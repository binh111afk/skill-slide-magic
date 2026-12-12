# Chẩn đoán từ phản hồi thực và bản thử sáng

## Các ví dụ cần học đúng vai trò

- [Ảnh đối chiếu bộ du lịch người dùng gửi để chỉ lỗi](../assets/diagnostic-travel.jpg): đây là ví dụ chẩn đoán, không phải style cần sao chép. Không dùng số liệu trong ảnh làm nguồn cho bài khác.
- [Bản thử Huế bị góp ý](../assets/rejected-hue.jpg): chỉ ra việc lặp cùng hero, khung và chữ còn cứng.
- [Bản sáng sau góp ý](../assets/bright-trial.jpg): bản được người dùng chọn để chốt sau khi tăng độ đậm chữ; trang mốc năm đã được nới khoảng cách hình–chữ. Học các quyết định trong đúng ngữ cảnh, không coi đây là preset cho mọi chủ đề.
- [Ca Xưởng ý tưởng được duyệt ở ngữ cảnh trước](approved-case-study.md): học quan hệ hình–chữ, không học một style mặc định.

Không coi mọi hình trong gói là “mẫu tốt”. Phân biệt ví dụ được duyệt, ví dụ bị góp ý và bản thử kỹ thuật. Chính phản hồi mới là lý do điều chỉnh skill.

## Các lỗi đã được chỉ ra

1. **Bám vào giấy:** một AI khác dùng skill đã áp phong cách giấy cả khi đề hợp với hướng sáng hơn. Nguyên nhân là ví dụ giấy quá nổi bật và thiếu bước chọn style độc lập.
2. **Trang số liệu chung chung:** số lớn, timeline và card dễ thành bố cục AI có sẵn; chúng không tự nối với chất lượng thị giác của tranh minh họa.
3. **Type chưa được thiết kế:** font có sẵn hoặc chữ nặng/cứng không hợp bài; chỉ chọn một font serif cũng không tự tạo cá tính. Thiếu điều chỉnh tỷ lệ, khoảng cách, cách xuống dòng, bóng hoặc alpha có chủ đích.
4. **Hero lặp:** Ngọ Môn ở bìa rồi xuất hiện thêm nhiều lần. Lặp cùng ảnh không thay thế được hệ hình ảnh có chiều sâu.
5. **Bố cục quá khuôn:** hình chữ nhật và chữ cùng trục trên nhiều trang, thiếu khung mềm/crop hợp hình và thay đổi nhịp. Cố thêm đồ trang trí vẫn không sửa gốc.
6. **Chữ quá mảnh:** display có cá tính nhưng nét thiếu lực, nhất là khi xem nhỏ. Cần kiểm tra weight thực và tăng độ đậm có kiểm soát, không mặc định chữ mảnh mới nghệ thuật.
7. **Chữ sát hình:** mốc “1993” đứng quá gần vùng ảnh dù chưa chạm. Đã dịch cả cụm số–tiêu đề–nội dung–nguồn về một trục thoáng hơn; cần kiểm tra gutter bằng phần hiển thị thật.

## Thay đổi phương pháp

Chọn lại art direction từ brief; dùng manifest theo dõi ảnh; duyệt các ứng viên font bằng chữ có dấu thật; chọn frame theo chủ thể; dùng hiệu ứng chữ có điều kiện; giải bài dữ liệu theo ý nghĩa; review các trang khác chức năng cạnh nhau. Không tự khen “nghệ” vì có bo góc hoặc một tranh đẹp.

## Bản thử sáng đã thực hiện điều gì

Một thử nghiệm sáu trang lấy ảnh thật và cutout làm trọng tâm, dùng trắng–xanh nhẹ, Ojuju cho display và Be Vietnam Pro cho phần đọc. Các trang gồm bìa có cutout; hoạt động văn hóa trong khung bo mềm; một ảnh chi tiết mái tràn trang; mốc 1993 gắn với ảnh cửa vòm; gallery bất đối xứng; trang kết dùng ảnh khác. Ảnh hero không lặp giữa các trang.

