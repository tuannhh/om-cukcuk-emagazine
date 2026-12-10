"""Render the corrected social thumbnails from the approved source assets.

Writes only assets-gen/og-thumbnail*.jpg and assets-gen/manifest.json.
Run from the repository root: python3 assets-gen/rebuild_thumbnail_v2.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets-gen"
PHOTO = ROOT / "source/photos/p26.jpg"
BACKGROUND = OUT / "hero-keyart.png"
OM_LOGO = ROOT / "source/ref/om-logo.png"
MISA_LOGO = ROOT / "source/ref/Group-2087330203.svg.png"
PHUDU = ROOT / "source/fonts/Phudu[wght].ttf"
BE_BOLD = ROOT / "source/fonts/BeVietnamPro-Bold.ttf"
BE_SEMIBOLD = ROOT / "source/fonts/BeVietnamPro-SemiBold.ttf"

CREAM = (255, 248, 232, 255)
AMBER = (242, 169, 59, 255)
BLUE = (111, 168, 255, 255)
DEEP_GREEN = (2, 50, 39, 255)


def phudu(size: int, weight: int = 800) -> ImageFont.FreeTypeFont:
    """Load Phudu at its actual variable-font weight, not the thin default."""
    font = ImageFont.truetype(str(PHUDU), size)
    font.set_variation_by_axes([weight])
    return font


def be(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def alpha_crop(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    box = im.getbbox()
    return im.crop(box) if box else im


def clean_misa_logo() -> Image.Image:
    """Remove the supplied image's white square so the chip has one clean surface."""
    im = Image.open(MISA_LOGO).convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if r > 244 and g > 244 and b > 244:
                px[x, y] = (r, g, b, 0)
    return alpha_crop(im)


def cover(im: Image.Image, size: tuple[int, int], focal_x: float = 0.5, focal_y: float = 0.5) -> Image.Image:
    """Crop to cover while allowing the team photo to retain the rightmost person."""
    target_w, target_h = size
    source_w, source_h = im.size
    target_ratio = target_w / target_h
    source_ratio = source_w / source_h
    if source_ratio > target_ratio:
        crop_w = round(source_h * target_ratio)
        left = round((source_w - crop_w) * focal_x)
        box = (left, 0, left + crop_w, source_h)
    else:
        crop_h = round(source_w / target_ratio)
        top = round((source_h - crop_h) * focal_y)
        box = (0, top, source_w, top + crop_h)
    return im.crop(box).resize(size, Image.Resampling.LANCZOS)


