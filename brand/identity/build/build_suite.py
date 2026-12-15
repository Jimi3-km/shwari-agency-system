"""Builds the Shwari Agents identity suite: logo SVGs, HTML sources for every PNG, and a render manifest.

Run:  python build_suite.py        (needs fonttools)   then   node render_suite.mjs
The mark is constructed, not drawn freehand: see ../README.md for the grid.
"""
import json
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
ID = os.path.dirname(HERE)
FONTS = os.path.join(ID, "fonts")
F600 = os.path.join(FONTS, "space-grotesk-latin-600-normal.woff")
F500 = os.path.join(FONTS, "space-grotesk-latin-500-normal.woff")

INDIGO, INK, PAPER, LIME = "#4B3BDB", "#14151F", "#F6F5F1", "#C8F169"
MUTED, SUB_D = "#6B6F85", "#A9ACC4"


# ---------- geometry -------------------------------------------------------
def text_outline(font_path, text, size, x, y, tracking=0.0, anchor="start"):
    f = TTFont(font_path)
    upm, gs, cmap, hmtx = f["head"].unitsPerEm, f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    k = size / upm
    adv = [hmtx[cmap[ord(c)]][0] * k for c in text]
    width = sum(adv) + tracking * size * (len(text) - 1)
    cx = x - width / 2 if anchor == "middle" else x
    d = []
    for c, a in zip(text, adv):
        pen = SVGPathPen(gs)
        gs[cmap[ord(c)]].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        d.append(pen.getCommands())
        cx += a + tracking * size
    return " ".join(d), width


def s_group(s_col, dot):
    """The S (two stacked arcs, ask then answer) plus the lime reply dot. Centre of S: (50,44)."""
    return (
        f'<path d="M63 31 A13 13 0 1 0 50 44 A13 13 0 1 1 42.5 67.65" fill="none" '
        f'stroke="{s_col}" stroke-width="8.5" stroke-linecap="round"/>'
        f'<circle cx="36.5" cy="57" r="4.9" fill="{dot}"/>'
    )


def bubble(tile, s_col, dot):
    return (
        f'<rect x="8" y="6" width="84" height="76" rx="26" fill="{tile}"/>'
        f'<path d="M26 74 L19 95 L47 79 Z" fill="{tile}" stroke="{tile}" stroke-width="4" stroke-linejoin="round"/>'
        + s_group(s_col, dot)
    )


def monogram_tile(tile, s_col, dot):
    return (
        f'<rect width="100" height="100" rx="24" fill="{tile}"/>'
        f'<g transform="translate(50 50) scale(1.12) translate(-50 -44)">{s_group(s_col, dot)}</g>'
    )


def svg(vb, body, label="Shwari Agents"):
    x, y, w, h = vb
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" role="img" '
            f'aria-label="{label}">{body}</svg>\n')


THEMES = {
    "color":   dict(tile=INDIGO, s=PAPER, dot=LIME,  word=INK,   sub=MUTED),   # for light backgrounds
    "reverse": dict(tile=INDIGO, s=PAPER, dot=LIME,  word=PAPER, sub=SUB_D),   # for dark backgrounds
    "mono":    dict(tile=INK,    s=PAPER, dot=PAPER, word=INK,   sub=INK),     # one colour, dark
    "white":   dict(tile=PAPER,  s=INK,   dot=INK,   word=PAPER, sub=PAPER),   # one colour, light
}

# ---------- logo files -----------------------------------------------------
def horizontal(t):
    w1, ww = text_outline(F600, "Shwari", 60, 120, 62)
    w2, _ = text_outline(F500, "AGENTS", 14, 123, 90, tracking=0.34)
    body = (f'<g transform="translate(0 5)">{bubble(t["tile"], t["s"], t["dot"])}</g>'
            f'<path d="{w1}" fill="{t["word"]}"/><path d="{w2}" fill="{t["sub"]}"/>')
    return svg((0, 0, 120 + ww + 6, 112), body)


