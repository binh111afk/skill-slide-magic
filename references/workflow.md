# Workflow chi tiết

Workflow này triển khai entrypoint mới. Trước khi lập art direction, đọc [visual-calibration](visual-calibration.md), mở các ảnh mục tiêu và ví dụ lỗi. Đừng dùng ca giấy thủ công làm thẩm mỹ mặc định. Bản chỉ đạo, storyboard và PASS cấu trúc đều là phương tiện; ảnh render so với chuẩn thị giác mới quyết định có cần sửa concept hay không.

## 1. Đọc yêu cầu và audit mẫu

Tách ba lớp: **nội dung phải có**, **thẩm mỹ mong muốn**, **ràng buộc thao tác**. Ví dụ 16 trang là quy mô; “nghệ nhưng không rối” là thẩm mỹ; chỉ sửa một slide và lưu bản sao là ràng buộc. Không dùng thẩm mỹ để bỏ nội dung hoặc sửa ngoài phạm vi.

Nếu có deck, kiểm tra số trang, tỉ lệ, thứ tự, chữ, ảnh, layout/master và ghi chú. Tạo contact sheet. Với chỉnh cả bộ, đọc và xem đủ bộ; không chỉ xem bìa.

Audit bằng điều nhìn thấy được:

- Ảnh tràn mép, cắt nền hay trong khung? Phần nào ở tiền cảnh?
- Tiêu đề chiếm bao nhiêu diện tích? Chữ có vùng yên không?
- Họa tiết gắn với chủ đề ra sao: dẫn mắt, tạo khung, phân đoạn hay trang trí?
- Nền, cutout và các ảnh có cùng chất liệu không?
- Bảng/biểu đồ có theo hệ chữ và màu không?
- Có trang mạnh và trang nghỉ không? Bố cục có đổi theo nội dung không?

Không ghi chung chung “đẹp, premium, creative” mà thiếu cơ chế. Kết quả là một brief làm việc có đối tượng, mục đích, cấu trúc, ràng buộc và 3–5 đặc điểm thị giác có thể tái áp dụng.

## 2. Chọn hướng nghệ thuật

Chọn hướng với asset và chữ thật. Thử hình dáng/weight/scale của từ có dấu ngay cạnh/chung với asset, xem silhouette và vùng đọc. Không chốt oval/vòm rồi tìm ảnh để lấp; frame và cutout là hai cách xử lý khác nhau. Một concept chỉ tốt trong mô tả nhưng render giống nhóm chưa đạt trong calibration thì cần thay trước khi mở rộng.

Với đề mở, cân nhắc các hướng khác nhau khi cần như [style-selection-and-originality.md](style-selection-and-originality.md), rồi tự chọn hướng hợp nội dung và triển khai được cả bộ. Không cần một số lượng concept cố định hoặc bắt người dùng chọn khi họ đã giao quyền tự quyết. Đừng chọn giấy kem/serif chỉ vì ca minh họa dùng chúng. Tự do nghĩ cách dàn cảnh và tương tác chữ–hình theo [creative-composition.md](creative-composition.md).

Một hướng phải trả lời được hai câu: che chữ đi, hình có gợi đúng tinh thần bài không; và có thể tạo trang nhiều chữ, chia phần, dữ liệu trong cùng hệ không?

| Chủ đề | Hướng có cơ sở | Mô-típ có nhiệm vụ |
| --- | --- | --- |
| Hành trình văn hóa | Sổ tay quan sát, ảnh cắt nền, nét bản đồ | Đường đi dẫn hành trình; dấu lưu địa điểm; lớp giấy như tư liệu |
| Vườn cộng đồng | Gouache thực vật và cấu trúc phát triển | Cành nối phần; lá tạo vùng khung; màu hoa nhấn kết quả |
| Quy trình sáng tạo | Xưởng giấy, mực in và nét đang thành hình | Bàn tay tạo hành động; nét/ribbon là dòng ý tưởng; vật liệu neo cảnh |
| Biển và bảo tồn | Mặt nước, nhịp sóng, ảnh tài liệu chú giải | Đường nước dẫn mắt; lớp độ sâu chia phần; màu nhấn dành cho dữ liệu |

