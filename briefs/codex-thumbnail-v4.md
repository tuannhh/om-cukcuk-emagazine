# Codex — Làm lại thumbnail chia sẻ (bản 4)

Người phụ trách chê bản hiện tại (`assets-gen/og-thumbnail.jpg`: nền xanh tối, chữ Phudu) là "hơi xấu".
Làm lại HOÀN TOÀN, ghi đè 2 file:
- `assets-gen/og-thumbnail.jpg` — 1200×630, JPEG ≤ 300 KB (ảnh Facebook/Zalo khi chia sẻ link)
- `assets-gen/og-thumbnail-square.jpg` — 1080×1080

Chỉ ghi trong `assets-gen/` (script mới: `assets-gen/rebuild_thumbnail_v4.py`). Cập nhật `assets-gen/manifest.json`.
Dựng bằng PIL (ghép ảnh), KHÔNG dùng AI tạo/sửa ảnh người thật.

## Bắt buộc có
1. **Ảnh tập thể** `source/photos/p19.jpg` (2560×1706): đoàn MISA (áo vàng logo MISA, áo trắng) cùng anh quản lý OM
   (áo đen) và nhân viên OM (áo xanh, tạp dề) dưới vườn đèn dây của OM. Đây là nhân vật chính của thumbnail:
   crop sát để thấy ĐỦ 6 người, khuôn mặt to và rõ (mặt cao ≥ 50 px ở bản 1200×630), giữ chút đèn dây phía trên.
   Chỉ crop + chỉnh ấm/sáng nhẹ, không làm méo người. Không để chữ, logo, huy hiệu đè lên MẶT ai.
2. **Hai logo** (PNG nền trong suốt, giữ đúng tỉ lệ, không đổi màu, không bóp méo):
   - OM Nướng: `source/ref/om-logo-green.png` (dùng trên nền sáng) / `source/ref/om-logo-white.png` (nền tối)
   - MISA CukCuk: `source/ref/misa-cukcuk.png` (nền sáng) / `source/ref/misa-cukcuk-white.png` (nền tối)
   Đặt thành cụm "OM  ×  MISA CukCuk" rõ ràng, cao logo ≥ 40 px (bản ngang), đủ khoảng thở.
3. **Font tiêu đề mới** (giống trang web): `motion/public/fonts/BarlowCondensedCaps-ExtraBold.ttf` và
   `...-Bold.ttf` (font tĩnh, đã là bản CHỈ IN HOA: gõ chữ thường cũng ra chữ hoa). Chữ phụ:
   `source/fonts/BeVietnamPro-Bold.ttf` / `-SemiBold.ttf` / `-Medium.ttf`.

## Nội dung chữ (đúng chính tả, đủ dấu)
- Tiêu đề: `VÌ SAO OM NƯỚNG` / `CHỌN MISA CUKCUK?` — "MISA CUKCUK" màu xanh CukCuk #2662FF, còn lại xanh OM #0B5440.
- Điểm nhấn số: `4 → 10 CHI NHÁNH` + `trong 2 năm` — số màu cam #E8662E hoặc amber #F2A93B (dạng huy hiệu/dải nổi bật).
- Nhãn nhỏ: `CASE STUDY · NGÀNH NHÀ HÀNG`
- Nút giả: `Đọc câu chuyện →` (nền xanh #11664F, chữ trắng, bo tròn).

## Hướng thiết kế
- Nền SÁNG theo tông OM: kem #FBF6EC / #F8EEDA, điểm xanh lá #11664F, nhấn xanh CukCuk #2662FF, cam #E8662E. Giống web e-magazine
  (xem `site/assets/css/main.css` phần màu; ảnh hero `assets-gen/hero-keyart.png` để cảm nhận tông).
- Bản ngang: cột chữ trái ~45% (logo trên cùng → nhãn → tiêu đề rất lớn → dải 4 → 10 → nút), ảnh tập thể bên phải ~55%
  khung bo góc lớn (hoặc vòm) có viền trắng + bóng mềm; có thể chèn 1–2 vật trang trí tách nền sẵn có
  (`assets-gen/cut-herbs.png`, `cut-banana-leaf.png`) ở mép, nhỏ, không che người.
- Tiêu đề phải đọc rõ khi thu nhỏ còn 400 px ngang (feed điện thoại): cao chữ hoa ≥ 56 px ở bản 1200×630.
- Bản vuông: ảnh tập thể lớn phía trên (~55%), logo + tiêu đề + 4 → 10 + nút phía dưới; không để khoảng trống chết.
- Tránh: nền tối nặng nề, quá nhiều chữ, chữ dính nhau, dấu tiếng Việt chạm dòng trên/dưới (đặt dòng theo
  `font.getbbox()` thật, khoảng cách dòng ≥ 18 px, kiểm tra va chạm bbox như bản v3).

## Kiểm tra trước khi báo
Mở xem cả 2 ảnh (và bản thu nhỏ 400 px ngang): đủ 6 người, mặt không bị che/cắt, 2 logo đúng, dấu đúng tuyệt đối
(Ọ, Ư, Ớ, Ể…), không chồng chữ. Báo ngắn: kích thước, dung lượng, bố cục.
