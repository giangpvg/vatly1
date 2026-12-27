# Ma trận dạng bài Vật lý 1

Nguồn tham khảo: `deon/Test De 1_Vat ly 1_GD2_HK1_23_24.pdf`, đề minh họa mã 899, ba trang, 25 câu trong 60 phút. Không có đáp án chính thức trong file. Nội dung đã được đọc từ ảnh từng trang; trích xuất text đơn thuần không đọc được đề.

Mỗi đề mới giữ thứ tự 25 dạng dưới đây. Các bài tính có số liệu khác đề gốc và khác nhau giữa ba đề; các câu lý thuyết có biến thể về cùng khái niệm. Phạm vi được xác định theo đề mẫu, chưa có bài giảng để đối chiếu toàn bộ chương trình.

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

Mỗi đề gồm 4 câu chủ đề 01, 7 câu chủ đề 02, 6 câu chủ đề 03, 3 câu chủ đề 04 và 5 câu chủ đề 05. Ngân hàng tổng cộng tương ứng 12, 21, 18, 9 và 15 câu.

## Điểm cần làm rõ từ đề gốc

- Câu 21 đề gốc có hai cặp lựa chọn lặp. Bộ mới dùng bốn giá trị khác nhau.
- Câu 22 có vận tốc góc âm nhưng hỏi tốc độ góc. Bộ mới hỏi rõ tốc độ và lời giải lấy trị tuyệt đối.
- Chu trình theo chiều kim đồng hồ được mô tả rõ trên đồ thị p–V, trục V nằm ngang, để xác định dấu công.
- Công thức đoạn nhiệt yêu cầu quá trình thuận nghịch; giả thiết này được ghi trong câu mới.
- Hằng số đổi atm và Kelvin được nêu rõ để kết quả làm tròn nhất quán.

## Kiểm chứng

`tests/physics-cases.json` giữ dữ kiện ban đầu, loại bài và đáp án kỳ vọng của bộ sinh. `tests/quiz.test.js` tính lại độc lập các câu số liệu, kiểm tra đạo hàm/tích phân và khử thời gian; đối chiếu nội dung sau chuyển đổi Markdown. Toàn bộ biểu thức toán được kiểm tra bằng KaTeX với chế độ báo lỗi. Các phương án nhiễu dùng lỗi đổi đơn vị, thiếu hệ số 1/2, sai dấu, dùng vận tốc tức thời thay trung bình hoặc nhầm Cp với Cv tùy dạng.
