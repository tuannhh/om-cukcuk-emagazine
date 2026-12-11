"""Tối ưu ảnh cho e-magazine.

Đầu vào:  source/photos (ảnh thật sự kiện), source/web (ảnh 2 website), assets-gen (ảnh Codex tạo).
Đầu ra:   site/assets/img/{photos,web,gen} dạng WebP nhiều cỡ + site/assets/og (thumbnail chia sẻ).
Chạy:     python3 scripts/build_images.py  (chạy lại an toàn, ghi đè đầu ra)
"""
from pathlib import Path
import shutil
from PIL import Image, ImageOps, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site/assets/img"
QUALITY = 80

# Ảnh thật dùng cỡ rất lớn (full-bleed) cần thêm bản 2400px
FULL_BLEED = {"p19", "p24", "p26", "p25", "p28", "p20"}


OG_VERSION = "v4"


def save_webp(im: Image.Image, dst: Path, width: int, quality: int = QUALITY) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = im.copy()
    if im.width > width:
        h = round(im.height * width / im.width)
        im = im.resize((width, h), Image.LANCZOS)
    im.save(dst, "WEBP", quality=quality, method=6)


def warm(im: Image.Image) -> Image.Image:
    """Chỉnh màu rất nhẹ cho ảnh thật cùng tông ấm (không chỉnh người)."""
    im = ImageEnhance.Color(im).enhance(1.06)
    im = ImageEnhance.Contrast(im).enhance(1.03)
    return im


def photos() -> None:
    for src in sorted((ROOT / "source/photos").glob("p*.jpg")):
        im = warm(ImageOps.exif_transpose(Image.open(src)).convert("RGB"))
        for w in (900, 1600) + ((2400,) if src.stem in FULL_BLEED else ()):
            save_webp(im, OUT / f"photos/{src.stem}-{w}.webp", w)
        # ảnh xem trước siêu nhỏ để làm nền mờ khi đang tải
        save_webp(im, OUT / f"photos/{src.stem}-48.webp", 48, 40)


WEB = {
    "Than-bo-uop-sa-min-2048x2048.png.webp": "om-than-bo",
    "HINH-min-2048x2048.png.webp": "om-mon-an",
    "Lau-tom-bau-min.png.webp": "om-lau-tom",
    "DSCF0722-2048x2048.png.webp": "om-goi-la",
    "3.jpg.webp": "om-goc-vuon",
    "25.11-Khong-gian-decor-min-1-1365x2048.png.webp": "om-khong-gian",
    "DSC8514-min.png.webp": "om-cua-so",
    "award-web-con-lon.jpeg.webp": "om-giai-thuong",
    "img-hero.webp": "cukcuk-pos",
    "img-solution-1.webp": "cukcuk-goi-mon",  # cukcuk.vn — "Gọi món nhanh"
    "img-ecosystem.webp": "cukcuk-he-sinh-thai",  # cukcuk.vn — sơ đồ kết nối
    "om-ve-khach-nang-ly.jpg": "om-khach-nang-ly",  # omnuong.vn/ve-om-nuong — ảnh đầu trang
    "om-ve-ban-tiec-dem.jpg": "om-ban-tiec-dem",  # omnuong.vn/ve-om-nuong — mục 04
}


def web() -> None:
    for name, slug in WEB.items():
        src = ROOT / "source/web" / name
        if not src.exists():
            continue
        im = Image.open(src)
        keep_alpha = im.mode in ("RGBA", "LA", "P") and slug in ("cukcuk-pos", "cukcuk-goi-mon", "cukcuk-he-sinh-thai")
        im = im.convert("RGBA" if keep_alpha else "RGB")
        for w in (900, 1600) + ((2400,) if slug == "cukcuk-he-sinh-thai" else ()):
            save_webp(im, OUT / f"web/{slug}-{w}.webp", w, 88 if slug == "cukcuk-he-sinh-thai" else QUALITY)


def generated() -> None:
    gen = ROOT / "assets-gen"
    for src in sorted(gen.glob("*.png")):
        im = Image.open(src)
        if src.stem.startswith("cut-"):
            save_webp(im.convert("RGBA"), OUT / f"gen/{src.stem}.webp", 900, 86)
        else:
            im = im.convert("RGB")
            for w in (900, 1600):
                save_webp(im, OUT / f"gen/{src.stem}-{w}.webp", w)
    og = ROOT / "site/assets/og"
    og.mkdir(parents=True, exist_ok=True)
    # Facebook/Zalo cache ảnh theo URL → mỗi lần làm lại thumbnail thì tăng OG_VERSION và sửa og:image trong index.html
    for old in og.glob("og-*.jpg"):
        old.unlink()
    for name, out in (("og-thumbnail.jpg", f"og-cover-{OG_VERSION}.jpg"), ("og-thumbnail-square.jpg", f"og-cover-{OG_VERSION}-square.jpg")):
        if (gen / name).exists():
            shutil.copy2(gen / name, og / out)


if __name__ == "__main__":
    photos()
    web()
    generated()
    total = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    print(f"Xong. Tổng dung lượng ảnh: {total / 1_048_576:.1f} MB")