Đây là ví dụ tư duy, không phải mô-típ bắt buộc.

### Bản chỉ đạo để tác nhân khác tiếp tục được

```yaml
project: Tên bài
audience: Người xem chính
purpose: Điều cần hiểu hoặc làm
canvas: Tỉ lệ và kích thước cụ thể
narrative: Một câu về logic hình ảnh toàn bộ bài
material: Chất liệu chính, nét, độ hạt và ánh sáng
palette:
  background: Màu và vai trò
  ink: Màu chữ chính
  accent: Màu nhấn, dùng ở đâu
  support: Màu phụ, giới hạn dùng
typography:
  display: Font, cỡ, độ đậm, cách dùng
  body: Font, cỡ, độ dài dòng
  captions_and_data: Quy tắc chữ nhỏ và dữ liệu
motifs:
  - name: Mô-típ
    meaning: Vì sao hợp chủ đề
    uses: Các nhiệm vụ được phép
    avoid: Cách dùng gây nhiễu
layout_grammar:
  margins: Lề và vùng an toàn
  quiet_zones: Vùng đặt chữ
  art_anchors: Điểm neo hình
  edge_rules: Tràn mép và crop
  depth_rules: Nền, nội dung, tiền cảnh
rhythm: Các họ trang và cách xen kẽ
editable: Phần cần là native objects
```

Điền giá trị thực trước khi dựng. Một tập tính từ thẩm mỹ không phải bản chỉ đạo.

## 3. Storyboard cả bài

Mỗi hàng storyboard gồm: số trang; vai trò; ý chính; nội dung bắt buộc; trọng tâm nhìn đầu tiên; vùng chữ và số dòng dự kiến; điểm neo hình; điều nối các phần và nối với trang trước/sau; tài sản/crop; mật độ mạnh/vừa/yên; phần cần native.

Không có outline 16 trang mặc định. Chọn các chức năng mà nội dung thực cần: mở đề; nhập vai; giải thích một ảnh; so sánh; chứng minh bằng dữ liệu; quan sát chi tiết; chuyển phần; tương tác; kết. Thứ tự và hình thức xuất phát từ câu chuyện. Không buộc có timeline, KPI, bảng, team hoặc ba bước nếu không có lý do.

Với bộ mẫu, tạo phạm vi layout đủ hữu ích nhưng có chủ đề rõ và số trang đúng yêu cầu. Với bài nội dung thật, mỗi trang phải làm một công việc. Không chèn trang trống để lấy nhịp. Đổi mật độ theo chức năng: một đoạn giải thích dày có thể được theo sau bằng một hình lớn hoặc kết luận ngắn.

### Nhiều bộ

Viết khác biệt của từng bộ bằng cả **ý tưởng và cách sắp xếp**. Ví dụ một bộ là cảnh nhập vai có ảnh tràn; một bộ có khung thực vật hữu cơ; một bộ là ấn phẩm editorial. Nếu đổi màu rồi vẫn nhận ra cùng một bộ khung, khác biệt chưa đủ.

## 4. Lát cắt kiểm chứng

Ưu tiên bìa có chủ thể và ý tưởng thị giác rõ theo [cover-design.md](cover-design.md); xem các ảnh tham khảo thay vì chỉ đọc mô tả. Bìa là quyết định mở đầu quan trọng, nhưng lát cắt vẫn cần trang thân bài để chứng minh hướng đó làm được cả bộ.

Chọn bìa, trang nhiều chữ, trang ảnh/chia phần và trang dữ liệu nếu có. Tự xem cạnh nhau trước khi mở rộng.

- Chỉ bìa đẹp: chưa có hệ thiết kế.
- Mọi trang giống nhau: chưa có ngữ pháp bố cục.
- Mỗi ảnh một chất liệu: tài sản chưa nhất quán.
- Chữ vừa trên bản phác nhưng không vừa file thật: chưa kiểm tra triển khai.

Chỉ ra được tâm điểm, vùng yên và điểm neo của từng trang. Không tự chấm bằng cảm giác “nghệ” hoặc số lượng đồ họa.

