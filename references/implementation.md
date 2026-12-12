# Dựng và xuất file dùng được

## Ảnh trong editor chưa chứng minh ảnh có trong PPTX

Một ca thử thực tế hiển thị ảnh đúng trên bản live nhưng xuất media rỗng khi dùng source path. Kiểm tra **chính file cuối**: mở lại, render và xem đủ trang; với PPTX có thể kiểm tra các image parts trong ZIP có dữ liệu thật. CRC hợp lệ vẫn có thể đi kèm một media part 0 byte. `scripts/check_deck.py` bắt media ảnh nhúng rỗng và cảnh báo link ảnh ngoài, nhưng không giải mã ảnh hay thay việc xem PowerPoint.

Nếu backend xuất path thành media rỗng/link máy cục bộ, dùng API được hỗ trợ để nhúng byte ảnh (`blob`/`dataUrl` hoặc tương đương), giữ nguyên frame/crop/alt, xuất lại rồi kiểm tra. Không coi PNG preview thủ công là bằng chứng file PowerPoint đã đóng gói đủ hình. Đọc đúng API và kết quả export; không suy đoán tên field hoặc cố nhúng đường dẫn thành URI.

## Chuẩn bị công cụ

Đọc skill trình chiếu và tài liệu backend có sẵn trong môi trường. Xác định hỗ trợ import, master/layout, text, image/crop, table, chart, font, hyperlink, export và render. Không chép đường dẫn runtime hoặc tên API từ máy khác. Nếu API trả job/download URL thay vì bytes, dùng đúng kết quả thực tế; không giả định export luôn trả Blob.

Giữ nguồn ban đầu, thư mục làm việc, asset và đầu ra riêng. Lưu file mới nếu người dùng không yêu cầu ghi đè. Với trình biên tập live, đồng bộ sửa đổi cuối vào cả bản live và file xuất; tránh hai phiên bản khác nhau.

## Xây hệ thống trước khi dựng hàng loạt

Định nghĩa canvas và design tokens một chỗ: màu theo vai trò, kiểu chữ, cỡ/lề/khoảng cách, độ dày nét, cách crop, chú thích, số trang. Tạo một số họ layout theo chức năng: bìa; divider; nội dung; ảnh; so sánh; tiến trình; dữ liệu; kết. Chúng chung ngôn ngữ nhưng không cùng một khung cứng.

Thứ tự lớp thường là nền/chất liệu → hình cảnh → đường dẫn hoặc nhấn → nội dung → nhãn/chú thích. Thay đổi có chủ ý khi cutout cần đi trước/sau chữ; đừng để ảnh nền phủ mất text/master. Nếu backend có thứ tự kế thừa đặc biệt, thử trên một trang trước.

Chỉ dùng một hệ tọa độ khi thiết kế. Công thức: 1 inch = 72 pt = 96 CSS px = 914400 EMU; 1 pt = 12700 EMU; 1 px ở quy ước 96 dpi = 9525 EMU. Đừng trộn px và pt giữa font và hình. Khi đổi kích thước trang, scale toàn bộ hệ thống rồi xem lại chữ/crop, không kéo từng thành phần tùy ý.

## Tính chỉnh sửa

- Tiêu đề, nội dung, nhãn, số liệu và chú thích là text native.
- Bảng và biểu đồ dùng native nếu định dạng hỗ trợ; giữ dữ liệu nhúng có nhãn, đơn vị và nguồn/demo note.
- Artwork có thể là ảnh raster riêng; không làm phẳng cả slide chỉ để giống preview.
- Mô-típ đơn giản có thể là vector/native để đổi màu hoặc kéo dài theo dữ liệu.
- Phân biệt phần sửa được với artwork nếu người dùng cần dùng làm template.

Với bộ mẫu, placeholder phải có chiều dài đại diện thực tế. Một layout chỉ đẹp khi có hai chữ không chứng minh nó dùng được. Thử tiêu đề dài vừa phải, đoạn có dấu tiếng Việt và trang dữ liệu thật.

## Chữ và vùng an toàn

Chọn font có đủ glyph và kiểm tra dấu tiếng Việt. Khởi điểm cho trang 16:9 thuyết trình: body khoảng 20–28 pt, chú thích khoảng 12–16 pt; tùy tỷ lệ, khoảng nhìn và mật độ mà điều chỉnh. Đây là gợi ý, không phải luật để bỏ qua mẫu hoặc yêu cầu cụ thể. Cỡ lớn không cứu được nền rối.

Font khai báo khác font được render thực. Kiểm tra weight/italic, dấu, xuống dòng và fallback trong bản xuất. Một renderer có thể chọn sai biến thể trong khi PowerPoint hiển thị đúng hoặc ngược lại. Đừng chỉnh toàn bộ thiết kế từ một preview sai font mà chưa xác minh.

