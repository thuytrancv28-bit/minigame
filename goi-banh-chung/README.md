# Gói bánh chưng – Booth Tết FTEL30 × GO! (Xuân Đinh Mùi 2027)

**Chơi ngay:** https://thuytrancv28-bit.github.io/minigame/goi-banh-chung/
**Danh sách khách (cho nhân viên booth):** https://thuytrancv28-bit.github.io/minigame/goi-banh-chung/#quan-ly

| Điền thông tin | Hứng nguyên liệu, né chú dê | Luộc bánh | Danh sách khách |
|---|---|---|---|
| ![](docs/form.png) | ![](docs/hung-nguyen-lieu.png) | ![](docs/luoc-banh.png) | ![](docs/quan-ly.png) |

## Cách chơi
0. **Điền thông tin (bắt buộc):** họ tên, số điện thoại (10 số, bắt đầu bằng 0; nhập có dấu cách hoặc +84 cũng được), địa chỉ, và tích ô đồng ý cho FPT Telecom dùng thông tin để liên hệ tư vấn và trao quà. Thiếu ô nào thì ô đó viền đỏ và báo lỗi, chưa cho chơi.
1. **Hứng nguyên liệu:** kéo khuôn gỗ sang trái, phải để hứng đủ 4 lá dong, 3 bát gạo nếp, 2 bát đậu xanh, 2 miếng thịt. Thanh công thức trên cùng đếm số đã hứng.
   - Né dép, vỏ chuối, hòn đá: hứng nhầm mất 1 tim, hết 3 tim là thua.
   - Bao lì xì: hứng được cộng 1 tim.
   - Đồ rơi nhanh dần, đồ lạ xuất hiện nhiều dần.
2. **Chú dê (linh vật năm Mùi):** từ giây thứ 6, cứ 6–9 giây có một chú dê chạy ngang sàn, có cảnh báo 1 giây trước. **Vuốt lên** (máy tính: phím ↑ hoặc Space) để khuôn nhảy qua. Bị húc thì khuôn văng sang bên, đơ gần 1 giây và rơi mất 1 nguyên liệu đã hứng.
3. **Gói bánh:** hứng đủ thì bánh tự gói: lót lá, cho nhân, gấp vuông, buộc lạt.
4. **Luộc bánh:** chạm liên tục để giữ kim lửa trong vùng xanh.
   - Lửa nhỏ: bánh không chín thêm. Lửa vừa: thanh "Độ chín" tăng, cần tổng 9 giây. Lửa to: nước cạn dần, cạn hết là thua.
   - Sự kiện bất ngờ "Gió lùa!" (lửa tụt) và "Củi bén lửa!" (lửa bùng).
5. **Kết quả:** 1–3 sao (bánh chín = 1 sao; gói dưới 40 giây còn ≥2 tim = +1; nồi còn ≥50% nước = +1). Màn kết quả hiện **họ tên, 3 số cuối SĐT và giờ chơi** để nhân viên đối chiếu khi trao lộc. Mọi khách đều nhận lộc như nhau.
   - **Chơi lại:** cùng khách chơi tiếp, không phải điền lại.
   - **Người chơi tiếp theo:** xóa form, quay về màn điền thông tin.

## Dữ liệu khách
- Mỗi khách được lưu ngay khi bấm Chơi ngay, rồi cập nhật kết quả (Bánh chín / Cạn nước / Hết tim), số sao và số lượt chơi.
- Dữ liệu lưu **trên chính thiết bị chạy game** (localStorage của trình duyệt). Vì vậy nên cho khách chơi trên máy tính bảng hoặc điện thoại của booth. Nếu khách quét QR chơi trên máy riêng, dữ liệu nằm trên máy khách và booth không xem được.
- Xem danh sách: thêm `#quan-ly` vào cuối link (trên đúng thiết bị đó). Có nút **Tải file CSV** (mở được bằng Excel, có dấu tiếng Việt), **Sao chép** (dán thẳng vào Excel/Google Sheet), **Xóa dữ liệu** (bấm 2 lần) và **Về game**.
- Không xóa dữ liệu trình duyệt (lịch sử, cookie) của máy booth trước khi đã tải CSV về.
- **Gửi thẳng về Google Sheet (tùy chọn):** trong `index.html` có hằng số `SHEET_URL`. Dán link web app của Google Apps Script vào đó thì mỗi lượt chơi sẽ được gửi (POST, nội dung JSON: `id, thoi_gian, ho_ten, sdt, dia_chi, ket_qua, sao, luot`) về Sheet, khách chơi trên máy riêng cũng thu được.

## Kỹ thuật
- Một file `index.html` (~43 KB), vẽ bằng Canvas 2D, không cần máy chủ, không thư viện ngoài (chỉ font Google Fonts: Baloo 2, Be Vietnam Pro).
- Âm thanh tạo bằng Web Audio (không dùng file), có nút ♪ tắt/bật.
- Muốn chỉnh độ khó: số lượng cần hứng ở object `T` (`need`), tốc độ rơi và nhịp dê ở `spawn()` / `goatStep()`, độ khó giữ lửa ở `boilStep()` (tốc độ tụt lửa, thời gian cần chín `dt/9`, tốc độ cạn nước).
