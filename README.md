# Vật lý 1 · Góc ôn tập

Ứng dụng ôn Vật lý 1 dựa trên giao diện và tính năng của dự án tham khảo `thtt/`, với nội dung biên soạn theo đề và bài tập trong `deon/`.

Web ôn tập: **https://giangpvg.me/vatly1/**.

- **450 câu**, chia thành 7 chủ đề, có đáp án và lời giải; gồm 437 bài tập và 13 câu lý thuyết.
- **18 đề cố định**, mỗi đề 25 câu/60 phút. Đề 01–03 giữ đủ 25 dạng của mã 899; đề 04 bổ sung Newton, động lượng, khối tâm và các dạng mở rộng. **Đề 05–18 chỉ gồm bài tập tính toán; đợt mới 09–18 có 250 bài mới.**
- Ôn theo chủ đề, hiện lời giải ngay; thi thử cho sửa đáp án trước khi nộp và tự nộp khi hết giờ.
- Lưu bài đang làm, lịch sử, câu sai và câu đánh dấu trên trình duyệt.
- Công thức toán, tìm kiếm không dấu và giao diện điện thoại.

18 đề dùng chung ngân hàng 450 câu. Đây là tài liệu tự luyện biên soạn mới, không phải đề hoặc đáp án chính thức. Phạm vi gồm các dạng được chọn từ PDF đã cung cấp; chưa có toàn bộ bài giảng để xác nhận bao phủ toàn bộ học phần.

## Chạy web

Cần Node.js **20.19+** (khuyến nghị Node.js 22), npm và Python 3.

```bash
npm ci
npm run dev
```

Mở địa chỉ Vite in ra, thường là `http://localhost:5173/`. Chạy các lệnh ở thư mục gốc dự án.

## Đọc đề dạng tài liệu

- [Đề ôn số 01](Dethi/de-01.md)
- [Đề ôn số 02](Dethi/de-02.md)
- [Đề ôn số 03](Dethi/de-03.md)
- [Đề ôn số 04 — bổ sung](Dethi/de-04.md)
- [Đề 05 — bài tập tính toán](Dethi/de-05.md)
- [Đề 06 — bài tập tính toán](Dethi/de-06.md)
- [Đề 07 — bài tập tính toán](Dethi/de-07.md)
- [Đề 08 — bài tập tính toán](Dethi/de-08.md)
- [Đề 09 — bài tập tính toán](Dethi/de-09.md)
- [Đề 10 — bài tập tính toán](Dethi/de-10.md)
- [Đề 11 — bài tập tính toán](Dethi/de-11.md)
- [Đề 12 — bài tập tính toán](Dethi/de-12.md)
- [Đề 13 — bài tập tính toán](Dethi/de-13.md)
- [Đề 14 — bài tập tính toán](Dethi/de-14.md)
- [Đề 15 — bài tập tính toán](Dethi/de-15.md)
- [Đề 16 — bài tập tính toán](Dethi/de-16.md)
- [Đề 17 — bài tập tính toán](Dethi/de-17.md)
- [Đề 18 — bài tập tính toán](Dethi/de-18.md)

Mỗi file có phần đề, bảng đáp án nhanh và lời giải ở cuối. Nguồn câu hỏi theo chủ đề nằm trong `Cauhoi/`. Trang chủ có liên kết xem PDF minh họa gốc.

## Dữ liệu và quy ước

Lấy g = 10 m/s², R = 8,315 J/(mol·K), 1 atm = 101325 Pa. Đổi °C sang Kelvin bằng cộng 273,15. Quy ước Q = ΔU + A, với A là công khí thực hiện. Khí lưỡng nguyên tử bỏ qua kích thích dao động. Các giả thiết đặc thù được ghi ngay trong từng câu.

Đã đọc trực tiếp ba trang đề gốc, hai đề bổ sung dạng ảnh và nội dung đọc được của hai tài liệu bài tập/minh họa. Các câu tính toán dùng dữ kiện mới; mỗi câu có bốn phương án khác nhau. Tốc độ góc dùng độ lớn của vận tốc góc và các bài đoạn nhiệt nêu rõ giả thiết thuận nghịch. Chi tiết giới hạn tài liệu: [docs/02-sources.md](docs/02-sources.md).