def stacked(t):
    cx = 150
    w1, _ = text_outline(F600, "Shwari", 64, cx, 196, anchor="middle")
    w2, _ = text_outline(F500, "AGENTS", 15, cx, 232, tracking=0.34, anchor="middle")
    body = (f'<g transform="translate({cx - 50} 0)">{bubble(t["tile"], t["s"], t["dot"])}</g>'
            f'<path d="{w1}" fill="{t["word"]}"/><path d="{w2}" fill="{t["sub"]}"/>')
    return svg((0, 0, 300, 250), body)


def wordmark(t):
    w1, ww = text_outline(F600, "Shwari", 60, 6, 62)
    w2, _ = text_outline(F500, "AGENTS", 14, 9, 90, tracking=0.34)
    return svg((0, 8, ww + 12, 92), f'<path d="{w1}" fill="{t["word"]}"/><path d="{w2}" fill="{t["sub"]}"/>')


def symbol(t):
    return svg((0, 0, 100, 100), bubble(t["tile"], t["s"], t["dot"]))


MONO_THEMES = {
    "color": dict(tile=INDIGO, s=PAPER, dot=LIME),
    "ink":   dict(tile=INK, s=PAPER, dot=PAPER),
    "paper": dict(tile=PAPER, s=INK, dot=INK),
}


def monogram(t):
    return svg((0, 0, 100, 100), monogram_tile(t["tile"], t["s"], t["dot"]))


def animated_symbol():
    css = ("@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
           "@keyframes pop{0%{transform:scale(0)}70%{transform:scale(1.25)}100%{transform:scale(1)}}"
           "@keyframes rise{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}"
           ".b{animation:rise .35s cubic-bezier(.2,.7,.2,1) both}"
           ".s{stroke-dasharray:1;stroke-dashoffset:1;animation:draw .8s .25s cubic-bezier(.65,0,.35,1) forwards}"
           ".d{transform-box:fill-box;transform-origin:center;transform:scale(0);animation:pop .35s 1.05s cubic-bezier(.3,1.4,.5,1) forwards}"
           "@media (prefers-reduced-motion:reduce){.b,.s,.d{animation:none!important;stroke-dashoffset:0!important;transform:none!important;opacity:1!important}}")
    body = (f'<style>{css}</style><g class="b">'
            f'<rect x="8" y="6" width="84" height="76" rx="26" fill="{INDIGO}"/>'
            f'<path d="M26 74 L19 95 L47 79 Z" fill="{INDIGO}" stroke="{INDIGO}" stroke-width="4" stroke-linejoin="round"/></g>'
            f'<path class="s" pathLength="1" d="M63 31 A13 13 0 1 0 50 44 A13 13 0 1 1 42.5 67.65" fill="none" '
            f'stroke="{PAPER}" stroke-width="8.5" stroke-linecap="round"/>'
            f'<circle class="d" cx="36.5" cy="57" r="4.9" fill="{LIME}"/>')
    return svg((0, 0, 100, 100), body)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)


manifest = []
HTML_DIR = os.path.join(HERE, "html")


def page(name, w, h, body, css="", out=None, transparent=False):
    """Writes an HTML source and queues a PNG render of it."""
    font_css = "".join(
        f"@font-face{{font-family:'Space Grotesk';font-weight:{wt};src:url('../../fonts/space-grotesk-latin-{wt}-normal.woff')}}"
        for wt in (400, 500, 600, 700))
    html = (f"<!doctype html><meta charset='utf-8'><style>{font_css}"
            f"*{{box-sizing:border-box}}html,body{{margin:0}}body{{width:{w}px;height:{h}px;overflow:hidden;"
            f"font-family:'Space Grotesk',system-ui,sans-serif;-webkit-font-smoothing:antialiased}}{css}</style>{body}")
    p = os.path.join(HTML_DIR, name + ".html")
    write(p, html)
    manifest.append(dict(html=os.path.relpath(p, HERE).replace("\\", "/"), w=w, h=h,
                         out=os.path.relpath(out, HERE).replace("\\", "/"), transparent=transparent))


