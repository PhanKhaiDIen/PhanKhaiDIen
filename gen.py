"""Generate the profile README cards: `python gen.py` -> assets/light/*.svg + assets/dark/*.svg.
Edit DATA, rerun, then commit README.md + assets/ to the PhanKhaiDIen/PhanKhaiDIen repo."""
from pathlib import Path
from html import escape

# ---------------- DATA ----------------
NAME = "Daniel Phan"
NAME_W = 413  # Georgia 76px width of NAME; remeasure if you change NAME
GREETING = "Xin chào, tôi là"
INTRO = ["I make web apps, mobile apps and small odd things",
         "with cameras: a webcam sign-language tutor, or a",
         "village that grows on your taskbar while you type."]
META = "github.com/PhanKhaiDIen   ·   on GitHub since 2024   ·   14 public repos"
ABOUT = ["I like owning a project end to end. A React front end, a Node or",
         "Spring Boot API behind it, and now and then a hand-tracking model",
         "or a Windows app on the side. Most of what I build starts as a",
         "small “what if”, and I keep going until it works on someone",
         "else’s machine, not just mine."]
WORK = [  # key, title, status, desc lines, tags, link label, drawing
    ("fingspell", "FingSpell", "live",
     ["Learn the ASL fingerspelling alphabet with your",
      "webcam, right in the browser. Real-time hand",
      "tracking, a step-by-step path and an AI tutor."],
     "React · Vite · Node.js · Hand tracking", "fingsp3ll.vercel.app", "hand"),
    ("langgo", "Làng Gõ", "windows app",
     ["A tiny pixel village on your Windows taskbar.",
      "Type anywhere and the villagers build, working",
      "their way across all 63 provinces of Vietnam."],
     "Python · JavaScript · Desktop", "PhanKhaiDIen/go-xuyen-viet", "village"),
    ("battery", "Battery Swap", "repo",
     ["Management software for an EV battery-swap",
      "station network, with a Spring Boot back end",
      "and a MySQL database."],
     "Java · Spring Boot · MySQL", "PhanKhaiDIen/Battery-Swap-Management", "battery"),
    ("guitar", "Virtual Guitar", "repo",
     ["Play guitar in the browser. Rebuilt from plain",
      "JavaScript into a component-based React app",
      "on Vite."],
     "React · Vite · JavaScript", "PhanKhaiDIen/Virtual-Guitar-", "guitar"),
]
MORE = [("soul", "Soul Game", ["A game project", "written in C#."], "C#"),
        ("music", "Minimal Music App", ["A music player UI,", "no back end yet."], "Flutter"),
        ("books", "Web Bán Sách", ["An online bookstore", "website."], "PHP")]
STACK = [("Front end", "React, Vite, JavaScript, HTML & CSS"),
         ("Back end", "Node.js, Express, Spring Boot, PHP, MySQL"),
         ("Mobile", "Flutter, Dart, Kotlin"),
         ("Also", "Python, C#, hand tracking with the webcam")]
BUTTONS = [("btn-github", "GitHub", "@PhanKhaiDIen"),
           ("btn-demo", "Try FingSpell", "live in your browser"),
           ("btn-repos", "All repositories", "14 public")]

# ---------------- STYLE ----------------
THEMES = {
    "light": dict(paper="#f6f2ea", ink="#1d1a16", muted="#6e665a", red="#c2412d", rule="#d6cdbd", tint="#ede5d6"),
    "dark": dict(paper="#191713", ink="#efe8dc", muted="#a59c8d", red="#e5694f", rule="#3a352d", tint="#24211c"),
}
SERIF = "Georgia,'Iowan Old Style','Palatino Linotype',serif"
SANS = "'Segoe UI',-apple-system,'Helvetica Neue',Arial,sans-serif"
CSS = """<style>
@keyframes in{from{opacity:0;transform:translateY(8px)}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes nudge{0%,70%,100%{transform:translateX(0)}85%{transform:translateX(4px)}}
@keyframes hum{50%{transform:translateY(1.2px)}}
.in{animation:in .7s ease-out both}
.dr{animation:draw 1.1s .5s ease-out both}
.ng{animation:nudge 3s ease-in-out infinite}
.hm{animation:hum .16s linear infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important;stroke-dashoffset:0!important}}
</style>"""


