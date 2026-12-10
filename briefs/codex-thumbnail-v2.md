# Codex — Sửa thumbnail chia sẻ (bản 2)

Claude đã xem `assets-gen/og-thumbnail.jpg` và `og-thumbnail-square.jpg`. Nền key-visual tốt, nhưng cần sửa để
thumbnail "dừng tay người lướt feed". GHI ĐÈ đúng 2 file đó (được phép), giữ 1200×630 (≤ 300 KB) và 1080×1080.
Chỉ ghi trong `assets-gen/`. Cập nhật `assets-gen/manifest.json`.

Lỗi cần sửa:
1. Chữ quá mảnh: `Phudu[wght].ttf` là font biến thiên — PIL đang lấy độ đậm mỏng nhất. Phải đặt trục weight
   (`font.set_variation_by_axes([800])` hoặc `set_variation_by_name`) → tiêu đề ExtraBold/Black.
2. Tiêu đề phải RẤT lớn, chiếm phần lớn nửa trái: dòng `TỪ 4 → 10` (số "4 → 10" màu amber #F2A93B, cao ~170–190px
   ở bản 1200×630) và dòng `CHI NHÁNH` trắng đậm ~90px. Câu phụ `Vì sao OM Nướng chọn MISA CukCuk?` Be Vietnam Pro
   Bold ~38px, chữ "MISA CukCuk" màu xanh #6FA8FF hoặc trắng gạch chân xanh.
3. Ảnh thật `source/photos/p26.jpg`: crop lại để thấy ĐỦ cả 5 người (không cắt người bên phải) và chữ OM bóng đèn
   phía sau; khung bo góc lớn + viền trắng mảnh + đổ bóng; có thể xoay nhẹ -2° cho sinh động.
4. Chip logo: logo MISA CukCuk đang có nền trắng vuông phía sau — làm trong suốt (bỏ nền trắng của
   `source/ref/Group-2087330203.svg.png`, hoặc vẽ lại chip nền kem bo tròn đồng nhất cho cả hai logo).
5. Thêm nút giả CTA nhỏ màu amber: `Đọc câu chuyện →` (gợi người xem bấm vào).
6. Bớt khoảng trống chết; bố cục cân, chữ đọc rõ trên điện thoại (xem thử ở 400px ngang).
7. Bản vuông 1080×1080: bố cục dọc — tiêu đề lớn phía trên, ảnh thật ở giữa, logo + CTA dưới; không để trống giữa.

Kiểm tra lại bằng cách mở ảnh xem, dấu tiếng Việt đúng tuyệt đối, rồi báo ngắn.
