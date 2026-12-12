# Dựng được ý tưởng, không dừng ở lời mô tả

Đọc khi tạo bộ nghệ thuật mới. Các lượt thử cho thấy chỉ xem mẫu và đọc “hòa chữ–hình” vẫn dễ ra ảnh lớn + font hệ thống + dải màu. Tài liệu này hướng dẫn chuẩn bị vật liệu để triển khai ý tưởng thật, không đưa một template cố định.

## Tài sản hình ảnh phải có khả năng dàn dựng

Sau khi chọn chủ thể, tìm/tạo asset theo **vai trò**: hero có silhouette hoặc cảnh có vùng chữ; nền/không gian phụ; chi tiết hỗ trợ khi thực sự cần. Một ảnh ngẫu nhiên đúng địa danh chưa chắc phù hợp bìa. Xem nó có thể tạo một composition ở tỷ lệ slide hay không.

Với nguồn thật, giữ đặc điểm nhận diện. Có thể tách công trình khỏi trời, giữ người ở foreground, dùng chi tiết thật của vật thể để tạo trục; chọn công cụ mask/cutout phù hợp. Với nền minh họa/cảnh phụ, được tự sáng tạo bằng công cụ gen nếu hữu ích, ghi rõ đó là minh họa, không giả làm bằng chứng địa lý. **Ảnh thật và nền sáng tạo có thể kết hợp**; yêu cầu đúng tư liệu không buộc cả bộ chỉ là ảnh nguyên khung.

Nếu có công cụ tạo/chỉnh ảnh, chủ động dùng cho asset mà concept cần: vùng cảnh yên cho chữ, họa tiết cùng chất liệu, cutout hoặc một cụm minh họa riêng. Không gen toàn slide có chữ. Nếu thiếu công cụ gen, vẫn tạo composition từ ảnh thật chất lượng, mask/vector và typography; chọn ý tưởng thực hiện được. Đừng thay phần minh họa quan trọng bằng vài tam giác/hình hộp vẽ vội rồi gọi đó là kiến trúc có cá tính.

**Một phép xoay chữ không đủ:** xoay tên theo đường cầu có thể là bước đầu, nhưng nếu toàn trang vẫn là ảnh đầy khung + tên nghiêng + một footer lớn, hãy xem lại hierarchy/crop/vùng đọc và tinh thần bài. Không chọn nó chỉ vì dễ dựng native.

## Typography có đường triển khai thực

Gói có một số font OFL để giảm phụ thuộc font cài sẵn; không phải danh sách phải dùng hay cặp font mặc định:

| Tài nguyên | Khả năng để cân nhắc |
| --- | --- |
| `assets/fonts/Bungee-Regular.ttf` | Khối chữ display nặng, hình rõ; dùng khi tinh thần bài hợp |
| `assets/fonts/BricolageGrotesque-Variable.ttf` | Sans display có chi tiết hình dáng và dải weight; có thể hợp hướng sáng/đương đại |
| `assets/fonts/Fraunces-Variable.ttf` | Serif display có trục mềm và optical size; cân nhắc khi chất liệu cần tính biểu cảm |
| `assets/fonts/DancingScript-Variable.ttf` | Chữ viết mềm để nhấn một cụm ngắn, không dùng làm body |

Font không tự tạo ra nghệ thuật. Thử từ có dấu thật với asset thật; chọn hình dáng/weight rồi chỉnh size/spacing/vùng âm và lớp. Có thể tìm font khác hợp hơn, giữ phép dùng và nguồn. Các file OFL và nguồn nằm cùng bộ font.

Không sửa font thiếu glyph bằng việc thay cả display sang Arial/Bahnschrift rồi coi là hoàn tất. **Có glyph không đồng nghĩa renderer hiện đúng font/weight.** Mở bản render, đối chiếu mẫu chữ gốc. Font bị trộn glyph, nét quá mảnh hoặc rơi về generic là lỗi cần xử lý.

Ưu tiên title native khi giữ được hình dáng. Nếu công cụ không nạp được font dự án, chuyển đúng cụm display sang SVG glyph outline hoặc PNG trong suốt đủ nét, giữ text nguồn trong alt/Notes, body/data vẫn native. Nói rõ artwork không sửa như text. Không chấp nhận giảm chất lượng title chỉ để mọi chữ đều native.

### Helper tùy chọn cho SVG chữ thật

`scripts/render_lettering.mjs` dùng `@napi-rs/canvas` **đã có trong môi trường**. Không tự cài thư viện nếu chưa có quyền. Tìm runtime/node_modules của môi trường, không copy đường dẫn máy khác. Có thể dùng công cụ tương đương.

Tạo spec JSON trong thư mục dự án, đường dẫn tương đối theo vị trí spec:

```json
{
  "text": "TÊN CHỦ ĐỀ",
  "fontFile": "../skill/slide-magic/assets/fonts/BricolageGrotesque-Variable.ttf",
  "fontSizePx": 160,
  "weight": 800,
  "fill": "#163B40",
  "padding": 8,
  "outputSvg": "assets/title.svg",
  "outputPng": "assets/title-proof.png"
}
```

```text
node path/to/slide-magic/scripts/render_lettering.mjs spec.json path/to/node_modules
```

Helper đo biên glyph thật, chừa dấu và xuất SVG paths + JSON kích thước/source text; PNG là proof, không phải cả slide. Đặt artwork đúng tỷ lệ theo width/height trả về, không kéo méo. Đây là bước sản xuất lettering, không thay việc chọn type hoặc dàn trang. Với variable axes/kerning đặc biệt cần công cụ tinh hơn, kiểm tra phiên bản/API thực và proof trước khi dùng.

## Tự chọn phương án bằng bản dựng

Nếu bìa đầu chỉ đạt mức C/D trong calibration, dựng một **phương án khác thật sự về composition** bằng asset/type thật rồi mở hai render cạnh nhau. Chọn phương án gần chuẩn hơn hoặc làm lại. Không coi đổi màu/bo góc là phương án mới. Không cần tạo một số concept cố định hay trình người dùng duyệt.

Khi thân bài rơi về báo cáo thông thường, chọn một trang khó và dựng lại bằng chi tiết/hành động của chủ thể. Có thể vẫn giữ trang yên hoặc nguyên ảnh; nó phải có hierarchy và crop thuyết phục. Không phủ thêm hiệu ứng lên cả bộ để tạo khác biệt.

Nguồn font: [Bungee](https://github.com/google/fonts/tree/main/ofl/bungee), [Bricolage Grotesque](https://github.com/google/fonts/tree/main/ofl/bricolagegrotesque), [Fraunces](https://github.com/google/fonts/tree/main/ofl/fraunces), [Dancing Script](https://github.com/google/fonts/tree/main/ofl/dancingscript). Giấy phép OFL đi kèm từng họ; không suy ra font thương mại khác được phân phối cùng điều kiện.
