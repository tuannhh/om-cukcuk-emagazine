# Codex — Thumbnail bản 4.1 (sửa từ v4)

Claude đã xem `assets-gen/og-thumbnail.jpg` và `og-thumbnail-square.jpg` bản v4. Hướng sáng + logo + tiêu đề Barlow là ĐÚNG,
giữ nguyên các phần đó. Sửa trong `assets-gen/rebuild_thumbnail_v4.py`, chạy lại, ghi đè 2 ảnh, cập nhật manifest.

## Cần sửa
1. **Bỏ khối tròn cam lớn (góc trái dưới) và khối tròn/khối xanh dương (góc phải)** ở CẢ 2 bản — trông lạc lõng; ở bản vuông khối cam còn
   nằm sau chữ "VÌ SAO"/"CHỌN" làm chữ xanh trên nền cam khó đọc. Thay bằng trang trí rất nhẹ: lá chuối/sả nhỏ nép mép,
   hoặc hoạ tiết chấm mờ màu be #E2D6BD. Nền kem phải sạch.
2. **Dải 4 → 10 phải là điểm nhấn thứ hai, mạnh hơn nhiều**:
   - "4 → 10" Barlow Caps ExtraBold cao chữ ~80–90 px (bản ngang), màu cam #E8662E, mũi tên to tương xứng (không phải mũi tên nhỏ xíu).
   - Bên phải: "CHI NHÁNH" (Barlow Caps, ~40 px, xanh #0B5440) và dưới là "TRONG 2 NĂM" (Barlow Caps Bold ~26 px, màu #6b7a74) — đọc được khi thu 400 px.
   - Khối nền dải: trắng hoặc kem đậm #F8EEDA, bo góc, chiều rộng vừa nội dung (không kéo dài thừa khoảng trống bên phải).
3. **Ảnh tập thể**: crop chặt hơn — bớt mặt bàn phía dưới (chỉ giữ mép bàn một chút), bớt khoảng trống hai bên, để 6 người to hơn
   (mặt cao ≥ 60 px ở bản ngang). Vẫn thấy đèn dây phía trên.
4. Bản ngang: các khối bên trái căn lề trái thẳng hàng, khoảng cách dọc đều; nút "Đọc câu chuyện →" có thể đặt ngang hàng dưới dải 4 → 10.
5. Bản vuông: tiêu đề + dải 4 → 10 + nút căn lề trái thẳng hàng, không phần nào đè lên nền màu khác.

Kiểm tra lại như trước (bbox chữ không va chạm, dấu đúng, mặt không bị che), xem thử bản 400 px rồi báo ngắn.
