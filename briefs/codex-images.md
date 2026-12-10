# Brief cho Codex — Ảnh cho e-magazine "OM Nướng × MISA CukCuk"

Bạn là đối tác làm hình ảnh. Claude đang dựng trang e-magazine fullscreen (nền sáng) kể câu chuyện
chuỗi nhà hàng **OM Nướng** (lẩu nướng thuần Việt, TP.HCM, 4 → 10 chi nhánh trong 2 năm) chọn phần mềm
quản lý nhà hàng **MISA CukCuk** (bán hàng tập trung, gọi món QR, kết nối hoá đơn – kế toán MISA,
hỗ trợ cả đêm muộn). Nội dung bài: `source/case-study.txt`.

DÙNG SKILL `imagegen` (công cụ built-in `image_gen`, KHÔNG dùng CLI fallback) để tạo ảnh, rồi xử lý
cục bộ bằng Python/PIL. Mỗi ảnh một lần gọi `image_gen` riêng. Sau khi tạo, SAO CHÉP file chọn được
vào `assets-gen/` (không để file dự án chỉ nằm trong `~/.codex/generated_images`).

## Quy tắc chung (bắt buộc)
- CHỈ ghi file trong thư mục `assets-gen/`. Không sửa thư mục khác.
- Bảng màu: xanh lá OM `#11664F`, xanh đậm `#0B5440`, kem `#F8EEDA`, be `#E2D6BD`; điểm nhấn
  xanh dương CukCuk `#1877F1`/`#2662FF`; ánh than hồng ấm (amber `#F2A93B`). Tông tổng thể SÁNG, ấm, sang.
- Phong cách: nhiếp ảnh ẩm thực/editorial cao cấp, chất liệu thuần Việt (bàn gỗ mộc, chén gốm men lam,
  lò đất nung, lá chuối, sả, ớt, đèn dây vàng ấm, cây xanh) + công nghệ tinh tế (đường dữ liệu phát sáng
  mảnh màu xanh dương, mã QR, điện thoại, máy POS) — "truyền thống gặp công nghệ".
- KHÔNG chữ, KHÔNG logo, KHÔNG watermark trong ảnh AI (trừ thumbnail, phần chữ do bạn tự ghép bằng PIL).
- KHÔNG vẽ người thật nhận diện được; nếu có người thì chỉ bàn tay / bóng mờ phía xa.
- Ảnh người thật trong `source/photos/` là ảnh sự kiện THẬT: không dùng AI chỉnh sửa khuôn mặt/người.

## Danh sách ảnh cần giao (tên file chính xác)
1. `assets-gen/hero-keyart.png` — ngang 3:2 (1536×1024). Nhìn chếch từ trên xuống: bàn gỗ mộc,
   lò than đất nung đang hồng than, thịt bò ướp sả trên vỉ, lá chuối, chén gốm; đặt cạnh một điện thoại
   / máy tính bảng hiển thị giao diện gọi món (màn hình chỉ là khối màu trừu tượng, không chữ) và một
   tấm thẻ mã QR nhỏ. Những sợi sáng dữ liệu màu xanh dương mảnh bay lên hoà cùng khói than. Phần
   trái/giữa ảnh nên thoáng, sáng (để đặt tiêu đề), ánh sáng tự nhiên buổi chiều.
2. `assets-gen/hero-keyart-portrait.png` — dọc 2:3 (1024×1536), cùng ý tưởng cho mobile, khoảng
   trống phía trên 40% ảnh sáng để đặt chữ.
3. `assets-gen/ill-qr-order.png` (1536×1024) — cận cảnh bàn ăn OM: tay khách cầm điện thoại quét
   mã QR trên kệ mica nhỏ đặt cạnh lò nướng; xa mờ phía sau là đèn dây vàng và cây xanh.
4. `assets-gen/ill-invoice-flow.png` (1536×1024) — tờ hoá đơn giấy cuộn trên bàn gỗ, phần cuối hoá
   đơn biến dần thành các dải dữ liệu/ô lưới phát sáng xanh dương bay về phía một laptop kế toán mờ.
   Cảm giác: chính xác, an tâm. Không chữ số đọc được.
