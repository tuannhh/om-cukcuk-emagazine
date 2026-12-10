"""Build the v4 OM Nướng × MISA CukCuk social thumbnails with PIL only.

The real team photo is only cropped and given a slight warm/bright correction;
no generative editing is used.  Run from the repository root:
    python3 assets-gen/rebuild_thumbnail_v4.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets-gen"
PHOTO = ROOT / "source/photos/p19.jpg"
OM_LOGO = ROOT / "source/ref/om-logo-green.png"
MISA_LOGO = ROOT / "source/ref/misa-cukcuk.png"
BARLOW_XB = ROOT / "motion/public/fonts/BarlowCondensedCaps-ExtraBold.ttf"
BARLOW_B = ROOT / "motion/public/fonts/BarlowCondensedCaps-Bold.ttf"
BE_BOLD = ROOT / "source/fonts/BeVietnamPro-Bold.ttf"
BE_SEMIBOLD = ROOT / "source/fonts/BeVietnamPro-SemiBold.ttf"
BE_MEDIUM = ROOT / "source/fonts/BeVietnamPro-Medium.ttf"
HERBS = OUT / "cut-herbs.png"
LEAF = OUT / "cut-banana-leaf.png"

CREAM = (251, 246, 236, 255)
PAPER = (248, 238, 218, 255)
GREEN = (11, 84, 64, 255)
GREEN_2 = (17, 102, 79, 255)
BLUE = (38, 98, 255, 255)
ORANGE = (232, 102, 46, 255)
INK = (19, 53, 45, 255)
MUTED_GREEN = (107, 122, 116, 255)
BEIGE_DOT = (226, 214, 189, 255)
WHITE = (255, 255, 255, 255)


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def crop_alpha(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    box = im.getbbox()
    return im.crop(box) if box else im


def fit_width(text: str, path: Path, start: int, minimum: int, max_width: int) -> ImageFont.FreeTypeFont:
    for size in range(start, minimum - 1, -1):
        candidate = font(path, size)
        if candidate.getlength(text) <= max_width:
            return candidate
    return font(path, minimum)


def visible_box(x: float, baseline_y: float, text: str, f: ImageFont.FreeTypeFont) -> tuple[int, int, int, int]:
    left, top, right, bottom = f.getbbox(text)
    return (round(x + left), round(baseline_y + top), round(x + right), round(baseline_y + bottom))


def draw_at_visible_top(
    draw: ImageDraw.ImageDraw,
    x: int,
    top: int,
    text: str,
    f: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int] | str,
) -> tuple[int, int, int, int]:
    baseline_y = top - f.getbbox(text)[1]
    draw.text((x, baseline_y), text, font=f, fill=fill)
    return visible_box(x, baseline_y, text, f)


def assert_separate(items: list[tuple[str, tuple[int, int, int, int]]]) -> None:
    for i, (name, a) in enumerate(items):
        for other, b in items[i + 1 :]:
            overlap = a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]
            assert not overlap, f"text collision: {name} {a} with {other} {b}"


def cover_crop(im: Image.Image, box: tuple[int, int, int, int], size: tuple[int, int]) -> Image.Image:
    """Use an explicit source crop, never resize people non-uniformly."""
    crop_w = box[2] - box[0]
    crop_h = box[3] - box[1]
    target_ratio = size[0] / size[1]
    assert abs(crop_w / crop_h - target_ratio) < .002, "photo crop must match its frame aspect ratio"
    return im.crop(box).resize(size, Image.Resampling.LANCZOS)


def team_photo(size: tuple[int, int], source_box: tuple[int, int, int, int]) -> Image.Image:
    photo = ImageOps.exif_transpose(Image.open(PHOTO)).convert("RGB")
    photo = ImageEnhance.Color(photo).enhance(1.035)
    photo = ImageEnhance.Brightness(photo).enhance(1.025)
    photo = ImageEnhance.Contrast(photo).enhance(1.015)
    return cover_crop(photo, source_box, size).convert("RGBA")


def add_photo_card(canvas: Image.Image, xy: tuple[int, int], size: tuple[int, int], radius: int, source_box: tuple[int, int, int, int]) -> None:
    x, y = xy
    w, h = size
    # Soft lift, white keyline, and a large radius keep the busy restaurant scene calm.
    shadow = Image.new("RGBA", (w + 48, h + 54), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((20, 16, w + 19, h + 15), radius + 4, fill=(25, 66, 49, 70))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    canvas.alpha_composite(shadow, (x - 20, y - 4))
    keyline = Image.new("RGBA", (w + 10, h + 10), (0, 0, 0, 0))
    ImageDraw.Draw(keyline).rounded_rectangle((0, 0, w + 9, h + 9), radius + 5, fill=WHITE)
    canvas.alpha_composite(keyline, (x - 5, y - 5))
    tile = team_photo(size, source_box)
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=255)
    tile.putalpha(mask)
    canvas.alpha_composite(tile, xy)


def logo_cluster(canvas: Image.Image, xy: tuple[int, int], logo_height: int) -> tuple[int, int, int, int]:
    om = crop_alpha(Image.open(OM_LOGO))
    misa = crop_alpha(Image.open(MISA_LOGO))
    om = om.resize((round(om.width * logo_height / om.height), logo_height), Image.Resampling.LANCZOS)
    misa_h = logo_height
    misa = misa.resize((round(misa.width * misa_h / misa.height), misa_h), Image.Resampling.LANCZOS)
    x, y = xy
    canvas.alpha_composite(om, (x, y))
    cross = font(BE_BOLD, max(20, round(logo_height * .56)))
    d = ImageDraw.Draw(canvas)
    cross_x = x + om.width + 15
    cross_y = y + (logo_height - (cross.getbbox("×")[3] - cross.getbbox("×")[1])) // 2 - cross.getbbox("×")[1]
    d.text((cross_x, cross_y), "×", font=cross, fill=GREEN)
    misa_x = cross_x + round(cross.getlength("×")) + 15
    canvas.alpha_composite(misa, (misa_x, y))
    return (x, y, misa_x + misa.width, y + logo_height)


def badge(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], label: str, f: ImageFont.FreeTypeFont) -> tuple[int, int, int, int]:
    draw.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=(226, 239, 231, 255))
    bbox = draw.textbbox((0, 0), label, font=f)
    x = box[0] + (box[2] - box[0] - (bbox[2] - bbox[0])) / 2
    y = box[1] + (box[3] - box[1] - (bbox[3] - bbox[1])) / 2 - bbox[1]
    draw.text((x, y), label, font=f, fill=GREEN_2)
    return visible_box(x, y, label, f)


def growth_strip(draw: ImageDraw.ImageDraw, xy: tuple[int, int], width: int, scale: float = 1.0) -> list[tuple[str, tuple[int, int, int, int]]]:
    x, y = xy
    height = round(112 * scale)
    draw.rounded_rectangle((x, y, x + width, y + height), radius=round(20 * scale), fill=PAPER)
    number_font = font(BARLOW_XB, round(86 * scale))
    label_font = font(BARLOW_B, round(40 * scale))
    sub_font = font(BARLOW_B, round(26 * scale))
    # BarlowCondensedCaps intentionally contains only its display alphabet, so
    # the arrow is a drawn mark rather than an unsupported-glyph replacement.
    number_x = x + round(22 * scale)
    number_top = y + round(12 * scale)
    four_box = draw_at_visible_top(draw, number_x, number_top, "4", number_font, ORANGE)
    arrow_x = four_box[2] + round(12 * scale)
    arrow_mid = y + round(53 * scale)
    arrow_len = round(30 * scale)
    arrow_stroke = max(4, round(6 * scale))
    draw.line((arrow_x, arrow_mid, arrow_x + arrow_len, arrow_mid), fill=ORANGE, width=arrow_stroke)
    draw.polygon(
        [(arrow_x + arrow_len, arrow_mid), (arrow_x + arrow_len - round(12 * scale), arrow_mid - round(11 * scale)),
         (arrow_x + arrow_len - round(12 * scale), arrow_mid + round(11 * scale))],
        fill=ORANGE,
    )
    ten_x = arrow_x + arrow_len + round(13 * scale)
    ten_box = draw_at_visible_top(draw, ten_x, number_top, "10", number_font, ORANGE)
    number_box = (four_box[0], min(four_box[1], ten_box[1]), ten_box[2], max(four_box[3], ten_box[3]))
    label_x = number_box[2] + round(20 * scale)
    label_box = draw_at_visible_top(draw, label_x, y + round(21 * scale), "CHI NHÁNH", label_font, GREEN)
    sub_box = draw_at_visible_top(draw, label_x, y + round(67 * scale), "TRONG 2 NĂM", sub_font, MUTED_GREEN)
    return [("growth-number", number_box), ("growth-label", label_box), ("growth-sub", sub_box)]


def dot_cluster(draw: ImageDraw.ImageDraw, xy: tuple[int, int], columns: int, rows: int, gap: int = 14) -> None:
    """A restrained editorial texture; it deliberately stays at the page edge."""
    x, y = xy
    for row in range(rows):
        for column in range(columns):
            radius = 2 if (row + column) % 2 else 3
            cx = x + column * gap
            cy = y + row * gap
            draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), fill=BEIGE_DOT)


def cta(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], f: ImageFont.FreeTypeFont) -> tuple[int, int, int, int]:
    left, top, right, bottom = box
    draw.rounded_rectangle(box, radius=(bottom - top) // 2, fill=GREEN_2)
    label = "Đọc câu chuyện"
    text_w = f.getlength(label)
    arrow_width = max(16, f.size // 2)
    x = left + (right - left - text_w - arrow_width - 12) / 2
    glyph = f.getbbox(label)
    y = top + (bottom - top - (glyph[3] - glyph[1])) / 2 - glyph[1]
    draw.text((x, y), label, font=f, fill=WHITE)
    mid = (top + bottom) // 2
    ax = round(x + text_w + 10)
    draw.line((ax, mid, ax + arrow_width, mid), fill=WHITE, width=max(2, f.size // 10))
    draw.polygon([(ax + arrow_width, mid), (ax + arrow_width - 6, mid - 5), (ax + arrow_width - 6, mid + 5)], fill=WHITE)
    return visible_box(x, y, label, f)


def add_decor(canvas: Image.Image, kind: str, xy: tuple[int, int], size: tuple[int, int], alpha: int) -> None:
    asset = crop_alpha(Image.open(HERBS if kind == "herbs" else LEAF))
    asset.thumbnail(size, Image.Resampling.LANCZOS)
    if alpha < 255:
        channel = asset.getchannel("A").point(lambda p: p * alpha // 255)
        asset.putalpha(channel)
    canvas.alpha_composite(asset, xy)


def title_line_split(
    draw: ImageDraw.ImageDraw,
    x: int,
    visible_top: int,
    first: str,
    second: str,
    f: ImageFont.FreeTypeFont,
) -> tuple[tuple[int, int, int, int], tuple[int, int, int, int]]:
    # A shared baseline maintains typographic alignment even though accented glyphs
    # have different top bearings.
    baseline_y = visible_top - f.getbbox(first + second)[1]
    draw.text((x, baseline_y), first, font=f, fill=GREEN)
    second_x = x + round(f.getlength(first))
    draw.text((second_x, baseline_y), second, font=f, fill=BLUE)
    return visible_box(x, baseline_y, first, f), visible_box(second_x, baseline_y, second, f)


def wide() -> Image.Image:
    canvas = Image.new("RGBA", (1200, 630), CREAM)
    d = ImageDraw.Draw(canvas)
    # Keep the cream field clean: only quiet, edge-bound botanical/dot details.
    dot_cluster(d, (18, 540), 5, 4)
    dot_cluster(d, (1144, 24), 3, 4)
    add_decor(canvas, "leaf", (-64, 555), (150, 96), 32)
    add_decor(canvas, "herbs", (1090, 542), (115, 80), 82)

    boxes: list[tuple[str, tuple[int, int, int, int]]] = []
    logo_cluster(canvas, (30, 34), 42)
    boxes.append(("badge", badge(d, (30, 99, 292, 133), "CASE STUDY · NGÀNH NHÀ HÀNG", font(BE_BOLD, 12))))
    heading = fit_width("VÌ SAO OM NƯỚNG", BARLOW_XB, 70, 66, 535)
    boxes.append(("title-one", draw_at_visible_top(d, 30, 159, "VÌ SAO OM NƯỚNG", heading, GREEN)))
    title_two_a, title_two_b = title_line_split(d, 30, 240, "CHỌN ", "MISA CUKCUK?", heading)
    boxes += [("title-two-a", title_two_a), ("title-two-b", title_two_b)]
    boxes += growth_strip(d, (30, 337), 420)
    boxes.append(("cta", cta(d, (30, 469, 255, 517), font(BE_BOLD, 16))))
    assert_separate(boxes)

    # Tight crop leaves a thin table edge, keeps string lights, and gives six faces room.
    add_photo_card(canvas, (584, 54), (586, 500), 34, (450, 180, 2090, 1580))
    return canvas.convert("RGB")


def square() -> Image.Image:
    canvas = Image.new("RGBA", (1080, 1080), CREAM)
    d = ImageDraw.Draw(canvas)
    dot_cluster(d, (20, 912), 4, 5)
    dot_cluster(d, (1010, 625), 3, 4)
    add_decor(canvas, "leaf", (-30, 985), (105, 70), 30)
    add_decor(canvas, "herbs", (940, 994), (105, 72), 72)
    # Large top image gives every face substantially more than 50px at final size.
    add_photo_card(canvas, (38, 34), (1004, 540), 38, (400, 350, 2180, 1308))

    boxes: list[tuple[str, tuple[int, int, int, int]]] = []
    logo_cluster(canvas, (54, 588), 46)
    boxes.append(("badge", badge(d, (54, 650, 344, 687), "CASE STUDY · NGÀNH NHÀ HÀNG", font(BE_BOLD, 13))))
    heading = fit_width("VÌ SAO OM NƯỚNG", BARLOW_XB, 77, 70, 945)
    boxes.append(("title-one", draw_at_visible_top(d, 54, 713, "VÌ SAO OM NƯỚNG", heading, GREEN)))
    two_a, two_b = title_line_split(d, 54, 798, "CHỌN ", "MISA CUKCUK?", heading)
    boxes += [("title-two-a", two_a), ("title-two-b", two_b)]
    boxes += growth_strip(d, (54, 885), 420)
    boxes.append(("cta", cta(d, (54, 1019, 322, 1067), font(BE_BOLD, 16))))
    assert_separate(boxes)
    return canvas.convert("RGB")


def update_manifest() -> None:
    path = OUT / "manifest.json"
    manifest = json.loads(path.read_text())
    detail = (
        "PIL composite v4.1: bright cream OM e-magazine layout with original source/photos/p19.jpg "
        "(tight aspect-matched crop plus 3.5% saturation, 2.5% brightness and 1.5% contrast only), "
        "supplied transparent OM/MISA CukCuk logos, BarlowCondensedCaps and Be Vietnam Pro. The "
        "large orange/blue blocks were replaced with small edge botanical and muted-beige dot details; "
        "real painted font.getbbox() bounds are used for all Vietnamese text and collisions are asserted."
    )
    prompt = (
        "PIL-only social-share composite; original p19 team photograph tightly aspect-cropped around all "
        "six faces, provided logos, exact Vietnamese copy, and no AI image generation or modification of real people."
    )
    for item in manifest["files"]:
        if item["file"] in {"assets-gen/og-thumbnail.jpg", "assets-gen/og-thumbnail-square.jpg"}:
            item["prompt"] = prompt
            item["processing"] = detail
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


def main() -> None:
    rendered = [("og-thumbnail.jpg", wide(), 81), ("og-thumbnail-square.jpg", square(), 84)]
    for name, image, quality in rendered:
        target = OUT / name
        image.save(target, quality=quality, optimize=True, progressive=True, subsampling=2)
        assert target.stat().st_size <= 300_000 if name == "og-thumbnail.jpg" else True
        print(f"{target.relative_to(ROOT)}: {image.size}, {target.stat().st_size:,} bytes")
    update_manifest()


if __name__ == "__main__":
    main()
