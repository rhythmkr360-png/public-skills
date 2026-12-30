---
name: abstract-wallpapers
description: Make original abstract phone or desktop wallpapers from colour and shape only (no objects, scenes or text), matched to the widgets or UI shown on them. Use for app-store screenshots, widget or launcher mockups, and wallpaper sets.
---

# Abstract wallpapers

Make wallpapers in code so colours and size can be changed later. Use original gradients, shape fields and subtle grain; never copy a reference.

## Rules

- Colour and shape only. No sun, moon, mountains-with-sun, people, objects or text.
- Start from one technique per wallpaper; mix techniques, change their numbers or invent a new one when the design needs it. The five styles below are starting points, not limits.
- Match the widgets: take 3–4 colours from the widget pack and use them dark to light. Keep the area behind widgets calm (smooth gradient or blur), and put detail where the screen is empty.
- Always add fine grain last (noise about 3–5 of 255). It stops banding and makes the image look printed rather than flat digital.
- A plain two-colour gradient alone usually looks flat; give the wallpaper some structure (rings, bars, streaks, layers, a swirl or something new).
- Check a small copy: the structure should still read at thumbnail size, and the widget text on top must stay readable.

## Techniques

| Style | How it is built | Good for |
|---|---|---|
| `rings` | Concentric circles from a centre outside the canvas; each ring is shaded light→dark with a thin bright edge (gloss). | Bold, geometric widgets (Bauhaus, blue/primary colours) |
| `bars` | 3–5 tall columns of different heights; each column is its own vertical gradient; thin dark seam between columns. | Gold, bronze, Art Deco, music or equaliser themes |
| `swirl` | Angle field twisted by distance from a point, mapped to a colour ramp, then blurred heavily. | Soft pastel, calm, mood widgets |
| `aurora` | Dark background; many thin vertical light streaks of random width and height rising from a gently curved band; light blur. | Dark themes, green/teal, retro or night widgets |
| `mist` | 5–6 wavy horizontal layers, each darker than the last; the far layers are blurred more than the near ones (depth). | Editorial, paper, neutral or nature colours |

## Colour slots: what each one changes

Each style reads its colours in order. Any colours work; the choice sets the mood, so pick on purpose rather than by accident.

| Style | Slots | Effect of the choice |
|---|---|---|
| `rings` | ramp, dark → light | Wide value range gives strong gloss; close values give a soft, quiet look. |
| `bars` | 1 = background, rest = ramp up each bar | Dark background feels dramatic; light background feels airy. |
| `swirl` | ramp | Close tones give calm haze; contrasting tones give a bold vortex. |
| `aurora` | 1 = background top/bottom, 2 = background middle, 3 = light streaks | Dark 1–2 with a bright 3 gives a night-sky glow. A mid-tone 2 gives a warm, earthy glow (good behind bright widgets). |
| `mist` | 1 = top, 2 = bottom of sky, 3 = nearest layer | Bigger gap between 2 and 3 gives more depth. |

When colours are picked automatically from widgets, look at the result and swap slots or colours if the mood is not the one you want.

## Script

`scripts/wallpapers.py` makes any of the five:

```
python3 scripts/wallpapers.py rings out.png --size 1080x2340 --colors "#0A2878,#1E64D2,#78B4F5,#D2E6FF"
```

Defaults per style are inside the script. Use `--seed` for variations. Render at 2× the size you will show, then scale down. The script is a starting point: edit its numbers (ring count, bar heights, streak count, blur) or add new styles whenever the design calls for it.

## Placing widgets on the wallpaper

- Phone screen with rounded corners and a thin dark bezel; punch-hole camera only on light, empty tops.
- Widgets: rounded corners, soft drop shadow (blur ~10 px, offset ~8 px, ~30% black). Small widgets can sit in pairs side by side.
- Fill the phone like a real home screen; leave the wallpaper visible at the edges and in gaps.