def t(x, y, s, size, fill, font=SANS, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'


def caps(x, y, s, fill, size=11, anchor="start"):  # letter-spaced small label
    return t(x, y, s.upper(), size, fill, SANS, f'font-weight="600" letter-spacing="2" text-anchor="{anchor}"')


def d(i):
    return f'class="in" style="animation-delay:{i * .07:.2f}s"'


def svg(w, h, c, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">{CSS}'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="4" fill="{c["paper"]}" stroke="{c["rule"]}"/>{body}</svg>')


# ---------------- CARDS ----------------
def hero(c):
    b = f'<g {d(0)}>{t(44, 70, GREETING, 20, c["muted"], SERIF, "font-style=\"italic\"")}</g>'
    b += f'<g {d(1)}>{t(40, 146, NAME, 76, c["ink"], SERIF, "letter-spacing=\"-1\"")}</g>'
    w = NAME_W + 8
    # hand-drawn underline, drawn once
    b += (f'<path d="M44 166 C {44 + w * .3} 158, {44 + w * .7} 172, {44 + w} 161" stroke="{c["red"]}" stroke-width="3.2" '
          f'stroke-linecap="round" stroke-dasharray="{w + 20}" stroke-dashoffset="{w + 20}" class="dr"/>')
    for i, line in enumerate(INTRO):
        b += f'<g {d(3 + i)}>{t(44, 214 + i * 28, line, 18, c["ink"], SERIF)}</g>'
    # contents box, newspaper style
    x0 = 586
    b += f'<g {d(2)}><path d="M{x0} 44H840M{x0} 48H840" stroke="{c["ink"]}" stroke-width="1"/>{caps(x0, 72, "In this profile", c["red"])}'
    for i, (_, title, status, *_r) in enumerate(WORK):
        y = 108 + i * 34
        b += (t(x0, y, f"Nº {i + 1:02d}", 12, c["muted"], SANS, 'font-weight="600"')
              + t(x0 + 46, y, title, 17, c["ink"], SERIF)
              + f'<path d="M{x0 + 50 + len(title) * 8.6:.0f} {y - 4}H{790}" stroke="{c["rule"]}" stroke-dasharray="1 4"/>'
              + t(840, y, status, 12, c["red"] if status == "live" else c["muted"], SANS, 'text-anchor="end" font-style="italic"'))
    b += f'<path d="M{x0} 250H840" stroke="{c["ink"]}"/></g>'
    b += f'<path d="M44 300H840" stroke="{c["rule"]}"/><g {d(7)}>{t(44, 324, META, 12.5, c["muted"])}</g>'
    return svg(880, 344, c, b)


def button(c, label, sub):
    b = (t(22, 32, label, 18, c["ink"], SERIF) + t(22, 52, sub, 12, c["muted"])
         + f'<g class="ng"><path d="M244 36h22m-8-8 8 8-8 8" stroke="{c["red"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return svg(290, 70, c, b)


def about(c):
    b = f'<g {d(0)}>{t(44, 62, "About", 36, c["ink"], SERIF)}{caps(46, 86, "who’s behind this", c["red"])}</g>'
    b += f'<path d="M232 40V196" stroke="{c["rule"]}"/>'
    for i, line in enumerate(ABOUT):
        b += f'<g {d(1 + i)}>{t(262, 60 + i * 30, line, 18, c["ink"], SERIF)}</g>'
    return svg(880, 226, c, b)


def title(c, heading, hw, right):
    b = f'<g {d(0)}>{t(2, 52, heading, 36, c["ink"], SERIF)}</g>'
    b += f'<path d="M{hw + 18} 42H878" stroke="{c["ink"]}"/><path d="M{hw + 18} 46H878" stroke="{c["ink"]}"/>'
    b += f'<g {d(1)}>{caps(878, 72, right, c["muted"], 11, "end")}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="84" viewBox="0 0 880 84" fill="none">{CSS}{b}</svg>'


def drawing(c, kind, x, y):  # ink line drawings, ~100x80
    s = f'stroke="{c["ink"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "hand":  # open palm with tracking points on the fingertips
        o = (f'<path d="M30 78 C26 62 22 52 14 42 C10 36 18 32 24 38 L32 48 L30 16 C30 10 38 10 38 16 L40 40 L42 8 C42 2 50 2 50 8 '
             f'L51 40 L54 12 C55 6 63 7 62 13 L60 42 L66 22 C68 16 75 18 74 24 L68 54 C66 66 62 72 62 78" {s} transform="translate({x},{y})"/>')
        o += "".join(f'<circle cx="{x + px}" cy="{y + py}" r="3.2" fill="{c["red"]}"/>' for px, py in [(16, 40), (34, 12), (46, 5), (58, 9), (71, 20)])
        return o
    if kind == "village":
        o = ""
        for hx, hh in [(4, 26), (34, 38), (66, 22)]:
            by = y + 74
            o += (f'<path d="M{x + hx} {by}V{by - hh}l13 -12 13 12V{by}" {s}/>'
                  f'<rect x="{x + hx + 9}" y="{by - 11}" width="8" height="11" {s}/>')
        o += f'<path d="M{x - 4} {y + 74}H{x + 100}" {s}/>'
        o += f'<g class="ng"><path d="M{x + 92} {y + 30}l-8 -8m-3 3 6 -6 4 4 -6 6z" {s} fill="{c["red"]}"/></g>'
        return o
    if kind == "battery":
        return (f'<rect x="{x + 30}" y="{y + 10}" width="40" height="64" rx="5" {s}/><path d="M{x + 43} {y + 10}V{y + 4}H{x + 57}V{y + 10}" {s}/>'
                f'<path d="M{x + 54} {y + 24}l-10 18h9l-4 16 12-20h-9z" fill="{c["red"]}"/>'
                f'<path d="M{x + 82} {y + 30}c6 6 6 18 0 24M{x + 90} {y + 24}c10 10 10 26 0 36" {s} opacity=".55"/>')
    if kind == "guitar":
        o = f'<path d="M{x + 2} {y + 14}H{x + 100}M{x + 2} {y + 66}H{x + 100}" {s}/>'
        for i in range(6):
            yy = y + 22 + i * 8.4
            o += f'<path d="M{x + 2} {yy:.1f}H{x + 100}" stroke="{c["muted"]}" stroke-width="{.8 + i * .3:.1f}" {"class=\"hm\"" if i in (2, 3) else ""}/>'
        o += f'<circle cx="{x + 58}" cy="{y + 40}" r="5" fill="{c["red"]}"/>'
        return o
    return ""


def work(c, i, item):
    key, name, status, desc, tags, link, kind = item
    b = f'<g {d(0)}>{caps(28, 40, f"Nº {i + 1:02d}", c["red"])}{t(78, 40, status, 12.5, c["muted"], SANS, "font-style=\"italic\"")}</g>'
    b += f'<g {d(1)}>{drawing(c, kind, 312, 24)}</g>'
    b += f'<g {d(2)}>{t(26, 140, name, 32, c["ink"], SERIF)}</g>'
    for j, line in enumerate(desc):
        b += f'<g {d(3 + j)}>{t(28, 172 + j * 22, line, 14.5, c["muted"])}</g>'
    b += f'<g {d(6)}>{caps(28, 250, tags, c["ink"], 10.5)}</g>'
    b += f'<path d="M28 264H412" stroke="{c["rule"]}"/>'
    b += f'<g {d(7)}>{t(28, 286, link, 13, c["red"], SANS, "text-decoration=\"underline\"")}{t(412, 286, "→", 15, c["red"], SANS, "text-anchor=\"end\"")}</g>'
    return svg(436, 304, c, b)


def more(c, item):
    key, name, desc, tag = item
    b = f'<g {d(0)}>{t(22, 44, name, 21, c["ink"], SERIF)}</g>'
    for j, line in enumerate(desc):
        b += f'<g {d(1 + j)}>{t(22, 76 + j * 21, line, 14, c["muted"])}</g>'
    b += f'<path d="M22 128H268" stroke="{c["rule"]}"/>'
    b += f'<g {d(3)}>{caps(22, 152, tag, c["red"], 10.5)}<g class="ng">{t(268, 153, "→", 15, c["red"], SANS, "text-anchor=\"end\"")}</g></g>'
    return svg(290, 172, c, b)


def stack(c):
    h = 40 + 50 * len(STACK)
    b = ""
    for i, (group, items) in enumerate(STACK):
        y = 52 + i * 50
        b += f'<g {d(i)}>{t(44, y, group, 19, c["ink"], SERIF, "font-style=\"italic\"")}{t(232, y, items, 16, c["ink"])}</g>'
        if i < len(STACK) - 1:
            b += f'<path d="M44 {y + 20}H836" stroke="{c["rule"]}" stroke-dasharray="1 4"/>'
    return svg(880, h, c, b)


def footer(c):
    b = f'<g {d(0)}>{t(440, 64, "Cảm ơn bạn đã ghé qua.", 30, c["ink"], SERIF, "text-anchor=\"middle\" font-style=\"italic\"")}</g>'
    b += f'<g {d(1)}>{t(440, 96, "Got an idea or spotted a bug? Open an issue on any repo, I’d like to hear it.", 15, c["muted"], SANS, "text-anchor=\"middle\"")}</g>'
    b += f'<path d="M400 122h80" stroke="{c["red"]}" stroke-width="2"/>'
    return svg(880, 150, c, b)


# ---------------- BUILD ----------------
for theme, c in THEMES.items():
    out = Path(__file__).parent / "assets" / theme
    out.mkdir(parents=True, exist_ok=True)
    files = {"hero": hero(c), "about": about(c), "stack": stack(c), "footer": footer(c),
             "title-work": title(c, "Selected work", 221, "Nº 01 – 04"),
             "title-more": title(c, "Odds & ends", 202, "smaller things"),
             "title-stack": title(c, "Toolbox", 129, "what I reach for"),
             "title-activity": title(c, "Activity", 140, "updated daily")}
    files.update({k: button(c, label, sub) for k, label, sub in BUTTONS})
    files.update({f"work-{it[0]}": work(c, i, it) for i, it in enumerate(WORK)})
    files.update({f"more-{it[0]}": more(c, it) for it in MORE})
    for old in out.glob("*.svg"):
        old.unlink()
    for name, s in files.items():
        (out / f"{name}.svg").write_text(s, encoding="utf-8")
print("ok")
