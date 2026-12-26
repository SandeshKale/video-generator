# Union Budget Reel — Grok clip verification (13 Dec 2026)

Verification only. All 12 clips downloaded from Drive folder "Union Budget - 53 lakh crore"
(1cBb-nCaguHUVkJa-r4_5nORrs2Ups9Pz) to `clips/`; byte sizes match Drive listing exactly.
Mid-frames and motion-check frames in `qc-frames/`.

## Technical (all 12, uniform)

- H.264 video, **480×854 (9:16), 24 fps, 145 frames, 6.042 s** — exactly as expected, no deviations.
- AAC audio track present on every clip (standard Grok output — drop at assembly).

## Motion (pixel-diff, frames 0.4 s apart)

Mean absolute pixel difference (0–255 scale) at t=0.5 / 2.8 / 5.1 s. All well above 0 at
every point checked — **no static or frozen clip anywhere**.

| clip | 0.5 s | 2.8 s | 5.1 s |
|---|---|---|---|
| shot01 | 12.48 | 20.23 | 21.57 |
| shot02 | 9.68 | 11.43 | 11.05 |
| shot03 | 19.55 | 29.63 | 29.70 |
| shot05 | 20.94 | 24.04 | 18.67 |
| shot07 | 37.55 | 32.65 | 34.95 |
| shot09 | 31.80 | 30.37 | 25.50 |
| shot12 | 8.26 | 7.17 | 3.93 |
| shot14 | 16.52 | 12.21 | 10.93 |
| shot15 | 22.26 | 25.24 | 28.01 |
| shot17 | 24.79 | 25.11 | 18.61 |
| shot20 | 28.92 | 25.93 | 37.37 |
| shot22 | 12.41 | 16.65 | 19.76 |

## Per-clip eye-check (mid-frame t=3.0 s; flagged shots also checked at 0.5 s and 5.5 s)

- **shot01 Parliament emblem — PASS.** Golden emblem glowing at night, dark sky top half
  (headline space, as designed), no text. Matches hook intent.
- **shot02 red bahi-khata — PASS.** Open ledger on wooden desk; page markings are faint
  illegible scribbles, no readable text/numbers.
- **shot03 calculator hands — PASS.** Display stays blank/dark at 3.0 s and 5.5 s, keys
  unlabelled, hands and finger contact plausible. Known flag cleared.
- **shot05 coins/notes — PASS.** Hands counting coins, folded notes blurred in background;
  coin motifs visible but no readable denomination at 3.0 s or 5.5 s. Known flag cleared.
- **shot07 station crowd — PASS (soft).** Crowd pouring through station, porter with sack
  overhead, contact plausible, no legible signage. Low-res source softness as flagged in brief.
- **shot09 kirana — FLAG (minor).** Shopkeeper behind jars matches intent, hands plausible.
  But the top-shelf packet labels have sharpened into pseudo-text (one packet partially
  reads "Snac…"); no full brand name is readable, yet at 1080×1920 upscale the label
  texture will be visible for the 2.5 s shot. Mitigation: crop/blur the top shelf band at
  assembly, or re-roll. Not a hard fail.
- **shot12 RBI tower — PASS.** Plain tower, upward view, no signage text. Weakest motion
  (3.93 at 5.1 s) but still clearly moving — slow tilt as intended.
- **shot14 highway — PASS.** New road curving through fields, no sign gantry, no text/numbers.
- **shot15 train — PASS (minor note).** B&W train at wet night platform, steam, matches
  intent. Locomotive lettering stays soft/unreadable; only a cropped partial numeral
  fragment is visible bottom-left, illegible. Known flag cleared.
- **shot17 school children — PASS (minor note).** Uniformed children seated together match
  intent, no legible text. A cow's head enters frame right in the foreground — distracting
  but physically plausible; accept, or crop right edge at assembly.
- **shot20 chai stall — PASS.** Sepia chai pour, stream physics and hand contact correct,
  steam, no text.
- **shot22 Parliament emblem loop echo — PASS.** Same emblem framing as shot01, no text;
  side lion heads slightly less defined than shot01 but acceptable for the loop echo.

## Re-roll list

- **Required: none.** No clip fails the technical, motion or legibility gates.
- **Optional:** shot09 (packet pseudo-text on top shelf) — re-roll only if assembly
  crop/blur of the shelf band looks bad; shot17 cow foreground if it distracts in edit.