def background(size: tuple[int, int]) -> Image.Image:
    base = cover(Image.open(BACKGROUND).convert("RGB"), size).convert("RGBA")
    wash = Image.new("RGBA", size, DEEP_GREEN)
    wash.putalpha(195)
    base.alpha_composite(wash)
    # A subtle blue glow keeps the CukCuk visual language alive without competing with the copy.
    glow = Image.new("RGBA", size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((int(size[0] * .48), int(size[1] * .32), int(size[0] * 1.12), int(size[1] * 1.20)), fill=(37, 124, 233, 48))
    glow = glow.filter(ImageFilter.GaussianBlur(max(size) // 15))
    return Image.alpha_composite(base, glow)


def paste_team_photo(canvas: Image.Image, xy: tuple[int, int], size: tuple[int, int], radius: int, focal_x: float) -> None:
    photo = ImageOps.exif_transpose(Image.open(PHOTO)).convert("RGB")
    photo = ImageEnhance.Color(photo).enhance(1.045)
    photo = ImageEnhance.Brightness(photo).enhance(1.025)
    tile = cover(photo, size, focal_x=focal_x, focal_y=0.40).convert("RGBA")
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius, fill=255)
    tile.putalpha(mask)
    shadow = Image.new("RGBA", (size[0] + 32, size[1] + 36), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((16, 12, size[0] + 15, size[1] + 11), radius + 2, fill=(0, 0, 0, 122))
    shadow = shadow.filter(ImageFilter.GaussianBlur(11))
    canvas.alpha_composite(shadow, (xy[0] - 16, xy[1] - 6))
    border = Image.new("RGBA", (size[0] + 8, size[1] + 8), (0, 0, 0, 0))
    ImageDraw.Draw(border).rounded_rectangle((0, 0, size[0] + 7, size[1] + 7), radius + 4, fill=(255, 255, 255, 238))
    canvas.alpha_composite(border, (xy[0] - 4, xy[1] - 4))
    canvas.alpha_composite(tile, xy)


TextBox = tuple[int, int, int, int]


def glyph_box(x: float, y: float, text: str, font: ImageFont.FreeTypeFont) -> TextBox:
    """Return the real painted bounds from FreeType, including Vietnamese accents."""
    left, top, right, bottom = font.getbbox(text)
    return (round(x + left), round(y + top), round(x + right), round(y + bottom))


def draw_text_at_top(draw: ImageDraw.ImageDraw, x: int, top: int, text: str, font: ImageFont.FreeTypeFont, fill: tuple[int, int, int, int] | str) -> TextBox:
    """Place text by its *visible* top edge rather than PIL's font origin."""
    box = font.getbbox(text)
    y = top - box[1]
    draw.text((x, y), text, font=font, fill=fill)
    return glyph_box(x, y, text, font)


def pill(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], fill: tuple[int, int, int, int], text: str, font: ImageFont.FreeTypeFont) -> TextBox:
    draw.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill)
    left, top, right, bottom = box
    text_box = draw.textbbox((0, 0), text, font=font)
    x = left + (right - left - (text_box[2] - text_box[0])) / 2
    y = top + (bottom - top - (text_box[3] - text_box[1])) / 2 - text_box[1]
    draw.text((x, y), text, font=font, fill="white")
    return glyph_box(x, y, text, font)


def cta(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], font: ImageFont.FreeTypeFont) -> TextBox:
    """A text-safe CTA: draw the arrow as a shape, so no glyph fallback can drop it."""
    left, top, right, bottom = box
    draw.rounded_rectangle(box, radius=(bottom - top) // 2, fill=AMBER)
    label = "Đọc câu chuyện"
    label_box = draw.textbbox((0, 0), label, font=font)
    label_width = label_box[2] - label_box[0]
    total_width = label_width + 27
    text_x = left + (right - left - total_width) / 2
    text_y = top + (bottom - top - (label_box[3] - label_box[1])) / 2 - label_box[1]
    draw.text((text_x, text_y), label, font=font, fill="white")
    mid_y = (top + bottom) // 2
    arrow_x = int(text_x + label_width + 10)
    draw.line((arrow_x, mid_y, arrow_x + 14, mid_y), fill="white", width=max(2, font.size // 10))
    draw.polygon([(arrow_x + 14, mid_y), (arrow_x + 8, mid_y - 6), (arrow_x + 8, mid_y + 6)], fill="white")
    return glyph_box(text_x, text_y, label, font)


def draw_brand_chip(canvas: Image.Image, xy: tuple[int, int], height: int) -> TextBox:
    om = alpha_crop(Image.open(OM_LOGO))
    misa = clean_misa_logo()
    om.thumbnail((int(height * 2.9), height - 18), Image.Resampling.LANCZOS)
    misa.thumbnail((int(height * 4.2), height - 20), Image.Resampling.LANCZOS)
    width = om.width + misa.width + 74
    x, y = xy
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((x, y, x + width, y + height), radius=height // 2, fill=CREAM)
    canvas.alpha_composite(om, (x + 18, y + (height - om.height) // 2))
    cross_font = be(BE_SEMIBOLD, max(18, height // 2))
    cross_xy = (x + 30 + om.width, y + (height - cross_font.size) // 2 - 2)
    d.text(cross_xy, "×", font=cross_font, fill=(17, 93, 72, 255))
    canvas.alpha_composite(misa, (x + 55 + om.width, y + (height - misa.height) // 2))
    return glyph_box(*cross_xy, "×", cross_font)


def text_width(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> int:
    b = draw.textbbox((0, 0), text, font=font)
    return b[2] - b[0]


def fit_phudu(draw: ImageDraw.ImageDraw, text: str, max_width: int, start: int, minimum: int) -> ImageFont.FreeTypeFont:
    for size in range(start, minimum - 1, -1):
        font = phudu(size)
        if text_width(draw, text, font) <= max_width:
            return font
    return phudu(minimum)


def assert_no_text_collisions(boxes: list[tuple[str, TextBox]]) -> None:
    """Fail render if any two painted text bboxes intersect."""
    for index, (name, (left, top, right, bottom)) in enumerate(boxes):
        for other_name, (other_left, other_top, other_right, other_bottom) in boxes[index + 1:]:
            overlap = left < other_right and right > other_left and top < other_bottom and bottom > other_top
            assert not overlap, f"Text collision: {name} {left, top, right, bottom} vs {other_name} {other_left, other_top, other_right, other_bottom}"


def assert_line_gaps(lines: list[tuple[str, TextBox]], minimum: int) -> None:
    for (upper_name, (_, _, _, upper_bottom)), (lower_name, (_, lower_top, _, _)) in zip(lines, lines[1:]):
        gap = lower_top - upper_bottom
        assert gap >= minimum, f"Line gap {upper_name} → {lower_name} is {gap}px; expected ≥ {minimum}px"


def render_wide() -> Image.Image:
    c = background((1200, 630))
    d = ImageDraw.Draw(c)
    boxes: list[tuple[str, TextBox]] = []
    boxes.append(("badge", pill(d, (54, 42, 253, 78), (24, 119, 241, 255), "CASE STUDY • F&B", be(BE_BOLD, 17))))
    top = draw_text_at_top(d, 54, 106, "TỪ", phudu(64), CREAM)
    # These visual tops are calculated from the actual previous glyph bbox, not font size.
    number = fit_phudu(d, "4 → 10", 555, 180, 150)
    amount = draw_text_at_top(d, 54, top[3] + 22, "4 → 10", number, AMBER)
    branch = fit_phudu(d, "CHI NHÁNH", 555, 86, 76)
    branch_box = draw_text_at_top(d, 54, amount[3] + 22, "CHI NHÁNH", branch, CREAM)
    sub = be(BE_BOLD, 29)
    sub_top = branch_box[3] + 22
    first = "Vì sao OM Nướng chọn "
    first_box = draw_text_at_top(d, 54, sub_top, first, sub, "white")
    second_box = draw_text_at_top(d, first_box[2], sub_top, "MISA CukCuk?", sub, BLUE)
    sub_box = (first_box[0], first_box[1], second_box[2], max(first_box[3], second_box[3]))
    cta_box = cta(d, (54, 496, 292, 542), be(BE_BOLD, 18))
    chip_box = draw_brand_chip(c, (54, 558), 48)
    boxes.extend([
        ("title-from", top), ("title-number", amount), ("title-branch", branch_box),
        ("subtitle-left", first_box), ("subtitle-right", second_box), ("cta", cta_box), ("brand-cross", chip_box),
    ])
    assert_line_gaps([("TỪ", top), ("4 → 10", amount), ("CHI NHÁNH", branch_box), ("subtitle", sub_box)], 22)
    assert_no_text_collisions(boxes)
    # Crop from the left so the full OM sign and all five people remain in view.
    paste_team_photo(c, (659, 104), (489, 326), 30, focal_x=0.0)
    return c.convert("RGB")


def render_square() -> Image.Image:
    c = background((1080, 1080))
    d = ImageDraw.Draw(c)
    boxes: list[tuple[str, TextBox]] = []
    boxes.append(("badge", pill(d, (70, 48, 286, 88), (24, 119, 241, 255), "CASE STUDY • F&B", be(BE_BOLD, 18))))
    top = draw_text_at_top(d, 70, 120, "TỪ", phudu(72), CREAM)
    number = fit_phudu(d, "4 → 10", 920, 170, 150)
    amount = draw_text_at_top(d, 70, top[3] + 28, "4 → 10", number, AMBER)
    branch = fit_phudu(d, "CHI NHÁNH", 920, 90, 76)
    branch_box = draw_text_at_top(d, 70, amount[3] + 28, "CHI NHÁNH", branch, CREAM)
    sub = be(BE_BOLD, 28)
    sub_top = branch_box[3] + 28
    first = "Vì sao OM Nướng chọn "
    first_box = draw_text_at_top(d, 70, sub_top, first, sub, "white")
    second_box = draw_text_at_top(d, first_box[2], sub_top, "MISA CukCuk?", sub, BLUE)
    sub_box = (first_box[0], first_box[1], second_box[2], max(first_box[3], second_box[3]))
    # The photo starts after the subtitle's true glyph bounds; its crop still shows all five people and OM lights.
    paste_team_photo(c, (70, 548), (940, 355), 32, focal_x=0.0)
    chip_box = draw_brand_chip(c, (70, 933), 58)
    cta_box = cta(d, (655, 938, 1010, 994), be(BE_BOLD, 21))
    boxes.extend([
        ("title-from", top), ("title-number", amount), ("title-branch", branch_box),
        ("subtitle-left", first_box), ("subtitle-right", second_box), ("cta", cta_box), ("brand-cross", chip_box),
    ])
    assert_line_gaps([("TỪ", top), ("4 → 10", amount), ("CHI NHÁNH", branch_box), ("subtitle", sub_box)], 28)
    assert_no_text_collisions(boxes)
    return c.convert("RGB")


def update_manifest() -> None:
    path = OUT / "manifest.json"
    manifest = json.loads(path.read_text())
    detail = (
        "PIL composite v2: hero key visual + full five-person source/photos/p26.jpg crop, "
        "Phudu variable font explicitly set to weight 800, cleaned transparent MISA logo, "
        "and supplied Vietnamese copy with CTA. v2.1 places every text line from its true "
        "font.getbbox() bounds, enforces 22px/28px line gaps, and asserts no text-bbox collisions before save."
    )
    for item in manifest["files"]:
        if item["file"] in {"assets-gen/og-thumbnail.jpg", "assets-gen/og-thumbnail-square.jpg"}:
            item["processing"] = detail
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


def main() -> None:
    wide = render_wide()
    square = render_square()
    wide.save(OUT / "og-thumbnail.jpg", quality=82, optimize=True, progressive=True, subsampling=2)
    square.save(OUT / "og-thumbnail-square.jpg", quality=84, optimize=True, progressive=True, subsampling=2)
    update_manifest()
    for name in ("og-thumbnail.jpg", "og-thumbnail-square.jpg"):
        path = OUT / name
        print(f"{path.relative_to(ROOT)}: {Image.open(path).size}, {path.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