def inline(svg_text, style=""):
    return svg_text.replace("<svg ", f'<svg style="{style}" ', 1)


# ---------- 1. logos -------------------------------------------------------
LOGO = os.path.join(ID, "logo")
for tname, t in THEMES.items():
    write(os.path.join(LOGO, f"primary-horizontal-{tname}.svg"), horizontal(t))
    write(os.path.join(LOGO, f"primary-stacked-{tname}.svg"), stacked(t))
    write(os.path.join(LOGO, f"wordmark-{tname}.svg"), wordmark(t))
    write(os.path.join(LOGO, f"symbol-{tname}.svg"), symbol(t))
for tname, t in MONO_THEMES.items():
    write(os.path.join(LOGO, f"monogram-{tname}.svg"), monogram(t))
write(os.path.join(LOGO, "symbol-animated.svg"), animated_symbol())
write(os.path.join(LOGO, "favicon.svg"), symbol(THEMES["color"]))

# PNG exports (transparent) of every logo svg
png_sizes = {"primary-horizontal": (1600, None), "primary-stacked": (1200, None),
             "wordmark": (1200, None), "symbol": (1024, 1024), "monogram": (1024, 1024)}
VB = {"primary-horizontal": None, "primary-stacked": (300, 250), "wordmark": None, "symbol": (100, 100), "monogram": (100, 100)}
for fn in sorted(os.listdir(LOGO)):
    if not fn.endswith(".svg") or fn.startswith(("favicon", "symbol-animated")):
        continue
    kind = fn.rsplit("-", 1)[0]
    s = open(os.path.join(LOGO, fn), encoding="utf-8").read()
    import re
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    W = png_sizes[kind][0]
    H = round(W * vb[3] / vb[2])
    page("logo-" + fn[:-4], W, H, inline(s, f"display:block;width:{W}px;height:{H}px"),
         out=os.path.join(LOGO, fn[:-4] + ".png"), transparent=True)

# ---------- 2. favicons ----------------------------------------------------
sym = symbol(THEMES["color"])
for px in (16, 32, 48):
    page(f"favicon-{px}", px, px, inline(sym, f"display:block;width:{px}px;height:{px}px"),
         out=os.path.join(LOGO, f"favicon-{px}.png"), transparent=True)
for px, name in ((180, "apple-touch-icon"), (192, "icon-192"), (512, "icon-512")):
    body = (f'<div style="width:{px}px;height:{px}px;background:{INDIGO}">'
            f'<svg viewBox="0 0 100 100" style="width:{px}px;height:{px}px;display:block">'
            f'<g transform="translate(50 50) scale(0.95) translate(-50 -44)">{s_group(PAPER, LIME)}</g></svg></div>')
    page(name, px, px, body, out=os.path.join(LOGO, name + ".png"))

# ---------- 3. social ------------------------------------------------------
SOC = os.path.join(ID, "social")


def avatar(kind, px):
    bg = {"paper": PAPER, "ink": INK, "indigo": INDIGO}[kind]
    if kind == "indigo":
        k = px * 0.7037
        inner = (f'<svg viewBox="0 0 100 100" style="width:{k}px;height:{k}px"><g transform="translate(50 50) '
                 f'translate(-50 -44)">{s_group(PAPER, LIME)}</g></svg>')
    else:
        inner = inline(sym, f"width:{px*0.5926}px;height:{px*0.5926}px")
    return (f'<div style="width:{px}px;height:{px}px;background:{bg};display:grid;place-items:center">{inner}</div>')


for kind in ("paper", "ink", "indigo"):  # master avatars; everything sits inside the central 70% for circle crops
    page(f"avatar-{kind}", 1080, 1080, avatar(kind, 1080), out=os.path.join(SOC, "avatars", f"avatar-{kind}-1080.png"))

PROFILES = [("instagram", "profile", 1080, "indigo"), ("facebook", "profile", 720, "indigo"),
            ("linkedin", "logo", 400, "paper"), ("x", "profile", 400, "indigo"), ("whatsapp", "profile", 640, "indigo")]