## Cập nhật nội dung

Sửa trực tiếp các file trong `Cauhoi/`, giữ cấu trúc câu hỏi, bốn lựa chọn, bảng đáp án và lời giải. `npm run dev`, `npm test` và `npm run build` tự chuyển đổi lại dữ liệu JSON và kiểm tra bảng đáp án.

Hoặc sửa dữ kiện và lời giải trong `scripts/generate_physics.py`, sau đó chạy:

```bash
npm run generate
```

Lệnh này **ghi lại toàn bộ bảy bộ câu hỏi, 18 file đề, danh sách đề và dữ kiện kiểm chứng**. Nếu đã sửa Markdown thủ công, cần chuyển thay đổi sang bộ sinh trước khi chạy lại. Khi thêm/xóa câu, đồng bộ `src/exams.json` và kiểm thử tương ứng. Khóa lưu trữ nên đổi phiên bản khi thay nội dung nhưng giữ ID để tránh tiến độ cũ áp vào câu mới. Đợt 09–18 giữ nguyên mã và nội dung của 200 câu trước cùng cấu trúc tám đề cũ; kiểm thử đối chiếu dữ liệu xác nhận tiến độ cũ tiếp tục khớp.

## Kiểm tra

```bash
npm test
npm run build
```

Các kiểm thử kiểm tra cấu trúc 450 câu, 25 dạng ở mỗi đề, phép tính độc lập, công thức KaTeX, lọc câu, chấm điểm và đồng hồ. Đồng thời kiểm tra 250 bài mới chỉ là bài tập, dữ kiện không lặp với ngân hàng cũ hoặc với nhau, và 200 câu trước giữ nguyên. Kiểm thử số học không thay thế duyệt học thuật bởi giảng viên.

Máy đã cài Google Chrome có thể kiểm tra giao diện khi dev server đang chạy:

```bash
npm run test:browser
```

Kiểm tra gồm ôn luyện, lời giải, thi thử cố định và tùy chỉnh, sửa đáp án, lưu/tiếp tục, câu đã lưu, đánh dấu, luyện lại, lịch sử và tự nộp khi hết giờ. Ảnh kiểm tra lưu tại `test-results/`, được bỏ qua bởi Git. Các chiều rộng kiểm tra: 320, 390, 768, 1024 và 1440 px.

## Build và lưu tiến độ

`npm run build` tạo `dist/` để đưa lên hosting tĩnh. Không cần backend. Khi đưa vào đường dẫn con, dùng `npm run build -- --base=/vatly1/` và kiểm tra bằng `npm run preview -- --base=/vatly1/`.

Repo dùng GitHub Pages với nguồn **GitHub Actions**. Workflow `.github/workflows/deploy-pages.yml` chạy khi push lên `main`: cài Node.js 22/Python 3.12, kiểm thử, build với base path lấy từ cấu hình Pages, rồi xuất bản riêng `dist/`. Các cập nhật chỉ sửa `README.md` hoặc `docs/` không chạy lại triển khai. Có thể chạy thủ công trong tab Actions bằng **Run workflow**.

GitHub Pages phải dùng **Settings → Pages → Build and deployment → Source → GitHub Actions**. Việc phục vụ trực tiếp thư mục gốc của nhánh sẽ đưa HTML chưa build lên web, khiến đường dẫn `/src/main.js` bị lỗi và trang trắng. Thư mục `dist/` tiếp tục được bỏ qua trong Git; workflow tạo bản build khi triển khai.

Đã kiểm tra bản build tại đường dẫn `/vatly1/` và website thật bằng Chrome: đủ 450 câu/18 đề, làm bài, chấm điểm, lưu/tiếp tục, tự nộp và bố cục điện thoại đều đạt.

Tiến độ lưu bằng `localStorage` với khóa riêng `vatly1-study-v1`; xóa dữ liệu trang sẽ xóa tiến độ. Đồng hồ vẫn chạy khi rời trang. Phông chữ trực tuyến có phông dự phòng, còn thư viện Markdown và toán được đóng gói cùng bản build.

Thiết kế và trạng thái kiểm chứng: [docs/00-overview.md](docs/00-overview.md). Ma trận dạng bài: [docs/01-question-design.md](docs/01-question-design.md).
