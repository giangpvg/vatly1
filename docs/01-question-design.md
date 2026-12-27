# Ma trận dạng bài Vật lý 1

Nguồn tham khảo: `deon/Test De 1_Vat ly 1_GD2_HK1_23_24.pdf`, đề minh họa mã 899, ba trang, 25 câu trong 60 phút. Không có đáp án chính thức trong file. Nội dung đã được đọc từ ảnh từng trang; trích xuất text đơn thuần không đọc được đề.

Ba đề 01–03 giữ thứ tự 25 dạng dưới đây. Các bài tính có số liệu khác đề gốc và khác nhau giữa ba đề; các câu lý thuyết có biến thể về cùng khái niệm. Phạm vi được xác định theo đề mẫu, chưa có bài giảng để đối chiếu toàn bộ chương trình.

| Câu trong đề | Dạng bài | Chủ đề |
| --- | --- | --- |
| 1 | Bảo toàn cơ năng xác định biến dạng cực đại lò xo | 02 |
| 2 | Vận tốc trung bình từ phương trình tọa độ | 01 |
| 3 | Nhiệt độ trong quá trình đoạn nhiệt thuận nghịch | 04 |
| 4 | Công lực đàn hồi bằng độ giảm thế năng | 02 |
| 5 | Hiệu suất Carnot | 05 |
| 6 | Cơ năng khi rơi tự do | 02 |
| 7 | Gia tốc pháp tuyến và tiếp tuyến | 01 |
| 8 | Công hợp lực và độ biến thiên động năng | 02 |
| 9 | Nhiệt độ khí lý tưởng, đổi đơn vị và Celsius/Kelvin | 04 |
| 10 | Động năng quay | 03 |
| 11 | Mômen lực và mômen quán tính đĩa | 03 |
| 12 | Nguyên lý I trong chu trình kín trên đồ thị p–V | 05 |
| 13 | Công ma sát, lực thế và sự phụ thuộc đường đi | 02 |
| 14 | Đạo hàm vectơ vị trí | 01 |
| 15 | Nội năng là hàm trạng thái | 05 |
| 16 | Tốc độ góc trung bình khi không đổi chiều | 03 |
| 17 | Hiệu suất từ nhiệt nhận và nhiệt thải | 05 |
| 18 | Thế năng đàn hồi | 02 |
| 19 | Tích phân vận tốc góc và điều kiện đầu | 03 |
| 20 | Định luật Boyle, nén đẳng nhiệt | 04 |
| 21 | Nhiệt lượng đẳng áp của khí lưỡng nguyên tử | 05 |
| 22 | Tốc độ góc tức thời và dấu của vận tốc góc | 03 |
| 23 | Công từ tích vô hướng lực và độ dời | 02 |
| 24 | Định nghĩa vận tốc góc và gia tốc góc trung bình | 03 |
| 25 | Khử thời gian để tìm phương trình quỹ đạo | 01 |

Mỗi đề gồm 4 câu chủ đề 01, 7 câu chủ đề 02, 6 câu chủ đề 03, 3 câu chủ đề 04 và 5 câu chủ đề 05. Riêng ba đề 01–03 có tương ứng 12, 21, 18, 9 và 15 câu theo năm chủ đề này.

## Điểm cần làm rõ từ đề gốc

- Câu 21 đề gốc có hai cặp lựa chọn lặp. Bộ mới dùng bốn giá trị khác nhau.
- Câu 22 có vận tốc góc âm nhưng hỏi tốc độ góc. Bộ mới hỏi rõ tốc độ và lời giải lấy trị tuyệt đối.
- Chu trình theo chiều kim đồng hồ được mô tả rõ trên đồ thị p–V, trục V nằm ngang, để xác định dấu công.
- Công thức đoạn nhiệt yêu cầu quá trình thuận nghịch; giả thiết này được ghi trong câu mới.
- Hằng số đổi atm và Kelvin được nêu rõ để kết quả làm tròn nhất quán.

## Kiểm chứng

`tests/physics-cases.json` giữ dữ kiện ban đầu, loại bài và đáp án kỳ vọng của bộ sinh. `tests/quiz.test.js` tính lại độc lập các câu số liệu, kiểm tra đạo hàm/tích phân và khử thời gian; đối chiếu nội dung sau chuyển đổi Markdown. Toàn bộ biểu thức toán được kiểm tra bằng KaTeX với chế độ báo lỗi. Các phương án nhiễu dùng lỗi đổi đơn vị, thiếu hệ số 1/2, sai dấu, dùng vận tốc tức thời thay trung bình hoặc nhầm Cp với Cv tùy dạng.


## Đề 04 — bổ sung từ các PDF mới

