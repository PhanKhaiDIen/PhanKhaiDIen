"""Pixel-style header, contact bar and footer for the profile README (look of the game Làng Gõ).
Run: python -P contact.py  (needs: pip install fonttools)  ->  assets/contact/*.svg
Fonts in fonts/ are OFL (VT323, Pixelify Sans); only the glyphs each SVG uses get embedded."""
import base64, io, math
from html import escape
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset

ROOT = Path(__file__).parent
TICKER = ["WEB & MOBILE", "REACT", "NODE.JS", "SPRING BOOT", "FLUTTER", "COMPUTER VISION", "PYTHON", "GAME DEV"]
CTA = ("MY GAME", "Play Làng Gõ on itch.io", "https://ambitouskidco.itch.io/lang-go")
BUTTONS = [  # file, title, sub, colour, icon
    ("linkedin", "LinkedIn", "in/điền-phan", "blue", "in"),
    ("github", "GitHub", "@PhanKhaiDIen", "wood", "gh"),
    ("fingspell", "FingSpell", "live web demo", "green", "hand"),
]

# palette taken from the game's title screen
SKY = ["#6fc6f1", "#86d1f5", "#a2dcf8", "#bfe7fa"]
MTN_FAR, MTN_NEAR, MTN_EDGE = "#93cbdc", "#5fa9bd", "#4a8fa3"
GRASS, GRASS_D, GRASS_L, DIRT, DIRT_D = "#8fd14f", "#5aa83c", "#b5e46a", "#9a6533", "#6e4420"
WOOD, WOOD_D, WOOD_L = "#5a3218", "#3a1f0e", "#7a4a24"
PAPER, PAPER_D, CREAM = "#f7ecd0", "#e2cc98", "#fff7e0"
GOLD, GOLD_L, OUT = "#f8b82e", "#ffd75e", "#4a230a"
RED, BLUE, BLUE_D, INK = "#d6452b", "#3b6fc4", "#27508f", "#2b1a0e"

VT, PX = ROOT / "fonts" / "VT323-Regular.ttf", ROOT / "fonts" / "PixelifySans.ttf"
_vt = TTFont(VT)
_cmap, _hmtx, _upm = _vt.getBestCmap(), _vt["hmtx"], _vt["head"].unitsPerEm


def vtw(s, size):  # exact advance width of s in VT323
    return sum(_hmtx[_cmap[ord(c)]][0] for c in s) * size / _upm


def font_face(name, path, text):
    if not text.strip():
        return ""
    f = TTFont(path)
    opts = subset.Options(); opts.layout_features = ["*"]; opts.name_IDs = ["*"]
    s = subset.Subsetter(opts); s.populate(text=text + " "); s.subset(f)
    buf = io.BytesIO(); f.save(buf)
    return f"@font-face{{font-family:'{name}';src:url(data:font/ttf;base64,{base64.b64encode(buf.getvalue()).decode()})}}"


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.body, self.css, self.vt, self.px = w, h, [], [], "", ""

    def add(self, s):
        self.body.append(s)

    def text(self, x, y, s, size, fill, font="vt", anchor="start", outline=None, ow=4, extra=""):
        fam = "VT" if font == "vt" else "PX"
        if font == "vt": self.vt += s
        else: self.px += s
        st = f' stroke="{outline}" stroke-width="{ow}" stroke-linejoin="miter" paint-order="stroke"' if outline else ""
        self.add(f'<text x="{x}" y="{y}" font-family="{fam},monospace" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{st} {extra}>{escape(s)}</text>')

    def render(self):
        css = font_face("VT", VT, self.vt) + font_face("PX", PX, self.px) + "".join(self.css)
        css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
                f'fill="none" shape-rendering="crispEdges"><style>{css}</style>{"".join(self.body)}</svg>')


