#!/usr/bin/env python3
"""Portable PPTX package checks. Not an aesthetic or rendering validator."""
import argparse
import hashlib
import json
import posixpath
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

NS = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
}
REL_NS = 'http://schemas.openxmlformats.org/package/2006/relationships'


def relationship_source(path):
    if path == '_rels/.rels':
        return ''
    folder, name = posixpath.split(path)
    return posixpath.join(posixpath.dirname(folder), name[:-5])


def target_path(source, target):
    path = unquote(urlsplit(target).path)
    if not path:
        return source
    if path.startswith('/'):
        return posixpath.normpath(path.lstrip('/'))
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), path))


def inspect(path, minimum=None, maximum=None):
    report = {'file': str(path), 'errors': [], 'warnings': [], 'slides': []}
    errors, warnings = report['errors'], report['warnings']
    with zipfile.ZipFile(path) as package:
        names = set(package.namelist())
        bad = package.testzip()
        if bad:
            errors.append('CRC failure: ' + bad)
        relations = {}
        for name in sorted(names):
            if not name.endswith('.rels'):
                continue
            source = relationship_source(name)
            if source and source not in names:
                errors.append('Relationship source missing: ' + source)
            rels = {}
            for rel in ET.fromstring(package.read(name)):
                if rel.tag != '{' + REL_NS + '}Relationship':
                    continue
                rid = rel.get('Id')
                external = rel.get('TargetMode') == 'External'
                target = rel.get('Target', '')
                resolved = target if external else target_path(source, target)
                if rid in rels:
                    errors.append('Duplicate relationship ID: ' + name + ' ' + str(rid))
                rels[rid] = {'type': rel.get('Type', ''), 'target': resolved, 'external': external}
                if not external and resolved not in names:
                    errors.append('Missing internal target: ' + name + ' -> ' + resolved)
            relations[source] = rels
        presentation = ET.fromstring(package.read('ppt/presentation.xml'))
        ordered = presentation.findall('p:sldIdLst/p:sldId', NS)
        report['slide_count'] = len(ordered)
        if minimum is not None and len(ordered) < minimum:
            errors.append('Slide count is below minimum ' + str(minimum))
        if maximum is not None and len(ordered) > maximum:
            errors.append('Slide count exceeds maximum ' + str(maximum))
        if not ordered:
            errors.append('No slides in presentation order')
        image_usage = {}
        for index, slide_id in enumerate(ordered, 1):
            rel = relations.get('ppt/presentation.xml', {}).get(slide_id.get('{' + NS['r'] + '}id'))
            if not rel or rel['external'] or not rel['type'].endswith('/slide'):
                errors.append('Invalid ordered slide relationship: ' + str(index))
                continue
            part = rel['target']
            if part not in names:
                continue
            root = ET.fromstring(package.read(part))
            texts = [node.text or '' for node in root.findall('.//a:t', NS)]
            fonts = sorted({node.get('typeface') for node in root.iter()
                            if node.tag in {'{' + NS['a'] + '}' + n for n in ('latin', 'ea', 'cs')}
                            and node.get('typeface')})
            linked = relations.get(part, {})
            hyperlinks = [r['target'] for r in linked.values() if r['type'].endswith('/hyperlink')]
            media = sorted({r['target'] for r in linked.values()
                            if r['type'].endswith('/image') and not r['external'] and r['target'] in names})
            for target in media:
                image_bytes = package.read(target)
                if not image_bytes:
                    errors.append('Empty embedded image asset: ' + target)
                digest = hashlib.sha256(image_bytes).hexdigest()
                usage = image_usage.setdefault(digest, {'sha256': digest, 'parts': set(), 'slides': set()})
                usage['parts'].add(target)
                usage['slides'].add(index)
            item = {
                'number': index, 'part': part,
                'text_characters': sum(map(len, texts)),
                'native_shapes': len(root.findall('.//p:sp', NS)),
                'pictures': len(root.findall('.//p:pic', NS)),
                'tables': len(root.findall('.//a:tbl', NS)),
                'chart_references': sum(r['type'].endswith('/chart') for r in linked.values()),
                'declared_fonts_on_slide': fonts,
                'hyperlink_targets': hyperlinks,
                'image_parts': media,
                'external_image_relationships': sum(r['type'].endswith('/image') and r['external'] for r in linked.values()),
            }
            report['slides'].append(item)
            if not item['text_characters']:
                warnings.append('Slide %d: no native text; review intentional image-only/empty layout and inherited content' % index)
            if item['external_image_relationships']:
                warnings.append('Slide %d: external image links may not work offline; verify embedding for delivery' % index)
        report['reused_image_assets'] = [
            {'sha256': item['sha256'], 'parts': sorted(item['parts']), 'slides': sorted(item['slides'])}
            for item in image_usage.values() if len(item['slides']) > 1
        ]
        report['note'] = ('Counts describe slide XML, not inherited master/layout content. Reused image hashes are '
                          'an inventory for human review, not a failure: distinguish hero art from backgrounds/logos. Font declarations are not '
                          'effective rendered fonts. No visual, overflow, editability-completeness, QR, website, or Canva checks.')
    report['status'] = 'FAIL' if errors else 'PASS'
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('presentation', type=Path)
    parser.add_argument('--min-slides', type=int)
    parser.add_argument('--max-slides', type=int)
    args = parser.parse_args()
    if any(v is not None and v < 0 for v in (args.min_slides, args.max_slides)):
        parser.error('Slide limits must be nonnegative')
    if args.min_slides is not None and args.max_slides is not None and args.min_slides > args.max_slides:
        parser.error('Minimum exceeds maximum')
    try:
        report = inspect(args.presentation, args.min_slides, args.max_slides)
    except (OSError, zipfile.BadZipFile, ET.ParseError, KeyError, ValueError) as exc:
        report = {'file': str(args.presentation), 'status': 'FAIL', 'errors': [str(exc)]}
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 1 if report['status'] == 'FAIL' else 0


if __name__ == '__main__':
    sys.exit(main())
