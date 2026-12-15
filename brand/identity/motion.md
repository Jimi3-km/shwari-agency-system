# Motion principles

Calm, quick, then still. Shwari means calm, so motion is brief and never decorative. Product UI motion is subtle; the dramatic moments are reserved for the logo and for ads.

## Durations
| Scale | Time | Use |
|---|---|---|
| Fast | 120 ms | Hover, press, small toggles |
| Medium | 220 to 350 ms | Menus, cards, entries |
| Slow | 600 to 900 ms | Logo build, hero reveals, ad scenes |

## Easing
| Name | Curve | Use |
|---|---|---|
| Enter | `cubic-bezier(.2,.7,.2,1)` | Things arriving: fast start, soft landing |
| Draw | `cubic-bezier(.65,0,.35,1)` | Strokes drawing, wipes, transitions between scenes |
| Pop | `cubic-bezier(.3,1.4,.5,1)` | The lime dot only: a small overshoot |
| Exit | `cubic-bezier(.4,0,1,1)` | Things leaving: quicker than entry |

## Choreography
- Enter from a small offset (4 to 12 px) with a fade; never fly in from off-screen.
- Text rises out from behind a mask line by line, about 80 ms apart.
- Price and number figures count up over 600 to 900 ms.
- Between ad scenes use a single colour wipe.

## Signature: the logo build (`logo/symbol-animated.svg`)
1. The bubble rises in (350 ms, Enter).
2. The S draws itself (800 ms, Draw, starts at 250 ms).
3. The lime dot pops in at the end (350 ms, Pop, starts at 1050 ms). It is the reply.
Total about 1.4 seconds. Play once; do not loop.

## Reduced motion
Always honour `prefers-reduced-motion: reduce`. In the animated logo all animations are switched off and the final state shows immediately. In product and web, replace movement with a simple fade or no change.

## Performance
Animate only `transform` and `opacity` where possible. Check at 60 fps on a mid-range phone before shipping. This has not been profiled yet.
