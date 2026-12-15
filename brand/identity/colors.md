# Colour system

Four brand colours plus a small neutral set. Indigo and ink do the work, paper is the surface, lime is a spark used sparingly.
Contrast ratios below were computed with the WCAG formula (checked on this build).

| Name | Hex | RGB | HSL | Role |
|---|---|---|---|---|
| Indigo | `#4B3BDB` | 75, 59, 219 | 246, 69%, 55% | Primary. The bubble, links, buttons |
| Ink | `#14151F` | 20, 21, 31 | 235, 22%, 10% | Text and dark surfaces |
| Paper | `#F6F5F1` | 246, 245, 241 | 48, 22%, 95% | Light surface. Slightly warm, not clinical white |
| Lime | `#C8F169` | 200, 241, 105 | 78, 83%, 68% | Accent: the reply dot, one highlight word, a call-out |
| Slate | `#6B6F85` | 107, 111, 133 | 231, 11%, 47% | Secondary text on light |
| Mist | `#A9ACC4` | 169, 172, 196 | 233, 19%, 72% | Secondary text on dark |
| White | `#FFFFFF` | 255, 255, 255 | 0, 0%, 100% | Cards and email backgrounds only |

Proportion on a typical layout: about 70% paper or ink, 20% indigo, 8% slate/mist, 2% lime.

## Contrast (WCAG AA needs 4.5:1 for normal text, 3:1 for large text and graphics)
| Pair (text on background) | Ratio | Use |
|---|---|---|
| Ink on paper | 16.64 | Body text. Passes AAA |
| Paper on ink | 16.64 | Body text on dark |
| Indigo on paper | 6.53 | Links, buttons. Passes AA |
| Indigo on white | 7.12 | Same |
| Paper on indigo | 6.53 | Button labels, the S inside the bubble |
| Lime on ink | 14.04 | Highlights on dark. Passes |
| Ink on lime | 14.04 | Label on a lime chip |
| Lime on indigo | 5.51 | The reply dot against the bubble. Passes |
| Slate on paper | 4.54 | Secondary text. Just passes; do not go lighter |
| Slate on white | 4.96 | Same |
| Mist on ink | 8.11 | Secondary text on dark |
| Mist on indigo | 3.18 | Large text only |
| Indigo on ink | 2.55 | Fails. Fine for a shape, never for text |
| Lime on paper | 1.19 | Fails. Never use lime on a light background |

## Rules
- Never set lime text or a lime shape on paper or white. On light backgrounds the accent is indigo.
- Never put indigo text on ink.
- Do not use colour alone to carry meaning; pair it with a word or icon.
- Colour-blind check: the brand never relies on indigo against lime to separate information. Both differ strongly in lightness (ink on lime is 14:1).

## Semantic colours
Not defined here. The Shwari product already has its own status colours; reuse those inside the app rather than adding a second set.

## Print
CMYK and Pantone values are not defined. Set them only if a printer asks, and match against a printed proof.
