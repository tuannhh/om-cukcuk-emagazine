#!/usr/bin/env python3
"""Đóng gói e-magazine để DevOps đăng lên một thư mục con của cukcuk.vn.

Cách dùng:
    python3 scripts/package_cukcuk.py --url https://www.cukcuk.vn/e-magazine/om-nuong/

Việc làm:
  1. Chép site/ sang dist/<tên-thư-mục>/ (tên thư mục = đoạn cuối của URL).
  2. Đổi mọi URL tuyệt đối của bản Netlify (canonical, og:url, og:image, twitter:image) sang URL mới.
  3. Bỏ các tệp trong assets/ mà trang không dùng tới (ảnh gốc, bản thừa) để gói nhẹ hơn.
  4. Kiểm tra không còn chữ "netlify" và mọi tệp được tham chiếu đều có mặt.
  5. Nén thành dist/<tên-thư-mục>.zip + ghi danh sách SHA-256 (CHECKSUMS.txt).
Chạy `npm run prepare-site` trước (lệnh `npm run package:cukcuk` đã gộp sẵn).
"""
import argparse
import hashlib
import re
import shutil
import sys
import zipfile
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
NETLIFY_BASE = "https://om-nuong-misa-cukcuk.netlify.app/"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True, help="URL công khai của bài, có dấu / ở cuối")
    a = ap.parse_args()
    url = a.url.strip()
    u = urlparse(url)
    if u.scheme != "https" or not u.netloc:
        sys.exit("URL phải là https://…")
    if not url.endswith("/"):
        url += "/"
    folder = [p for p in u.path.split("/") if p][-1] if u.path.strip("/") else "emagazine"

    out_root = ROOT / "dist"
    out = out_root / folder
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(SITE, out, ignore=shutil.ignore_patterns(".DS_Store"))

    # 1) đổi URL tuyệt đối
    idx = out / "index.html"
    html = idx.read_text(encoding="utf-8")
    n = html.count(NETLIFY_BASE)
    html = html.replace(NETLIFY_BASE, url)
    idx.write_text(html, encoding="utf-8")

    # 2) gom mọi đường dẫn assets/ được tham chiếu trong html, css, js
    texts = html
    for f in list((out / "assets").rglob("*.css")) + list((out / "assets/js").glob("*.js")):
        texts += f.read_text(encoding="utf-8", errors="ignore")
    refs = set(re.findall(r"assets/[A-Za-z0-9_./-]+\.[a-z0-9]+", texts))
    # css viết đường dẫn tương đối ../fonts/x.woff2, ../img/…
    refs |= {"assets/" + m for m in re.findall(r"\.\./((?:fonts|img|brand|video|og)/[A-Za-z0-9_./-]+\.[a-z0-9]+)", texts)}

    missing = [r for r in sorted(refs) if not (out / r).exists()]
    removed, kept_bytes, removed_bytes = [], 0, 0
    for f in sorted((out / "assets").rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(out).as_posix()
        keep = rel in refs or rel.startswith("assets/js/vendor/") or rel.startswith("assets/css/") or rel == "assets/js/main.js"
        if keep:
            kept_bytes += f.stat().st_size
        else:
            removed_bytes += f.stat().st_size
            removed.append(rel)
            f.unlink()
    for d in sorted((out / "assets").rglob("*"), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()

    leftovers = [str(f.relative_to(out)) for f in out.rglob("*") if f.is_file() and f.suffix in {".html", ".css", ".js"}
                 and "netlify" in f.read_text(encoding="utf-8", errors="ignore").lower()]

    # 3) checksum + zip
    lines = []
    for f in sorted(out.rglob("*")):
        if f.is_file():
            lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(out).as_posix()}")
    (out_root / f"{folder}-CHECKSUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    zpath = out_root / f"{folder}.zip"
    if zpath.exists():
        zpath.unlink()
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out.rglob("*")):
            if f.is_file():
                z.write(f, Path(folder) / f.relative_to(out))

    print(f"URL mới           : {url}  (đã thay {n} chỗ)")
    print(f"Thư mục           : {out.relative_to(ROOT)}  ({len(lines)} tệp, {kept_bytes/1e6:.1f} MB)")
    print(f"Bỏ tệp không dùng : {len(removed)} tệp, {removed_bytes/1e6:.1f} MB")
    print(f"Gói zip           : {zpath.relative_to(ROOT)}  ({zpath.stat().st_size/1e6:.1f} MB)")
    if missing:
        print("THIẾU TỆP được tham chiếu:", *missing, sep="\n  ")
    if leftovers:
        print("CÒN chữ netlify trong:", *leftovers, sep="\n  ")
    return 1 if (missing or leftovers) else 0


if __name__ == "__main__":
    sys.exit(main())
