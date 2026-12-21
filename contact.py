"""Contact bar for the profile README: `python contact.py` -> assets/contact/*.svg"""
from pathlib import Path
from html import escape

TICKER = ["WEB & MOBILE", "REACT", "NODE.JS", "SPRING BOOT", "FLUTTER", "COMPUTER VISION", "PYTHON", "BUILDING FINGSPELL"]
CTA_LABEL, CTA_TEXT, CTA_LINK = "LATEST PROJECT", "Try what I’m building at ", "fingsp3ll.vercel.app"
BUTTONS = [  # file, title, sub, style, icon
    ("linkedin", "LinkedIn", "in/điền-phan", "red", "linkedin"),
    ("github", "GitHub", "@PhanKhaiDIen", "ink", "github"),
    ("repos", "Repositories", "14 public repos", "paper", "repos"),
]

INK, RED, PAPER, CREAM, MUTED, LINE = "#1d1a16", "#b4462c", "#f8f4ec", "#f3ead9", "#a99f8f", "#3a342c"
SERIF = "Georgia,'Iowan Old Style','Palatino Linotype',serif"
MONO = "'Cascadia Code',Consolas,'SF Mono',Menlo,monospace"
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(w, h, body, css=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none"><style>{css}{RM}</style>{body}</svg>'


def ticker():
    text = "  ✦  ".join(TICKER) + "  ✦  "
    cw = 13 * .6 + 3  # mono 13px + letter-spacing 3
    w = round(len(text) * cw)
    row = lambda x: f'<text x="{x}" y="27" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{CREAM}" xml:space="preserve">{escape(text)}</text>'
    css = f"@keyframes m{{to{{transform:translateX(-{w}px)}}}}.m{{animation:m {w / 40:.0f}s linear infinite}}"
    body = (f'<rect width="880" height="42" rx="8" fill="{INK}"/>'
            f'<clipPath id="c"><rect x="14" width="852" height="42"/></clipPath>'
            f'<g clip-path="url(#c)"><g class="m">{row(14)}{row(14 + w)}{row(14 + 2 * w)}</g></g>')
    return svg(880, 42, body, css)


def cta():
    css = ("@keyframes p{0%{transform:scale(1);opacity:.55}100%{transform:scale(1.5);opacity:0}}"
           ".p{transform-box:fill-box;transform-origin:center;animation:p 2.4s ease-out infinite}"
           "@keyframes n{0%,70%,100%{transform:translateX(0)}85%{transform:translateX(4px)}}.n{animation:n 3s ease-in-out infinite}")
    body = (f'<rect width="880" height="86" rx="8" fill="{INK}"/>'
            f'<text x="34" y="31" font-family="{MONO}" font-size="11" letter-spacing="2.5" fill="{RED}" font-weight="600">{CTA_LABEL}</text>'
            f'<text x="32" y="64" font-family="{SERIF}" font-size="25" fill="{CREAM}">{escape(CTA_TEXT)}'
            f'<tspan fill="#d9744f" font-style="italic">{escape(CTA_LINK)}</tspan></text>'
            f'<circle cx="826" cy="43" r="25" stroke="{RED}" stroke-width="2" class="p"/>'
            f'<circle cx="826" cy="43" r="25" fill="#d9744f"/>'
            f'<g class="n"><path d="M815 43h20m-8-8 8 8-8 8" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return svg(880, 86, body, css)


def icon(kind, fg):
    if kind == "linkedin":
        return (f'<rect x="22" y="20" width="26" height="26" rx="4" stroke="{fg}" stroke-width="2"/>'
                f'<path d="M29 31v9M29 27v.5M34 40v-9M34 35c0-2.5 1.5-4 3.5-4s3.5 1.5 3.5 4v5" stroke="{fg}" stroke-width="2.2" stroke-linecap="round"/>')
    if kind == "github":
        return (f'<path transform="translate(22,20) scale(1.625)" fill="{fg}" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>')
    return (f'<rect x="25" y="19" width="20" height="28" rx="3" stroke="{fg}" stroke-width="2"/>'
            f'<path d="M30 27h10M30 32h10M30 37h6" stroke="{fg}" stroke-width="2" stroke-linecap="round"/>')


def button(title, sub, style, kind):
    bg, fg, sb = {"red": (RED, CREAM, "#f1c9b6"), "ink": (INK, CREAM, MUTED), "paper": (PAPER, INK, "#7a7163")}[style]
    stroke = f' stroke="#d9cfbf"' if style == "paper" else ""
    css = "@keyframes n{0%,70%,100%{transform:translate(0,0)}85%{transform:translate(3px,-3px)}}.n{animation:n 3s ease-in-out infinite}"
    body = (f'<rect x="1" y="1" width="{288}" height="64" rx="8" fill="{bg}"{stroke}/>' + icon(kind, fg)
            + f'<text x="64" y="31" font-family="{SERIF}" font-size="18" font-weight="700" fill="{fg}">{escape(title)}</text>'
            + f'<text x="64" y="50" font-family="{MONO}" font-size="11.5" fill="{sb}">{escape(sub)}</text>'
            + f'<g class="n"><path d="M256 40l12-12M258 28h10v10" stroke="{fg}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return svg(290, 66, body, css)


def hero():
    css = ("@keyframes in{from{opacity:0;transform:translateY(10px)}}.i{animation:in .8s ease-out both}"
           "@keyframes k{50%{opacity:0}}.k{animation:k 1s step-end infinite}")
    d = lambda i: f'class="i" style="animation-delay:{i * .1:.1f}s"'
    lines = ["I make web apps, mobile apps and small odd things with cameras:",
             "a webcam sign-language tutor, or a village that grows on your",
             "taskbar while you type."]
    body = (f'<rect width="880" height="250" rx="8" fill="{INK}"/>'
            f'<text x="800" y="228" text-anchor="end" font-family="{SERIF}" font-size="230" font-style="italic" fill="none" stroke="{LINE}" stroke-width="1.5">dp</text>'
            f'<g {d(0)}><text x="36" y="50" font-family="{MONO}" font-size="11.5" letter-spacing="2.5" fill="{RED}" font-weight="600">XIN CHÀO, TÔI LÀ</text></g>'
            f'<g {d(1)}><text x="32" y="118" font-family="{SERIF}" font-size="64" fill="{CREAM}" letter-spacing="-1">Daniel Phan<tspan fill="#d9744f">.</tspan></text></g>'
            f'<g {d(2)}><text x="36" y="154" font-family="{SERIF}" font-size="21" font-style="italic" fill="#d9744f">I build things you can click on.</text>'
            f'<rect x="352" y="138" width="2" height="20" fill="#d9744f" class="k"/></g>'
            + "".join(f'<g {d(3 + i)}><text x="36" y="{188 + i * 22}" font-family="{SERIF}" font-size="15.5" fill="{MUTED}">{escape(l)}</text></g>' for i, l in enumerate(lines)))
    return svg(880, 250, body, css)


def divider(left, right):
    body = (f'<text x="2" y="26" font-family="{MONO}" font-size="11.5" letter-spacing="2.5" fill="{RED}" font-weight="600">{escape(left)}</text>'
            f'<path d="M{len(left) * 9.4 + 18:.0f} 22H{878 - len(right) * 9.4 - 14:.0f}" stroke="#8b8478" stroke-dasharray="2 5"/>'
            f'<text x="878" y="26" text-anchor="end" font-family="{MONO}" font-size="11.5" letter-spacing="2.5" fill="#8b8478">{escape(right)}</text>')
    return svg(880, 40, body)


def footer():
    body = (f'<rect width="880" height="64" rx="8" fill="{INK}"/>'
            f'<text x="32" y="40" font-family="{SERIF}" font-size="20" font-style="italic" fill="{CREAM}">Cảm ơn bạn đã ghé qua.</text>'
            f'<text x="848" y="38" text-anchor="end" font-family="{MONO}" font-size="11.5" letter-spacing="1.5" fill="{MUTED}">github.com/PhanKhaiDIen</text>')
    return svg(880, 64, body)


out = Path(__file__).parent / "assets" / "contact"
out.mkdir(parents=True, exist_ok=True)
(out / "hero.svg").write_text(hero(), encoding="utf-8")
(out / "divider-github.svg").write_text(divider("ON GITHUB", "UPDATED DAILY"), encoding="utf-8")
(out / "footer.svg").write_text(footer(), encoding="utf-8")
(out / "ticker.svg").write_text(ticker(), encoding="utf-8")
(out / "cta.svg").write_text(cta(), encoding="utf-8")
for f, *rest in BUTTONS:
    (out / f"btn-{f}.svg").write_text(button(*rest), encoding="utf-8")
print("ok")
