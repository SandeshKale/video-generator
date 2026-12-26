# Animation and placement spec (premium pacing)

Machine-readable twin: `placement-spec.json` (same numbers). Canvas 1080×1920, 30 fps reference, total **80.0 s**. Everything is a transparent PNG, so an editor can retime freely; times below are a starting grid.
**A runnable proof of this exact sequence:** `python3 tools/motion_preview.py 04-groom 7` writes `preview/motion-proof-04-groom.mp4` (and `-frames.png`); `07-shubh-mangal-savdhan` is also included.

## Scene order
| # | file | in–out (s) | one idea |
|---|---|---|---|
| 1 | `01-ganesh-invocation` | 0.0–6.5 | invocation to Ganesha opens the card |
| 2 | `02-deities` | 6.5–15.0 | the three family deities, one line at a time |
| 3 | `03-couplet` | 15.0–24.0 | the invitation couplet, in two halves |
| 4 | `04-groom` | 24.0–32.0 | the groom and his parents |
| 5 | `05-bride` | 32.0–40.0 | the bride and her parents |
| 6 | `06-muhurat` | 40.0–49.5 | the wedding date and muhurat |
| 7 | `07-shubh-mangal-savdhan` | 49.5–55.0 | celebration beat: the traditional cry, petal burst and rings |
| 8 | `08-pre-events` | 55.0–64.0 | the two pre-wedding events |
| 9 | `09-venue` | 64.0–71.5 | where to come |
| 10 | `10-closing` | 71.5–80.0 | the closing invitation, held to the end |

The exact Devanagari strings for each scene are in `brief-text.json` and `placement-spec.json` (`text_lines`).

## Layers (bottom to top) and parallax
Each scene is exported as `overlays/NN-name.png` (all layers merged) and as separate files under `layers/<name>/NN-name.png`:

| layer | what | parallax weight |
|---|---|---|
| `glow` | warm halo behind the arch | 0 (breathes) |
| `back` | ivory jaali outer arch sheet, baked soft shadow | 0.4 |
| `frame` | deep-maroon brocade arch: silk, vignette, grain, foil border, ivory hairline, pearls, filigree, lotus flourish, medallion | 0.8 |
| `text` | gold-foil and ivory Devanagari | 1.0 |
| `toran` | marigold garland with mango leaves and bells | 1.3 |
| `petals-back` | far petals, small, crisp, 60 % opacity | 0.6 |
| `lights` | diya row with glow, scalloped foil rule, marigold chain (+ rings on scenes 7 and 10) | 1.0 |
| `petals-front` | near petals, large, soft-focus (out of focus = depth) | 2.2 |

`layers/deco` = everything except the text, `layers/text` = text only.

**Camera:** one slow dolly-in per scene, scale 1.000 → 1.018 over the scene (ease-in-out). Each layer takes `(scale-1) × weight`, so near layers travel more than far ones. No handheld sway; the only punches are scene 7's text (1.2 s) and scene 10's soft overshoot.

## Sequence inside every scene (seconds from the scene's "in")
| t | layer | action |
|---|---|---|
| 0.00 | glow | fade 0 → 0.55 over 1.4 s, then breathe 0.92↔1.0 on a 3.2 s sine |
| 0.15 | back | unfurl from the centre line outward, 70 px feathered edge, 1.3 s, smoothstep |
| 0.55 | frame | fade in 1.3 s while settling from scale 1.03 to 1.0, ease-out |
| 1.00 | toran | drop 46 px with fade, 1.2 s ease-out; then sway ±5 px (damped) |
| 1.20 | petals-back | fade in 1.0 s; drift down 14 px/s inside y 160–1500, fading at the band edges |
| 1.50 | lights | fade in 1.0 s; flame flicker ×0.93–1.0 (≈9 Hz × 3.7 Hz) |
| 2.20 | petals-front | fade in 1.0 s; drift down 46 px/s, ±9 px sway |
| 2.20 | text | feathered top-to-bottom wipe (46 px feather) + 18 px rise over 2.6 s; multi-part scenes use their own stagger below |
| shimmer | text | one sweep of `sprites/shimmer-band.png` (320 px, screen/add) left→right over x 150–918 in 1.3 s, **masked by the text alpha only**, 75 % strength |
| out−0.5 | all | 0.5 s cross-dissolve into the next scene; text leaves 0.15 s before the ornament |

## Per-scene overrides
| # | shimmer at | petals/s | stagger and extras |
|---|---|---|---|
| 1 | 3.2 s | 1.5 | single line; the lotus medallion pulses once (scale 1.0→1.06→1.0, 0.8 s) as the line lands |
| 2 | 5.2 s | 1.5 | three lines wiped in 1.0 s apart; the diamond rules draw outward from the centre as each line lands |
| 3 | 5.6 s | 1.5 | first couplet half, then (+3.2 s) the second half; the centre diamond rule draws between them |
| 4 | 5.0 s | 1.5 | honorific 'चि.' → name (0.5 s) → degrees (1.2 s) → parents/place block (1.9 s) → 'यांचे सुपुत्र' (3.1 s) |
| 5 | 5.0 s | 1.5 | honorific → name (0.5 s) → degree (1.2 s) → parents/place block (1.9 s) → 'यांची सुकन्या' (3.1 s) |
| 6 | 6.0 s | 2 | title 0 → tithi/shake 0.9 → date 1.8 (rings sparkle) → time 2.8 → 'या शुभ मुहूर्तावर' 3.6 |
| 7 | 1.6 s | 7 | 'शुभ मंगल' 0 → 'सावधान' 0.6 with a 1.2 s punch (scale 1.07→1.0, ease-out) ; petal burst of 40 at 0.7 s, rings sparkle twice |
| 8 | 5.6 s | 1.5 | card 1 (साखरपुडा) at 0; card 2 (हळदी समारंभ) at +3.4 s, card 1 dims to 72 % when card 2 arrives |
| 9 | 4.6 s | 1.5 | heading 0 → venue name 0.8 → address lines 1.6 (road line, then the two address lines) |
| 10 | 3.0 s | 4 | 'जरूर या!' scale 0.94→1.0 with a soft overshoot (0 s) → family line 1.1 s |

Easing: reveals ease-out cubic, unfurl smoothstep, camera ease-in-out. Never add a second drop shadow; sheet shadows are baked in.

## Compositing notes
- Place at 100 %, no scaling; the 150–918 / 140–1536 safe zone is built in (the verifier checks every layer file).
- Blend: normal for everything except the shimmer sweep (screen/add) and the glow (normal at ≤ 0.55, or add).
- If footage must show through the arch, lower `back` and `frame` opacity to about 0.85 and keep `text` at 1.0 (the text carries its own soft shadow).
- Best on warm or night temple footage; checked on a dark stand-in and on a bright pale one (`preview/contact-dark.png`, `contact-light.png`).
- No music is included; a shehnai or dhol hit on scene 7 is only a suggestion.
