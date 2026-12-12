# Sáng tạo bố cục và tương tác chữ–hình

## Tư duy bằng một ý tưởng thị giác

Với bìa, đọc [cover-design.md](cover-design.md) và xem các ảnh: người dùng cần chủ đề được thể hiện bằng chính bố cục và quan hệ chữ–hình, không chỉ bằng một dòng tên. Bìa là ưu tiên cao nhất cho ấn tượng mở đầu; thân bài vẫn phải có chất lượng tương xứng.

Không bắt đầu từ template “title trên + ba card”, “chữ trái + hình phải”, hoặc yêu cầu mỗi bộ đều phải có hiệu ứng nào đó. Bắt đầu từ thông điệp: người xem cần cảm thấy, nhận ra hoặc liên hệ điều gì? Có thể biến quan hệ đó thành không gian, vật liệu, ánh sáng, scale, nhịp, mặt nạ hoặc sự chuyển động ra sao?

Các ví dụ dưới đây chỉ mở khả năng. Không phải thư viện layout phải lặp, không phải công thức cho mọi chủ đề. Được nghĩ ra thủ pháp khác, hoặc kết hợp các hình thức nếu chúng cùng phục vụ ý tưởng. Một trang có thể là một cảnh được dàn dựng thay vì các ô nội dung được xếp.

## Một số cơ chế để khai triển

| Cơ chế | Ý đồ có thể phục vụ | Cách thực hiện và điểm kiểm tra |
| --- | --- | --- |
| Ánh sáng dẫn mắt/soi nội dung | Khám phá, tập trung, phát hiện hoặc một chủ đề liên quan ánh sáng | Dàn vùng sáng/tối, gradient hoặc minh họa riêng; chữ native trong vùng đọc. Bóng đèn chỉ là một ví dụ, không phải vật trang trí bắt buộc |
| Chữ là khung ảnh | Địa danh/khái niệm hiện qua chính tên gọi | Clip ảnh vào silhouette của chữ lớn; giữ chữ nhận ra được, crop có ý nghĩa. Chỉ phần lettering cần mask/vector; body/data vẫn native |
| Chữ hòa vào thành phần | Cảm giác cùng không gian, vật liệu hoặc hành động | Mask/layer, fade có kiểm soát, màu/texture, phối cảnh khi hỗ trợ. Giữ dấu và phần nhận diện; không dùng hình phẳng phủ chữ một cách lộ liễu |
| Hình đi trước/sau chữ | Chiều sâu, quan hệ gần–xa, chủ thể vượt khỏi khung | Cutout alpha sạch, điểm che được chọn có chủ ý, phần chữ cần đọc còn rõ. Không để overlap vô tình |
| Bóng và shadow của chữ | Hướng sáng, khoảng cách, cảm xúc hoặc một lớp vật thể | Chọn hướng, độ mềm, màu và cường độ theo cảnh. Không dùng cùng bóng trên mọi title |
| Scale, negative space và khoảng bất ngờ | Nhấn một ý, tạo nhịp, gợi một sự liên hệ | Dùng một yếu tố lớn/nhỏ hoặc khoảng trống có nghĩa; không thu body đến khó đọc và không để chữ sát mép/hình vô ý |
| Khung trở thành nội dung | Ô cửa, ống kính, mặt cắt, góc nhìn hoặc chất liệu liên quan chủ đề | Khung được chọn vì ý nghĩa và crop, không chỉ vì có preset. Có thể tạo hình riêng thay vì chỉ rect/roundRect |
| Chuyển tiếp nối câu chuyện | Sự biến đổi, tiếp tục hành động hoặc chuyển góc nhìn | Nếu công cụ hỗ trợ, dùng chuyển động/trạng thái có mục đích. Nếu không, dựng chuỗi tĩnh tương đương và nói đúng giới hạn |

## Chữ là khung ảnh: quy trình cụ thể

1. Chọn từ/cụm ngắn có ý nghĩa và font đủ nhận diện. Không mặc định mọi tiêu đề đều phải làm ảnh chữ.
2. Chọn ảnh thật/gen phù hợp và lên crop **trong glyph**: phần ảnh quan trọng có còn nhìn thấy qua các khoảng chữ không?
3. Dùng khả năng native text-picture-fill/mask nếu có. Nếu không, dùng SVG clipPath hoặc glyph outline có giấy phép rồi clip ảnh theo hình chữ bằng công cụ phù hợp. Đọc API thực, không giả định hỗ trợ.
4. Giữ các dấu tiếng Việt và khoảng âm bên trong chữ đúng hình. Chỉ thêm outline/shadow khi cần cho ý đồ hoặc độ nhận diện.
5. Giữ chuỗi chữ trong alt/Notes và bản nguồn. Nếu thành artwork, nói rõ khả năng chỉnh sửa; không gọi là text native. Đừng làm phẳng cả slide.
6. Xem ở thumbnail và full size. Nếu chỉ thấy một mảng ảnh không đọc ra từ, đổi font, crop, mức tương phản hoặc dùng treatment khác.

