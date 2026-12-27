# Góc ôn tập Vật lý 1

## Mục tiêu và phạm vi

Tái sử dụng ứng dụng trong `thtt/` để tự ôn Vật lý 1 từ tài liệu trong `deon/`. Có 8 đề, mỗi đề 25 câu/60 phút. Đề 01–03 bám 25 dạng của mã 899; đề 04 mở rộng theo các PDF bổ sung. Theo yêu cầu chỉ sinh thêm bài tập, đề 05–08 bổ sung 100 bài tính toán, không thêm lý thuyết. Mỗi câu có bốn phương án khác nhau và một lời giải. Đây là tài liệu tự luyện biên soạn mới, không phải đề hoặc đáp án chính thức.

## Thiết kế

- Vite và JavaScript thuần, kế thừa giao diện tiếng Việt, hỗ trợ điện thoại.
- Bảy chủ đề: động học; công và năng lượng; vật rắn quay; khí lý tưởng; nhiệt động lực học; Newton; động lượng/va chạm/khối tâm.
- `scripts/generate_physics.py` tạo nguồn Markdown, dữ kiện kiểm chứng và danh sách tám đề cố định. Số liệu và thứ tự phương án được tạo xác định để có thể tái lập. `create_exercises()` tạo riêng bốn đề chỉ có bài tập.
- `scripts/build_questions.py` chuyển Markdown thành `src/questions.json`, đối chiếu đáp án nhanh với lời giải.
- `src/quiz.js` xử lý chọn câu, chấm điểm và thời gian; `src/main.js` hiển thị và lưu tiến độ bằng khóa riêng `vatly1-study-v1`.
- Markdown được làm sạch bằng DOMPurify; KaTeX hiển thị công thức. Thư viện đóng gói cùng ứng dụng.
- Ứng dụng chạy tại thư mục gốc; `thtt/` là dự án tham khảo.
- GitHub Pages dùng nguồn GitHub Actions. `.github/workflows/deploy-pages.yml` kiểm thử và build trên Node.js 22/Python 3.12, lấy base path từ Pages, chỉ xuất bản `dist/` khi push lên `main`; thay đổi chỉ trong `docs/` hoặc `README.md` không kích hoạt triển khai.

## Dữ liệu và quy ước

Đã đọc trực tiếp cả ba trang PDF gốc vì PDF chứa ảnh. Dùng g = 10 m/s², R = 8,315 J/(mol·K), 1 atm = 101325 Pa, đổi nhiệt độ Celsius sang Kelvin bằng cộng 273,15. Với khí lưỡng nguyên tử giả sử không kích thích dao động, γ = 7/5 và Cp = 7R/2. Đoạn nhiệt giả sử thuận nghịch. Quy ước Q = ΔU + A, trong đó A là công khí thực hiện. Chu trình có chiều quay được mô tả trên đồ thị p–V, với V là trục ngang.

Đề mẫu có phương án lặp ở câu 21; các câu mới dùng bốn phương án riêng biệt. Câu hỏi tốc độ góc dùng |ω|; câu hỏi vận tốc góc giữ dấu. Đề 01–03 giữ đủ 25 dạng theo thứ tự của mã 899. Đề 04 dùng ma trận mở rộng riêng. Mỗi đề 05–08 gồm 25 bài tính toán, đủ bảy chủ đề, được gán phần II. Các đề cố định không chọn ngẫu nhiên mất cân đối giữa các chủ đề.

## Tiêu chí hoàn tất

- [x] 200 câu/7 chủ đề, 8 đề đủ 25 câu; 100 bài bổ sung đều là bài tập tính toán, phép tính được kiểm tra độc lập.
- [x] Ôn luyện, thi thử cố định, thi tùy chỉnh, chấm điểm, lưu/tiếp tục, câu sai và câu lưu.
- [x] 51 kiểm thử logic/nội dung/công thức đạt; build thành công. Dữ liệu và mã của 100 câu cũ được đối chiếu để giữ tiến độ.
- [x] Chrome kiểm tra ôn luyện, thi cố định/tùy chỉnh, lưu/tiếp tục, câu sai/lưu, đánh dấu, luyện lại, lịch sử và tự nộp. Bố cục đạt ở 320, 390, 768, 1024 và 1440 px; không có lỗi JavaScript hoặc tài nguyên cục bộ.

## Trạng thái bàn giao — 2026-12-27

Đã hoàn thành bản chạy cục bộ tại thư mục gốc. Tám đề Markdown kèm đáp án/lời giải nằm trong `Dethi/`, nguồn theo chủ đề trong `Cauhoi/`. Đợt mới là `Dethi/de-05.md` đến `Dethi/de-08.md`, chỉ có bài tập. Chrome đã làm và chấm đúng cả bốn đề mới, kiểm tra lời giải và không có lỗi công thức. Hướng dẫn sử dụng và cập nhật ở `README.md`; ma trận dạng bài ở `docs/01-question-design.md`; danh mục và giới hạn nguồn ở `docs/02-sources.md`.

Khuyến nghị Node.js 22; các thư viện yêu cầu Node.js 20 trở lên. Môi trường máy có Node.js 18 nên đã dùng Node.js 22 trong thư mục tạm cho kiểm thử trình duyệt. Build trên môi trường hiện có cũng thành công.

## Triển khai và sửa trang trắng — 2026-12-27

Website đã xuất bản tại **https://giangpvg.me/vatly1/**. Trước khi sửa, Pages dùng kiểu `legacy`, nguồn nhánh `main` tại thư mục gốc: HTML còn `%BASE_URL%` và gọi `/src/main.js`, tài nguyên trả 404 nên trang trắng. Đã chuyển Pages sang kiểu `workflow`, thêm quy trình build Vite và đẩy commit `5be1e73` lên `origin/main`.

[Lần chạy triển khai](https://github.com/giangpvg/vatly1/actions/runs/52102061837) đã kiểm thử, build và deploy thành công. HTML production hiện tải JavaScript/CSS từ `/vatly1/assets/`. Chrome kiểm tra cả preview production tại `/vatly1/` và website thật đều đạt: đủ 7 chủ đề/8 đề, chọn/sửa đáp án, lời giải, chấm điểm, lưu/tiếp tục, câu lưu/sai, lịch sử, tự nộp và bố cục 320–1440 px. Không có lỗi JavaScript hoặc tài nguyên cục bộ. Các bản cập nhật tiếp theo cần push lên `main` và theo dõi workflow này.

Dự án chưa có `.ai/` khi bắt đầu; tiếp tục lưu ngữ cảnh tại `docs/` theo chỉ dẫn của người dùng.
