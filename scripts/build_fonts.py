"""Font tiêu đề: Barlow Condensed (Google Fonts, OFL) bản "chỉ in hoa".

Thiết kế ban đầu dùng Phudu (font OM, chỉ có chữ hoa) nên mọi tiêu đề tự hiện in hoa.
Để giữ nguyên kiểu đó mà dễ đọc hơn, ta trỏ chữ thường → glyph chữ hoa (kể cả có dấu: ể → Ể)
trong bảng cmap, rồi:
  - xuất TTF cho Remotion: motion/public/fonts/BarlowCondensedCaps-<w>.ttf
  - subset WOFF2 (Latin + tiếng Việt) cho web: site/assets/fonts/barlowc-<w>.woff2
"""
import subprocess
from pathlib import Path
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source/fonts"
WEIGHTS = {"Light": 300, "SemiBold": 600, "Bold": 700, "ExtraBold": 800}
UNICODES = ("U+0000-00FF,U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,"
            "U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB,U+2000-206F,U+2190-2193,U+2212")

for name, w in WEIGHTS.items():
    f = TTFont(SRC / f"BarlowCondensed-{name}.ttf")
    n = 0
    for t in f["cmap"].tables:
        if not t.isUnicode():
            continue
        for cp in list(t.cmap):
            ch = chr(cp)
            up = ch.upper()
            if ch != up and len(up) == 1 and ord(up) in t.cmap and ch != "ß":
                t.cmap[cp] = t.cmap[ord(up)]
                n += 1
    caps = ROOT / f"motion/public/fonts/BarlowCondensedCaps-{name}.ttf"
    f.save(caps)
    subprocess.run(["pyftsubset", str(caps), f"--unicodes={UNICODES}", "--flavor=woff2", "--layout-features=*",
                    f"--output-file={ROOT / f'site/assets/fonts/barlowc-caps-{w}.woff2'}"], check=True)
    print(name, "remapped", n)