## 5. Tạo tài sản

Đọc [art-direction-and-prompts.md](art-direction-and-prompts.md). Tạo đúng hình đã có chỗ trong storyboard. Trước khi gen, chọn nhánh ảnh thật / tài sản có sẵn / gen / native theo vai trò. Khi cần ảnh bên ngoài hoặc cutout, làm theo [image-sourcing-and-cutouts.md](image-sourcing-and-cutouts.md); khi title là điểm nhấn thị giác, dùng [creative-typography.md](creative-typography.md).

Một bộ có thể cần cảnh bìa; biến thể nền nội dung yên; cảnh chia phần có tương phản; vài cutout/ảnh nội dung. Đây là **vai trò tài sản**, không phải số ảnh tối thiểu. Nếu ảnh thật và đồ họa native đã đủ, không gen thêm.

Lưu manifest: tên file/asset_id, nguồn, vai trò, slide dùng, crop, vùng yên, alpha và biến thể; với ảnh lặp ghi lý do. Kiểm tra tần suất trước khi mở rộng: một ảnh hero không được tái xuất liên tục chỉ để “đồng bộ”. Ghi rõ các nền/logo lặp lại có chủ đích. Không dùng một bìa bận trong mọi khung chỉ để lấp ảnh.

## 6. Dựng và mở rộng

Đọc [implementation.md](implementation.md). Định nghĩa một lần màu, font, cỡ theo vai trò, lề, chân trang, tiêu đề và nét dẫn.

Dùng master/layout nếu phù hợp. Tái dùng các phần thật sự chung, nhưng không ép mọi slide vào hàm “title + three cards”.

Thứ tự dựng một trang:

1. Chốt tâm điểm và vùng đọc.
2. Đặt hình theo điểm neo, không theo góc còn trống.
3. Đặt tiêu đề và nội dung ở cỡ đã chọn.
4. Tạo quan hệ qua trục, lớp, nét hoặc chất liệu.
5. Thêm chú thích/nguồn cần thiết.
6. Xem thật và sửa trước khi chuyển họ trang.

Nếu không vừa, xem lại nội dung, chiều rộng, số cột, crop và số trang trước khi thu chữ. Với nội dung bị khóa, chỉ điều chỉnh vùng được phép; không tự viết lại.

## 7. Hai vòng kiểm tra

### Đúng và dùng được

Đủ nội dung, đúng số trang/thứ tự/phạm vi; dữ liệu khớp; link đúng; native còn sửa; font có dấu; tài sản không mất; file mở; QR giải mã được nếu có.

### Hình thức và mạch bài

Xem từng trang ở kích thước đọc được, rồi cả contact sheet. Tìm đứt gãy về màu theo vai trò, chất liệu, nét vẽ, cỡ chữ, trục đọc, độ dày nét, cách nhấn và nhịp dày/yên.

Một file không lỗi cấu trúc vẫn có thể dở. Dùng [quality-gates.md](quality-gates.md) để kiểm tra quan hệ thực.

## 8. Giao và xử lý phản hồi

Giao đúng định dạng/nơi lưu. Preview có cả trang nhấn và trang nội dung, không chỉ bìa. Giữ bản gốc nếu yêu cầu bản mới. Với bản live và file xuất, sửa đúng cả hai hoặc nói rõ bản nào đã sửa.

| Phản hồi | Quay lại đâu |
| --- | --- |
| Rời rạc | Ý tưởng xuyên suốt và quan hệ bố cục |
| Rối | Tâm điểm cạnh tranh, vùng đọc, chi tiết không có nhiệm vụ |
| Đơn điệu | Quy mô, cấu trúc, nhịp trang; thêm hình có ý nghĩa |
| Không giống mẫu | Cơ chế hình/chữ/chất liệu của mẫu, không chỉ bảng màu |
| Khó dùng | Vùng thay nội dung, native objects, font và cách thao tác |

Nếu hướng đã sai, không đánh bóng tiếp chính cấu trúc sai. Làm lại lát cắt có chất lượng rồi áp dụng logic đó cho phạm vi được giao.
