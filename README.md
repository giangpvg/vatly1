# Vật lý 1 · Góc ôn tập

Ứng dụng ôn Vật lý 1 dựa trên giao diện và tính năng của dự án tham khảo `thtt/`, với nội dung biên soạn theo đề minh họa mã 899 trong `deon/`.

- **75 câu hỏi mới**, chia thành 5 chủ đề, có đáp án và lời giải.
- **3 đề cố định**, mỗi đề 25 câu/60 phút, giữ đủ 25 dạng bài của đề tham khảo.
- Ôn theo chủ đề, hiện lời giải ngay; thi thử cho sửa đáp án trước khi nộp và tự nộp khi hết giờ.
- Lưu bài đang làm, lịch sử, câu sai và câu đánh dấu trên trình duyệt.
- Công thức toán, tìm kiếm không dấu và giao diện điện thoại.

Ba đề dùng chung ngân hàng 75 câu. Đây là tài liệu tự luyện biên soạn mới, không phải đề hoặc đáp án chính thức. Phạm vi kiến thức bám đề PDF đã cung cấp; chưa có bài giảng để xác nhận bao phủ toàn bộ học phần.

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

Mỗi file có phần đề, bảng đáp án nhanh và lời giải ở cuối. Nguồn câu hỏi theo chủ đề nằm trong `Cauhoi/`. Trang chủ có liên kết xem PDF minh họa gốc.

## Dữ liệu và quy ước

Lấy g = 10 m/s², R = 8,315 J/(mol·K), 1 atm = 101325 Pa. Đổi °C sang Kelvin bằng cộng 273,15. Quy ước Q = ΔU + A, với A là công khí thực hiện. Khí lưỡng nguyên tử bỏ qua kích thích dao động. Các giả thiết đặc thù được ghi ngay trong từng câu.

Đã đọc trực tiếp ba trang đề gốc. Các câu tính toán dùng dữ kiện mới; mỗi câu có bốn phương án khác nhau. Đặc biệt, tốc độ góc dùng độ lớn của vận tốc góc và các bài đoạn nhiệt nêu rõ giả thiết thuận nghịch.

## Cập nhật nội dung

Sửa trực tiếp các file trong `Cauhoi/`, giữ cấu trúc câu hỏi, bốn lựa chọn, bảng đáp án và lời giải. `npm run dev`, `npm test` và `npm run build` tự chuyển đổi lại dữ liệu JSON và kiểm tra bảng đáp án.

Hoặc sửa dữ kiện và lời giải trong `scripts/generate_physics.py`, sau đó chạy:

```bash
npm run generate
```

Lệnh này **ghi lại toàn bộ năm bộ câu hỏi, ba file đề, danh sách đề và dữ kiện kiểm chứng**. Nếu đã sửa Markdown thủ công, cần chuyển thay đổi sang bộ sinh trước khi chạy lại. Khi thêm/xóa câu, đồng bộ `src/exams.json` và kiểm thử tương ứng. Khóa lưu trữ nên đổi phiên bản khi thay nội dung nhưng giữ ID để tránh tiến độ cũ áp vào câu mới.

## Kiểm tra

```bash
npm test
npm run build
```

Các kiểm thử kiểm tra cấu trúc 75 câu, độ phủ 25 dạng ở mỗi đề, phép tính độc lập, công thức KaTeX, lọc câu, chấm điểm và đồng hồ. Kiểm thử số học không thay thế duyệt học thuật bởi giảng viên.

Máy đã cài Google Chrome có thể kiểm tra giao diện khi dev server đang chạy:

```bash
npm run test:browser
```

Kiểm tra gồm ôn luyện, lời giải, thi thử cố định và tùy chỉnh, sửa đáp án, lưu/tiếp tục, câu đã lưu, đánh dấu, luyện lại, lịch sử và tự nộp khi hết giờ. Ảnh kiểm tra lưu tại `test-results/`, được bỏ qua bởi Git. Các chiều rộng kiểm tra: 320, 390, 768, 1024 và 1440 px.

## Build và lưu tiến độ

`npm run build` tạo `dist/` để đưa lên hosting tĩnh. Không cần backend. Khi đưa vào đường dẫn con, dùng `npm run build -- --base=/vatly1/` và kiểm tra bằng `npm run preview -- --base=/vatly1/`.

Tiến độ lưu bằng `localStorage` với khóa riêng `vatly1-study-v1`; xóa dữ liệu trang sẽ xóa tiến độ. Đồng hồ vẫn chạy khi rời trang. Phông chữ trực tuyến có phông dự phòng, còn thư viện Markdown và toán được đóng gói cùng bản build.

Thiết kế và trạng thái kiểm chứng: [docs/00-overview.md](docs/00-overview.md). Ma trận dạng bài: [docs/01-question-design.md](docs/01-question-design.md).