Nếu font display bị thay thế: kiểm tra tên family/style thật, glyph, file font và cơ chế nạp của **renderer thực tế**. Nạp font vào một thư viện canvas không chứng minh service render khác đã có font đó. Ưu tiên nạp/nhúng đúng font theo khả năng và phép dùng, hoặc chọn font sẵn có gần về hình dáng rồi review lại. Với lettering đặc biệt mà công cụ không thể giữ font, có thể chuyển riêng phần display thành SVG outline, giữ body/data native và lưu chuỗi chữ gốc trong Notes/manifest. Ghi rõ phần display sửa như artwork, không tuyên bố toàn bộ chữ là editable text. Không rasterize cả deck để che font lỗi. Đừng cài font/cấu hình toàn cục không cần thiết cho task.

Khi tràn chữ: kiểm tra nội dung có được phép rút gọn không; đổi phân bố vùng; chia trang nếu hợp lý; đổi crop/mật độ hình; cuối cùng mới giảm cỡ trong giới hạn đọc được. Không tự viết lại nội dung bị khóa. Đừng nới text box ra ngoài canvas chỉ vì phần chữ hiện tại chưa tràn.

## Hình ảnh và đường dẫn

Giữ tỷ lệ; dùng crop có chủ đích. Xem vùng crop ở kích thước cuối: đầu người, tay, sách hoặc điểm quan trọng không bị cắt ngẫu nhiên. Ảnh tràn mép là quyết định hợp lệ; ghi nhận để không nhầm thành lỗi hình học.

Nét nối phải chạm đúng điểm trong tọa độ thực. Với đường cong, tính điểm trên đường hoặc kéo node về điểm neo; đừng ước lượng bằng mắt ở thumbnail. Đường chạy xuyên nhãn phải có lý do và độ tương phản phù hợp.

Giữ ảnh gốc đủ chất lượng, tránh nén lặp. File quá lớn thì tối ưu bản sao theo kích thước hiển thị. Đừng vẽ checkerboard để giả tách nền. Nếu backend serialize asset thành URI nội bộ, kiểm tra dữ liệu ảnh có được đóng gói thật trong PPTX; một ID tham chiếu không có bytes không đủ để render ở máy khác.

## Link, QR và phạm vi sửa

Nếu yêu cầu hiển thị URL, đặt URL nhìn thấy và có thể gắn link vào chính dòng URL. Link trên tên bài chỉ phù hợp khi được cho phép. Không âm thầm thay URL hỏng hoặc bị rút gọn mà người dùng yêu cầu giữ nguyên. Có thể báo giới hạn riêng. Không thêm nguồn mới để làm slide đầy hơn.

Hyperlink tồn tại trong PPTX không chứng minh Canva giữ nó khi import. Khi người dùng yêu cầu nền tảng đích, kiểm tra tại đó nếu có quyền/công cụ; nếu chưa kiểm tra được, nói chính xác đã kiểm tra ở đâu. URL quá dài cần vùng đủ rộng, chia theo ranh giới dễ hiểu và tránh làm sai ký tự thực của link.

Với QR: lưu ảnh và decoded payload ban đầu; giữ vùng trắng, tương phản, tỷ lệ vuông; trang trí ngoài vùng mã. Giải mã lại bản render cuối và so payload trước/sau ở kích thước dùng thực tế. Không gen QR bằng AI, không tái màu từng module để hợp palette. Nếu không có decoder, không tuyên bố đã kiểm tra khả năng quét.

Khi chỉ được sửa một số trang, đối chiếu phần còn lại: số/thứ tự, text, media và các phần layout/animation bị khóa. Tránh xuất lại toàn bộ deck qua backend làm mất hiệu ứng mà không nhận biết. Chọn cách chỉnh package hoặc phần mềm gốc nếu cần bảo toàn. Không cho phép lời khuyên thiết kế mở rộng phạm vi sửa.

## Kiểm tra bản xuất

1. Xuất đúng định dạng; mở lại file thực, không chỉ preview đang chỉnh.
2. Kiểm tra số/thứ tự, font và ảnh nhúng; native chart/table còn chỉnh được.
3. Render toàn bộ trang, xem từng trang ở kích thước đọc được và contact sheet.
4. Nếu môi trường có phần mềm đích, kiểm tra bản đó; ghi rõ những kiểm tra chưa làm được.
5. Nếu sửa sau QA, xuất lại và kiểm tra phần chịu ảnh hưởng; đừng giao file cũ.

Script đi kèm chỉ kiểm tra package và inventory; kết hợp với review thị giác trong [quality-gates.md](quality-gates.md). Không dùng một báo cáo cấu trúc PASS để khẳng định slide đẹp hoặc không tràn chữ.
