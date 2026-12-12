import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const [specFile,moduleRoot]=process.argv.slice(2);
if(!specFile)throw new Error('Usage: node render_lettering.mjs spec.json [node_modules_directory]');
const specPath=path.resolve(specFile),base=path.dirname(specPath);
const spec=JSON.parse((await fs.readFile(specPath,'utf8')).replace(/^\uFEFF/,''));
const canvasModule=moduleRoot?require.resolve('@napi-rs/canvas',{paths:[path.resolve(moduleRoot)]}):require.resolve('@napi-rs/canvas');
const {createCanvas,GlobalFonts,SvgExportFlag}=require(canvasModule);
const fontFile=path.resolve(base,spec.fontFile),family='SlideMagicProjectFont';
if(!GlobalFonts.registerFromPath(fontFile,family))throw new Error('Font registration failed: '+fontFile);
const size=spec.fontSizePx??144,weight=spec.weight??700,padding=spec.padding??8;
if(!Number.isFinite(size)||size<=0||size>2000)throw new Error('Invalid fontSizePx');
const lines=String(spec.text??'').split('\n');
if(!lines.some(x=>x.trim()))throw new Error('text is empty');
const leading=size*(spec.lineHeight??1.12),font=`${weight} ${size}px "${family}"`;
const measure=createCanvas(1,1).getContext('2d');measure.font=font;
let minX=Infinity,maxX=-Infinity,minY=Infinity,maxY=-Infinity;
for(let i=0;i<lines.length;i++){
 const m=measure.measureText(lines[i]);
 minX=Math.min(minX,-m.actualBoundingBoxLeft);maxX=Math.max(maxX,m.actualBoundingBoxRight);
 minY=Math.min(minY,i*leading-m.actualBoundingBoxAscent);maxY=Math.max(maxY,i*leading+m.actualBoundingBoxDescent);
}
const width=Math.ceil(maxX-minX+padding*2),height=Math.ceil(maxY-minY+padding*2);
if(width>16000||height>16000)throw new Error('Artwork too large; reduce fontSizePx');
function draw(ctx){
 ctx.font=font;ctx.textBaseline='alphabetic';ctx.fillStyle=spec.fill??'#163B40';
 for(let i=0;i<lines.length;i++)ctx.fillText(lines[i],padding-minX,padding-minY+i*leading);
}
const svgCanvas=createCanvas(width,height,SvgExportFlag.ConvertTextToPaths);draw(svgCanvas.getContext('2d'));
const svg=svgCanvas.getContent();
if(/<text(?:\s|>)/i.test(svg.toString()))throw new Error('SVG still contains text instead of glyph outlines');
const output=path.resolve(base,spec.outputSvg);await fs.mkdir(path.dirname(output),{recursive:true});await fs.writeFile(output,svg);
if(spec.outputPng){const png=createCanvas(width,height);draw(png.getContext('2d'));const pngFile=path.resolve(base,spec.outputPng);await fs.mkdir(path.dirname(pngFile),{recursive:true});await fs.writeFile(pngFile,png.toBuffer('image/png'));}
const metadata={text:spec.text,fontFile:spec.fontFile,fontSizePx:size,weight,width,height,fill:spec.fill??'#163B40',editableAs:'lettering artwork, not native text'};
await fs.writeFile(output+'.json',JSON.stringify(metadata,null,2));
process.stdout.write(JSON.stringify({...metadata,outputSvg:output})+'\n');
