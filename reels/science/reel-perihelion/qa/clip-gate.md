# qa/clip-gate.md — clip gate for the 12 Grok clips (run 13 Dec 2026)

All 12 clips came from the Drive folder "grok clips / Perihelion - Suraj sabse paas". Shots 12 and 14 were fetched through Composio because they are over the built-in Drive connector's 10 MB limit. `source/clips/` holds the originals byte-for-byte; `site/clips/` holds VP9 WebM copies at 720x1280 for Playwright Chromium (CRF 34; s12 and s14 at CRF 40 because frost grain made them 10 MB each).

## Format — PASS (all 12)
480x854, 24/1 fps, 145 frames, 6.0417 s, no audio track used.

## Hard cuts (`select=gt(scene,0.12)`) — 11 PASS, 1 FAIL
- **s22 has a hard cut at 3.75 s** (scene score 0.41, frame difference 59.6). clip-verification.md missed this because it only checked mid-frames. Use 0.4–2.9 s only.
- No cut in any other clip.

## Motion (mean absolute frame difference, 120 px grey; whole clip / quietest 0.5 s) — PASS (all 12)
| clip | mean | quietest 0.5 s | note |
|---|---|---|---|
| s01 | 9.24 | 6.66 | cow enters about 0.8 s |
| s02 | 2.20 | 1.18 | Earth rotates |
| s03 | 2.20 | 1.00 | SDO limb flares (UV false colour) |
| s05 | 1.17 | 0.74 | lowest; fog drift, sun emerges late |
| s07 | 3.21 | 1.37 | globe turns, meridian ring crosses later |
| s09 | 5.84 | 4.92 | Bondi crowd, waves |
| s12 | 8.10 | 6.93 | frost grain is part of the number; real motion is a slow push |
| s14 | 9.13 | 6.31 | push through trees, sun flare |
| s15 | 1.30 | 1.05 | ISS arm moves |
| s17 | 7.88 | 2.88 | floodlight blow-out 0–1.5 s, faces late |
| s20 | 7.17 | 3.83 | B&W tea pouring |
| s22 | 6.58 | 4.60 | max 59.6 at the 3.75 s cut |

## Physics and contact (eye check on 1 fps contact sheets, low resolution) — PASS with windows
- s01: feet and cow hooves on the path look grounded.
- s12: **a smoke-like puff appears from the bushes at about 2.5 s with no source** and drifts right. Window 0.0–2.5 s.
- s14: fence posts and trunks stay rigid; orange leaves leave frame as the camera passes, not a morph.
- s17: blown-out floodlight early; use 3.0–5.5 s.
- s20: hands and kettle stay in contact while pouring.
- s22: use before the cut only.
- Hands, faces and contact still need a full-resolution frame check on the render.

## Windows used in `script.md`
s01 0.8–3.3 · s02 1.0–3.5 · s03 2.0–4.5 · s05 3.0–5.5 · s07 0.5–3.0 · s09 1.0–3.5 · s12 0.0–2.5 · s14 0.5–3.0 · s15 1.0–3.5 · s17 3.0–5.5 · s20 1.0–3.5 · s22 0.4–2.9

12 clips × 2.5 s = 30 s of footage; the rest of the 60 s is the animated number cards (orbit ellipse, subtraction counter, lap counter, light-time bars, tilt diagram), which must move on every frame.
