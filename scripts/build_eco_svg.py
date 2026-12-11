"""Dựng sơ đồ kết nối MISA CukCuk (mục C) thành SVG nội tuyến có chuyển động.

Vẽ lại theo sơ đồ gốc trên cukcuk.vn (source/web/img-ecosystem.webp); logo đối tác cắt từ chính ảnh đó
→ site/assets/img/eco/*.webp. Hai bố cục:
  - D: khung gần vuông cho cột ảnh dính bên trái (máy tính, máy tính bảng) — vòng nghiệp vụ quanh tâm
  - M: khung dọc cho điện thoại (≤760px) — dạng thẻ xếp chồng, chữ ≥ ~13px trên máy 390px
Kích thước chữ tính theo tỉ lệ hiển thị thật: D ≈ 0,6 (khung 642px/1000), M ≈ 0,55 (330px/600).
Chèn vào site/index.html giữa <!--eco:d-->…<!--/eco:d--> và <!--eco:m-->…<!--/eco:m-->.
Chạy lại an toàn nhiều lần; sau đó `npm run prepare-site` để gắn ?v= cho ảnh.
Chuyển động: dựng hình bằng GSAP (main.js, data-eco2); gói dữ liệu chạy trên đường nối bằng SMIL.
"""
import math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "site/index.html"
LOGO = "assets/img/eco/"

PARTNERS = [  # (tiêu đề, [(logo, rộng?)])
    ("Ngân hàng", [("vietqr", 0), ("vietcombank", 0), ("bank3", 0), ("techcombank", 0), ("acb", 0)]),
    ("Ví điện tử", [("momo", 0), ("zalopay", 0), ("viettelpay", 0)]),
    ("Giao vận", [("spx", 1), ("ahamove", 1)]),
    ("App Food", [("shopeefood", 0), ("grabfood", 0)]),
]
PK_COLORS = ["#2662ff", "#a5156e", "#f2552c", "#12a150"]  # màu gói dữ liệu theo nhóm đối tác
MISA = [  # thẻ hệ sinh thái MISA phụ: (nhãn 2 dòng, màu)
    (("CRM",), "#4b6bfb"),
    (("Nhân sự",), "#7b4dff"),
    (("Kho &", "Mua hàng"), "#3f6df0"),
    (("Sản xuất", "& Dự án"), "#1f9d5c"),
]
HL = "Hoá đơn · Thuế · Kế toán"


def esc(s):
    return s.replace("&", "&amp;")


