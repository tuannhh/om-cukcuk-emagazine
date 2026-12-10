"""Gắn ?v=<hash nội dung> vào đường dẫn CSS/JS/ảnh/video trong site/index.html.

Netlify cache /assets/* 7 ngày → nếu giữ nguyên tên tệp, trình duyệt người xem dùng bản cũ.
Mã phiên bản đổi theo nội dung tệp nên mỗi lần deploy, tệp nào thay đổi sẽ được tải lại.
Không gắn cho font (.woff2) để preload và @font-face trong CSS trùng URL. Chạy lại an toàn.
"""
import hashlib, re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
EXT = r"(?:css|js|mp4|jpe?g|png|webp|svg)"
PAT = re.compile(r'((?:src|href|poster|data-[\w-]+)=")(assets/[^"?#]+\.' + EXT + r')(?:\?v=[0-9a-f]+)?(")')


def stamp(m):
    f = SITE / m.group(2)
    if not f.exists():
        return m.group(0)
    h = hashlib.md5(f.read_bytes()).hexdigest()[:8]
    return f"{m.group(1)}{m.group(2)}?v={h}{m.group(3)}"


def main():
    p = SITE / "index.html"
    s = p.read_text()
    new, n = PAT.subn(stamp, s)
    p.write_text(new)
    print("stamped:", n)


if __name__ == "__main__":
    main()