## Ánh sáng hoặc chuyển động để hiện nội dung

Có thể xây một vùng sáng dẫn người xem đến ý chính, hoặc một chuỗi nơi nội dung dần xuất hiện. Chỉ dùng khi nó diễn đạt đúng ý đồ. Đừng thêm bóng đèn vào bài bất kỳ vì đây là ví dụ trong skill.

Nếu đầu ra có animation, kiểm tra trạng thái trình chiếu và trạng thái cuối; người xem phải tiếp cận đủ nội dung cần thiết. Nếu công cụ không hỗ trợ animation, làm cảnh tĩnh hoặc chuỗi trang phù hợp phạm vi; không tuyên bố đã có hiệu ứng động. Không giấu số liệu/nguồn bắt buộc trong vùng tối chỉ để giữ hình thức.

## Tự do có tiêu chí, không thành khuôn mới

- Thủ pháp có liên quan đến thông điệp/concept hoặc tạo một trải nghiệm thị giác có chủ ý.
- Điểm nhấn rõ; người xem biết nhìn ở đâu và vẫn đọc hiểu được.
- Bố cục được dựng cùng asset và type; không lấy ảnh đẹp để che một layout chung chung.
- Toàn bộ bài cùng ngôn ngữ nhưng có nhịp và giải pháp khác nhau theo nội dung.
- Font, màu, mask, shadow, fade, framing và crop được kiểm tra thật; hiệu ứng có lý do, không lạm dụng.

Không có yêu cầu “mỗi trang đều phải thật lạ”. Trang cần yên có thể yên; trang cần bất ngờ được phép dàn dựng mạnh. Cũng không lấy khả năng đọc làm lý do mặc định bỏ mọi thử nghiệm. Thiết kế và kiểm chứng để ý tưởng sáng tạo dùng được.

## Chọn và loại bỏ thủ pháp trên bản render

Một danh sách kỹ thuật không thay thế việc dàn dựng. Chọn giải pháp cho từng trang từ quan hệ nội dung, rồi xem nó có hoạt động với asset thật hay không:

- **Quan hệ chính:** hình dáng, hướng nhìn, hành động, vật liệu hoặc không gian của chủ thể quyết định điểm đặt và tỷ lệ chữ ra sao? Nếu ảnh nào cũng thay vào được mà không cần dàn lại, trang có thể vẫn quá chung chung.
- **Vai trò từng lớp:** tạm bỏ mặt trời, sóng, nét cong, vệt sáng hoặc nhãn phụ. Nếu bỏ đi mà ý tưởng và đường đọc không suy giảm, cân nhắc bỏ hẳn. Có thể giữ trang trí vì nhịp/cảm xúc, nhưng phải đánh giá phần nó đóng góp trên bản thật.
- **Sự phối hợp:** cutout sắc cạnh + vùng glow + giấy hạt + dải vector không tự hợp nhau vì cùng palette. Kiểm tra hướng sáng, độ sắc, tỷ lệ, điểm tiếp xúc và logic lớp; giảm hoặc làm lại phần lệch.
- **Nhịp cả bài:** đặt các bản render cạnh nhau. Hai ảnh khác nhau cùng được làm tối về bên phải rồi đặt cùng cụm tiêu đề/body vẫn có thể là một bố cục lặp. Đổi cách kể ở trang có vai trò khác; không cần thay tất cả bố cục yên bằng hiệu ứng mới.
- **Typography:** thử chính từ có dấu với hình đã chọn; so weight, hình dáng, khoảng âm và điểm neo. Đứng/nghiêng hoặc đổi màu trong cùng họ chữ là lựa chọn hợp lệ, nhưng không dùng nó làm dấu hiệu sáng tạo duy nhất xuyên mọi trang.

Vòng kiểm tra phải dựa trên ảnh render đọc được: ghi vấn đề quan sát thấy, sửa phần ảnh hưởng rồi mở lại. Không coi lời giải thích concept, ghi chú tự khen hay việc export thành công là bằng chứng thị giác. Nếu một thủ pháp phụ chưa giải quyết được, đơn giản hóa có chủ đích tốt hơn giữ một lớp dở dang. Trang số liệu vẫn cần đúng và rõ; thiết kế caption, nhãn và cách nhấn từ câu hỏi dữ liệu, không thêm họa tiết khiến số liệu sai hoặc khó so.