for plat, nm, px, kind in PROFILES:
    page(f"{plat}-{nm}", px, px, avatar(kind, px), out=os.path.join(SOC, plat, f"{nm}-{px}.png"))

ART = (f'<svg viewBox="0 0 100 100" style="position:absolute;left:-4%;top:-28%;height:170%;opacity:.07">'
       f'<g transform="translate(50 50) translate(-50 -44)">{s_group(PAPER, PAPER)}</g></svg>')
COVER_CSS = (f".c{{position:relative;width:100%;height:100%;overflow:hidden;color:{PAPER};"
             f"background:radial-gradient(110% 150% at 88% 10%,rgba(75,59,219,.6),rgba(20,21,31,0) 58%),{INK}}}"
             f".t{{white-space:nowrap;position:absolute;font-weight:600;letter-spacing:-.02em;line-height:1.02}}"
             f".t span{{color:{LIME}}}.s{{white-space:nowrap;position:absolute;color:{SUB_D};font-weight:500}}"
             f".u{{white-space:nowrap;position:absolute;color:{PAPER};font-weight:500;letter-spacing:.02em;opacity:.85}}")


def cover(name, w, h, left, out, center=False):
    fs = h * 0.19
    align = "text-align:center;transform:translateX(-50%);" if center else ""
    body = (f'<div class="c">{ART}'
            f'<div class="t" style="left:{left};top:{h*0.22}px;font-size:{fs}px;{align}">Ads that get<br><span>answered.</span></div>'
            f'<div class="s" style="left:{left};top:{h*0.22 + fs*2.25}px;font-size:{h*0.058}px;{align}">'
            f'Ad videos plus AI agents that answer your customers.</div>'
            f'<div class="u" style="left:{left};top:{h*0.22 + fs*2.25 + h*0.11}px;font-size:{h*0.05}px;{align}">'
            f'ai.tryavora.space/b/shwari</div></div>')
    page(name, w, h, body, COVER_CSS, out=out)


cover("cover-x", 1500, 500, "46%", os.path.join(SOC, "x", "header-1500x500.png"))
cover("cover-facebook", 1702, 630, "50%", os.path.join(SOC, "facebook", "cover-1702x630.png"), center=True)
cover("cover-linkedin-personal", 1584, 396, "46%", os.path.join(SOC, "linkedin", "personal-banner-1584x396.png"))
cover("cover-linkedin-page", 4200, 700, "40%", os.path.join(SOC, "linkedin", "page-cover-4200x700.png"))
cover("cover-linkedin-page-jpg", 4200, 700, "40%", os.path.join(SOC, "linkedin", "page-cover-4200x700.jpg"))


def post_like(w, h, top_pad, headline_top, fs, name, out):
    body = (f'<div style="position:relative;width:{w}px;height:{h}px;background:radial-gradient(100% 70% at 90% 0%,rgba(75,59,219,.55),rgba(20,21,31,0) 60%),{INK};color:{PAPER}">'
            + inline(sym, f"position:absolute;left:84px;top:{top_pad}px;width:150px;height:150px")
            + f'<div style="position:absolute;left:84px;top:{headline_top}px;font-size:{fs}px;line-height:1.04;font-weight:600;letter-spacing:-.03em">'
              f'Your ads bring<br>the messages.<br><span style="color:{LIME}">Shwari<br>answers them.</span></div>'
              f'<div style="position:absolute;left:84px;bottom:{top_pad}px;font-size:34px;color:{SUB_D};font-weight:500;letter-spacing:.02em">ai.tryavora.space/b/shwari</div></div>')
    page(name, w, h, body, out=out)


post_like(1080, 1350, 84, 430, 116, "post-4x5", os.path.join(SOC, "instagram", "post-1080x1350.png"))
post_like(1080, 1920, 250, 700, 116, "story-9x16", os.path.join(SOC, "instagram", "story-1080x1920.png"))  # 250 px top/bottom kept clear of app UI

