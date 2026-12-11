# Bàn giao DevOps: đăng e-magazine "OM Nướng × MISA CukCuk" lên cukcuk.vn

Bản xem trước hiện tại: https://om-nuong-misa-cukcuk.netlify.app (chỉ để duyệt nội dung, không phải bản chính thức).

## 1. Trang này là gì

- **Một trang tĩnh thuần**: 1 tệp `index.html` + thư mục `assets/` (CSS, JS, font, ảnh, video).
- Không backend, không cơ sở dữ liệu, không cần build hay Node.js trên máy chủ. Chỉ cần máy chủ web trả tệp.
- Mọi thư viện (GSAP, Lenis) và font đều **đóng sẵn trong gói**, không gọi CDN hay Google Fonts bên ngoài.
- Mọi đường dẫn bên trong là **tương đối** (`assets/...`), nên đặt ở thư mục con nào cũng chạy.
- Dung lượng: 68 tệp, khoảng 14,5 MB (2 video MP4 khoảng 9 MB, ảnh WebP, font WOFF2).

## 2. Hạ tầng cukcuk.vn hiện tại (quan sát từ bên ngoài, ngày 11/12/2026)

- `cukcuk.vn` chuyển hướng 301 sang `https://www.cukcuk.vn/`.
- Trang chạy **WordPress**, đứng sau **Cloudflare** (có bật APO cho WordPress).
- Đã có thư mục tĩnh ngoài WordPress ở gốc tên miền: `/cukcuk/images/…` và `/cukcuk/js/…`.
- Các câu chuyện khách hàng hiện là bài viết WordPress dạng `/<id>/<slug>/`, được liệt kê ở `/cau-chuyen-khach-hang/`.

## 3. Phương án đề xuất

**A. Thư mục tĩnh trên máy chủ gốc (khuyến nghị)**
- URL ví dụ: `https://www.cukcuk.vn/e-magazine/om-nuong/` (tên thư mục do bên cukcuk chốt).
- Giải nén gói vào đúng thư mục đó trên máy chủ gốc, cùng cách với thư mục `/cukcuk/` đang có.
- Cấu hình chuẩn của WordPress (`try_files $uri $uri/ /index.php` hoặc `.htaccess` mặc định) luôn trả tệp thật trước. WordPress sẽ không chặn đường dẫn này.

**B. Tên miền phụ**
- Ví dụ `emagazine.cukcuk.vn`, trỏ về bất kỳ máy chủ hoặc kho lưu trữ tĩnh nào.
- Dùng khi không tiện đặt tệp lên máy chủ WordPress.

**Không nên** dán mã vào trình soạn thảo bài viết hoặc trang WordPress. Theme và plugin sẽ chèn CSS/JS riêng, làm vỡ bố cục toàn màn hình và hiệu ứng cuộn.

Sau khi trang chạy, có thể tạo một bài trong `/cau-chuyen-khach-hang/` (ảnh bìa + tóm tắt) có liên kết sang URL e-magazine.

## 4. Gói bàn giao

- `dist/om-nuong.zip`: giải nén ra thư mục `om-nuong/` (`index.html` + `assets/`).
- `dist/om-nuong-CHECKSUMS.txt`: mã SHA-256 của từng tệp, để đối chiếu sau khi chép lên máy chủ.

Gói hiện dựng sẵn cho URL `https://www.cukcuk.vn/e-magazine/om-nuong/`. **Nếu chốt URL khác**, báo lại để dựng lại gói. Bên phát triển chạy lệnh:

```bash
CUKCUK_URL=https://www.cukcuk.vn/<thu-muc>/<ten>/ npm run package:cukcuk
```

URL chỉ xuất hiện ở 5 thẻ `<head>`: `canonical`, `og:url`, `og:image`, `og:image:secure_url`, `twitter:image`. Facebook và Zalo dùng các thẻ này để lấy tiêu đề và ảnh xem trước. Nút "Chia sẻ" trong trang cũng chia sẻ đúng URL `canonical`.

## 5. Yêu cầu với máy chủ web

| Hạng mục | Yêu cầu | Lý do |
|---|---|---|
| Dấu `/` cuối URL | `/e-magazine/om-nuong` phải chuyển hướng 301 sang `/e-magazine/om-nuong/` | Đường dẫn `assets/…` là tương đối; thiếu `/` thì ảnh, CSS, JS sẽ lỗi 404 |
| MIME type | `.webp` → `image/webp`, `.woff2` → `font/woff2`, `.mp4` → `video/mp4`, `.svg` → `image/svg+xml` | IIS đời cũ chưa có sẵn `webp` và `woff2` |
| Range request | Trả `Accept-Ranges: bytes` / `206 Partial Content` cho `.mp4` | Safari trên iPhone không phát video nếu thiếu |
| Nén | gzip hoặc brotli cho `html`, `css`, `js`, `svg` | Tải nhanh hơn |
| Cache `index.html` | `Cache-Control: public, max-age=0, must-revalidate` | Cập nhật bài thì người đọc thấy ngay |
| Cache `assets/*` | `Cache-Control: public, max-age=604800` hoặc lâu hơn | Mỗi tệp có `?v=<mã băm>`; đổi nội dung thì mã đổi, nên cache lâu vẫn an toàn |

