# Slide Magic

Skill hướng dẫn AI tạo slide nghệ thuật: có ý tưởng thị giác rõ ràng, chữ và hình kết nối với nhau, bố cục đa dạng và nội dung dễ đọc.

Không mặc định nền giấy, một bảng màu hay một bố cục cho mọi đề tài. Chọn hướng thiết kế theo chủ đề, người xem và mẫu tham khảo; dùng hiệu ứng khi có chủ ý.

## Cài đặt

Clone repository vào thư mục skill mà ứng dụng AI của bạn hỗ trợ. Ví dụ với Codex trên Windows:

```powershell
git clone https://github.com/binh111afk/skill-slide-magic.git "$env:USERPROFILE/.agents/skills/slide-magic"
```

Nếu tải ZIP, giải nén và đặt thư mục chứa `SKILL.md` thành `slide-magic` trong thư mục skill của ứng dụng. Không để lồng thêm một cấp `slide-magic/slide-magic/`.

Mở lại phiên AI nếu ứng dụng cần tải lại danh sách skill. Với tác nhân không có cơ chế cài skill, yêu cầu nó đọc `SKILL.md`, sau đó mở những tài liệu được liên kết theo công việc.

## Sử dụng

```text
Dùng $slide-magic tạo bộ 5 slide về Bắc Ninh.
Chọn hướng nghệ thuật hợp chủ đề, đầu tư bìa, kết nối chữ với hình,
đa dạng bố cục, giữ chữ dễ đọc và kiểm tra ảnh render trước khi giao.
```

Skill hướng dẫn cách làm; khả năng tạo ảnh, tìm ảnh, tách nền và dựng PowerPoint phụ thuộc công cụ của AI. Nếu không tạo ảnh được, dùng ảnh người dùng cung cấp hoặc nguồn bên ngoài phù hợp, cùng typography và đồ họa vector. Không giả vờ đã tạo, tách nền hay kiểm tra một kết quả chưa thực hiện.

## Quy trình chính

1. Đọc brief, xem toàn bộ mẫu và xác định điều cần giữ.
2. Chọn hướng nghệ thuật phù hợp; không sao chép một preset cho mọi đề tài.
3. Lập câu chuyện, ý tưởng bìa và quan hệ giữa các trang.
4. Tìm hoặc tạo tài sản hình ảnh; tách nền khi cần, chọn font hỗ trợ tiếng Việt.
5. Dựng chữ, ảnh, khung và lớp theo một bố cục có chủ ý; ưu tiên khả năng chỉnh sửa.
6. Render và xem từng trang lẫn toàn bộ deck; sửa khoảng cách, tương phản, crop, font, overlap và trang số liệu.

## Tài liệu

- [Hướng dẫn chính](SKILL.md)
- [Calibration bằng ảnh đạt–chưa đạt](references/visual-calibration.md)
- [Dựng tài sản hình ảnh và typography thật](references/building-the-visual.md)
- [Workflow chi tiết](references/workflow.md)
- [Chọn phong cách và tránh rập khuôn](references/style-selection-and-originality.md)
- [Thiết kế bìa](references/cover-design.md)
- [Bố cục sáng tạo](references/creative-composition.md)
- [Typography sáng tạo](references/creative-typography.md)
- [Tìm ảnh và tách nền](references/image-sourcing-and-cutouts.md)
- [Thiết kế trang số liệu](references/artful-data.md)
- [Các lỗi thường gặp](references/common-mistakes.md)
- [Kiểm tra chất lượng](references/quality-gates.md)

`assets/` chứa ví dụ và ảnh tham khảo; đọc tài liệu để phân biệt mẫu tích cực với ví dụ lỗi. Không dùng bộ ví dụ như một template cố định.

`scripts/check_deck.py` hỗ trợ kiểm tra cấu trúc PPTX; không thay thế việc xem ảnh render và đánh giá thiết kế.

`assets/fonts/` chứa một số font OFL cùng giấy phép và nguồn để dùng trong dự án, không phải cặp font bắt buộc. `scripts/render_lettering.mjs` là helper tùy chọn để tạo SVG glyph outline khi renderer không giữ đúng font; đọc hướng dẫn dựng typography trước khi dùng. Nó dùng thư viện có sẵn trong môi trường, không tự cài font toàn cục hoặc phụ thuộc mới.
