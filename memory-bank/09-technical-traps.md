# 09 — Bẫy kỹ thuật đã gặp

## 1. `codex exec -i ảnh "prompt"` báo "No prompt provided via stdin"
**Triệu chứng:** Codex thoát ngay. **Nguyên nhân:** `-i/--image` nhận nhiều giá trị nên nuốt luôn chuỗi prompt.
**Cách tránh:** đưa prompt qua stdin: `echo "..." | codex exec ... -i a.jpg -i b.png -`.

## 2. Phudu biến thiên trong PIL ra chữ mảnh nhất
**Triệu chứng:** thumbnail v1 chữ mảnh. **Nguyên nhân:** `Phudu[wght].ttf` là variable font, PIL mặc định trục weight thấp nhất.
**Cách tránh:** `font.set_variation_by_axes([800])`. Đo vị trí dòng bằng `font.getbbox()` thật (dấu Ừ/Á cao hơn cỡ chữ) để không chồng dòng.

## 3. GSAP `.from(opacity:0)` trên phần tử CSS đang `opacity:0`
**Triệu chứng:** chữ hero không hiện. **Nguyên nhân:** `.from` tween tới giá trị hiện tại (vẫn là 0 do `.js [data-hero-in]`).
**Cách tránh:** dùng `fromTo(... {opacity:0}, {opacity:1})` cho phần tử được ẩn sẵn bằng CSS.

## 4. Tràn ngang trên điện thoại (scrollWidth 383 > 375)
**Nguyên nhân:** hoá đơn xoay `rotate(1.5deg)` + `body{overflow-x:hidden}` không đủ trên iOS.
**Cách tránh:** `html, body, main { overflow-x: clip }` và bỏ xoay hoá đơn ở mobile. Kiểm tra lại bằng `document.documentElement.scrollWidth`.

## 5. Phudu chỉ có chữ HOA
Mọi tiêu đề Phudu hiển thị in hoa (đặc trưng font OM) — đừng "sửa" bằng text-transform; muốn chữ thường dùng Be Vietnam Pro/Playfair.

## 6. Logo OM gốc chỉ 246×96 px
Đã vector hoá bằng vtracer (`hierarchical='cutout'`, chỉ giữ path xanh) → `om-logo.svg` (fill currentColor) và bản green/white.
Trong `<img>` currentColor thành đen → luôn dùng bản `-green`/`-white`.

## 7. Thứ tự flex làm vỡ chữ
`display:flex` trên đoạn có text + `<b>` biến từng mẩu thành cột riêng (khung giải thưởng). Bọc text trong 1 `<span>`.

## 8. Ảnh chụp màn hình của trình duyệt trong app có thể trễ 1 bước
Khi kiểm thử bằng script cuộn + chụp, thêm `wait` 1s trước khi chụp; cuộn bằng `__lenis.scrollTo(y,{immediate:true})`.

## 9. Từ ghép tiếng Việt bị tách dòng ("kiểm / soát", "phần / mềm")
- Trình duyệt ngắt dòng ở mọi dấu cách; tiếng Việt mỗi âm tiết cách nhau nên từ ghép bị tách.
- Cách làm: `python3 scripts/vn_nowrap.py site/index.html` nối âm tiết bằng U+00A0 theo danh sách `WORDS` (chạy lại an toàn). **Sửa nội dung xong phải chạy lại**, thêm từ mới vào `WORDS`.
- Bẫy kèm: GSAP SplitText mặc định `reduceWhiteSpace: true` dùng `/\s+/` → biến U+00A0 thành dấu cách thường. Trong `main.js` mọi SplitText phải có `wordDelimiter: ' ', reduceWhiteSpace: false, prepareText: keepNbsp`.
- Kiểm tra: đoạn JS dò từng chỗ xuống dòng (cặp "cuối dòng / đầu dòng") ở 1440 và 375 px, soát bằng mắt.

## 10. Glyph "Ể" của Phudu
- Dấu hỏi trên chữ Ê hoa của Phudu ở cỡ nhỏ trông gần giống dấu sắc ("ĐỂ" ~ "ĐẾ"). Mã ký tự đúng (U+1EC3) — là thiết kế font, không phải lỗi dữ liệu.
