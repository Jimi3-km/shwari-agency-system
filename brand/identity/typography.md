# Typography

One family does everything: **Space Grotesk**. Geometric with slightly quirky letterforms, so it feels designed by a person without being fussy. It matches the S in the mark.

- **Licence:** SIL Open Font Licence. Free for web, app, print and video. The licence file is in `fonts/`.
- **Files:** `fonts/space-grotesk-latin-{400,500,600,700}-normal.woff` (Latin only; Swahili and English are covered; other scripts need a fallback).

## Weights
| Weight | Use |
|---|---|
| 600 SemiBold | Headlines, the wordmark, big numbers |
| 500 Medium | Labels, buttons, the "AGENTS" tag, small caps |
| 400 Regular | Body text and UI copy |
| 700 Bold | Rare: emphasis inside headlines |

No italics in the system. For emphasis use weight, or the lime highlight word (on dark only).

## Scale (px, 1.25 to 1.4 steps)
| Step | Size / line height | Use |
|---|---|---|
| Caption | 12 / 16 | Legal lines, captions. Tracked +0.08 em when uppercase |
| Small | 14 / 20 | Secondary text |
| Body | 16 / 24 | Default |
| Lead | 20 / 28 | Intro paragraphs |
| H3 | 28 / 34 | Section heads |
| H2 | 40 / 44, tracking -0.02 em | Page heads |
| H1 | 56 / 58, tracking -0.025 em | Hero, covers |
| Display | 80+ / 1.0, tracking -0.03 em | Posters and social only |

Headlines run tight (negative tracking). Body stays at normal tracking.

## Fallback stack
`'Space Grotesk', 'Helvetica Neue', Arial, system-ui, sans-serif`
The fallback is similar in width and weight, so layouts hold if the font fails to load.

## Pairing
No second family. If long-form reading (reports, articles) needs a quieter face, use the system sans at 16 to 18 px; do not add a serif.

## Rules
- Headlines: sentence case, no all caps. The only uppercase is the tracked "AGENTS" tag and small labels.
- Keep line length near 60 to 70 characters.
- Numbers and prices use the same face. Currency code before the figure (KES 15,000).
- Check body text against `colors.md` for contrast.
