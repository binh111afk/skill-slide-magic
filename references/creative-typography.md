# Typography sáng tạo và chữ chen lớp ảnh

“Sáng tạo chữ” thường là thiết kế cách chữ hoạt động trong bố cục; không nhất thiết tạo một file font mới. Tự thiết kế type treatment trong phạm vi brief, giữ đúng nội dung và dấu tiếng Việt.

## Từ mẫu đến quyết định

Quan sát chiều rộng/cao chữ, độ đậm, tương phản nét, khoảng cách, cách ngắt dòng, quan hệ với ảnh và tỷ lệ tiêu đề so với trang. Mẫu Ninh Bình cho thấy type có cá tính và cảnh cắt lớp; mẫu di sản cho thấy chữ lớn được công trình che một phần để tạo chiều sâu. Học cơ chế này, không sao chép tên địa danh hoặc ép mọi bài thành chữ hẹp in hoa.

Chọn một treatment chính và dùng có nhịp:

Với brief nghệ thuật, duyệt font theo **hình dáng chữ thực**, không dựa vào tên “display”. Thử một cụm có dấu dài vừa phải ở cỡ cuối: nét mềm hay sắc, độ rộng, tương phản nét, đầu nét, lòng chữ và dấu có hợp hình không? Chọn vài ứng viên thực sự khác nhau và xem cùng asset. Arial/Calibri có thể dùng cho body hoặc khi template bắt buộc, nhưng không phải lựa chọn title mặc định chỉ vì cài sẵn. Ngược lại, dùng một font lạ không tự làm layout nghệ thuật.

Nếu theme sáng/thân thiện mà type đang vuông, nặng và cứng, cân nhắc weight nhẹ hơn, hình chữ mềm/đặc trưng hơn, thay ngắt dòng và khoảng cách. Không chỉ thêm italic vào cùng một font nặng. Giữ hệ chữ ổn định sau khi chọn; không thay font mỗi trang để tạo sự đa dạng.

Ngược lại, **nghệ thuật không đồng nghĩa chữ mảnh**. Display có tương phản nét cao có thể mất nét dọc khi trình chiếu hoặc thu nhỏ. So Regular/Medium/Semibold ở kích thước dùng thật, tăng độ đậm khi chữ thiếu lực và giữ khác biệt rõ với body. Với variable font, xác minh trục weight thực đã được áp dụng; yêu cầu CSS “700” hoặc bật Bold không chứng minh renderer đã chọn đúng instance. Ưu tiên instance/font weight thật. Nếu dùng lettering outline và chỉ cần tăng độ dày nhẹ, có thể mở rộng viền cùng màu có kiểm soát; xem lại dấu, khoảng trống trong chữ và các nét giao nhau. Không dùng viền quá dày làm bít lòng chữ hoặc phá đặc trưng font.

| Treatment | Cách dựng | Điều kiểm tra |
| --- | --- | --- |
| Chữ lớn như kiến trúc trang | Native type lớn, align theo hình | Còn đọc được, không đẩy body thành chú thích |
| Title nhiều dòng có nhịp | Ngắt theo nghĩa, scale có phân cấp | Không vỡ cụm từ hoặc mất dấu |
| Chữ và hình đan lớp | Nền → native title → cutout | Giữ nhận diện từng từ, alpha sạch |
| Từ nhấn italic/khác weight | Một vai trò nhấn ổn định | Không đổi kiểu tùy hứng mỗi dòng |
| Khoảng cách chữ có chủ đích | Tracking/kerning khi backend hỗ trợ | Khoảng trống quanh dấu, đọc ở thumbnail |
| Outline/echo chữ | Native khi hỗ trợ; layer phụ giảm tương phản | Không tạo bóng rối hoặc bản sao lệch vô nghĩa |

Không dùng tất cả treatment cùng lúc. Body, caption và dữ liệu giữ hệ đơn giản để bìa có chỗ nổi bật.

## Workflow thực hành

1. Viết nguyên tiêu đề và xác định từ trọng tâm; giữ nguyên wording bị khóa.
2. Chọn font thật có glyph tiếng Việt, giấy phép phù hợp và khả dụng trong môi trường xuất. Dùng cặp display/body khi brief nghệ thuật hoặc mẫu phù hợp; giữ vai trò xuyên suốt.
3. Phác hai cách sắp chữ cạnh asset thật. So độ dài chữ, hướng mái/cành/chủ thể và khoảng trống, không phác chữ trên khung trống rồi hy vọng ảnh hợp sau.
4. Đặt title native; chỉnh size, line break, tracking hoặc vị trí. Nếu backend không hỗ trợ kerning riêng, dùng các từ/nhóm ký tự có lý do; tránh tách từng dấu khỏi chữ vì dễ lệch khi thay font.
5. Thêm foreground cutout để tạo chiều sâu ở một phần có kiểm soát. So lớp che ở cả preview và file xuất.
6. Kiểm tra ở thumbnail: nhận ra chủ đề và từ chính. Ở full size: dấu, mép, chữ cuối, baseline và sự giao nhau đều sạch.
7. Áp nguyên tắc cho title/body/divider/closing; không đem kiểu title 200 pt vào bảng hoặc đoạn dài.

Chọn hiệu ứng từ ý đồ thị giác, rồi đọc [visual-finishing.md](visual-finishing.md) để triển khai shadow, fade một phần chữ, outline hoặc depth. Có thể dùng để diễn đạt ý tưởng/cảm xúc, không chỉ chữa tương phản. Không mặc định dùng tất cả hoặc mặc định cấm tất cả. Review ở kích thước thật, giữ khả năng đọc và tránh lặp treatment theo quán tính. Với chữ làm khung ảnh hoặc chữ thành một phần của cảnh, đọc [creative-composition.md](creative-composition.md).

Nếu cần lettering rất đặc biệt không dựng được native, có thể dùng vector/ảnh chữ riêng nhưng phải kiểm tra chính tả từng ký tự, nói rõ phần đó không sửa như text và giữ chuỗi nội dung trong Notes. Không tự làm phẳng toàn bộ deck. Không nhận là đã “tạo font” khi chỉ dùng chữ ảnh hoặc font có sẵn.

Một cách triển khai khi có công cụ font/vector: nạp file font có phép dùng → layout cụm chữ và dấu ở cỡ thật → chuyển glyph thành paths → xuất SVG có alpha, giữ bounds và vùng an toàn → áp gradient/shadow được hỗ trợ → đặt riêng phần lettering vào trang. Ví dụ backend `@napi-rs/canvas` có thể hỗ trợ `SvgExportFlag.ConvertTextToPaths`; chỉ dùng nếu phiên bản đang có xác nhận API, không coi module này là phụ thuộc bắt buộc của skill. Giữ source font, license, chuỗi chữ và thông số dựng trong thư mục làm việc. Đây là phương án bảo toàn hình dáng khi native font không hoạt động, không phải mặc định cho mọi title.

## Bắt lỗi trước khi giao

- Chữ bị ảnh che đến mức đọc sai: đổi vị trí che/crop hoặc quy mô, không đổ lỗi người xem.
- Typeface lạ nhưng bố cục vẫn rời: sửa quan hệ hình–chữ, không tìm thêm font.
- Một title quá dài: nếu được phép thì biên tập theo nghĩa; nếu khóa wording thì đổi layout/chia dòng có chủ đích.
- Font chỉ đẹp trong renderer: thử trong ứng dụng đích, sửa fallback đúng vai.
- Mỗi trang một kiểu title: giảm treatment về cùng hệ, giữ khác biệt bằng bố cục/mật độ.