# ---------- 4. applications (stress tests) ---------------------------------
APP = os.path.join(ID, "applications")
hz = horizontal(THEMES["color"])
card_front = (f'<div style="width:1050px;height:600px;background:{PAPER};position:relative">'
              + inline(hz, "position:absolute;left:84px;top:84px;width:420px") + '</div>')
card_back = (f'<div style="width:1050px;height:600px;background:{INDIGO};position:relative;color:{PAPER}">'
             f'<svg viewBox="0 0 100 100" style="position:absolute;right:-60px;top:-110px;height:620px;opacity:.14"><g transform="translate(50 50) translate(-50 -44)">{s_group(PAPER, PAPER)}</g></svg>'
             f'<div style="position:absolute;left:84px;bottom:84px;line-height:1.5"><div style="font-size:44px;font-weight:600;letter-spacing:-.01em">James Koikai</div>'
             f'<div style="font-size:26px;color:{LIME};font-weight:500">Founder</div>'
             f'<div style="font-size:24px;margin-top:22px;opacity:.92">ai.tryavora.space/b/shwari</div>'
             f'<div style="font-size:24px;opacity:.92">Nairobi, Kenya</div></div></div>')
page("card-front", 1050, 600, card_front, out=os.path.join(APP, "business-card-front.png"))
page("card-back", 1050, 600, card_back, out=os.path.join(APP, "business-card-back.png"))

sig = (f'<div style="width:900px;height:260px;background:#fff;padding:40px 48px;display:flex;gap:32px;align-items:flex-start;color:{INK}">'
       + inline(sym, "width:104px;height:104px;flex:none")
       + f'<div style="font-size:23px;line-height:1.5"><div style="font-weight:600;font-size:28px">James Koikai, Shwari Agents</div>'
         f'<div style="color:{MUTED}">1035 Western Heights, Karuna Road, Nairobi 00100, Kenya</div>'
         f'<div style="color:{INDIGO};font-weight:500">ai.tryavora.space/b/shwari</div>'
         f'<div style="color:{MUTED};font-size:19px">Reply "no" and I will not email again.</div></div></div>')
page("email-signature", 900, 260, sig, out=os.path.join(APP, "email-signature.png"))

# ---------- 5. contact sheet -----------------------------------------------
def cell(bg, svg_text, w, label, fg):
    return (f'<div style="background:{bg};border-radius:20px;padding:36px;display:flex;flex-direction:column;align-items:center;'
            f'justify-content:center;gap:18px;min-height:240px">{inline(svg_text, f"width:{w}px;height:auto")}'
            f'<div style="font-size:15px;color:{fg};letter-spacing:.08em;text-transform:uppercase">{label}</div></div>')


def small_row(bg, fg):
    cells = "".join(f'<div style="text-align:center;color:{fg};font-size:12px">{inline(sym, f"width:{px}px;height:{px}px;display:block;margin:0 auto 6px")}{px}px</div>' for px in (16, 24, 32, 48, 64))
    return f'<div style="background:{bg};border-radius:20px;padding:36px;display:flex;gap:36px;align-items:flex-end;justify-content:center">{cells}</div>'


sheet = (f'<div style="width:1800px;padding:56px;background:#E9E7E0">'
         f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">'
         + cell(PAPER, horizontal(THEMES["color"]), 400, "Primary, horizontal", MUTED)
         + cell(INK, horizontal(THEMES["reverse"]), 400, "Primary, reverse", SUB_D)
         + cell("#FFFFFF", stacked(THEMES["color"]), 250, "Primary, stacked", MUTED)
         + cell(PAPER, wordmark(THEMES["color"]), 300, "Wordmark", MUTED)
         + cell(INK, wordmark(THEMES["reverse"]), 300, "Wordmark, reverse", SUB_D)
         + cell(INDIGO, wordmark(THEMES["white"]), 300, "Wordmark, one colour on indigo", PAPER)
         + cell(PAPER, symbol(THEMES["color"]), 150, "Symbol", MUTED)
         + cell(INK, symbol(THEMES["reverse"]), 150, "Symbol, reverse", SUB_D)
         + cell("#FFFFFF", symbol(THEMES["mono"]), 150, "Symbol, one colour", MUTED)
         + cell(PAPER, monogram(MONO_THEMES["color"]), 150, "Monogram", MUTED)
         + cell(INK, monogram(MONO_THEMES["paper"]), 150, "Monogram, paper", SUB_D)
         + cell(INDIGO, monogram(MONO_THEMES["ink"]), 150, "Monogram, ink on indigo", PAPER)
         + f'</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:24px">'
         + small_row(PAPER, MUTED) + small_row(INK, SUB_D) + '</div></div>')
