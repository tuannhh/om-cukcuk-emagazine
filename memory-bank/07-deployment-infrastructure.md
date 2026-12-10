# 07 — Triển khai & hạ tầng

## Chạy local
```bash
npm install          # gsap, lenis (chỉ để lấy file vendor)
npm run vendor       # chép gsap/lenis vào site/assets/js/vendor
npm run images       # dựng lại WebP + thumbnail từ source/ và assets-gen/
npm run dev          # http://localhost:8140
```
(Trong Claude desktop: cấu hình preview tên `om-emagazine` ở `~/.claude/launch.json`.)

## Dựng lại video Remotion
```bash
cd motion && npm install && node render.mjs            # cả 3 phim
node render.mjs StoryFilm                              # 1 phim
npx remotion studio src/index.ts                       # xem/chỉnh trực quan
```
Sau khi render, NÉN lại (render gốc ~10 MB):
```bash
cd site/assets/video && for f in growth-map growth-map-vertical story-film; do ffmpeg -y -i $f.mp4 -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -movflags +faststart -an $f.tmp.mp4 && mv $f.tmp.mp4 $f.mp4; done
```
Ảnh/phông cho Remotion nằm ở `motion/public/` (photos = bản 1600 của site, fonts TTF, brand SVG).

## Ảnh do Codex tạo
Brief: `briefs/codex-images.md`, `briefs/codex-thumbnail-v2.md`. Kết quả + prompt: `assets-gen/manifest.json`.
Lệnh đã dùng (prompt qua stdin vì `-i` nhận nhiều giá trị):
```bash
echo "Đọc và thực hiện brief briefs/codex-images.md" | codex exec --skip-git-repo-check -s workspace-write -C . -i <ảnh-tham-khảo> -
```

## Deploy Netlify
```bash
npx -y netlify-cli deploy --prod --dir site     # site đã link trong .netlify/ (lần đầu dùng --create-site om-nuong-misa-cukcuk)
```
`netlify.toml`: publish = `site`, header bảo mật + cache `/assets/*` 7 ngày, `index.html` không cache.
Đổi tên miền → phải sửa toàn bộ URL tuyệt đối trong `<head>` (canonical, og:url, og:image, twitter:image).
