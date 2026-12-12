# Hiệu ứng phải được dựng cùng câu chuyện

Đọc khi người dùng yêu cầu chuyển động, animation hoặc Morph. Đừng gắn cùng một transition lên các trang đã thiết kế rời rạc rồi coi là hoàn thành yêu cầu.

## Storyboard các cặp trang trước

Trước hết bìa và một trang thân bài phải có bố cục tĩnh dùng được. Nếu phải thêm một vật thể tượng trưng khác chất liệu, che chủ thể hoặc lặp cùng hai ảnh chỉ để có vật chạy Morph, hãy đổi kế hoạch chuyển động. Hiệu ứng không bù được thiết kế rời rạc; tắt toàn bộ hiệu ứng thì từng trang vẫn phải đọc rõ và có dàn dựng.

Với mỗi cặp trang liền nhau, ghi đối tượng chung, trạng thái đầu/cuối, ý nghĩa chuyển động và vùng chữ cần bảo vệ. Có thể theo cùng tuyến đường, mở một ảnh thành chi tiết, chuyển cửa sổ đọc qua các cảnh, đổi trạng thái một hình dữ liệu hoặc dùng chất liệu tạo ra nội dung. Chọn ảnh theo nội dung trước, không ép mọi trang dùng một hero. Nếu cặp trang không có quan hệ chuyển động có ý nghĩa, dùng Fade, Push hoặc chuyển phần khác; không bắt mọi cặp đều Morph.

Morph nội suy **cùng đối tượng**. Giữ asset/crop/hệ tỷ lệ khi cần chuyển vị trí, kích thước, màu hoặc độ trong suốt. Sao chép đối tượng từ trang trước và sửa trạng thái thường ổn hơn tạo mới rồi mong phần mềm đoán. Với PowerPoint, có thể đặt tên duy nhất `!!GateLeft` cho cùng cánh cửa trên hai trang để buộc ghép cặp; không dùng chung tên cho ảnh khác nhau hoặc các câu chữ khác nghĩa. Chỉ ghép khi đúng loại đối tượng và quan hệ có ý nghĩa. Chữ tiêu đề mới có thể Fade độc lập, không cần ép nó biến từ câu cũ.

Đối tượng có thể đi từ/ra ngoài canvas nếu công cụ đích hỗ trợ. Kiểm tra đường đi: không xuyên qua chữ đang cần đọc, không có nhảy lớp, không hiện lại ảnh đã tắt ở đầu chuyển cảnh. Cùng một hero xuất hiện nhiều trang chỉ có lý do khi nó đang đi tiếp qua các trạng thái kể chuyện; không lấy Morph làm cớ lặp trang trí.

## Phối hiệu ứng trong trang

Chọn theo vai trò: Fade để đưa câu mới vào, Wipe để mở một đường/nhãn theo hướng đọc, Fly với quãng ngắn để hướng chú ý, nhấn nhẹ một chi tiết khi cần. Không cần mọi trang có mọi loại hiệu ứng. Không dùng rung, xoay hoặc zoom chỉ để tăng số lượng. Blur/shadow chữ vẫn cần ý đồ riêng, không bật mặc định.

Đừng gắn entrance làm ẩn một đối tượng chung trước lúc Morph cần nhìn thấy nó. Thường để Morph xử lý chuyển vị trí của vật thể chung và cho nội dung mới xuất hiện sau đó. Nếu cần auto-play, cấu hình trigger/delay đủ đọc và kiểm tra video; bản trình chiếu vẫn có thể click để sang trang. Không đặt thời gian ngắn đến mức khán giả chưa đọc xong.

## Triển khai và kiểm tra thật

Đọc khả năng backend. Một số trình biên tập/export không hỗ trợ Morph hay timeline. Nếu có PowerPoint gốc hoặc cách chỉnh OOXML được hỗ trợ, có thể hoàn thiện hiệu ứng ở file PPTX riêng; giữ các timing part và nội dung đang có. Không gọi Fade dự phòng là Morph. Mở lại file trong phần mềm đích để xác nhận loại transition, thời gian và animation sequence.

Với OOXML, Morph dùng namespace PowerPoint 2015/09 và AlternateContent có fallback cho trình đọc cũ. Bảo toàn namespace và vị trí transition trước timing/extLst; không dùng một enum đoán được mà chưa xác nhận phần mềm chấp nhận. Tham khảo [Microsoft về đặt tên ghép đối tượng](https://support.microsoft.com/en-gb/powerpoint/morph-transition-tips-and-tricks) và [lược đồ Morph](https://learn.microsoft.com/en-us/openspecs/office_standards/ms-pptx/22e711ee-35a7-42cb-b87c-1c277ec11070). Chỉ áp dụng phương pháp đúng môi trường, không copy đường dẫn máy hoặc số enum chưa kiểm tra.

Render tĩnh tất cả trang chỉ kiểm tra được hai đầu. Cần trình chiếu hoặc xuất video **chính PPTX cuối**, xem cả các khung giữa mỗi transition và hiệu ứng trong trang. Bắt chữ bóng ma do match sai, ảnh kép, flash trắng/đen, đổi crop bất ngờ, xung đột z-order, vật đi xuyên chữ và nội dung xuất hiện quá chậm. Sửa rồi xem lại các cặp bị ảnh hưởng.

Giao PPTX kèm video ngắn nếu có. Nói rõ kiểm tra bằng phần mềm nào; PNG không thể thể hiện hiệu ứng và Canva/trình đọc khác có thể không giữ Morph hoặc timeline PowerPoint.
