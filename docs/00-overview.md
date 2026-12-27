# Góc ôn tập Vật lý 1

## Mục tiêu và phạm vi

Tái sử dụng ứng dụng trong `thtt/` để tự ôn Vật lý 1 từ đề minh họa trong `deon/`. Sinh 3 đề mới, mỗi đề 25 câu/60 phút, bám 25 dạng của đề mã 899. Mỗi câu có bốn phương án khác nhau và một lời giải. Đây là tài liệu tự luyện biên soạn mới, không phải đề hoặc đáp án chính thức.

## Thiết kế

- Vite và JavaScript thuần, kế thừa giao diện tiếng Việt, hỗ trợ điện thoại.
- Năm chủ đề: động học; công và năng lượng; vật rắn quay; khí lý tưởng; nhiệt động lực học.
- `scripts/generate_physics.py` tạo nguồn Markdown, dữ kiện kiểm chứng và danh sách ba đề cố định. Số liệu và thứ tự phương án được tạo xác định để có thể tái lập.
- `scripts/build_questions.py` chuyển Markdown thành `src/questions.json`, đối chiếu đáp án nhanh với lời giải.
- `src/quiz.js` xử lý chọn câu, chấm điểm và thời gian; `src/main.js` hiển thị và lưu tiến độ bằng khóa riêng `vatly1-study-v1`.
- Markdown được làm sạch bằng DOMPurify; KaTeX hiển thị công thức. Thư viện đóng gói cùng ứng dụng.
- Ứng dụng chạy tại thư mục gốc; `thtt/` là dự án tham khảo.

## Dữ liệu và quy ước

Đã đọc trực tiếp cả ba trang PDF gốc vì PDF chứa ảnh. Dùng g = 10 m/s², R = 8,315 J/(mol·K), 1 atm = 101325 Pa, đổi nhiệt độ Celsius sang Kelvin bằng cộng 273,15. Với khí lưỡng nguyên tử giả sử không kích thích dao động, γ = 7/5 và Cp = 7R/2. Đoạn nhiệt giả sử thuận nghịch. Quy ước Q = ΔU + A, trong đó A là công khí thực hiện. Chu trình có chiều quay được mô tả trên đồ thị p–V, với V là trục ngang.

Đề mẫu có phương án lặp ở câu 21; các câu mới dùng bốn phương án riêng biệt. Câu hỏi tốc độ góc dùng |ω|; câu hỏi vận tốc góc giữ dấu. Mỗi đề mới giữ đủ 25 dạng theo thứ tự của đề tham khảo, không chọn ngẫu nhiên mất cân đối giữa các chủ đề.

## Tiêu chí hoàn tất

- [x] 75 câu/5 chủ đề, 3 đề đủ 25 dạng; phép tính được kiểm tra độc lập.
- [x] Ôn luyện, thi thử cố định, thi tùy chỉnh, chấm điểm, lưu/tiếp tục, câu sai và câu lưu.
- [x] 25 kiểm thử logic/nội dung/công thức đạt; build thành công.
- [x] Chrome kiểm tra ôn luyện, thi cố định/tùy chỉnh, lưu/tiếp tục, câu sai/lưu, đánh dấu, luyện lại, lịch sử và tự nộp. Bố cục đạt ở 320, 390, 768, 1024 và 1440 px; không có lỗi JavaScript hoặc tài nguyên cục bộ.

## Trạng thái bàn giao — 2026-12-27

Đã hoàn thành bản chạy cục bộ tại thư mục gốc. Ba đề Markdown kèm đáp án/lời giải nằm trong `Dethi/`, nguồn theo chủ đề trong `Cauhoi/`. Hướng dẫn sử dụng và cập nhật ở `README.md`; ma trận 25 dạng ở `docs/01-question-design.md`.

Khuyến nghị Node.js 22; các thư viện yêu cầu Node.js 20 trở lên. Môi trường máy có Node.js 18 nên đã dùng Node.js 22 trong thư mục tạm cho kiểm thử trình duyệt. Build trên môi trường hiện có cũng thành công. Chưa có bước xuất bản website trong phạm vi công việc này.

Dự án chưa có `.ai/` khi bắt đầu; tiếp tục lưu ngữ cảnh tại `docs/` theo chỉ dẫn của người dùng.