5. `assets-gen/ill-night-support.png` (1536×1024) — khu vườn nhà hàng ban đêm khi đã muộn, đèn dây
   vàng ấm, bàn ghế gỗ trống gần hết; trên quầy là điện thoại sáng màn hình xanh dương (cuộc gọi hỗ trợ).
   Vẫn giữ độ sáng vừa phải, không quá tối.
6. `assets-gen/ill-chain-map.png` (1536×1024) — bản đồ minh hoạ TP.HCM cách điệu tông kem/be, đường
   sông Sài Gòn mảnh, 10 điểm sáng xanh lá (chi nhánh) nối về một nút trung tâm xanh dương bằng các
   đường cong dữ liệu. Phong cách flat-isometric tinh tế, nền sáng, không chữ.
7. Bộ cutout nền trong suốt (PNG có alpha) để làm lớp parallax trôi nổi — làm theo mục
   "Transparent image requests" của skill (nền chroma-key phẳng rồi chạy `remove_chroma_key.py`):
   - `assets-gen/cut-clay-grill.png` — lò than đất nung nhỏ có vỉ, than hồng (không thịt).
   - `assets-gen/cut-banana-leaf.png` — một tàu lá chuối tươi, chéo.
   - `assets-gen/cut-herbs.png` — bó sả + vài trái ớt đỏ + lá chanh.
   - `assets-gen/cut-qr-card.png` — tấm thẻ QR mica đứng nghiêng (mã QR trừu tượng).
   - `assets-gen/cut-ceramic-bowl.png` — chén gốm men lam truyền thống, góc 3/4.
   Lá chuối/sả màu xanh → dùng key màu magenta `#ff00ff`. Kiểm tra alpha: 4 góc trong suốt, không viền màu.
8. THUMBNAIL CHIA SẺ FACEBOOK — `assets-gen/og-thumbnail.jpg` đúng 1200×630 (≤ 300 KB) và bản vuông
   `assets-gen/og-thumbnail-square.jpg` 1080×1080. Mục tiêu: dừng tay người lướt feed, muốn bấm xem.
   Cách làm:
   - Dùng `image_gen` tạo một nền key-visual (không chữ) sáng, ấm: than hồng + sợi sáng dữ liệu xanh dương.
   - Ghép bằng PIL: ảnh thật `source/photos/p26.jpg` (đội ngũ OM & MISA trước biển chữ OM bóng đèn —
     chỉ crop/tăng nhẹ độ ấm, KHÔNG AI-edit người) đặt trong khung bo góc lớn ở một bên.
   - Chữ do bạn tự đặt bằng PIL với font trong `source/fonts/` (Phudu cho tiêu đề, Be Vietnam Pro cho
     phụ đề) — dấu tiếng Việt phải đúng tuyệt đối:
     - Nhãn nhỏ: `CASE STUDY • F&B`
     - Tiêu đề lớn: `Từ 4 lên 10 chi nhánh` (con số "4 → 10" nổi bật màu amber/xanh)
     - Câu phụ: `Vì sao OM Nướng chọn MISA CukCuk?`
     - Logo: `source/ref/om-logo.png` (OM) và `source/ref/Group-2087330203.svg.png` (MISA CukCuk —
       crop sát phần logo, bỏ khoảng trắng) đặt cạnh nhau với dấu `×`.
   - Chữ đủ lớn để đọc trên điện thoại; chừa lề an toàn 60px; độ tương phản cao.
9. `assets-gen/manifest.json` — liệt kê từng file: kích thước, prompt cuối cùng dùng, ghi chú xử lý.

Ảnh tham khảo phong cách (chỉ để tham khảo màu/chất liệu, không sao chép): `source/ref/`.
Font: `source/fonts/`. Ảnh thật: `source/photos/`.

Xong thì kiểm tra lại từng file (mở xem), sửa cái chưa đạt, rồi trả lời ngắn: danh sách file + trạng thái.
