# E-magazine · OM Nướng × MISA CukCuk

Bài e-magazine fullscreen kể câu chuyện OM Nướng (4 → 10 chi nhánh) chọn MISA CukCuk.

- Demo: https://om-nuong-misa-cukcuk.netlify.app
- Chạy local: `npm install && npm run dev` → http://localhost:8140
- Tri thức dự án: xem [`memory-bank/`](memory-bank/README.md) (đọc `11-coding-rules.md` trước khi sửa).

Thư mục: `site/` (trang deploy) · `motion/` (Remotion) · `assets-gen/` (ảnh Codex) · `source/` (tư liệu gốc) · `scripts/` · `briefs/` (brief giao Codex).

## Nhánh `deploy/cukcuk` (đăng lên cukcuk.vn)

- Nhánh này **không** deploy Netlify (`npm run deploy` bị chặn có chủ đích).
- Đóng gói cho DevOps: `CUKCUK_URL=https://www.cukcuk.vn/e-magazine/om-nuong/ npm run package:cukcuk` → `dist/om-nuong.zip` + `dist/om-nuong-CHECKSUMS.txt`.
- Hướng dẫn cho DevOps: [`docs/BAN-GIAO-DEVOPS-CUKCUK.md`](docs/BAN-GIAO-DEVOPS-CUKCUK.md).