Đề 04 có 25 câu thuộc các dạng sau, theo thứ tự:

1. Quán tính và định luật I Newton.
2. Áp lực trong thang máy tăng tốc.
3. Kéo vật bằng lực xiên, không ma sát.
4. Trượt trên mặt phẳng nghiêng có ma sát.
5. Cân bằng dây treo dưới lực ngang.
6. Máy Atwood lý tưởng.
7. Động lượng và đổi km/h sang m/s.
8. Xung lượng khi bóng bật ngược khỏi tường.
9. Va chạm dính một chiều.
10. Giật lùi của súng.
11. Tọa độ khối tâm.
12. Hình trụ đặc lăn không trượt.
13. Bảo toàn mômen động lượng.
14. Mômen lực tiếp tuyến.
15. Hãm quay, đổi vòng/phút sang rad/s.
16. Nhiệt lượng trong nén đẳng áp với nội năng đã biết.
17. Nhiệt lượng đẳng tích khí đơn nguyên tử.
18. Nhiệt dung riêng, không có chuyển thể.
19. Công giãn đẳng nhiệt thuận nghịch.
20. Thể tích sau nén đoạn nhiệt thuận nghịch.
21. Thể tích từ phương trình khí lý tưởng.
22. Phương trình khí lý tưởng giữa hai trạng thái.
23. Tích phân công lực biến thiên theo vị trí.
24. Độ cao nảy sau hao hụt cơ năng.
25. Gia tốc trung bình từ vận tốc đa thức.

Sau đề 04, ngân hàng có 100 câu/7 chủ đề. Số câu theo chủ đề 01–07: 13, 23, 22, 12, 19, 6, 5. Bốn đề đầu rời nhau, không có câu dùng lại giữa các đề. Danh mục tài liệu và các giới hạn đọc nguồn được ghi ở `docs/02-sources.md`.

## Đề 05–08 — chỉ bổ sung bài tập

Theo yêu cầu chỉ sinh bài tập, thêm 100 bài tính toán với số liệu mới, chia thành bốn đề 25 câu/60 phút. Không thêm câu lý thuyết trong đợt này. Mỗi đề dùng cùng ma trận để có thể luyện lặp dạng với dữ kiện khác:

| Chủ đề | Số bài mỗi đề | Dạng tính toán |
| --- | --- | --- |
| 01 | 3 | Vận tốc trung bình; khử thời gian tìm quỹ đạo; gia tốc trung bình |
| 02 | 4 | Biến dạng cực đại lò xo; công đàn hồi; công lực biến thiên; cơ năng rơi tự do |
| 03 | 4 | Động năng quay; mômen hợp lực; tích phân vận tốc góc; mômen hãm và đổi vòng/phút |
| 04 | 3 | Nhiệt độ đoạn nhiệt thuận nghịch; áp suất đẳng nhiệt; phương trình khí giữa hai trạng thái |
| 05 | 4 | Hiệu suất Carnot; nhiệt lượng khi nén đẳng áp; nung đẳng tích; nhiệt dung riêng |
| 06 | 4 | Áp lực thang máy; mặt phẳng nghiêng có ma sát; Atwood; lực căng dây cân bằng |
| 07 | 3 | Xung lượng khi bật ngược; va chạm dính; tọa độ khối tâm |

Sau đề 08, ngân hàng có 200 câu, gồm 187 bài tập và 13 câu lý thuyết cũ. Số câu theo chủ đề 01–07 là 25, 39, 38, 24, 35, 22, 17. Tám đề đầu rời nhau. Các đợt bổ sung giữ nguyên mã và nội dung của câu đã có.

## Đề 09–18 — thêm 10 đề bài tập

Thêm 250 bài tính toán theo ma trận 25 dạng của đề 05–08, đủ bảy chủ đề trong mỗi đề. Dữ kiện của từng dạng được thay mới, không trùng bộ thông số với ngân hàng trước đó hoặc giữa 10 đề mới. Mỗi bài có bốn phương án khác nhau và lời giải tính số; không bổ sung câu lý thuyết.

Tổng hiện tại: 450 câu/18 đề, gồm 437 bài tập và 13 câu lý thuyết cũ. Số câu theo chủ đề 01–07: 55, 79, 78, 54, 75, 62, 47. Mỗi đề vẫn có 25 câu/60 phút; 18 đề không dùng lại ID câu của nhau. Toàn bộ 200 câu và tám cấu hình đề cũ giữ nguyên. `tests/legacy-question-hashes.json` lưu dấu kiểm tra 200 câu trước để phát hiện việc vô tình đánh số lại hoặc thay nội dung làm lệch tiến độ trình duyệt.
