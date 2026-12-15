"""Builds the January 2027 Shwari Agents post set (1 to 10 January): 12 image posts (4:5, 1080x1350 JPEG), the website hero banner
(2400x900 JPEG), and posts.json (captions, dates, media, what each is about). Reels are rendered by launch-video/client-ads/make-reel.mjs.
Run:  python build_posts.py && node render.mjs
Copy rules: brand/CLAIMS.md and the shwari-marketing skill. No prices, no percentages, no results, no 24/7, no testimonials."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "january-2027")
HTML = os.path.join(HERE, "html_jan")
os.makedirs(HTML, exist_ok=True)
os.makedirs(os.path.join(OUT, "images"), exist_ok=True)
os.makedirs(os.path.join(OUT, "banner"), exist_ok=True)

INK, INDIGO, PAPER, LIME, SLATE, MIST = "#14151F", "#4B3BDB", "#F6F5F1", "#C8F169", "#6B6F85", "#A9ACC4"
S_PATH = "M63 31 A13 13 0 1 0 50 44 A13 13 0 1 1 42.5 67.65"
URL = "ai.tryavora.space/b/shwari"
FONT = "../../../identity/fonts/space-grotesk-latin-%d-normal.woff"
manifest = []


def sym(bubble, s, dot, px):
    return (f'<svg viewBox="0 0 100 100" width="{px}" height="{px}"><rect x="8" y="6" width="84" height="76" rx="26" fill="{bubble}"/>'
            f'<polygon points="26,74 19,95 47,79" fill="{bubble}"/><path d="{S_PATH}" fill="none" stroke="{s}" stroke-width="8.5" stroke-linecap="round"/>'
            f'<circle cx="36.5" cy="57" r="4.9" fill="{dot}"/></svg>')


def css(bg, fg, hi, w, h):
    faces = "".join(f'@font-face{{font-family:"SG";font-weight:{x};src:url("{FONT % x}") format("woff")}}' for x in (400, 500, 600, 700))
    return (faces + f'*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{w}px;height:{h}px;overflow:hidden;background:{bg}}}'
            f'body{{position:relative;font-family:"SG",Arial,sans-serif;color:{fg}}}.hi{{color:{hi}}}'
            f'.top{{position:absolute;left:84px;right:84px;top:76px;display:flex;align-items:center;justify-content:space-between}}'
            f'.brand{{display:flex;align-items:center;gap:18px;font-weight:700;font-size:25px;letter-spacing:.3em}}'
            f'.tag{{font-weight:600;font-size:22px;letter-spacing:.2em;padding:12px 22px;border-radius:40px;border:2px solid {fg}55}}'
            f'.foot{{position:absolute;left:84px;right:84px;bottom:70px;display:flex;align-items:center;justify-content:space-between;font-weight:500;font-size:30px}}'
            f'.foot i{{display:block;width:140px;height:6px;border-radius:3px;background:{hi}}}')


THEMES = {
    "ink": dict(bg=INK, fg=PAPER, hi=LIME, sub=MIST, mark=(INDIGO, PAPER, LIME), glow=INDIGO),
    "indigo": dict(bg=INDIGO, fg=PAPER, hi=LIME, sub="#D7D3FA", mark=(PAPER, INDIGO, INDIGO), glow="#7B6DF0"),
    "paper": dict(bg=PAPER, fg=INK, hi=INDIGO, sub=SLATE, mark=(INDIGO, PAPER, LIME), glow="#DAD6FA"),
}


def deco(t, kind):
    th = THEMES[t]
    wm = f'<svg viewBox="0 0 100 100" style="position:absolute;width:1300px;height:1300px;right:-420px;top:{ {"a":330,"b":470,"c":260}[kind]}px;opacity:{0.07 if t != "paper" else 0.06};transform:rotate(-10deg)"><path d="{S_PATH}" fill="none" stroke="{th["fg"]}" stroke-width="8.5" stroke-linecap="round"/></svg>'
    glow = f'<div style="position:absolute;inset:0;background:radial-gradient(60% 38% at 82% 10%,{th["glow"]}{"cc" if t=="ink" else "88"},transparent 70%)"></div>'
    return glow + wm


def page(name, theme, tag, body, kind="a", w=1080, h=1350):
    th = THEMES[theme]
    html = (f'<!doctype html><meta charset="utf-8"><style>{css(th["bg"], th["fg"], th["hi"], w, h)}{body["css"]}</style>'
            f'{deco(theme, kind)}<div class="top"><div class="brand">{sym(*th["mark"], 62)}<span>SHWARI AGENTS</span></div><div class="tag">{tag}</div></div>'
            f'{body["html"]}<div class="foot"><span>{URL}</span><i></i></div>')
    open(os.path.join(HTML, name + ".html"), "w", encoding="utf-8").write(html)
    manifest.append({"html": f"html_jan/{name}.html", "out": f"../january-2027/images/{name}.jpg", "w": w, "h": h})


def head(lines, size=132, sub=None, subsize=44, top=250, hi=()):
    t = "".join(f'<div class="{"hi" if i in hi else ""}">{l}</div>' for i, l in enumerate(lines))
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return dict(css=f'.h{{position:absolute;left:84px;right:84px;top:{top}px;font-weight:700;font-size:{size}px;line-height:1.02;letter-spacing:-.03em}}'
                    f'.sub{{margin-top:44px;font-weight:500;font-size:{subsize}px;line-height:1.3;letter-spacing:0;color:var(--sub);max-width:880px}}',
                html=f'<div class="h">{t}{s}</div>')


def withvars(theme, b):
    b["css"] = f':root{{--sub:{THEMES[theme]["sub"]}}}' + b["css"]
    return b


def lst(items, top=640, numbered=False, gap=None, size=None, theme="paper"):
    th = THEMES[theme]
    n = len(items)
    # Size the rows so the list always ends above the footer (y 1190).
    size = size or (44 if n <= 4 else 40)
    pad = 24 if n <= 4 else 18
    gap = gap or (22 if n <= 4 else 16)
    rows = "".join(
        f'<div class="row"><b>{i + 1 if numbered else ""}</b><span>{x}</span></div>' for i, x in enumerate(items))
    c = (f'.list{{position:absolute;left:84px;right:84px;top:{top}px;display:flex;flex-direction:column;gap:{gap}px}}'
         f'.row{{display:flex;align-items:center;gap:30px;padding:{pad}px 36px;border-radius:30px;background:{th["fg"]}{"0d" if theme=="paper" else "14"};border:2px solid {th["fg"]}{"18" if theme=="paper" else "2a"};font-weight:600;font-size:{size}px;line-height:1.15;letter-spacing:-.01em}}'
         f'.row b{{flex:none;display:flex;align-items:center;justify-content:center;width:66px;height:66px;border-radius:50%;background:{th["hi"]};color:{PAPER if theme=="paper" else INK};font-size:34px}}'
         f'.row b:empty{{width:22px;height:22px;background:{th["hi"]}}}')
    return dict(css=c, html=f'<div class="list">{rows}</div>')


def merge(a, b):
    return dict(css=a["css"] + b["css"], html=a["html"] + b["html"])


posts = []


def add(pid, date, kind, theme, tag, body, caption, about, platforms=("instagram", "facebook"), service=None, **kw):
    if kind == "image":
        page(pid, theme, tag, body, **kw)
    posts.append(dict(id=pid, date=date, kind=kind, media=(f"images/{pid}.jpg" if kind == "image" else f"reels/{pid}.mp4"),
                      caption=caption, about=about, platforms=list(platforms), service=service))


TAGS = "#ShwariAgents #SmallBusiness #AIagents"

os.makedirs(os.path.join(OUT, "reels"), exist_ok=True)
CTA = "Book a free 20-minute setup call: " + URL + "\n\n" + TAGS
END = {"len": 3.4, "tag": "Ads that get answered.", "cta": "Book a free 20-minute setup call", "url": URL}
REELS = {}


def reel(rid, date, scenes, caption, about, service=None):
    REELS[rid] = {"scenes": scenes, "end": END}
    posts.append(dict(id=rid, date=date, kind="reel", media=f"reels/{rid}.mp4", caption=caption, about=about,
                      platforms=["instagram", "facebook"], service=service))


# ---- 1 to 10 January 2027: six images and four Reels, one a day -----------------------------------------------------
add("j01-happy-new-year", "2027-01-01", "image", "ink", "NEW YEAR",
    withvars("ink", head(["Happy", "new year."], 190, "Here is to ads that get answered.", 54, hi=(1,), top=360)),
    "Happy new year from Shwari Agents.\n\nHere is to ads that get answered: ad videos made to your liking, and AI agents that answer the people who reply.\n\n" + CTA,
    "New year greeting, 1 January.")

reel("j02-whats-in-your-ad", "2027-01-02",
     [{"kicker": "Your ad video shows", "lines": ["Your", "product."], "len": 2.4},
      {"lines": ["Your", "price."], "len": 2.2},
      {"lines": ["One clear", "next step."], "hi": [1], "sub": "Made to your liking, before you pay.", "len": 3.4}],
     "What goes in your ad video?\n\nYour product, your price and one clear next step. We make it to your liking, and you can ask for changes to the product, the words, the voice or the look before you pay.\n\n" + CTA + " #AdVideos",
     "Reel: what an ad video shows, and that it is made to your liking.", service="Free 15-second sample ad")

add("j03-do-i-need-a-website", "2027-01-03", "image", "indigo", "QUESTIONS",
    withvars("indigo", head(["Do I need", "a website", "first?"], 150, "No. Your own booking page comes with every Shwari account, free.", 52, hi=(2,), top=300)),
    "Do I need a website first?\n\nNo. Every Shwari account comes with its own booking page. Add your services, your photos and your booking style, then share the link.\n\nSee ours: " + URL + "\n\n" + TAGS,
    "FAQ: a free booking page comes with the account, so no website is needed first.")

add("j04-your-monday", "2027-01-04", "image", "paper", "THE WEEK",
    merge(withvars("paper", head(["Your Monday,", "in three", "steps."], 124, None, top=250, hi=(2,))),
          lst(["Check your new leads", "Verify the payments customers claimed", "Approve this week's posts"], top=680, numbered=True)),
    "Your Monday, in three steps.\n\nCheck your new leads. Verify the payments customers claimed. Approve this week's posts. Your agents handle the first reply, and you stay in charge.\n\n" + CTA,
    "A simple weekly routine: leads, payment checks, post approval.")

reel("j05-your-rules", "2027-01-05",
     [{"kicker": "1 · You set", "lines": ["The", "catalogue."], "len": 2.4},
      {"kicker": "2 · You can", "lines": ["Take over", "any chat."], "hi": [1], "len": 2.6},
      {"kicker": "3 · You confirm", "lines": ["Every", "payment."], "hi": [1], "sub": "No agent marks a payment as paid.", "len": 3.2}],
     "Your agents, your rules.\n\nYou set the catalogue they answer from. You can take over any chat. You confirm every payment, because no Shwari agent marks a payment as paid.\n\n" + CTA,
     "Reel: the owner sets the catalogue, can take over, and confirms every payment.")

add("j06-what-a-good-ad-has", "2027-01-06", "image", "paper", "AD TIPS",
    merge(withvars("paper", head(["What a good", "ad video", "has."], 124, None, top=250, hi=(2,))),
          lst(["A clear first line", "One product, shown well", "Captions on screen", "One next step"], top=660)),
    "What a good ad video has.\n\nA clear first line. One product, shown well. Captions on screen. One next step for the customer.\n\nWe build ad videos to your liking, and you can ask for changes before you pay. Start with a free 15-second sample: " + URL + "\n\n" + TAGS + " #AdVideos",
    "Four things a good ad video has, and the free sample offer.", service="Free 15-second sample ad")

reel("j07-the-first-reply", "2027-01-07",
     [{"kicker": "Without help", "lines": ["You answer", "every message."], "len": 3.0},
      {"kicker": "With Shwari", "lines": ["Agents take", "the first reply."], "hi": [1], "len": 3.0},
      {"lines": ["You step in", "when it matters."], "hi": [1], "sub": "And you confirm every payment.", "len": 3.2}],
     "Who takes the first reply?\n\nYour Shwari agents answer from your catalogue. You step in when it matters, and you confirm every payment yourself.\n\n" + CTA,
     "Reel: agents take the first reply, the owner steps in and confirms payments.")

add("j08-order-to-receipt", "2027-01-08", "image", "indigo", "INVOICES",
    withvars("indigo", head(["From order", "to receipt."], 150, "Agents record the order and send the invoice. After you verify the payment, a receipt follows.", 50, hi=(1,), top=320)),
    "From order to receipt.\n\nYour Shwari agents record the order and send the invoice. After you verify the payment, the customer gets a confirmation and a PDF receipt.\n\nMeet the agents: " + URL + "\n\n" + TAGS,
    "Order, invoice, then receipt after the owner verifies payment.")

reel("j09-where-customers-write", "2027-01-09",
     [{"kicker": "Where customers write", "lines": ["Web chat", "and Telegram."], "len": 3.0},
      {"kicker": "With Meta's approval", "lines": ["WhatsApp,", "Instagram,", "Messenger."], "hi": [2], "len": 3.6},
      {"lines": ["One inbox", "for all of it."], "hi": [1], "len": 2.8}],
     "Where your customers write.\n\nShwari agents answer on web chat and Telegram, and with Meta's approval on WhatsApp, Instagram and Messenger. Everything lands in one inbox.\n\n" + CTA,
     "Reel: the channels, with the Meta approval note.")

add("j10-free-setup-call", "2027-01-10", "image", "ink", "SETUP CALL",
    merge(withvars("ink", head(["A free 20-minute", "setup call."], 100, None, top=250, hi=(1,))),
          lst(["Your business and catalogue", "Which channels to connect", "How your agents should answer", "A free 15-second sample ad"], top=620, theme="ink")),
    "A free 20-minute setup call.\n\nWe cover your business and catalogue, which channels to connect, how your agents should answer, and a free 15-second sample ad made to your liking.\n\nBook it: " + URL + "\n\n" + TAGS,
    "What the free setup call covers.", service="Free 15-second sample ad")

for rid, spec in REELS.items():
    json.dump(spec, open(os.path.join(OUT, "reels", rid + ".json"), "w"), indent=1, ensure_ascii=False)
json.dump(manifest, open(os.path.join(HERE, "manifest_jan.json"), "w"), indent=1)
json.dump(sorted(posts, key=lambda p: p["date"]), open(os.path.join(OUT, "posts.json"), "w"), indent=1, ensure_ascii=False)
print(len(manifest), "pages;", len(posts), "posts;", len(REELS), "reels")
