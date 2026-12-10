# 08 — Bảo mật & quyền riêng tư

- Không đăng nhập, không thu thập dữ liệu, không cookie, không script bên thứ ba (không analytics, không SDK Facebook —
  chia sẻ bằng link `sharer.php` để không nhúng tracking).
- Header (netlify.toml): CSP chỉ cho phép tài nguyên cùng nguồn (`'unsafe-inline'` cho script vì có 1 dòng inline thêm class `.js`
  trong `<head>`), `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy`, `Permissions-Policy`.
- Link ngoài dùng `rel="noopener"`.
- Ảnh người thật: chỉ ảnh sự kiện do người phụ trách cung cấp; không AI-chỉnh khuôn mặt.
- Nếu thêm font/script từ CDN ngoài → phải cập nhật CSP, nếu không trình duyệt sẽ chặn.
