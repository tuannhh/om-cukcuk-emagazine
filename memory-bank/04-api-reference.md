# 04 — Tham chiếu API

Không có API nội bộ. Liên kết ra ngoài duy nhất:

| Mục đích | URL | Ghi chú |
|---|---|---|
| Chia sẻ Facebook | `https://www.facebook.com/sharer/sharer.php?u=<url bài>` | Mở popup (desktop) / tab mới (mobile). `<url>` = `link[rel=canonical]` khi chạy local, ngược lại = `location.origin + pathname` |
| Sao chép liên kết | Clipboard API | Có dự phòng `prompt()` |
| Chia sẻ hệ thống | `navigator.share` | Nút chỉ hiện khi trình duyệt hỗ trợ |
| Link thương hiệu | https://www.cukcuk.vn, https://omnuong.vn | `target=_blank rel=noopener` |

Facebook lấy thumbnail từ thẻ Open Graph trong `<head>` (og:image 1200×630, URL tuyệt đối).
