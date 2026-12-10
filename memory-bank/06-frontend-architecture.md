# 06 — Kiến trúc giao diện

Tệp: `site/index.html`, `site/assets/css/main.css`, `site/assets/js/main.js`.

## Thuộc tính data-* (JS bám vào, đổi tên phải sửa cả JS)
| Thuộc tính | Tác dụng |
|---|---|
| `data-reveal` | Hiện dần khi cuộn tới (ẩn sẵn bằng `.js [data-reveal]`) |
| `data-split` / `data-split-lines` | SplitText tách từ/dòng rồi trượt lên |
| `data-hero-in`, `data-hero-title`, `data-hero-art` | Timeline mở đầu (sau màn chờ) |
| `data-float="n"` | Lớp cutout trôi (parallax cuộn + chuột) |
| `data-count`, `data-count-from`, `data-format="vi"`, `data-pad` | Đếm số |
| `data-expand` | Ảnh mở rộng từ khung bo góc ra toàn màn |
| `data-autoplay` + `data-src-desktop/mobile` + `data-poster-*` | Video tự phát khi thấy 45%, tự chọn bản ngang/dọc |
| `data-film`, `data-film-play` | Phim chính, phát khi bấm |
| `data-journey`, `data-features`/`data-feature`/`data-feature-img`, `data-eco`, `data-receipt`, `data-clock`, `data-timeline`, `data-strip` | Các khối tương tác từng chương |
| `data-share="facebook|copy|native"` | Nút chia sẻ (thanh trên, khối cuối, thanh dưới mobile) |
| `data-chapter` + `data-nav` | Đánh dấu chương đang đọc trên thanh trên |

## Desktop vs điện thoại (≤ 760px)
- Desktop: hero 2 cột; tính năng dạng ảnh dính + chữ cuộn; dải ảnh được ghim và trượt ngang; hoá đơn dính bên phải.
- Điện thoại: bố cục riêng — hero ảnh vòm trên/chữ dưới; video bản đồ bản DỌC 1080×1920; tính năng mỗi mục kèm ảnh riêng
  (`.feature__mimg`); sơ đồ hệ sinh thái thành lưới thẻ; dải ảnh vuốt ngang (scroll-snap); thanh dưới nổi có tiến độ đọc + nút Chia sẻ.
- `prefers-reduced-motion`: tắt hiệu ứng, hiện toàn bộ nội dung.
- Không JS/GSAP: `showAll()` bỏ class `.js` để nội dung vẫn hiện.

## Ảnh
`site/assets/img/photos/pNN-{900,1600[,2400]}.webp` (ảnh thật), `img/web/*` (ảnh 2 website), `img/gen/*` (ảnh Codex).
Logo: `site/assets/brand/` (om-logo-green/white.svg = logo OM đã vector hoá; misa-cukcuk(.white).svg, cukcuk-icon.svg).
