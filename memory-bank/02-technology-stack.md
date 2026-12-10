# 02 — Công nghệ & lý do chọn

| Phần | Công nghệ | Lý do |
|---|---|---|
| Trang | HTML + CSS + JS thuần, không bundler | 1 trang tĩnh, dễ deploy, không cần build |
| Chuyển động khi cuộn | GSAP 3.13 (+ ScrollTrigger, SplitText) | Chuẩn e-magazine, các plugin nay miễn phí; sao chép từ npm vào `site/assets/js/vendor` |
| Cuộn mượt | Lenis 1.3 | Cuộn mượt desktop, cảm ứng giữ nguyên native |
| Phim chuyển động | Remotion 4.0.290 (React) trong `motion/` | Render MP4 từ code: bản đồ tăng trưởng 4→10 (ngang + dọc) và phim kể chuyện ~30s từ ảnh thật |
| Ảnh AI | Codex CLI + skill `imagegen` (built-in `image_gen`) | Theo yêu cầu: Codex tạo/xử lý ảnh minh hoạ, cutout nền trong suốt, thumbnail |
| Xử lý ảnh | Python + Pillow (`scripts/build_images.py`) | Xuất WebP nhiều cỡ (900/1600/2400) |
| Vector hoá logo OM | vtracer (Python) | Logo gốc trên web chỉ 246px → vector để nét ở mọi cỡ |
| Font | Tiêu đề: **Barlow Condensed** (Google Fonts, OFL) bản "chỉ in hoa" do `scripts/build_fonts.py` tạo (thay Phudu từ 2026-12-11 vì dấu nhỏ, "ĐỂ"≈"ĐẾ"); thân bài Be Vietnam Pro; trích dẫn Playfair Display Italic | Đều có dấu tiếng Việt; subset woff2 tự host (CSP font-src self) |
| Hosting | Netlify (site tĩnh) | Theo yêu cầu demo |

Bảng màu (CSS `:root` và `motion/src/theme.ts`): paper `#FBF6EC`, cream `#F8EEDA`, beige `#E2D6BD`, green `#11664F`,
deep `#0B5440`, blue `#1877F1`, blue2 `#2662FF`, amber `#F2A93B`, ember `#E8662E`.
- Xanh lá/kem lấy từ CSS của omnuong.vn; xanh dương lấy từ logo SVG của cukcuk.vn.

Sơ đồ:
```
source/ (tư liệu gốc) ─┬─> scripts/build_images.py ─> site/assets/img/**.webp
assets-gen/ (Codex) ───┘                             site/assets/og/*.jpg
motion/ (Remotion) ── node render.mjs ──> site/assets/video/*.mp4 (+ poster)
site/ ── netlify deploy ──> om-nuong-misa-cukcuk.netlify.app
```
