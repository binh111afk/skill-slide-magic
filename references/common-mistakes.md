# Checklist lỗi thường gặp trước khi giao

Đây là checklist tổng hợp phản hồi thực trong quá trình xây skill. Dùng để phát hiện vấn đề rồi sửa ở đúng cấp, không phải danh sách hiệu ứng phải thêm vào mọi bài. Hướng dẫn triển khai chi tiết nằm ở các tài liệu được liên kết.

| Lỗi dễ mắc | Dấu hiệu quan sát được | Cách sửa và điều kiện đạt |
| --- | --- | --- |
| Bìa đẹp chung chung, không nói đúng chủ thể | Hình chỉ làm nền hoặc thumbnail; title thay sang chủ đề khác vẫn hợp nguyên layout | Chọn hình đúng chủ đề, có sức nặng và một ý tưởng tương tác chữ–hình. Xem [bốn ví dụ bìa](cover-design.md); học cơ chế, không sao chép họa tiết |
| Ép bài vào style mẫu cũ | Chủ đề sáng/hiện đại nhưng vẫn giấy kem, watercolor, serif chỉ vì ví dụ dùng vậy | Chọn lại art direction từ brief; xem [chọn style](style-selection-and-originality.md). Bài mới có lý do riêng cho chất liệu, type và màu |
| Gọi đổi màu là đổi phong cách | Các bộ có cùng vị trí hình/chữ và cùng outline | Đổi cách dùng hình, framing, type và bố cục theo concept; không chỉ đổi palette |
| Hình và chữ rời rạc | Tranh như sticker hoặc một ô thêm vào cuối | Thiết kế cùng lúc tâm điểm, vùng đọc, trục, điểm neo và lớp; quan hệ nhìn thấy được |
| Lặp hero quá nhiều | Một Ngọ Môn/bàn tay dùng ở bìa rồi thêm nhiều trang | Theo dõi asset_id và tần suất. Chọn hình khác theo nội dung; lặp nền/logo có chủ đích được xem riêng |
| Dựng theo outline có sẵn | Bài nào cũng ba bước, timeline, ba KPI, chart, table, team | Storyboard theo câu chuyện thật. Không thêm loại trang không cần chỉ để đủ mẫu |
| Bố cục cứng và vuông theo quán tính | Mọi ảnh chữ nhật, mọi hàng/cột giống nhau dù brief muốn mềm | Chọn frame/crop, khoảng thở và nhịp hình phù hợp; có thể bo góc, oval hoặc organic khi hợp. Không bo toàn bộ để chữa một concept sai |
| Font thiếu cá tính | Title dùng font mặc định vì có sẵn, không được thử với asset | Duyệt font theo hình dáng và dấu tiếng Việt, thiết kế scale/kerning/ngắt dòng; body có thể trung tính |
| Font quá mảnh | Nét dọc/title mất khi thu nhỏ hoặc trình chiếu, không nổi hơn body | Thử weight thật Medium/Semibold phù hợp; kiểm tra variable axis và kết quả render. Chữ nghệ thuật vẫn cần đủ lực và tương phản |
| Khai báo đúng font nhưng hiện sai | File ghi tên display nhưng preview vẫn là font thay thế | Xác minh renderer/font loading thực; không dựa vào metadata. Xem [typography](creative-typography.md) và giới hạn native/vector |
| Chữ quá sát hình | Số lớn/dấu/shadow gần mép ảnh, nhìn chật dù chưa overlap | Nới gutter theo phần hiển thị thật; căn lại cả cụm số/title/body/source. Xem [hoàn thiện](visual-finishing.md) |
| Che nhau vô tình | Ảnh nuốt dấu/chữ, chữ đè mặt người hoặc chi tiết chính | Đổi vùng đọc/crop/vị trí. Overlap chỉ hợp lệ khi có chủ ý và không mất thông tin cần nhận ra |
| Khung ảnh không hợp | Bo góc cắt chủ thể; khung tem/vòm gượng; mọi ảnh giống card | Chọn khung theo nội dung, giữ tỷ lệ, review crop đầy đủ; đa dạng có logic |
| Lạm dụng hoặc cấm hiệu ứng theo khuôn | Mọi title đều có cùng shadow/fade, hoặc bỏ mọi thủ pháp khiến ý tưởng thiếu sức sống | Chọn hiệu ứng theo ý đồ từng trang; có thể tạo cảm xúc, ánh sáng, chiều sâu hoặc quan hệ chữ–hình. Không áp preset/cấm hàng loạt; giữ thông tin đọc được. Nếu composite tạo viền ngoài ý muốn, sửa hoặc bỏ |
| Cutout giả hoặc mép xấu | Hộp trắng/checkerboard, viền halo, mất cành/mái/lỗ mở | Kiểm tra alpha thật trên nền sáng/tối, sửa mask, đặt có điểm neo. Với chứng cứ ưu tiên mask giữ pixels |
| Số liệu trông như dashboard AI | KPI cách đều/card/timeline chung chung, thiếu kỳ/đơn vị | Chọn exhibit theo câu hỏi, giữ native chart/table khi cần, nhãn trực tiếp và nguồn rõ. Xem [trang số liệu](artful-data.md) |
| Chỉ chăm bìa | Trang thân bài/bảng/link cẩu thả hoặc khác hệ | Review cả trang khó và toàn bộ thứ tự; chất lượng phải đi qua cả bài |
| Tin PASS hoặc thumbnail là đủ | Chưa xem chữ/dấu/crop ở kích thước thật | Xem từng trang đủ lớn rồi contact sheet, sửa và render lại. Script chỉ hỗ trợ kiểm tra cấu trúc |
| Tuyên bố chỉnh sửa/kiểm tra quá mức | Lettering vector được gọi editable text; chưa thử Canva/QR nhưng nói đã kiểm tra | Nói đúng phần nào sửa như text/artwork và công cụ nào đã kiểm tra; không che giới hạn bằng lời hứa |

## Cách dùng trong vòng cuối

Chọn các hàng có liên quan, kiểm tra trên artifact thật và sửa mọi lỗi quan sát được. Khi không áp dụng, không cần dựng thêm hiệu ứng/ảnh/chart chỉ để “đủ checklist”. Bản đẹp phải đúng nội dung, đọc rõ, hợp chủ đề, có điểm nhấn và không tạo cảm giác rập khuôn. Không dùng checklist để tự chấm điểm “wow” thay người dùng.
