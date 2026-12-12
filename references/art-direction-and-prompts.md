# Chỉ đạo hình ảnh và prompt

## 1. Chọn một cơ chế kết nối

Chọn cơ chế phù hợp nội dung, không chọn một túi đồ trang trí:

- Du lịch: lớp cảnh quan, đường đi, dấu chú giải và ảnh tư liệu cùng dẫn hành trình.
- Thực vật: cấu trúc cành/lá tạo hướng đọc; hình quan sát chi tiết đi cùng nhãn; màu lấy từ cây.
- Sáng tạo: chất liệu giấy, nét vẽ và dấu thao tác nối quá trình nghĩ → thử → kể.
- Khoa học: hình quan sát/ảnh thật, đường chú giải và hệ mã dữ liệu thống nhất; giữ tính chính xác.

Mỗi mô-típ phải có công việc: dẫn mắt, tạo chuyển phần, neo chân trang, chia nhóm hoặc diễn đạt tiến trình. Nếu bỏ nó mà không mất ý nghĩa hay nhịp, cân nhắc bỏ hẳn.

## 2. Lập danh sách tài sản trước khi tạo

| Tài sản | Mục đích | Không gian cần để lại |
| --- | --- | --- |
| Cảnh bìa | Xác lập thế giới, điểm nhấn mạnh | Vùng tiêu đề có độ yên đủ lớn |
| Nền nội dung | Giữ chất liệu nhưng đọc được nhiều chữ | Phần lớn mặt trang yên |
| Cảnh chia phần | Đổi nhịp, tạo tương phản | Vùng tiêu đề ngắn |
| Cutout | Cùng tồn tại với chữ/sơ đồ native | Hướng nhìn và chân neo đã định |
| Ảnh tư liệu | Minh chứng thực | Crop giữ thông tin quan trọng |

Không dùng cảnh bìa giàu chi tiết làm nền cho mọi trang. Không sinh hình chỉ vì có một góc trống. Với hình dùng lại, lưu tên, mục đích, tỷ lệ, vùng an toàn, nguồn/quyền dùng nếu có, và trang sử dụng.

## 3. Tách prompt thành phần cố định và biến đổi

**Style lock** giữ nguyên giữa các tài sản: chất liệu, bảng màu theo vai trò, nét, ánh sáng, mức chi tiết, cảm giác chiều sâu. **Composition brief** thay đổi theo vai trò trang: điểm neo, vùng yên, mật độ, hướng, crop, tỷ lệ. Mô tả rõ cả hai; câu “same style” đơn lẻ thường chưa đủ.

Mẫu prompt khung, thay toàn bộ phần trong ngoặc:

```text
Create [asset role], not a finished slide.
Visual world: [one-sentence concept grounded in the subject].
Material and technique: [medium, texture, edge treatment, depth].
Palette: [background, ink, accent, secondary; restraint and hierarchy].
Main subject/action: [specific subject, gesture and meaning].
Composition: [anchor, scale, direction, edge crop, foreground/background].
Reserve [location and approximate share] as a calm low-detail area for
editable slide text. The artwork should guide attention toward that area.
Continuity: [shared material/motif] from the reference; preserve its visual
language while adapting the composition to this role.
Avoid: lettering, labels, fake logos, watermarks, random decorative icons,
busy texture behind the reading area, unrelated styles.
Aspect ratio: [ratio]. Output: [opaque scene / true transparent cutout].
```

### Ví dụ cảnh bìa từ ca được duyệt

```text
Editorial sketchbook artwork, warm cream rag paper, deep plum ink,
burnt orange folded paper ribbon and restrained muted turquoise accents.
A large expressive hand at the right edge draws and folds the orange
ribbon; the ribbon sweeps toward the lower edge. Small checker detail
belongs to the same printed-paper world. Tactile grain, controlled depth.
Keep the left half quiet for large editable typography. No text or letters.
Compose one continuous scene; avoid a framed illustration pasted beside
an empty rectangle. Wide 16:9 artwork.
```

### Biến thể nội dung cùng thế giới

```text
Use the same cream paper, plum printing, orange paper and muted turquoise
material language as the supplied cover reference. Create a much quieter
body-page background. Keep the upper 85% nearly empty and low contrast.
A thin folded ribbon enters from the bottom edge and exits naturally;
one restrained checker fragment anchors it. No hand, no central focal
object, no lettering. Wide 16:9. Do not recreate the busy cover scene.
```

### Biến thể cutout

```text
An open handmade paper book supported by a drawn hand, matching the
reference's cream paper, deep plum ink and orange accent. Oblique view,
coherent anatomy and perspective, subtle paper grain. Designed to occupy
the lower-right region and face inward toward slide text. No lettering.
Isolated on a genuinely transparent background; no checkerboard pixels,
no opaque white box, no ambient rectangular shadow.
```

Các ví dụ trên minh họa cách giữ chất liệu khi đổi vai trò. Không mặc định áp dụng bàn tay/ribbon cho chủ đề khác.

## 4. Kiểm tra ảnh trước khi đưa lên slide

Xem ảnh thật, không chỉ tin prompt. Kiểm tra vùng chữ có yên thật không; hình hướng vào hay ra khỏi trang; có chi tiết thừa, chữ giả, tay sai hoặc mép cắt xấu không; chất liệu có khớp bộ không. Nếu định dùng ảnh có nền trong suốt, kiểm tra alpha thật và viền trên cả nền sáng/tối. Hình bàn cờ được vẽ trong ảnh không phải transparency.

Khi có ảnh tham chiếu, đưa ảnh đó cho công cụ nếu được hỗ trợ. Chọn một ảnh chuẩn về chất liệu rồi tạo biến thể theo nó; đừng sinh từng trang từ các prompt độc lập. Không gọi API chưa đọc tài liệu và không giả định khả năng tham chiếu/tách nền.

Nếu kết quả lệch, sửa đúng một vấn đề nhận diện được: “giảm chi tiết vùng trên”, “đưa chủ thể xuống mép phải”, “bỏ khung trắng”, “giữ màu mực plum thay đen”. Không chỉ nói “make it more beautiful”. Gen lại khi lỗi nằm ở cấu trúc cảnh; dùng crop khi hình đã đúng nhưng khung chưa đúng.

## 5. Dùng ảnh tìm kiếm và hình native đúng chỗ

Ảnh thật cần cho địa điểm, người, hiện vật và sự kiện có thật; không thay bằng ảnh AI rồi trình bày như chứng cứ. Ghi nguồn theo yêu cầu và điều kiện sử dụng. Không tải ảnh qua một cách khác để né hạn chế hiển thị hoặc truy cập.

Tạo hình học đơn giản, bảng, trục dữ liệu, nét timeline và nhãn bằng đối tượng native khi có thể. Không gen chữ, QR, biểu đồ có số liệu hoặc thông tin pháp lý vào artwork để dùng thay nội dung chính xác. Tài sản đẹp chỉ là đầu vào; chất lượng cuối cùng phụ thuộc cả cách đặt vào trang.