page("logo-sheet", 1800, 1445, sheet, out=os.path.join(ID, "logo-sheet.png"))


# ---------- 6. visual platform tests ---------------------------------------
TEST = os.path.join(SOC, "_tests")
rel = lambda p: "../../" + os.path.relpath(p, ID).replace("\\", "/")
imgs = [("Instagram", os.path.join(SOC, "instagram", "profile-1080.png")), ("Facebook", os.path.join(SOC, "facebook", "profile-720.png")),
        ("LinkedIn", os.path.join(SOC, "linkedin", "logo-400.png")), ("X", os.path.join(SOC, "x", "profile-400.png")),
        ("WhatsApp", os.path.join(SOC, "whatsapp", "profile-640.png")),
        ("Avatar, paper", os.path.join(SOC, "avatars", "avatar-paper-1080.png")), ("Avatar, ink", os.path.join(SOC, "avatars", "avatar-ink-1080.png"))]
row = lambda bg, fg, px, circle: "".join(
    f'<div style="text-align:center;color:{fg};font-size:13px"><img src="{rel(p)}" style="width:{px}px;height:{px}px;display:block;margin:0 auto 8px;'
    f'border-radius:{"50%" if circle else "0"}"> {n}</div>' for n, p in imgs)
ct = (f'<div style="width:2000px;padding:40px;background:{PAPER};color:{INK}">'
      f'<div style="font-size:18px;margin-bottom:14px">Circle crop at 320 px</div><div style="display:flex;gap:28px">{row(PAPER, MUTED, 200, True)}</div>'
      f'<div style="font-size:18px;margin:26px 0 14px">Circle crop at 110 px</div><div style="display:flex;gap:28px">{row(PAPER, MUTED, 110, True)}</div>'
      f'<div style="font-size:18px;margin:26px 0 14px">Circle crop at 40 px (comments, lists)</div><div style="display:flex;gap:28px;align-items:flex-end">{row(PAPER, MUTED, 40, True)}</div>'
      f'<div style="background:{INK};padding:26px;margin-top:26px;border-radius:12px"><div style="font-size:18px;color:{SUB_D};margin-bottom:14px">Dark mode, circle crop at 110 px</div>'
      f'<div style="display:flex;gap:28px">{row(INK, SUB_D, 110, True)}</div></div></div>')
page("test-circle-crops", 2000, 940, ct, out=os.path.join(TEST, "test-circle-crops.png"))


def zone(label, x, y, w, h, kind):
    col = "rgba(255,80,80,.55)" if kind == "avoid" else "rgba(0,0,0,.6)"
    return (f'<div style="position:absolute;left:{x}%;top:{y}%;width:{w}%;height:{h}%;background:{col};color:#fff;font-size:22px;'
            f'display:grid;place-items:center;text-align:center;padding:6px">{label}</div>')


def over(title, p, w, h, zones, show_w):
    k = show_w / w
    return (f'<div style="margin-bottom:34px"><div style="font-size:20px;margin-bottom:8px">{title}</div>'
            f'<div style="position:relative;width:{show_w}px;height:{h*k}px"><img src="{rel(p)}" style="width:100%;height:100%;display:block">{"".join(zones)}</div></div>')