class SVG:
    def __init__(self, p, w, h):
        self.p, self.w, self.h = p, w, h
        self.layers = {k: [] for k in ("bg", "ln", "pk", "cards", "hub", "chips", "bottom", "label")}

    def add(self, layer, s):
        self.layers[layer].append(s)

    def defs(self):
        p = self.p
        return f"""<defs>
<filter id="{p}sh" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#1d3a8a" flood-opacity=".13"/></filter>
<filter id="{p}gl" x="-40%" y="-80%" width="180%" height="260%"><feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#2662ff" flood-opacity=".42"/></filter>
<linearGradient id="{p}hub" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6f9bff"/><stop offset="1" stop-color="#1f4fe0"/></linearGradient>
<linearGradient id="{p}hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5b86ff"/><stop offset="1" stop-color="#2a55e8"/></linearGradient>
<linearGradient id="{p}kt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2fc070"/><stop offset="1" stop-color="#12894b"/></linearGradient>
<radialGradient id="{p}ring" cx=".5" cy=".5" r=".5"><stop offset=".55" stop-color="#e6edff"/><stop offset="1" stop-color="#f3f6fe" stop-opacity="0"/></radialGradient>
</defs>"""

    def out(self):
        body = "".join("".join(v) for v in self.layers.values())
        return (f'<svg class="eco2__svg" viewBox="0 0 {self.w} {self.h}" aria-hidden="true" focusable="false">'
                f'{self.defs()}{body}</svg>')

    # ---------- khối dựng ----------
    def partner_card(self, x, y, w, h, title, logos, tile, gap, fs):
        p = self.p
        s = [f'<g class="e-pc"><rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="20" fill="#fff" stroke="#e3e9f6" filter="url(#{p}sh)"/>',
             f'<text class="e-t" x="{x + w / 2:.1f}" y="{y + fs + 12:.1f}" font-size="{fs}">{esc(title)}</text>']
        tw = [tile * (1.6 if wide else 1) for _, wide in logos]
        cx = x + (w - (sum(tw) + gap * (len(logos) - 1))) / 2
        ty = y + h - tile - 14
        for (name, wide), t in zip(logos, tw):
            s.append(f'<rect x="{cx:.1f}" y="{ty:.1f}" width="{t:.1f}" height="{tile}" rx="{tile * .26:.1f}" fill="#fff" stroke="#e8edf7"/>')
            pad = tile * (.08 if not wide else .13)
            s.append(f'<image href="{LOGO}{name}.webp" x="{cx + pad:.1f}" y="{ty + pad:.1f}" width="{t - 2 * pad:.1f}" height="{tile - 2 * pad:.1f}" preserveAspectRatio="xMidYMid meet"/>')
            cx += t + gap
        s.append("</g>")
        self.add("cards", "".join(s))

    def line(self, pid, d, cls="e-ln", color=None, dur=None, begin=0.0, r=6):
        st = f' stroke="{color}"' if color and "e-ln--hl" in cls else ""
        self.add("ln", f'<path id="{self.p}{pid}" class="{cls}" d="{d}"{st}/>')
        if dur:
            self.add("pk", f'<circle class="e-pk" r="{r}" fill="{color}" stroke="#fff" stroke-width="2"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" calcMode="linear"><mpath href="#{self.p}{pid}"/></animateMotion></circle>')

    def _lines(self, cx, cy, lines, fs, cls, lh=1.2):
        y0 = cy - (len(lines) - 1) * fs * lh / 2 + fs * .36
        return "".join(f'<text class="{cls}" x="{cx:.1f}" y="{y0 + i * fs * lh:.1f}" font-size="{fs}">{esc(l)}</text>' for i, l in enumerate(lines))

    def chip(self, cx, cy, w, h, text, fs, hl=False):
        p = self.p
        lines = text.split("\n")
        rx = min(h / 2, 26)
        if hl:
            rect = f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" rx="{rx}" fill="url(#{p}hl)" filter="url(#{p}gl)"/>'
            self.add("chips", f'<g class="e-chip e-chip--hl">{rect}{self._lines(cx, cy, lines, fs, "e-ct e-ct--hl")}</g>')
        else:
            rect = f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" rx="{rx}" fill="#fff" stroke="#e3e9f6" filter="url(#{p}sh)"/>'
            self.add("chips", f'<g class="e-chip">{rect}{self._lines(cx, cy, lines, fs, "e-ct")}</g>')

    def hub(self, cx, cy, r, rings, pulse=True):
        p = self.p
        for rr in rings:
            self.add("bg", f'<circle class="e-ring" cx="{cx}" cy="{cy}" r="{rr}" fill="url(#{p}ring)"/>')
        ic = r * 1.12
        pl = (f'<circle class="e-pulse" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2662ff" stroke-width="3"/>'
              f'<circle class="e-pulse e-pulse--2" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2662ff" stroke-width="3"/>') if pulse else ""
        self.add("hub", f'<g class="e-hub">{pl}<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{p}hub)" filter="url(#{p}gl)"/>'
                        f'<circle cx="{cx}" cy="{cy}" r="{r - 8}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>'
                        f'<image href="assets/brand/cukcuk-icon.svg" x="{cx - ic / 2:.1f}" y="{cy - ic / 2:.1f}" width="{ic:.1f}" height="{ic:.1f}"/></g>')

    def box(self, x, y, w, h, lines, fill, fs, cls="e-bt", logo=None, hl=False):
        p = self.p
        flt = f"url(#{p}gl)" if hl else f"url(#{p}sh)"
        s = [f'<g class="{cls}"><rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="18" fill="{fill}" filter="{flt}"' + (' stroke="#e3e9f6"' if fill == "#fff" else "") + "/>"]
        col = "#334155" if fill == "#fff" else "#fff"
        tx = x + w / 2
        if logo:
            ls = min(h * .62, 64)
            tw = len(lines[0]) * fs * .6
            lx = x + (w - (ls + 10 + tw)) / 2
            s.append(f'<image href="{LOGO}{logo}.webp" x="{lx:.1f}" y="{y + (h - ls) / 2:.1f}" width="{ls:.1f}" height="{ls:.1f}"/>')
            tx = lx + ls + 10 + tw / 2
        y0 = y + h / 2 - (len(lines) - 1) * fs * .6 + fs * .36
        for i, l in enumerate(lines):
            s.append(f'<text class="e-bx" x="{tx:.1f}" y="{y0 + i * fs * 1.2:.1f}" font-size="{fs}" fill="{col}">{esc(l)}</text>')
        s.append("</g>")
        self.add("bottom", "".join(s))

    def label(self, x, y, text, fs, cls="e-lb"):
        self.add("label", f'<text class="{cls}" x="{x}" y="{y}" font-size="{fs}">{esc(text)}</text>')


def curve(x1, y1, x2, y2, k=.5):
    m = y1 + (y2 - y1) * k
    return f"M{x1:.1f} {y1:.1f}C{x1:.1f} {m:.1f} {x2:.1f} {m:.1f} {x2:.1f} {y2:.1f}"


def partner_grid(S, x0, y0, cw, ch, g, tile, gap, fs, spine_to, dur0):
    """4 thẻ đối tác 2×2; đường nối đi từ mép trong của thẻ vào trục giữa rồi xuống tâm."""
    mid = S.w / 2
    for i, (title, logos) in enumerate(PARTNERS):
        r, c = divmod(i, 2)
        x = x0 + c * (cw + g)
        y = y0 + r * (ch + 12)
        S.partner_card(x, y, cw, ch, title, logos, tile, gap, fs)
        ex = x + cw if c == 0 else x
        ym = y + ch / 2
        S.line(f"p{i}", f"M{ex:.1f} {ym:.1f}L{mid} {ym:.1f}L{mid} {spine_to}", color=PK_COLORS[i], dur=dur0 + i * .25, begin=i * .5)


# ======================= bố cục máy tính (gần vuông) =======================
def build_desktop():
    W = 1000
    S = SVG("ed-", W, 1000)
    S.label(500, 34, "ĐỐI TÁC KẾT NỐI", 20)
    cw, g = 484, 12
    x0 = (W - (2 * cw + g)) / 2
    HUB = (500, 562)
    partner_grid(S, x0, 50, cw, 122, g, 60, 10, 25, HUB[1] - 92, 2.4)
    S.hub(*HUB, 90, [262, 176])
    S.label(500, 693, "MISA CukCuk", 25, cls="e-hubt")
    rx, ry = 330, 190
    chips = [(250, "Bán hàng\nonline"), (290, "Thanh toán"), (212, "Order"), (328, "AI Agent"),
             (172, "Marketing\n& CSKH"), (8, "Báo cáo\ndoanh thu"), (135, "Nhân viên"), (45, "Quản lý\nkho, NVL")]
    pos = {}
    for a, t in chips:
        cx = HUB[0] + rx * math.cos(math.radians(a))
        cy = HUB[1] + ry * math.sin(math.radians(a))
        pos[t] = (cx, cy)
        S.chip(cx, cy, 186, 68, t, 23)
    # nhánh trọng tâm: Hoá đơn · Thuế · Kế toán → Cục thuế + Kế toán MISA
    hy = 764
    S.chip(500, hy, 320, 62, HL, 21, hl=True)
    S.line("h0", f"M500 {HUB[1] + 90}L500 {hy - 31}", cls="e-ln e-ln--hl", color="#2662ff", dur=1.3, begin=.3, r=6)
    by, bh = 838, 104
    cards = [(20, 130), (162, 130), (304, 190), (506, 190), (708, 130), (850, 130)]
    S.box(304, by, 190, bh, ["Cục thuế"], "#fff", 21, cls="e-bt e-bt--key", logo="cucthue")
    S.box(506, by, 190, bh, ["Tài chính", "& Kế toán"], f"url(#{S.p}kt)", 23, cls="e-bt e-bt--key", hl=True)
    S.line("h1", curve(500, hy + 31, 399, by), cls="e-ln e-ln--hl", color="#f2a93b", dur=1.7, begin=.2, r=7)
    S.line("h2", curve(500, hy + 31, 601, by), cls="e-ln e-ln--hl", color="#12a150", dur=1.7, begin=1.05, r=7)
    side = [(0, "Marketing\n& CSKH"), (1, "Nhân viên"), (4, "Quản lý\nkho, NVL"), (5, "Báo cáo\ndoanh thu")]
    for (ci, t), (lines, col) in zip(side, MISA):
        x, w = cards[ci]
        S.box(x, by, w, bh, list(lines), col, 22)
        ex = x + w / 2
        dx, dy = ex - HUB[0], by - HUB[1]
        n = math.hypot(dx, dy)
        sx, sy = HUB[0] + dx / n * 92, HUB[1] + dy / n * 92
        S.line(f"s{ci}", f"M{sx:.1f} {sy:.1f}L{ex:.1f} {by}", cls="e-ln e-ln--hl e-ln--misa", color=col, dur=2.0, begin=.3 + ci * .35, r=6)
    S.label(500, 984, "CƠ QUAN THUẾ & HỆ SINH THÁI MISA", 19)
    return S.out()


# ======================= bố cục điện thoại (dọc) =======================
def build_mobile():
    W = 600
    S = SVG("em-", W, 1128)
    S.label(300, 30, "ĐỐI TÁC KẾT NỐI", 20)
    cw, g = 293, 8
    x0 = (W - (2 * cw + g)) / 2
    panel_y = 340
    partner_grid(S, x0, 46, cw, 128, g, 48, 7, 24, panel_y, 2.1)
    # khối "phần mềm bán hàng": tâm + 8 nghiệp vụ xếp 2 cột
    S.add("bg", f'<rect class="e-ring" x="30" y="{panel_y}" width="540" height="436" rx="30" fill="#e9effe" stroke="#d5e0fb"/>')
    S.hub(300, panel_y + 74, 50, [], pulse=True)
    S.label(300, panel_y + 164, "MISA CukCuk", 27, cls="e-hubt")
    items = ["Bán hàng online", "Thanh toán", "Order", "AI Agent", "Marketing & CSKH", "Báo cáo doanh thu", "Nhân viên", "Quản lý kho, NVL"]
    for i, t in enumerate(items):
        r, c = divmod(i, 2)
        S.chip(171 + c * 258, panel_y + 214 + r * 62, 252, 54, t, 22)
    hy = panel_y + 436 + 58
    S.line("h0", f"M300 {panel_y + 436}L300 {hy - 31}", cls="e-ln e-ln--hl", color="#2662ff", dur=.9, begin=.3, r=6)
    S.chip(300, hy, 440, 62, HL, 23, hl=True)
    by, bh = hy + 31 + 50, 92
    S.box(30, by, 266, bh, ["Cục thuế"], "#fff", 25, cls="e-bt e-bt--key", logo="cucthue")
    S.box(304, by, 266, bh, ["Tài chính", "& Kế toán"], f"url(#{S.p}kt)", 24, cls="e-bt e-bt--key", hl=True)
    S.line("h1", curve(300, hy + 31, 163, by), cls="e-ln e-ln--hl", color="#f2a93b", dur=1.5, begin=.2, r=7)
    S.line("h2", curve(300, hy + 31, 437, by), cls="e-ln e-ln--hl", color="#12a150", dur=1.5, begin=.95, r=7)
    w4, g4 = 143, 6
    xs = (W - (4 * w4 + 3 * g4)) / 2
    my = by + bh + 46
    bus = my - 22
    for i, (lines, col) in enumerate(MISA):
        x = xs + i * (w4 + g4)
        S.box(x, my, w4, 84, list(lines), col, 22)
        ex = x + w4 / 2
        sx, gx = (30, 14) if i < 2 else (570, 586)
        S.line(f"s{i}", f"M{sx} {panel_y + 218}L{gx} {panel_y + 218}L{gx} {bus}L{ex:.1f} {bus}L{ex:.1f} {my}",
               cls="e-ln e-ln--hl e-ln--misa", color=col, dur=2.6, begin=.3 + i * .4, r=6)
    S.label(300, my + 84 + 38, "CƠ QUAN THUẾ & HỆ SINH THÁI MISA", 18)
    S.h = my + 84 + 52
    return S.out()


def inject(html, key, svg):
    pat = re.compile(rf"(<!--eco:{key}-->).*?(<!--/eco:{key}-->)", re.S)
    assert len(pat.findall(html)) == 1, key
    return pat.sub(lambda m: m.group(1) + svg + m.group(2), html)


if __name__ == "__main__":
    h = HTML.read_text()
    h = inject(h, "d", build_desktop())
    h = inject(h, "m", build_mobile())
    HTML.write_text(h)
    print("eco svg: ok")
