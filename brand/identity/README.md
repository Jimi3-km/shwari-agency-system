# Shwari Agents: visual identity

Built with the brand-identity method (logo system, colour, type, imagery, iconography, motion, stress tests).
Direction: minimal, premium, human. The idea in one line: **ads that get answered.**

Open `logo-sheet.png` for every logo on one page.

## The idea behind the mark
A speech bubble (the conversation) holds an S made of two stacked arcs: a question, then its answer.
The S stops short, and a lime dot sits where the stroke would continue: the reply arriving.
The bubble tail leans off-centre so it reads as drawn by a person, not stamped.

## The four logo types (plus lockups)
| Type | Use it when | Files in `logo/` |
|---|---|---|
| 1. Primary lockup (horizontal, and stacked) | There is room: websites, decks, email, documents | `primary-horizontal-*`, `primary-stacked-*` |
| 2. Wordmark | A tight horizontal strip, or the symbol is already close by | `wordmark-*` |
| 3. Symbol | App icons, favicons, small spaces, stickers | `symbol-*`, `favicon*.png`, `symbol-animated.svg` |
| 4. Monogram | Avatars, app tiles, tiny contexts where the bubble tail is too fine | `monogram-color / ink / paper` |

Colour versions: `color` (for light backgrounds), `reverse` (for dark), `mono` (all ink) and `white` (all paper).
Every SVG has a transparent PNG next to it.

## Social media logos (`social/`, one folder per platform)
| File | Size | Notes |
|---|---|---|
| `instagram/profile-1080.png` | 1080 x 1080 | Indigo monogram. Safe for circle crops |
| `instagram/post-1080x1350.png` | 1080 x 1350 | Feed post template, 4:5 |
| `instagram/story-1080x1920.png` | 1080 x 1920 | Story template; 250 px kept clear top and bottom |
| `facebook/profile-720.png` | 720 x 720 | Indigo monogram |
| `facebook/cover-1702x630.png` | 1702 x 630 | Text centred and inside the mobile crop |
| `linkedin/logo-400.png` | 400 x 400 | Page logo, symbol on paper (LinkedIn's own recommended size) |
| `linkedin/page-cover-4200x700.png` / `.jpg` | 4200 x 700 | Page cover (LinkedIn's own figure); JPEG is the lighter copy |
| `linkedin/personal-banner-1584x396.png` | 1584 x 396 | Personal profile banner |
| `x/profile-400.png`, `x/header-1500x500.png` | 400 x 400, 1500 x 500 | X |
| `whatsapp/profile-640.png` | 640 x 640 | WhatsApp Business profile |
| `avatars/avatar-{paper,ink,indigo}-1080.png` | 1080 x 1080 | Master avatars to reuse anywhere |

Favicon and app set in `logo/`: `favicon.svg`, `favicon-16/32/48.png`, `apple-touch-icon.png` (180), `icon-192.png`, `icon-512.png`.
See `platform-sizes.md` for the size test and what it does and does not prove. Tests found and fixed one fault (the Facebook subline wrapping into the web address). Visual proofs are in `social/_tests/`.

## Construction (all values in a 100 x 100 box)
- S: two arcs of radius 13, centres at (50,31) and (50,57), stroke 8.5, round caps. The lower arc stops at 215 degrees; the dot (radius 4.9) sits at (36.5,57).
- Bubble: rounded rectangle 84 x 76, corner radius 26, plus a tail with softened corners.
- Wordmark: Space Grotesk SemiBold, drawn as outlines (no font needed). "AGENTS" is Medium, 14 against 60, tracked at 0.34 em.

## Rules
- **Clear space:** keep at least one quarter of the symbol's width free on every side.
- **Minimum size:** symbol 16 px (on the contact sheet it reads as a bubble with an S; the lime dot is lost below 24 px); horizontal lockup 120 px wide; wordmark 80 px wide.
- **Do not:** recolour the S, put the symbol in lime, stretch it, add shadows or outlines, or place the colour logo on a busy photo (use a reverse or mono version on a calm area).
- **Dark backgrounds:** the indigo bubble on ink has a contrast of only 2.55:1. It reads as a shape, but for anything where the bubble must stand out, use the paper monogram or the white one-colour logo.

## Stress tests (`applications/`)
Business card front and back, an email signature using the address format required for outreach, the social post template, and the small-size row on the contact sheet.
Not yet tested: embroidery, signage, a printed proof. Print colours (CMYK, Pantone) are not defined.

## Rebuild
```
python build/build_suite.py     # needs: pip install fonttools
node build/render_suite.mjs     # needs Chrome (puppeteer cache) and tools/leadgen dependencies
python build/test_platforms.py  # checks every export's real pixel size, rewrites platform-sizes.md
```
Fonts are in `fonts/` (Space Grotesk, SIL Open Font Licence; licence file included).
The older single-logo files in `../logo/` are superseded by this folder.
