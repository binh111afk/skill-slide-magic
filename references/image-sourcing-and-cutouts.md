# Tìm hình bên ngoài và biến thành thành phần slide

## Chọn nhánh trước khi chọn ảnh

**Ảnh thật là lựa chọn ưu tiên để khảo sát trước**, đặc biệt với văn học, lịch sử, văn hóa và chủ thể có thật. Tìm ảnh, xem bản gốc, thử crop/quan hệ với chữ rồi mới quyết định có cần gen. Đây là thứ tự ra quyết định, không bắt mọi bộ phải dùng ảnh thật nếu brief hoặc art direction cần minh họa. Gen phù hợp cho trang trí, vật liệu, ẩn dụ, thế giới minh họa chủ đích hoặc chỗ thiếu ảnh phù hợp; không mặc định gen lại chủ thể chính.

Với văn học: nhân vật hư cấu không có ảnh đời thực. Ưu tiên ảnh sách/tác giả/bối cảnh liên quan hoặc ảnh phim, sân khấu chuyển thể đã xác minh. Ghi rõ ảnh từ tác phẩm chuyển thể nào, không nhầm cảnh phim với toàn bộ nội dung truyện và không giả ảnh gen thành ảnh phim. Giữ nguyên tương tác trong cảnh nếu tách người ra sẽ làm mất ý nghĩa, ví dụ Thị Nở trao bát cháo cho Chí. Chỉ tách nền khi nó giúp dàn dựng thật sự.

Chọn theo việc hình cần làm:

| Nhu cầu | Nhánh ưu tiên |
| --- | --- |
| Địa danh, nhân vật, hiện vật hay sản phẩm thật | Ảnh người dùng hoặc ảnh thật đã xác minh nguồn |
| Nhân vật văn học hư cấu | Ảnh phim/sân khấu chuyển thể đúng nhân vật, ghi rõ nguồn và vai trò minh họa |
| Cảnh ẩn dụ, chất liệu, thế giới minh họa riêng | Gen nếu công cụ hỗ trợ |
| Hình học, đường dẫn, nhãn và dữ liệu | Đối tượng native |
| Chủ thể cần chen lớp chữ hoặc ghép cảnh | Ảnh tách nền/cutout với alpha thật |

Kết hợp các nhánh trong cùng bộ được phép nếu có cùng art direction. Không coi “không gen ảnh” đồng nghĩa với “chỉ được vẽ hình tròn”.

## Workflow tìm ảnh có chủ đích

1. Viết asset brief: chủ thể nào, vai trò, góc chụp, hướng, kích thước dự kiến, tỷ lệ, cần tách phần gì và vùng chữ ở đâu.
2. Tìm bằng tên cụ thể + góc chụp/loại ảnh. Có thể thử tiếng Việt và tiếng Anh; với hiện vật thêm địa điểm/đơn vị lưu giữ để tránh nhầm.
3. Xem kết quả và mở trang gốc. Một thumbnail đẹp chưa đủ: kiểm tra chủ thể, tác giả, kích thước thật, quyền sử dụng và link tải.
4. Chọn ảnh theo **silhouette và bố cục**: mái/cành/tượng có đường biên rõ; chi tiết không bị che; góc phù hợp; đủ pixels ở kích thước đặt cuối. Đừng chọn ảnh xấu về bố cục rồi trông chờ tách nền cứu toàn bộ.
5. Tải bản hợp lệ phù hợp độ phân giải, giữ bản gốc. Không hotlink làm tài sản duy nhất trong deck; không tải để né hạn chế hiển thị/truy cập. Không xóa watermark.
6. Ghi manifest: trang nguồn, URL ảnh, tác giả/đơn vị, giấy phép/điều kiện, thay đổi đã làm, slide dùng. Credit đi vào Notes hoặc vị trí nhìn thấy khi điều kiện dùng yêu cầu.

Ưu tiên ảnh thật đúng chủ thể hơn hình đẹp nhưng không xác minh được. Không gọi ảnh được tìm qua công cụ tìm kiếm là “miễn phí bản quyền” nếu chưa kiểm tra.

## Workflow tách nền

