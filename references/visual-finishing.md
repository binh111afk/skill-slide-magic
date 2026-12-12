# Khung ảnh, shadow, fade và độ mềm

## Hình dạng khung là một quyết định thiết kế

Không mặc định mọi ảnh là hình chữ nhật góc vuông; cũng không bo mọi thứ như giao diện app. Chọn từ chủ thể và concept:

| Khung | Hợp khi | Cần tránh |
| --- | --- | --- |
| Chữ nhật/crop tràn mép | Phong cảnh, tư liệu có nhiều thông tin, nhịp editorial | Lề vô tình biến cảnh nhập vai thành thumbnail |
| Bo góc | Hướng sáng, thân thiện, mềm; ảnh người/đời sống | Radius quá lớn cắt đầu/chủ thể; mọi ảnh biến thành card |
| Vòm/cửa sổ | Có ý niệm kiến trúc/khung nhìn phù hợp | Dùng chỉ vì “nghệ”, cắt mất nội dung |
| Tròn/oval | Chi tiết tập trung hoặc chân dung phù hợp | Crop nhóm người/phong cảnh dài thành ảnh khó hiểu |
| Khung tem/collage/giấy | Có câu chuyện tương ứng | Ép chủ đề hiện đại vào scrapbook |
| Cutout không khung | Chủ thể cần chen lớp và neo cảnh | Mép alpha xấu, lơ lửng, thiếu điểm tựa |

Với canvas 1280×720, radius khoảng 16–36 px là phạm vi thử cho ảnh lớn mềm; đây không phải số bắt buộc. Xem ảnh thật sau khi crop. Cùng một họ ảnh so sánh nên dùng frame có logic chung, không mỗi ảnh một hình tùy hứng. Giữ lề và khoảng cách đủ để frame được nhận ra.

## Typography có chiều sâu

### Quyết định có cần hiệu ứng không

Không có preset hiệu ứng hay quy định mọi title phải phẳng. Bắt đầu bằng ý đồ và quan hệ chữ–hình, đồng thời chọn font, weight, tỷ lệ, khoảng cách và tương phản. Hiệu ứng có thể giúp diễn đạt một ý, tạo cảm xúc, chiều sâu, ánh sáng hoặc một liên tưởng thị giác. Xác định được nó làm gì ở **trang cụ thể**, thay vì bật vì công cụ có sẵn.

So các phương án ở kích thước thật: ý tưởng có rõ hơn, có điểm nhấn và đọc được không? Một kỹ thuật có ích ở bìa không tự có ích trên mốc năm hay gallery. Không áp preset lên mọi title, không đặt chỉ tiêu số hiệu ứng, không làm mờ dữ liệu chỉ để lặp treatment. Nếu hiệu ứng không đóng góp, bỏ; nếu nó là phần quan trọng của ý tưởng và thực hiện tốt, giữ. Đừng biến chống lạm dụng thành phong cách tối giản bắt buộc.

Các kỹ thuật dưới đây là lựa chọn có điều kiện, không phải việc phải làm. Chọn theo vùng ảnh và vai trò chữ. Không thêm shadow vì tiêu đề đang nhạt do font/layout chọn sai.

### Soft shadow

Dùng cho chữ trên ảnh khi cần tách khỏi chi tiết hoặc muốn lớp chữ nổi nhẹ. Chọn màu bóng từ cảnh/màu mực, độ lệch nhỏ, blur đủ mềm và opacity thấp. Điểm thử cho title lớn: offset khoảng 1–4 pt, blur 6–15 pt, opacity 15–30%; xem lại ở kích thước thật. Không coi các con số này là preset cho mọi font/cỡ/nền.

Kiểm tra hiệu ứng tác động lên **glyph**, không thành bóng của hình chữ nhật chứa chữ. Bóng cứng, đen đậm, lệch xa thường làm chữ nặng và cũ. Trên nền trắng phẳng, shadow có thể không cần. Giữ chung hướng sáng nếu nhiều lớp có bóng.

