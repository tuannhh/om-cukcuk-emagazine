# 10 — Lịch sử phát triển

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-10 | Khởi tạo dự án, đọc tư liệu docx + 29 ảnh, lấy màu/logo/ảnh từ omnuong.vn & cukcuk.vn | Yêu cầu dựng e-magazine hợp tác OM × CukCuk |
| 2026-12-10 | Codex (skill imagegen) tạo 6 ảnh minh hoạ + 5 cutout + thumbnail v1 | Người phụ trách yêu cầu phối hợp Codex làm ảnh |
| 2026-12-10 | Remotion: GrowthMap (ngang/dọc) + StoryFilm ~30s | Yêu cầu dùng skill chuyển động (remotion/hyperframes) |
| 2026-12-11 | Dựng trang: 5 chương, GSAP/Lenis, bố cục riêng mobile, nút chia sẻ Facebook/copy/native, OG tags | Bản hoàn chỉnh v1 |
| 2026-12-11 | Thumbnail v2 → v3 (Codex): chữ đậm, 4→10 lớn, đủ 5 người, sửa chồng dòng | Bản v1 chữ mảnh, nhiều khoảng trống |
| 2026-12-11 | Sửa: hero-in không hiện, tràn ngang mobile, khung giải thưởng vỡ dòng, timeline mobile, poster phim | Kiểm thử desktop 1440 + mobile 375 |
| 2026-12-11 | Deploy Netlify `om-nuong-misa-cukcuk` | Demo |
| 2026-12-11 | Góp ý vòng 1: bỏ dòng meta hero; tiêu đề hero mỗi ý một dòng (co theo `cqi`); video bản đồ chạy lặp (thêm mờ dần cuối clip, 370 khung) + bỏ nút Xem lại; chống tách từ ghép (`scripts/vn_nowrap.py`); thu khoảng cách giữa các phần; tiêu đề phân cấp phụ (serif nghiêng) / chính (Phudu) + nhấn từ khoá; số chương & kicker đồng nhất | Phản hồi người phụ trách sau bản v1 |
| 2026-12-11 | Góp ý vòng 2: chống cache (stamp ?v=), sửa kim đồng hồ (svgOrigin), font tiêu đề Phudu → Barlow Condensed Caps (web + 3 video), sơ đồ "Không thay thế mọi thứ" lệch khi xoay màn hình (clearProps), ảnh mục B thay bằng ảnh "Gọi món nhanh" của cukcuk.vn | Phản hồi người phụ trách |
| 2026-12-11 | Thumbnail v4 → v4.1 (Codex, PIL): nền kem sáng, logo OM × MISA CukCuk, tiêu đề Barlow Caps, dải 4 → 10, ảnh tập thể p19 (đoàn MISA + OM); tệp web đổi tên `og-cover-v4.jpg` để Facebook lấy ảnh mới | Bản cũ bị chê xấu, font cũ |
| 2026-12-11 | Tạo kho GitHub riêng tư tuannhh/om-cukcuk-emagazine, đẩy nhánh main | Yêu cầu người phụ trách |
| 2026-12-11 | Tiêu đề hero bị cắt "CUKCUK" trên điện thoại: cỡ chữ 16.2cqi → 13.6cqi (mobile), 14.2 → 13.8cqi (desktop); dòng dài nhất "CHỌN MISA CUKCUK" rộng ≈ 6.9em nên cỡ chữ phải ≤ 14.4cqi | Góp ý trên Android |
| 2026-12-11 | Góp ý vòng 3: trích dẫn lớn căn giữa, rộng 1200px, giãn dòng 1.5, bỏ balance; SplitText dòng dùng autoSplit (tách lại khi đổi khổ); giãn dòng tiêu đề (1.2) + chữ nghiêng (1.4); video bản đồ: tiêu đề "Một đầu mối quản lý cho cả chuỗi" một dòng, bản dọc căn giữa | Góp ý người phụ trách |
| 2026-12-11 | Bỏ tên sản phẩm ngoài MISA (KiotViet, Sapo, iPOS, CRM) → "phần mềm bán hàng", "phần mềm chấm công" (ô CRM ghi "Phần mềm quản lý khách hàng"); bỏ thẻ ghi chú KiotViet/Sapo (đoạn đó dùng `.prose-grid--solo`); đầu trang khổ dọc căn giữa chữ theo hình | Góp ý người phụ trách |
| 2026-12-11 | Nhánh `deploy/cukcuk`: gói đăng cukcuk.vn (`npm run package:cukcuk`, scripts/package_cukcuk.py đổi 5 URL tuyệt đối + bỏ 97 tệp thừa), nút chia sẻ luôn dùng canonical, chặn `npm run deploy` trên nhánh; tài liệu docs/BAN-GIAO-DEVOPS-CUKCUK.md | Chuẩn bị đăng cukcuk.vn |
| 2026-12-11 | Bỏ ảnh p28 (mặt tiền đêm); bỏ vị trí cơ sở 11 (OM chưa công bố, chỉ nói "cơ sở thứ 11"); video bản đồ nối cơ sở 11 về CukCuk bằng nét đứt cam; lượt khách cao điểm 2.500+ (trang + phim); màn tải dùng logo MISA CukCuk có chữ | Góp ý người phụ trách |
| 2026-12-12 | Thay ảnh: đầu trang = ảnh khách nâng ly (omnuong.vn/ve-om-nuong, khung ngang, huy hiệu lên góc trên); mục C = sơ đồ kết nối gốc cukcuk.vn (img-ecosystem, hiện TRỌN ở mọi khổ, điện thoại chạm để mở ảnh lớn); mục 04 = ảnh bàn tiệc đêm (omnuong.vn). Ảnh gốc ở source/web/ | Góp ý người phụ trách |
| 2026-12-12 | Mục C: vẽ lại sơ đồ kết nối MISA CukCuk thành SVG nội tuyến có chuyển động (scripts/build_eco_svg.py, chèn giữa <!--eco:d--> / <!--eco:m-->): bố cục vòng cho máy tính, bố cục thẻ dọc cho điện thoại; logo đối tác cắt từ ảnh gốc cukcuk.vn → assets/img/eco/; CukCuk nối tới Cục thuế, Kế toán, CRM, Nhân sự, Kho & Mua hàng, Sản xuất & Dự án; gói dữ liệu chạy bằng SMIL, dựng dần bằng GSAP | Góp ý người phụ trách |
