# 11 — Quy tắc bắt buộc khi sửa

1. **Nội dung:** chỉ dùng thông tin có trong `source/case-study.txt` hoặc trang công khai của 2 thương hiệu; không bịa số liệu, năm, lời trích.
2. **Màu & font:** dùng biến CSS trong `:root`; tông OM là chính, xanh CukCuk là điểm nhấn; nền luôn sáng.
3. **Mỗi thay đổi giao diện phải kiểm cả desktop (≥1280) và điện thoại (375)** — điện thoại có bố cục riêng, không chỉ co nhỏ.
4. **Không chỉnh ảnh người thật bằng AI.** Ảnh AI mới phải ghi chú "minh hoạ" khi có thể gây hiểu nhầm là ảnh thật.
5. **Ảnh mới** → đặt nguồn vào `source/` hoặc `assets-gen/`, chạy `npm run images`, không bỏ ảnh gốc nặng vào `site/`.
6. **Video** → sửa trong `motion/src`, render + nén lại (xem 07).
7. **Đổi URL site** → sửa canonical/og:*/twitter:image trong `<head>`; sau deploy dùng Facebook Sharing Debugger để làm mới thumbnail.
8. Giữ tương thích không-JS: phần tử ẩn sẵn chỉ ẩn dưới class `.js`.
9. Sau mỗi thay đổi: cập nhật memory-bank tương ứng + 1 dòng ở `10-development-history.md`.