Title có thử gradient alpha và soft shadow; khung ảnh có radius khác nhau theo vai trò; mốc năm dùng typography với ngữ cảnh thay vì ba KPI mặc định. Trong quá trình render, native title bị thay font; phần display sau đó chuyển thành SVG outline để giữ nét Ojuju thật, trong khi body/caption vẫn là text native. Do đó không được mô tả toàn bộ title là editable text. Đây là **một hướng thử cho brief cụ thể**, không phải preset thay thế giấy cho mọi bài. Không bắt AI dùng Ojuju/blue/bo góc trong bài kỹ thuật hoặc template bị khóa nếu không hợp.

Bản chốt của ca này bỏ fade ở bìa và mốc năm, bỏ shadow chữ thừa; giữ nét chữ đậm hơn và khoảng cách thoáng. Người dùng chỉ ra việc lạm dụng, đồng thời làm rõ rằng AI vẫn cần tự do sáng tạo: ánh sáng dẫn nội dung, chữ hòa vào hình, chữ làm khung ảnh và các thủ pháp khác đều được phép khi có ý đồ. **Không dùng phiên bản nhiều hiệu ứng hoặc phiên bản chữ phẳng làm preset cho bài mới.** Quyết định theo concept và chất lượng thực hiện.

## Nguồn và giới hạn của bản thử

Ảnh Ngọ Môn dùng ở bìa: Lưu Ly, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ngo_Mon.jpg); trang nguồn nêu public domain và CC BY-SA 3.0. Cutout tạo bằng công cụ chỉnh ảnh ImageGen, dùng làm minh họa bố cục; với nhu cầu đo đạc/chứng cứ cần ảnh gốc hoặc mask giữ pixels. Không coi prompt “giữ nguyên” là bảo đảm công cụ không thay chi tiết.

Các ảnh khác được trích từ bộ tham khảo di sản do người dùng cung cấp. Package không đủ metadata để xác định tác giả/giấy phép từng ảnh; không tự ghi tác giả hoặc tuyên bố chúng là ảnh gen. Không đưa các ảnh gốc đó vào gói skill để dùng như thư viện tài sản chung.

Mốc 1993 có nguồn [UNESCO World Heritage Centre](https://whc.unesco.org/en/list/678) và [quyết định 17 COM XI](https://whc.unesco.org/en/decisions/3361/). Font Ojuju từ [Google Fonts](https://github.com/google/fonts/tree/main/ofl/ojuju), SIL OFL 1.1. Các nguồn này ghi để truy vết ca thử, không phải danh sách nguồn bắt buộc cho bài mới.

Preview là ảnh render dùng để review trực quan. Không suy ra từ đó rằng font, gradient hoặc shadow đã được kiểm tra trên mọi ứng dụng. Với đầu ra mới phải tự kiểm tra công cụ đích. Không gắn nhãn “được duyệt” cho bản thử nếu người dùng chưa nói vậy.

## Prompt cutout dùng trong ca thử

Dùng công cụ ImageGen tích hợp ở chế độ edit/background extraction, đầu vào là ảnh Ngọ Môn thật, yêu cầu output alpha. Prompt đã dùng:

```text
Extract the historic Ngo Mon gate architecture from this exact supplied
photograph as a transparent slide component. Keep the full architectural
silhouette including roof ornaments, yellow tiles, wooden upper pavilions,
stone gate wall and openings, and front stone balustrade. Remove sky,
all trees, ground pavement and people outside the architecture. Preserve
photographic appearance, original colors, camera angle, roof geometry,
window arrangement and proportions; do not redesign or stylize the monument,
do not invent extra architectural details. Retain delicate roof-tip ornament
edges. Crop relatively tightly around the architecture with a little
transparent padding; wide landscape image. Genuinely transparent alpha,
no solid background, no fake checkerboard, no cast rectangular shadow.
No lettering or watermarks.
```

Prompt này thể hiện ý định, không bảo đảm giữ nguyên pixels. Dùng công cụ mask không sinh lại ảnh nếu cần bất biến chi tiết.
