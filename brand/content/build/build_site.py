"""Booking-website images: one 1200x833 card per service and a 2400x900 hero banner, in the Shwari brand.
Run:  python build_site.py && MANIFEST=manifest_site.json node render.mjs
No prices, results or testimonials in the pictures."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(HERE, "html_site")
os.makedirs(HTML, exist_ok=True)
os.makedirs(os.path.join(os.path.dirname(HERE), "website"), exist_ok=True)

INK, INDIGO, PAPER, LIME, SLATE, MIST = "#14151F", "#4B3BDB", "#F6F5F1", "#C8F169", "#6B6F85", "#A9ACC4"
S_PATH = "M63 31 A13 13 0 1 0 50 44 A13 13 0 1 1 42.5 67.65"
FONT = "../../../identity/fonts/space-grotesk-latin-%d-normal.woff"
manifest = []


def box(x, y, w, h, style="", inner=""):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>'


def text(x, y, t, size, color, weight=700, extra=""):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;font-weight:{weight};font-size:{size}px;line-height:1.04;'
            f'letter-spacing:-.025em;color:{color};white-space:nowrap;{extra}">{t}</div>')


def mark(x, y, px):
    return (f'<svg viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px;width:{px}px;height:{px}px">'
            f'<rect x="8" y="6" width="84" height="76" rx="26" fill="{INDIGO}"/><polygon points="26,74 19,95 47,79" fill="{INDIGO}"/>'
            f'<path d="{S_PATH}" fill="none" stroke="{PAPER}" stroke-width="8.5" stroke-linecap="round"/><circle cx="36.5" cy="57" r="4.9" fill="{LIME}"/></svg>')


def play(x, y, d, bg=LIME, fg=INK):
    return box(x, y, d, d, f"border-radius:50%;background:{bg}",
               f'<svg viewBox="0 0 10 10" style="width:100%;height:100%"><path d="M4 3 L7.2 5 L4 7 Z" fill="{fg}"/></svg>')


def lines(x, y, widths, color, gap=30, h=14):
    return "".join(box(x, y + i * gap, w, h, f"border-radius:{h}px;background:{color}") for i, w in enumerate(widths))


def video(x, y, w, h, bg, caption=True):
    inner = play((w - w * .42) / 2, h * .3, w * .42)
    if caption:
        inner += lines(w * .14, h * .72, [w * .72, w * .5], "#F6F5F1cc", gap=h * .075, h=max(8, h * .028))
    return box(x, y, w, h, f"border-radius:{w * .14}px;background:{bg};border:3px solid #ffffff2e;box-shadow:0 30px 60px #0006", inner)


def bubble(x, y, w, h, bg, fg, t, size=32, tail="left"):
    r = "30px 30px 30px 8px" if tail == "left" else "30px 30px 8px 30px"
    return box(x, y, w, h, f"border-radius:{r};background:{bg};color:{fg};font-weight:600;font-size:{size}px;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px #0004", t)


def page(name, bg, glow, body, w=1200, h=833, mark_color=PAPER):
    faces = "".join(f'@font-face{{font-family:"SG";font-weight:{x};src:url("{FONT % x}") format("woff")}}' for x in (400, 500, 600, 700))
    wm = (f'<svg viewBox="0 0 100 100" style="position:absolute;width:{h * 1.3}px;height:{h * 1.3}px;right:{-h * .42}px;top:{h * .12}px;opacity:.06;transform:rotate(-10deg)">'
          f'<path d="{S_PATH}" fill="none" stroke="{mark_color}" stroke-width="8.5" stroke-linecap="round"/></svg>')
    html = (f'<!doctype html><meta charset="utf-8"><style>{faces}*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{w}px;height:{h}px;overflow:hidden;background:{bg}}}'
            f'body{{position:relative;font-family:"SG",Arial,sans-serif}}</style>'
            f'<div style="position:absolute;inset:0;background:radial-gradient(60% 55% at 85% 8%,{glow},transparent 72%)"></div>{wm}{body}')
    open(os.path.join(HTML, name + ".html"), "w", encoding="utf-8").write(html)
    manifest.append({"html": f"html_site/{name}.html", "out": f"../website/{name}.jpg", "w": w, "h": h})


# 1. 20-minute setup call: a calendar with one booked slot and a chat bubble.
cells = "".join(box(40 + c * 74, 120 + r * 74, 58, 58, f"border-radius:16px;background:{INDIGO if (r, c) == (1, 3) else '#14151F12'}") for r in range(4) for c in range(6))
page("setup-call", INK, "#4B3BDBdd",
     mark(80, 70, 96) + text(80, 230, "Setup", 108, PAPER) + text(80, 350, "call", 108, LIME) + text(84, 500, "20 minutes, free", 40, MIST, 500)
     + box(610, 150, 510, 450, f"border-radius:40px;background:{PAPER};box-shadow:0 40px 80px #0007",
           text(40, 38, "Pick a time", 40, INK) + cells)
     + bubble(500, 620, 420, 108, LIME, INK, "See you then", 36))

# 2. Ads that get answered: four ad videos and a reply.
page("ads-that-get-answered", INDIGO, "#7B6DF0cc",
     text(80, 80, "Ads that get", 92, PAPER) + text(80, 182, "answered.", 92, LIME)
     + "".join(video(80 + i * 218, 350 - (i % 2) * 34, 190, 338, c) for i, c in enumerate([INK, "#242640", INK, "#242640"]))
     + bubble(866, 120, 270, 104, PAPER, INK, "Is it open?", 32)
     + bubble(900, 610, 240, 104, LIME, INK, "Yes, we are", 30, "right"))

# 3. Free 15-second sample ad: one large video with a timer.
page("free-sample-ad", INK, "#4B3BDBdd",
     mark(80, 70, 96) + text(80, 230, "Free", 108, LIME) + text(80, 350, "sample ad", 108, PAPER) + text(84, 500, "15 seconds, made for you", 40, MIST, 500)
     + video(730, 66, 390, 693, INDIGO)
     + bubble(690, 108, 160, 90, LIME, INK, "0:15", 40))

# 4. Shwari only: a booking page and a chat that answers.
site = (box(0, 0, 640, 56, "background:#14151F14", "".join(box(24 + i * 30, 20, 16, 16, f"border-radius:50%;background:{SLATE}88") for i in range(3)))
        + box(30, 84, 580, 190, f"border-radius:22px;background:{INK}", lines(150, 55, [280, 200], "#F6F5F1cc", gap=34, h=18) + box(220, 125, 140, 36, f"border-radius:12px;background:{INDIGO}"))
        + "".join(box(30 + i * 198, 300, 184, 200, "border-radius:20px;background:#14151F0d;border:2px solid #14151F18",
                      box(16, 16, 148, 80, f"border-radius:14px;background:{INDIGO}33") + lines(16, 114, [130, 90], "#6B6F8566", gap=26, h=12)) for i in range(3)))
page("shwari-only", PAPER, "#DAD6FA",
     mark(70, 56, 88) + text(180, 70, "Your page, and agents", 52, INK) + text(180, 130, "that answer.", 52, INDIGO)
     + box(70, 240, 640, 530, "border-radius:34px;background:#fff;overflow:hidden;box-shadow:0 40px 80px #14151f2a", site)
     + bubble(750, 300, 380, 108, "#fff", INK, "Can I book today?")
     + bubble(780, 450, 370, 108, INDIGO, PAPER, "Yes. Pick a time.", tail="right")
     + bubble(750, 600, 300, 108, LIME, INK, "Booked"), mark_color=INK)

# Hero: decoration at the sides only, the website puts its own words in the middle.
page("hero", INK, "#4B3BDBcc",
     video(90, 130, 250, 444, INDIGO) + video(380, 380, 190, 338, "#242640")
     + bubble(1900, 150, 370, 120, PAPER, INK, "Can I book?", 42)
     + bubble(2000, 330, 320, 120, INDIGO, PAPER, "Yes, pick a time", 36, "right")
     + bubble(1860, 520, 240, 120, LIME, INK, "Booked", 42),
     w=2400, h=900)

json.dump(manifest, open(os.path.join(HERE, "manifest_site.json"), "w", encoding="utf-8"), indent=1)
print(len(manifest), "pages")