def r(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def panel(x, y, w, h, fill, light, dark, border=OUT, shadow=True):
    """Chunky pixel panel: 4px outline, bevel, drop shadow."""
    s = r(x + 4, y + 4, w, h, border) if shadow else ""
    s += r(x, y, w, h, border) + r(x + 4, y + 4, w - 8, h - 8, fill)
    s += r(x + 4, y + 4, w - 8, 4, light) + r(x + 4, y + 4, 4, h - 8, light)
    s += r(x + 4, y + h - 8, w - 8, 4, dark) + r(x + w - 8, y + 4, 4, h - 8, dark)
    return s


def mountains(y0, base, amp, seed, color, edge, step=8):
    s = ""
    for i, x in enumerate(range(0, 880, step)):
        h = amp * (0.55 + 0.45 * math.sin(x / 47 + seed) * math.sin(x / 19 + seed * 2.1)) + amp * 0.35 * abs(math.sin(x / 83 + seed))
        top = int((base - h) // 4 * 4)
        s += r(x, top, step, y0 - top, color) + r(x, top, step, 4, edge)
    return s


def cloud(x, y):
    return (r(x + 8, y, 24, 4, "#fff") + r(x, y + 4, 48, 8, "#fff") + r(x + 4, y + 12, 36, 4, "#e9f6fd"))


def bamboo(x, top, bottom, flip=False):
    s = ""
    for k, dx in enumerate((0, 16, 30)):
        t = top + k * 28
        s += r(x + dx, t, 8, bottom - t, GRASS_D) + r(x + dx + 2, t, 2, bottom - t, GRASS)
        for ny in range(t + 24, bottom, 32):
            s += r(x + dx - 2, ny, 12, 4, "#3f7f2a")
            lx = x + dx + (10 if (ny // 32 + k) % 2 == 0 else -18)
            s += r(lx, ny - 6, 16, 4, GRASS) + r(lx + (4 if lx > x + dx else 0), ny - 10, 8, 4, GRASS_L)
    return s


def train():
    s = ""
    for i in range(3):  # blue carriages
        x = i * 76
        s += r(x, 0, 72, 28, OUT) + r(x + 4, 4, 64, 20, BLUE) + r(x + 4, 4, 64, 4, "#5d8fe0")
        s += "".join(r(x + 10 + j * 13, 10, 8, 8, "#cfe6ff") for j in range(4))
        s += r(x + 10, 28, 8, 4, OUT) + r(x + 54, 28, 8, 4, OUT)
    x = 228  # red engine
    s += r(x, -4, 64, 32, OUT) + r(x + 4, 0, 56, 24, RED) + r(x + 4, 0, 56, 4, "#ef6a4f")
    s += r(x + 40, 4, 14, 10, "#ffe9b0") + r(x + 10, -12, 8, 8, OUT) + r(x + 10, 28, 8, 4, OUT) + r(x + 46, 28, 8, 4, OUT)
    return s


def hero():
    v = Svg(880, 300)
    v.css.append("@keyframes drift{from{transform:translateX(-120px)}to{transform:translateX(1000px)}}"
                 ".c1{animation:drift 60s linear infinite}.c2{animation:drift 85s linear -40s infinite}"
                 "@keyframes go{from{transform:translateX(-320px)}to{transform:translateX(900px)}}.tr{animation:go 16s linear infinite}"
                 "@keyframes k{50%{opacity:0}}.k{animation:k 1s step-end infinite}"
                 "@keyframes bob{50%{transform:translateY(-4px)}}.b{animation:bob 1.6s steps(2) infinite}")
    for i, c in enumerate(SKY):
        v.add(r(0, i * 44, 880, 44 if i < 3 else 300, c))
    v.add(f'<g class="c1">{cloud(40, 28)}</g><g class="c2">{cloud(300, 56)}{cloud(620, 20)}</g>')
    v.add(mountains(240, 200, 70, 1.3, MTN_FAR, "#a9d8e6"))
    v.add(mountains(240, 232, 46, 4.1, MTN_NEAR, MTN_EDGE))
    # ground, rails, dirt
    v.add(r(0, 236, 880, 16, GRASS) + r(0, 236, 880, 4, GRASS_L) + r(0, 252, 880, 8, GRASS_D))
    v.add(r(0, 260, 880, 40, DIRT) + "".join(r(x, 276, 8, 6, DIRT_D) for x in range(4, 880, 20)) + r(0, 272, 880, 4, "#55565c"))
    v.add(f'<g class="tr"><g transform="translate(0,240)">{train()}</g></g>')
    v.add(bamboo(14, 24, 252) + bamboo(822, 40, 252))
    # title
    v.text(440, 58, "XIN CHÀO, TÔI LÀ", 28, CREAM, anchor="middle", outline=OUT, ow=6)
    v.add('<g class="b">')
    v.text(444, 134, "DANIEL PHAN", 72, OUT, "px", "middle", extra='font-weight="700"')
    v.add('<linearGradient id="gd" x1="0" x2="0" y1="0" y2="1"><stop offset=".5" stop-color="#ffd75e"/><stop offset=".5" stop-color="#f8b82e"/>'
          '<stop offset=".82" stop-color="#f8b82e"/><stop offset=".82" stop-color="#e98a1c"/></linearGradient>')
    v.text(440, 130, "DANIEL PHAN", 72, "url(#gd)", "px", "middle", outline=OUT, ow=10, extra='font-weight="700"')
    v.add("</g>")
    # wooden sign with tagline
    tag = "I build things you can click on."
    w = int(vtw(tag, 30)) + 64
    x0 = 440 - w // 2
    v.add(panel(x0, 154, w, 48, WOOD, WOOD_L, WOOD_D))
    v.text(440, 186, tag, 30, PAPER, anchor="middle")
    v.add(f'<rect x="{x0 + w - 28}" y="166" width="10" height="22" fill="{GOLD}" class="k"/>')
    return v.render()


def diamond(x, y, c):
    return r(x + 4, y, 4, 4, c) + r(x, y + 4, 12, 4, c) + r(x + 4, y + 8, 4, 4, c)


def ticker():
    v = Svg(880, 44)
    items, x, parts = TICKER, 0, ""
    for it in items:
        parts += f'<text x="{x}" y="30" font-family="VT,monospace" font-size="26" fill="{GOLD_L}">{escape(it)}</text>'
        v.vt += it
        x += vtw(it, 26) + 20
        parts += diamond(int(x), 15, RED)
        x += 32
    w = int(x)
    v.css.append(f"@keyframes m{{to{{transform:translateX(-{w}px)}}}}.m{{animation:m {w / 45:.0f}s linear infinite}}")
    v.add(r(0, 0, 880, 44, WOOD_D) + r(0, 4, 880, 36, WOOD) + r(0, 4, 880, 4, WOOD_L))
    v.add(f'<clipPath id="c"><rect x="8" y="0" width="864" height="44"/></clipPath><g clip-path="url(#c)"><g class="m">'
          + "".join(f'<g transform="translate({16 + i * w},0)">{parts}</g>' for i in range(3)) + "</g></g>")
    return v.render()


def arrow(x, y, c):  # 20x20 pixel arrow →
    return r(x, y + 8, 14, 4, c) + r(x + 10, y + 4, 4, 12, c) + r(x + 14, y + 6, 4, 8, c) + r(x + 6, y, 4, 4, c) + r(x + 6, y + 16, 4, 4, c) + r(x + 10, y + 2, 4, 4, c) + r(x + 10, y + 14, 4, 4, c)


def cta():
    label, text, _ = CTA
    v = Svg(880, 100)
    v.css.append("@keyframes n{0%,60%,100%{transform:translateX(0)}80%{transform:translateX(6px)}}.n{animation:n 1.6s steps(3) infinite}")
    v.add(panel(0, 0, 872, 92, PAPER, CREAM, PAPER_D))
    # little red tile with a pixel roof, like the game's menu button
    v.add(panel(20, 20, 52, 52, RED, "#ef6a4f", "#a8321c", shadow=False))
    v.add(r(42, 32, 8, 4, CREAM) + r(36, 36, 20, 4, CREAM) + r(30, 40, 32, 4, CREAM) + r(36, 44, 20, 16, CREAM) + r(43, 50, 6, 10, RED))
    v.text(92, 40, label, 22, RED)
    v.text(92, 72, text, 38, INK)
    v.add(panel(786, 20, 52, 52, GOLD, GOLD_L, "#d88a14", shadow=False))
    v.add(f'<g class="n">{arrow(800, 36, OUT)}</g>')
    return v.render()


def icon(kind, x, y):
    if kind == "in":
        return r(x + 8, y + 8, 4, 4, INK) + r(x + 8, y + 14, 4, 14, INK) + r(x + 16, y + 14, 4, 14, INK) + r(x + 20, y + 14, 6, 4, INK) + r(x + 26, y + 18, 4, 10, INK)
    if kind == "gh":  # pixel cat head
        return (r(x + 6, y + 6, 4, 4, INK) + r(x + 26, y + 6, 4, 4, INK) + r(x + 6, y + 10, 24, 14, INK) + r(x + 10, y + 24, 16, 4, INK)
                + r(x + 12, y + 14, 4, 4, CREAM) + r(x + 20, y + 14, 4, 4, CREAM) + r(x + 14, y + 28, 4, 4, INK))
    # open hand
    return (r(x + 8, y + 6, 4, 14, INK) + r(x + 14, y + 4, 4, 16, INK) + r(x + 20, y + 6, 4, 14, INK) + r(x + 26, y + 10, 4, 12, INK)
            + r(x + 4, y + 16, 4, 6, INK) + r(x + 8, y + 18, 22, 10, INK) + r(x + 12, y + 28, 14, 4, INK))


def button(title, sub, colour, kind):
    fill, light, dark = {"blue": (BLUE, "#5d8fe0", BLUE_D), "wood": (WOOD, WOOD_L, WOOD_D), "green": (GRASS_D, GRASS, "#3f7f2a")}[colour]
    v = Svg(290, 80)
    v.css.append("@keyframes n{0%,60%,100%{transform:translate(0,0)}80%{transform:translate(4px,0)}}.n{animation:n 1.6s steps(3) infinite}")
    v.add(panel(2, 2, 280, 70, fill, light, dark))
    v.add(panel(16, 16, 42, 42, PAPER, CREAM, PAPER_D, shadow=False) + icon(kind, 18, 18))
    v.text(72, 40, title, 32, CREAM, outline=OUT, ow=4)
    v.text(72, 60, sub, 19, PAPER)
    v.add(f'<g class="n">{arrow(246, 28, CREAM)}</g>')
    return v.render()


def divider(left, right):
    v = Svg(880, 44)
    v.text(4, 30, left, 26, GOLD, outline=OUT, ow=5)
    v.text(876, 30, right, 26, GOLD, anchor="end", outline=OUT, ow=5)
    a, b = int(vtw(left, 26)) + 24, 876 - int(vtw(right, 26)) - 24
    v.add("".join(r(x, 20, 8, 4, GOLD) + r(x, 24, 8, 4, OUT) for x in range(a, b - 8, 16)))
    return v.render()


def house(x, y, wall, roof):
    return (r(x + 4, y - 24, 32, 4, OUT) + r(x, y - 20, 40, 8, roof) + r(x - 4, y - 12, 48, 4, OUT)
            + r(x + 4, y - 8, 32, 8 + 0, wall) + r(x + 4, y, 32, 12, wall) + r(x + 16, y + 2, 8, 10, OUT) + r(x + 8, y - 4, 6, 6, "#ffe9b0"))


def footer():
    v = Svg(880, 112)
    v.add(r(0, 40, 880, 12, GRASS) + r(0, 40, 880, 4, GRASS_L) + r(0, 52, 880, 4, GRASS_D) + r(0, 56, 880, 56, DIRT))
    v.add("".join(r(x, 68 + (x // 40) % 3 * 12, 8, 4, DIRT_D) for x in range(12, 880, 52)))
    v.add(house(708, 28, PAPER, RED) + house(764, 28, "#f2d9a0", "#c2662a") + house(820, 28, PAPER, BLUE))
    v.add(bamboo(640, 0, 44))
    v.text(24, 92, "Cảm ơn bạn đã ghé qua!", 34, CREAM, outline=OUT, ow=5)
    v.text(856, 96, "github.com/PhanKhaiDIen", 22, PAPER_D, anchor="end")
    return v.render()


out = ROOT / "assets" / "contact"
out.mkdir(parents=True, exist_ok=True)
for old in out.glob("*.svg"):
    old.unlink()
files = {"hero": hero(), "ticker": ticker(), "cta": cta(), "divider-github": divider("ON GITHUB", "UPDATED DAILY"), "footer": footer()}
files.update({f"btn-{f}": button(*rest) for f, *rest in BUTTONS})
for name, s in files.items():
    (out / f"{name}.svg").write_text(s, encoding="utf-8")
print({n: f"{len(s) // 1024} KB" for n, s in files.items()})