**Đích:** chủ thể có silhouette sạch để đặt lên các nền khác nhau, không phải một ảnh có nền trắng trông giống cutout.

1. Xem ảnh gốc; xác định phần giữ: mái, chân đế, cành, bàn tay… và phần bỏ: trời, tường hậu cảnh, pavement…
2. Chọn công cụ có sẵn: background remover/segmentation/mask editor; hoặc công cụ chỉnh ảnh hỗ trợ alpha. Đọc khả năng thật, không giả định CLI hay API tồn tại. Công cụ có thể cần tải model hoặc có phí; không tự hứa kết quả trước khi chạy.
3. Với ảnh chứng cứ hoặc công trình cần chính xác, ưu tiên mask giữ nguyên pixels. Công cụ generative có thể thay chi tiết dù prompt bảo giữ; kiểm tra và không dùng thay bản gốc làm chứng cứ chính xác nếu bị biến đổi.
4. Xuất PNG/WebP có alpha, giữ file gốc riêng. Crop biên trong suốt thừa để khung đặt và điểm neo có ý nghĩa.
5. Xem trên nền sáng và tối ở kích thước sử dụng. Tìm viền trắng/đen, lỗ thủng, mép tóc/cành/mái bị mất, mảng nền còn sót và shadow hình chữ nhật. Kiểm tra pixel alpha thật, không chỉ phần mở rộng `.png`.
6. Nếu mép chưa đạt, chỉnh mask hoặc chạy lại mục tiêu cụ thể. Không dùng glow dày để che một mask hỏng.
7. Đặt vào trang với một quan hệ rõ: chân đế chạm mép, mái che một phần chữ, cành hướng vào nội dung hoặc vật thể nối hai vùng. Kiểm tra ở bản render cuối.

Prompt ví dụ khi chỉ có công cụ chỉnh ảnh generative:

```text
Extract [exact subject] from the supplied photograph onto a genuinely
transparent background. Keep [silhouette, geometry, color, camera angle,
fine edge details]. Remove only [specified background]. Do not redraw,
stylize, add or alter the subject. Preserve holes/openings where appropriate.
Crop with modest transparent padding. No opaque white box, checkerboard
pixels, new text or rectangular cast shadow.
```

Prompt không phải bằng chứng rằng pixels giữ nguyên; vẫn so với ảnh gốc.

## Ghép ảnh và chữ thành một cảnh

- Đặt nền/chất liệu ở lớp sau; chữ lớn native ở giữa; cutout ở lớp trước. Đây là kỹ thuật mask bằng hình chồng, không cần biến toàn bộ slide thành ảnh.
- Giữ đủ phần nhận diện của mỗi chữ; dấu tiếng Việt không bị nuốt. Có thể cho mái đi qua chân chữ, không nên che cả từ để người xem đoán.
- Cân tỷ lệ chủ thể với type; một công trình bé dưới chữ khổng lồ có thể chỉ như sticker. Cho nó đủ trọng lượng để tạo không gian chung.
- Crop chi tiết từ cùng ảnh thật để nối bìa với trang giải thích; nếu lặp, đổi vai trò có chủ đích, không rải cùng silhouette khắp nơi.
- Ảnh tư liệu chính xác giữ bản gốc; cutout chỉnh generative có thể chỉ dùng làm minh họa trang trí và phải ghi rõ khi dễ gây nhầm.

## Khi thiếu công cụ

- **Không gen được:** dùng ảnh nguồn thật/ảnh người dùng và typography native; vẫn làm đủ art direction và QA.
- **Không có search:** dùng assets được cung cấp hoặc có sẵn, nói rõ khi thiếu ảnh thật thiết yếu; không bịa URL hay nguồn.
- **Không tách nền được:** tìm asset có alpha hợp lệ hoặc chọn ảnh toàn khung, dải ảnh tràn mép, crop có chủ đích. Không giả alpha bằng một mảng màu gần giống nền.
- **Không có ảnh phù hợp:** dùng hướng typography/editorial khi hợp chủ đề. Nếu yêu cầu bắt buộc là ảnh thật chính xác mà thiếu nguồn, cần xin nguồn hoặc làm rõ phần chờ, không tự gen thay.