Header bảo mật đang dùng trên bản Netlify (tuỳ chọn, nên giữ):

```
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

Trang có 1 đoạn script nội tuyến nhỏ trong `<head>`. Nếu bên cukcuk áp Content-Security-Policy cho đường dẫn này, CSP phải cho phép `'unsafe-inline'` với `script-src` và `style-src`. Nếu chèn thêm GTM/Clarity thì thêm tên miền của chúng vào CSP.

### Ví dụ nginx

```nginx
location = /e-magazine/om-nuong { return 301 /e-magazine/om-nuong/; }
location ^~ /e-magazine/om-nuong/ {
    try_files $uri $uri/index.html =404;   # không rơi về WordPress
    location ~* \.html$ { add_header Cache-Control "public, max-age=0, must-revalidate"; }
    location ^~ /e-magazine/om-nuong/assets/ { add_header Cache-Control "public, max-age=604800"; }
}
# MIME: kiểm tra /etc/nginx/mime.types đã có webp, woff2, mp4, svg (nginx ≥ 1.21 có sẵn).
# Đừng đặt khối `types {}` trong location: nó THAY toàn bộ bảng MIME, làm .html/.css/.js sai kiểu.
```

### Ví dụ IIS (`web.config` đặt trong thư mục `om-nuong/`)

```xml
<configuration>
  <system.webServer>
    <staticContent>
      <remove fileExtension=".webp" /><mimeMap fileExtension=".webp" mimeType="image/webp" />
      <remove fileExtension=".woff2" /><mimeMap fileExtension=".woff2" mimeType="font/woff2" />
      <remove fileExtension=".mp4" /><mimeMap fileExtension=".mp4" mimeType="video/mp4" />
    </staticContent>
    <defaultDocument><files><clear /><add value="index.html" /></files></defaultDocument>
  </system.webServer>
</configuration>
```

## 6. Cloudflare

- **Tắt Rocket Loader** cho đường dẫn này (Configuration Rule). Rocket Loader viết lại thứ tự `<script defer>`, làm hiệu ứng không chạy.
- APO cho WordPress không ảnh hưởng thư mục tĩnh. Cloudflare mặc định không cache HTML tĩnh; nếu có rule cache HTML thì **Purge** URL sau mỗi lần cập nhật.
- Sau mỗi lần cập nhật: Purge `https://www.cukcuk.vn/e-magazine/om-nuong/` (tệp trong `assets/` tự đổi mã `?v=` nên không cần purge).

## 7. Đo lường (tuỳ chọn, hỏi Marketing)

Trang hiện **không** gắn mã theo dõi nào. Nếu cần đo như các trang khác của cukcuk.vn, chèn đoạn GTM của site (thẻ `<script>` trong `<head>` và `<noscript>` ngay sau `<body>`) vào `index.html`. Chỉ cần sửa thủ công đúng 2 chỗ này.

## 8. Kiểm tra sau khi đăng

1. Mở URL trên máy tính và điện thoại. Trang chạy hết hiệu ứng và không bị trắng phần nào.
2. DevTools → Network: không có tệp 404. Thử cả URL **không** có `/` cuối, phải tự chuyển sang URL có `/`.
3. Trên iPhone (Safari): video bản đồ tăng trưởng tự chạy lặp; video "Thước phim" bấm phát được.
4. Mở `https://developers.facebook.com/tools/debug/`, dán URL, bấm **Scrape Again**. Phải hiện ảnh xem trước (ảnh tập thể OM × MISA) và tiêu đề "Từ 4 lên 10 chi nhánh: Vì sao OM Nướng chọn MISA CukCuk?".
5. Bấm nút "Chia sẻ" trong trang. Hộp chia sẻ Facebook phải mang đúng URL trên cukcuk.vn.
6. Đối chiếu mã băm với `om-nuong-CHECKSUMS.txt` (tuỳ chọn): `shasum -a 256 -c` (macOS/Linux) hoặc `Get-FileHash` (Windows).

## 9. Cập nhật nội dung về sau

Bên phát triển sửa trên nhánh `main` (bản xem trước Netlify). Khi duyệt xong thì gộp sang nhánh `deploy/cukcuk` và chạy `npm run package:cukcuk`, rồi gửi lại zip mới. DevOps **thay toàn bộ** thư mục `om-nuong/` (xoá cũ, chép mới) và Purge Cloudflare.