### Fade/độ mờ một phần chữ

Có thể dùng ở title/word art để hòa chân chữ vào cảnh hoặc tạo khoảng chuyển. Giữ phần định danh của từ và dấu đủ rõ. Ví dụ thân trên chữ rõ, phần thấp giảm alpha dần; không làm mất nửa một từ quan trọng và bắt người xem đoán.

Ưu tiên native gradient text fill/alpha mask khi backend hỗ trợ. Nếu không, dùng thủ pháp lớp ảnh trước chữ hoặc vector/mask theo khả năng có thật. Một hình chữ nhật cùng màu nền phủ lên chữ chỉ phù hợp trên nền phẳng và khi mép chuyển đã được xử lý; nó thường hỏng trên ảnh. Không giả đã làm blur/fade nếu API không hỗ trợ. Nếu buộc dùng ảnh chữ riêng, giữ wording trong Notes và nói rõ phần đó không editable như text.

Không fade body, nhãn số liệu, nguồn hoặc hướng dẫn bắt buộc. Với title cần đọc trọn, hiệu ứng chỉ làm mờ vùng không mất khả năng nhận diện. Kiểm tra hai chiều: ảnh che chữ và chữ che chi tiết hình. Overlap hợp lệ cần lý do; collision vô tình phải sửa.

### Outline/ghost type

Có thể tạo chữ viền hoặc một lớp chữ nhẹ phía sau để dẫn mắt, nhưng chỉ một treatment mạnh cho một vùng. Đừng chồng shadow + outline + glow + gradient vì muốn “wow”. Lớp phụ không được tranh với title chính hoặc nhìn như chữ bị nhân đôi lỗi.

## Làm mềm mà vẫn rõ

### Khoảng cách giữa hình và chữ

Một bố cục không va chạm vẫn có thể quá sát. Chừa một gutter nhìn thấy được giữa mép ảnh/khung và chữ, kể cả chữ số lớn, dấu, outline và shadow. Với hai vùng độc lập trên canvas 1280×720, khoảng 32–56 px là điểm thử; tùy chủ thể và độ lớn chữ mà điều chỉnh, không coi là luật cố định. Đo phần hiển thị thật, không chỉ text box hoặc khung SVG có padding.

Khi một mốc lớn như “1993” đứng ngay cạnh vùng ảnh, căn lại cả cụm số–tiêu đề–body–nguồn theo một trục có khoảng thở. Không chỉ đẩy riêng số khiến các dòng dưới mất liên kết. Xem ở kích thước trình chiếu và thumbnail. Nếu chủ ý chen lớp, chỉ vùng chen lớp đó được bỏ gutter; không lấy lý do nghệ thuật để chấp nhận các chữ vô tình sát mép hoặc chạm hình.

Độ mềm có thể đến từ font có đường nét mềm, góc ảnh bo vừa phải, đường cong dẫn mắt, gradient rất nhẹ, ảnh có ánh sáng, khoảng trống và chênh lệch scale. Không cần bo mọi bảng, làm nhòe toàn bài hoặc tăng pastel đến thiếu tương phản.

Một bố cục quá cứng thường cần sửa cả type, crop và quan hệ; chỉ đổi radius từ 0 lên 24 không đủ. Một bố cục thiếu điểm nhấn cần một trọng tâm mạnh, không thêm nhiều hiệu ứng nhỏ cạnh tranh nhau.

## Vòng kiểm tra hoàn thiện

Xem title trước/sau hiệu ứng cạnh nhau. Giữ hiệu ứng khi nó giúp quan hệ hình–chữ hoặc thứ bậc nhìn tốt hơn. Xem từng cạnh frame, dấu tiếng Việt, vùng giao nhau, vị trí shadow và viền alpha. Sau đó thu nhỏ: chủ thể và từ chính vẫn phải nhận ra. Render lại bản xuất vì mask/gradient/shadow có thể khác giữa công cụ.