zones_html = (
    over("Facebook cover 1702 x 630: grey = cropped on mobile (about 16:9 of the height)", os.path.join(SOC, "facebook", "cover-1702x630.png"), 1702, 630,
         [zone("cropped on mobile", 0, 0, 13.7, 100, "crop"), zone("cropped on mobile", 86.3, 0, 13.7, 100, "crop")], 1500)
    + over("X header 1500 x 500: red = approximate profile photo overlap (not an official figure)", os.path.join(SOC, "x", "header-1500x500.png"), 1500, 500,
           [zone("avatar zone (approx.)", 0, 40, 30, 60, "avoid")], 1500)
    + over("LinkedIn personal banner 1584 x 396: red = approximate profile photo overlap", os.path.join(SOC, "linkedin", "personal-banner-1584x396.png"), 1584, 396,
           [zone("avatar zone (approx.)", 0, 35, 26, 65, "avoid")], 1500)
    + over("LinkedIn page cover 4200 x 700: red = approximate logo overlap", os.path.join(SOC, "linkedin", "page-cover-4200x700.png"), 4200, 700,
           [zone("logo zone (approx.)", 0, 40, 16, 60, "avoid")], 1500))
page("test-cover-safe-zones", 1580, 2030, f'<div style="padding:40px;background:{PAPER};color:{INK}">{zones_html}</div>',
     out=os.path.join(TEST, "test-cover-safe-zones.png"))


# ---------- 7. Instagram profile with the name ------------------------------
# Icon kept at the same size as the plain avatar and moved up to make room; the name sits low but inside the circle crop.
name_d, name_w = text_outline(F600, "Shwari Agents", 96, 540, 842, tracking=0.012, anchor="middle")
ig_mono = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080" style="display:block">'
           f'<rect width="1080" height="1080" fill="{INDIGO}"/>'
           f'<g transform="translate(540 455) scale(7.6) translate(-50 -44)">{s_group(PAPER, LIME)}</g>'
           f'<path d="{name_d}" fill="{PAPER}"/></svg>')
name_d2, _ = text_outline(F600, "Shwari Agents", 96, 540, 884, tracking=0.012, anchor="middle")
ig_bubble = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080" style="display:block">'
             f'<rect width="1080" height="1080" fill="{PAPER}"/>'
             f'<g transform="translate(540 440) scale(6.4) translate(-50 -51)">{bubble(INDIGO, PAPER, LIME)}</g>'
             f'<path d="{name_d2}" fill="{INK}"/></svg>')
page("instagram-profile-name-indigo", 1080, 1080, ig_mono, out=os.path.join(SOC, "instagram", "profile-with-name-indigo-1080.png"))
page("instagram-profile-name-paper", 1080, 1080, ig_bubble, out=os.path.join(SOC, "instagram", "profile-with-name-paper-1080.png"))
ig_imgs = [("Indigo", os.path.join(SOC, "instagram", "profile-with-name-indigo-1080.png")),
           ("Paper", os.path.join(SOC, "instagram", "profile-with-name-paper-1080.png"))]
rowi = lambda bg, fg, px: "".join(
    f'<div style="text-align:center;color:{fg};font-size:13px"><img src="{rel(pp)}" style="width:{px}px;height:{px}px;display:block;margin:0 auto 8px;border-radius:50%"> {n} {px}px</div>' for n, pp in ig_imgs)
igt = (f'<div style="width:1500px;padding:36px;background:{PAPER};color:{INK}"><div style="display:flex;gap:40px;align-items:flex-end">{rowi(PAPER, MUTED, 320)}{rowi(PAPER, MUTED, 110)}{rowi(PAPER, MUTED, 64)}{rowi(PAPER, MUTED, 40)}</div>'
       f'<div style="background:{INK};margin-top:26px;padding:26px;border-radius:12px;display:flex;gap:40px;align-items:flex-end">{rowi(INK, SUB_D, 110)}{rowi(INK, SUB_D, 64)}</div></div>')
page("test-instagram-name", 1500, 640, igt, out=os.path.join(TEST, "test-instagram-name.png"))

write(os.path.join(HERE, "manifest.json"), json.dumps(manifest, indent=1))
print("html pages:", len(manifest))
