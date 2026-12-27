# Góc ôn tập Vật lý 1

## Mục tiêu và phạm vi

Tái sử dụng ứng dụng trong `thtt/` để tự ôn Vật lý 1 từ tài liệu trong `deon/`. Có 18 đề, mỗi đề 25 câu/60 phút. Đề 01–03 bám 25 dạng của mã 899; đề 04 mở rộng theo các PDF bổ sung. Theo yêu cầu chỉ sinh thêm bài tập, đề 05–18 chỉ có bài tập tính toán; đợt mới 09–18 bổ sung 250 bài. Mỗi câu có bốn phương án khác nhau và một lời giải. Đây là tài liệu tự luyện biên soạn mới, không phải đề hoặc đáp án chính thức.

## Thiết kế

- Vite và JavaScript thuần, kế thừa giao diện tiếng Việt, hỗ trợ điện thoại.
- Bảy chủ đề: động học; công và năng lượng; vật rắn quay; khí lý tưởng; nhiệt động lực học; Newton; động lượng/va chạm/khối tâm.
- `scripts/generate_physics.py` tạo nguồn Markdown, dữ kiện kiểm chứng và danh sách 18 đề cố định. Số liệu và thứ tự phương án được tạo xác định để có thể tái lập. `create_exercises()` tạo riêng 14 đề chỉ có bài tập, với các bộ dữ kiện được kiểm tra không lặp ở đợt mới.
- `scripts/build_questions.py` chuyển Markdown thành `src/questions.json`, đối chiếu đáp án nhanh với lời giải.
- `src/quiz.js` xử lý chọn câu, chấm điểm và thời gian; `src/main.js` hiển thị và lưu tiến độ bằng khóa riêng `vatly1-study-v1`.
- Markdown được làm sạch bằng DOMPurify; KaTeX hiển thị công thức. Thư viện đóng gói cùng ứng dụng.
- Ứng dụng chạy tại thư mục gốc; `thtt/` là dự án tham khảo.
- GitHub Pages dùng nguồn GitHub Actions. `.github/workflows/deploy-pages.yml` kiểm thử và build trên Node.js 22/Python 3.12, lấy base path từ Pages, chỉ xuất bản `dist/` khi push lên `main`; thay đổi chỉ trong `docs/` hoặc `README.md` không kích hoạt triển khai.

## Dữ liệu và quy ước

Đã đọc trực tiếp cả ba trang PDF gốc vì PDF chứa ảnh. Dùng g = 10 m/s², R = 8,315 J/(mol·K), 1 atm = 101325 Pa, đổi nhiệt độ Celsius sang Kelvin bằng cộng 273,15. Với khí lưỡng nguyên tử giả sử không kích thích dao động, γ = 7/5 và Cp = 7R/2. Đoạn nhiệt giả sử thuận nghịch. Quy ước Q = ΔU + A, trong đó A là công khí thực hiện. Chu trình có chiều quay được mô tả trên đồ thị p–V, với V là trục ngang.

Đề mẫu có phương án lặp ở câu 21; các câu mới dùng bốn phương án riêng biệt. Câu hỏi tốc độ góc dùng |ω|; câu hỏi vận tốc góc giữ dấu. Đề 01–03 giữ đủ 25 dạng theo thứ tự của mã 899. Đề 04 dùng ma trận mở rộng riêng. Mỗi đề 05–18 gồm 25 bài tính toán, đủ bảy chủ đề, được gán phần II. Các đề cố định không chọn ngẫu nhiên mất cân đối giữa các chủ đề.

## Tiêu chí hoàn tất

- [x] 450 câu/7 chủ đề, 18 đề đủ 25 câu; 250 bài đợt mới đều là bài tập tính toán, phép tính được kiểm tra độc lập.
- [x] Ôn luyện, thi thử cố định, thi tùy chỉnh, chấm điểm, lưu/tiếp tục, câu sai và câu lưu.
- [x] 52 kiểm thử logic/nội dung/công thức đạt; build thành công. Dữ liệu và mã của 200 câu cũ được đối chiếu để giữ tiến độ; cấu trúc tám đề cũ giữ nguyên.
- [x] Chrome kiểm tra ôn luyện, thi cố định/tùy chỉnh, lưu/tiếp tục, câu sai/lưu, đánh dấu, luyện lại, lịch sử và tự nộp. Bố cục đạt ở 320, 390, 768, 1024 và 1440 px; không có lỗi JavaScript hoặc tài nguyên cục bộ.

## Trạng thái bàn giao — 2026-12-27

Đã hoàn thành và xuất bản bản 18 đề. Các đề Markdown kèm đáp án/lời giải nằm trong `Dethi/`, nguồn theo chủ đề trong `Cauhoi/`. Đợt mới là `Dethi/de-09.md` đến `Dethi/de-18.md`, gồm 250 bài tập. Chrome đã làm và chấm đúng các đề mới cả ở preview `/vatly1/` và website thật, kiểm tra lời giải và không có lỗi công thức. Hướng dẫn sử dụng và cập nhật ở `README.md`; ma trận dạng bài ở `docs/01-question-design.md`; danh mục và giới hạn nguồn ở `docs/02-sources.md`.

Khuyến nghị Node.js 22; các thư viện yêu cầu Node.js 20 trở lên. Môi trường máy có Node.js 18 nên đã dùng Node.js 22 trong thư mục tạm cho kiểm thử trình duyệt. Build trên môi trường hiện có cũng thành công.

## Triển khai và sửa trang trắng — 2026-12-27

Website đã xuất bản tại **https://giangpvg.me/vatly1/**. Trước khi sửa, Pages dùng kiểu `legacy`, nguồn nhánh `main` tại thư mục gốc: HTML còn `%BASE_URL%` và gọi `/src/main.js`, tài nguyên trả 404 nên trang trắng. Đã chuyển Pages sang kiểu `workflow`, thêm quy trình build Vite và đẩy commit `5be1e73` lên `origin/main`.

[Lần triển khai ban đầu](https://github.com/giangpvg/vatly1/actions/runs/52102061837) đã kiểm thử, build và deploy thành công bản 8 đề. HTML production tải JavaScript/CSS từ `/vatly1/assets/`. Các bản cập nhật tiếp theo cần push lên `main` và theo dõi workflow này.

Đợt thêm 10 đề được lưu trong commit `929abff`, đã push lên `main` và [triển khai thành công](https://github.com/giangpvg/vatly1/actions/runs/52102854389). Chrome kiểm tra website thật với 18 đề/450 câu đạt các luồng làm bài, chấm điểm, lời giải, lưu/tiếp tục, tự nộp và bố cục 320–1440 px. Không có lỗi JavaScript hoặc tài nguyên cục bộ.

Dự án chưa có `.ai/` khi bắt đầu; tiếp tục lưu ngữ cảnh tại `docs/` theo chỉ dẫn của người dùng.
