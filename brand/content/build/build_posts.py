"""Builds the December 2026 Shwari Agents post set: 12 image posts (4:5, 1080x1350 JPEG), the website hero banner
(2400x900 JPEG), and posts.json (captions, dates, media, what each is about). Reels are rendered by launch-video/client-ads/make-reel.mjs.
Run:  python build_posts.py && node render.mjs
Copy rules: brand/CLAIMS.md and the shwari-marketing skill. No prices, no percentages, no results, no 24/7, no testimonials."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "december-2026")
HTML = os.path.join(HERE, "html")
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
    manifest.append({"html": f"html/{name}.html", "out": f"../december-2026/images/{name}.jpg", "w": w, "h": h})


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

# ---- images ---------------------------------------------------------------------------------------------------------
add("p01-ads-that-get-answered", "2026-12-16", "image", "ink", "WELCOME",
    withvars("ink", head(["Ads that", "get", "answered."], 176, "Ad videos made to your liking, plus AI agents that answer the people who reply.", hi=(2,), top=330)),
    "Ads that get answered.\n\nShwari Agents makes ad videos to your liking, and gives you AI agents that answer the people who reply to them. Your own booking page comes with it.\n\nSee how it works and book a free 20-minute setup call: " + URL + "\n\n" + TAGS,
    "Introduces Shwari Agents: ad videos plus AI agents that answer replies, with a booking page.")

add("p03-made-to-your-liking", "2026-12-19", "image", "paper", "AD VIDEOS",
    merge(withvars("paper", head(["Your video,", "made to your", "liking."], 118, None, top=250, hi=(2,))),
          lst(["The product we feature", "The words on screen", "The voice", "The look and colours"], top=660)),
    "Your video, made to your liking.\n\nTell us the product, the words, the voice or the look you would change, and we adjust it before you pay.\n\nStart with a free 15-second sample: " + URL + "\n\n" + TAGS + " #AdVideos",
    "Ad videos can be changed to the client's liking before they pay.", service="Free 15-second sample ad")

add("p04-will-it-quote-the-wrong-price", "2026-12-20", "image", "indigo", "QUESTIONS",
    withvars("indigo", head(["Will it quote", "the wrong", "price?"], 140, "Agents answer from the catalogue you give them. They never invent a price.", 52, hi=(2,), top=300)),
    "Will it quote the wrong price?\n\nShwari agents answer from the catalogue you give them. If it is not in your catalogue, they do not make it up, and a person on your side can take over any chat.\n\nSee the catalogue and booking page for yourself: " + URL + "\n\n" + TAGS,
    "FAQ: agents answer from the catalogue and never invent a price.")

add("p05-built-for-owners-who-sell-through-chat", "2026-12-22", "image", "paper", "WHO IT IS FOR",
    merge(withvars("paper", head(["Built for owners", "who sell through", "chat."], 108, None, top=250, hi=(2,))),
          lst(["Salons and barbers", "Shops and online brands", "Studios and clinics", "Service companies", "Stays, rentals and venues"], top=640)),
    "Built for owners who sell through chat.\n\nSalons, shops, studios, service companies, stays and venues: if your customers message you to ask, order or book, Shwari agents can take the first reply.\n\nBook a free 20-minute setup call: " + URL + "\n\n" + TAGS,
    "Who Shwari is for: owner-run businesses that sell through chat.")

add("p06-same-price-question", "2026-12-23", "image", "ink", "AGENTS",
    withvars("ink", head(["Answering the", "same price", "question all day?"], 118, "Let your Shwari agents take the first reply. You step in when it matters.", 50, hi=(2,), top=330)),
    "Answering the same price question all day?\n\nLet your Shwari agents take the first reply from your catalogue. You can take over any chat, and you confirm every payment yourself.\n\nBook a free 20-minute setup call: " + URL + "\n\n" + TAGS,
    "Agents take the first reply; the owner can take over and confirms every payment.")

add("p07-what-your-agents-do", "2026-12-24", "image", "indigo", "AGENTS",
    merge(withvars("indigo", head(["What your", "agents do."], 150, None, top=250, hi=(1,))),
          lst(["Answer customers from your catalogue", "Record orders and bookings", "Send invoices and receipts as PDFs"], top=600, theme="indigo")),
    "What your Shwari agents do.\n\nThey answer customers from your catalogue, record orders and bookings, and send invoices and receipts as PDFs on your letterhead. A person on your side confirms every payment.\n\nMeet the team: " + URL + "\n\n" + TAGS,
    "What the agents do: answer, record orders and bookings, send invoices and receipts.")

add("p08-happy-christmas", "2026-12-25", "image", "ink", "THE SEASON",
    withvars("ink", head(["Happy", "Christmas."], 170, "Shwari means calm in Swahili. We wish you a calm one.", 56, hi=(1,), top=380)),
    "Happy Christmas from all of us at Shwari Agents.\n\nShwari means calm in Swahili. We wish you a calm one.\n\n" + TAGS,
    "Christmas greeting. Post on 25 December only.")

add("p09-one-booking-page-five-styles", "2026-12-27", "image", "paper", "BOOKING PAGE",
    merge(withvars("paper", head(["One booking", "page. Five", "styles."], 128, None, top=250, hi=(2,))),
          lst(["Appointments", "Stays", "Rentals", "Venues and events", "Enquiry"], top=680)),
    "One booking page, five styles.\n\nAppointments, stays, rentals, venues and events, or a simple enquiry page. Pick the one that fits your business, and it comes with your Shwari account.\n\nSee ours: " + URL + "\n\n" + TAGS,
    "Booking page styles: appointments, stays, rentals, venues and events, enquiry.")

add("p10-see-it-before-you-decide", "2026-12-28", "image", "indigo", "FREE SAMPLE",
    dict(css=(':root{--sub:#D7D3FA}.h{position:absolute;left:84px;right:84px;top:250px;font-weight:700;font-size:132px;line-height:1.02;letter-spacing:-.03em}'
              '.phone{position:absolute;left:50%;top:600px;width:410px;height:600px;margin-left:-205px;border-radius:56px;background:#14151F;border:12px solid #0b0c14;box-shadow:0 40px 90px #0008;overflow:hidden}'
              '.phone .in{position:absolute;inset:0;background:radial-gradient(80% 50% at 70% 8%,#4B3BDBcc,transparent 70%),#14151F;padding:46px 34px}'
              '.phone .k{font-size:17px;font-weight:700;letter-spacing:.24em;color:#A9ACC4;margin-top:110px}.phone .t{font-size:56px;font-weight:700;line-height:1.02;letter-spacing:-.03em;margin-top:18px;color:#F6F5F1}'
              '.play{position:absolute;left:50%;bottom:56px;margin-left:-44px;width:88px;height:88px;border-radius:50%;background:#C8F169;display:flex;align-items:center;justify-content:center}'
              '.play:after{content:"";margin-left:8px;border-left:30px solid #14151F;border-top:19px solid transparent;border-bottom:19px solid transparent}'),
          html='<div class="h">See it before<br>you <span class="hi">decide.</span></div><div class="phone"><div class="in"><div class="k">15 SECONDS</div><div class="t">Your<br>product.<br><span class="hi">Your line.</span></div></div><div class="play"></div></div>'),
    "See it before you decide.\n\nAsk for a free 15-second sample ad. We make it for your business, and you can ask for changes to the product, the words, the voice or the look before you pay for more.\n\nBook a free 20-minute setup call: " + URL + "\n\n" + TAGS + " #AdVideos",
    "Free 15-second sample ad offer.", service="Free 15-second sample ad")

add("p11-how-we-make-your-ad", "2026-12-29", "image", "paper", "AD VIDEOS",
    merge(withvars("paper", head(["How we make", "your ad."], 140, None, top=250, hi=(1,))),
          lst(["Pick the product", "Write the line", "Add a voice and captions", "Cut it for Reels and Stories"], top=600, numbered=True)),
    "How we make your ad.\n\n1. Pick the product\n2. Write the line\n3. Add a voice and captions\n4. Cut it for Reels and Stories\n\nYou can ask for changes before you pay.\n\nStart with a free 15-second sample: " + URL + "\n\n" + TAGS + " #AdVideos",
    "The four steps of making an ad video.", service="Free 15-second sample ad")

add("p12-run-it-by-talking", "2026-12-30", "image", "ink", "SHWARI",
    withvars("ink", head(["Run it by", "talking."], 168, "Tell Shwari what to change, in plain words. On the web, or on Telegram.", 52, hi=(1,), top=360)),
    "Run it by talking.\n\nShwari is the manager agent. Tell it in plain words what to change in your business, and it sets it up. You can talk to it on the web or on Telegram.\n\nBook a free 20-minute setup call: " + URL + "\n\n" + TAGS,
    "Shwari the manager agent sets up the business from plain language, on the web or Telegram.")

# phone post that uses the live page screenshot (rendered after the banner is uploaded)
shot = "phone-shwari.png"
add("p02-a-free-website", "2026-12-18", "image", "indigo", "FREE WEBSITE",
    dict(css=(':root{--sub:#D7D3FA}.h{position:absolute;left:84px;right:84px;top:250px;font-weight:700;font-size:96px;line-height:1.02;letter-spacing:-.03em}'
              '.phone{position:absolute;left:50%;top:590px;width:470px;height:610px;margin-left:-235px;border-radius:64px;background:#0b0c14;border:14px solid #0b0c14;box-shadow:0 40px 90px #0008;overflow:hidden}'
              f'.phone img{{width:100%;height:100%;object-fit:cover;object-position:top;display:block}}.sub{{margin-top:30px;font-weight:500;font-size:42px;color:#D7D3FA}}'),
          html=f'<div class="h">A <span class="hi">free website</span><br>for your business.</div><div class="phone"><img src="{shot}"></div>'),
    "A free website for your business.\n\nEvery Shwari account comes with its own booking page. This is ours. Add your services, your photos and your booking style, and share the link.\n\nSee it live: " + URL + "\n\n" + TAGS,
    "A free booking website page; shows the live Shwari page.")

# ---- reels ----------------------------------------------------------------------------------------------------------
add("ads-that-get-answered", "2026-12-17", "reel", "", "", dict(css="", html=""),
    "You pay for ads. Customers reply. Who answers?\n\nYour Shwari agents answer on web chat and Telegram, and with Meta's approval on WhatsApp, Instagram and Messenger. Ad videos made to your liking come with it.\n\nBook a free 20-minute setup call: " + URL + "\n\n" + TAGS + " #AdVideos",
    "Reel: you pay for ads, customers reply, agents answer.")
add("how-it-works", "2026-12-21", "reel", "", "", dict(css="", html=""),
    "How it works. A customer messages you. Shwari answers from your catalogue. A person checks the payment.\n\nBook a free 20-minute setup call: " + URL + "\n\n" + TAGS,
    "Reel: three steps from message to confirmed payment.")
add("you-confirm-every-payment", "2026-12-26", "reel", "", "", dict(css="", html=""),
    "Customers claim a payment. You confirm it.\n\nNo Shwari agent ever marks a payment as paid. After you verify, the customer gets a confirmation and a PDF receipt.\n\nMeet the agents: " + URL + "\n\n" + TAGS,
    "Reel: a person confirms every payment; receipt follows.")
add("new-year", "2026-12-31", "reel", "", "", dict(css="", html=""),
    "Happy new year.\n\nStart the year with ads that get answered. Ask for a free 15-second sample ad, made to your liking.\n\nBook a free 20-minute setup call: " + URL + "\n\n" + TAGS + " #AdVideos",
    "Reel: new year greeting and the free sample. Post on 31 December.", service="Free 15-second sample ad")

# ---- website hero banner (2400x900). Text is drawn by the page on top, so this is art only; the centre must stay quiet. ---
hero = (f'<!doctype html><meta charset="utf-8"><style>{css(INK, PAPER, LIME, 2400, 900)}</style>'
        f'<div style="position:absolute;inset:0;background:radial-gradient(55% 90% at 78% 0%,{INDIGO}dd,transparent 70%),radial-gradient(45% 80% at 12% 100%,{INDIGO}88,transparent 72%)"></div>'
        f'<svg viewBox="0 0 100 100" style="position:absolute;width:1500px;height:1500px;left:450px;top:-300px;opacity:.12;transform:rotate(-8deg)"><path d="{S_PATH}" fill="none" stroke="{PAPER}" stroke-width="5" stroke-linecap="round"/></svg>'
        f'<svg viewBox="0 0 100 100" style="position:absolute;width:560px;height:560px;left:70px;top:300px"><rect x="8" y="6" width="84" height="76" rx="26" fill="#1c1d2c"/><polygon points="26,74 19,95 47,79" fill="#1c1d2c"/></svg>'
        f'<svg viewBox="0 0 100 100" style="position:absolute;width:420px;height:420px;right:120px;top:420px"><rect x="8" y="6" width="84" height="76" rx="26" fill="#1f2040"/><polygon points="26,74 19,95 47,79" fill="#1f2040"/></svg>'
        + "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{r}px;height:{r}px;border-radius:50%;background:{LIME};opacity:{o}"></div>'
                  for x, y, r, o in [(560, 620, 26, .55), (1750, 250, 18, .4), (2090, 690, 22, .5), (330, 190, 14, .35), (1180, 800, 16, .3)])
        + f'<div style="position:absolute;inset:0;background:radial-gradient(120% 100% at 50% 50%,transparent 55%,rgba(0,0,0,.45) 100%)"></div>')
open(os.path.join(HTML, "hero.html"), "w", encoding="utf-8").write(hero)
manifest.append({"html": "html/hero.html", "out": "../december-2026/banner/shwari-hero-2400x900.jpg", "w": 2400, "h": 900})

json.dump(manifest, open(os.path.join(HERE, "manifest.json"), "w"), indent=1)
json.dump(sorted(posts, key=lambda p: p["date"]), open(os.path.join(OUT, "posts.json"), "w"), indent=1, ensure_ascii=False)
print(len(manifest), "pages;", len(posts), "posts")
