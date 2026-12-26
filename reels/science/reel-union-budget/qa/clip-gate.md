# Clip gate: frame-by-frame check of the 12 Grok clips (13 Dec 2026)

Fetched from Google Drive "grok clips" > "Union Budget - 53 lakh crore". Byte sizes match the Drive listing for all 12. Every clip is 480×854, 24 fps, 145 frames, 6.042 s, with an AAC track (dropped in `tools/prep_clips.sh`).

**Method.** Hard-cut scan: mean absolute frame-to-frame difference, a cut flagged where a jump exceeds 4× the clip's median + 6. Eye check: contact sheets at 0.08 / 1 / 2 / 2.5 / 3 / 4 / 5 / 5.96 s, plus full-size frames wherever something looked off. Brief's own check: `docs/clip-verification.md`.

**Result.** No hard cuts in any clip. No re-rolls needed. Three clips need handling, all done in `site/index.html`.

| Clip | Median diff | What I saw | Window used (s) | Slots |
|---|---|---|---|---|
| shot01 Parliament emblem, night | 4.35 | Clean push-in. A one-frame flash at 0.04 s (frame 1 only) | 0.1–2.6, 0.2–2.7 | 1, 22 |
| shot02 red ledger | 1.40 | Blank ruled pages, slow push-in, clean | 0.3–2.8, 3.0–5.5 (mirrored), 0.2+ (end card, blurred) | 4, 11, 24 |
| shot03 calculator hands | 6.35 | Display blank, keys unlabelled at this size, clean | 0.3–2.8, 2.6–5.1 (mirrored) | 5, 8 |
| shot05 coins | 4.46 | No readable denominations, clean | 0.3–2.8, 3.0–5.5 (mirrored) | 6, 13 |
| shot07 station crowd | 9.82 | Push-in; a porter with a sack grows large by 4–6 s, natural | 0.3–2.8, 3.2–5.7 (mirrored) | 2, 7 |
| shot09 kirana stall | 5.45 | **Flag:** top shelf band (top ~35% of frame, y 0–700 at 1080×1920) shows pseudo-text packets ("Snac…") | 0.3–2.8, 2.8–5.3 (mirrored), both with a blurred, darkened band over y 0–820 | 10, 20 |
| shot12 RBI tower | 1.11 | Slow tilt; flag and traffic light bottom-left early, no text. Motion weak after ~2.5 s | 0.0–2.5, 0.2–2.7 (mirrored, 1.16×) | 12, 14 |
| shot14 highway | 3.44 | Yellow chevron signs (arrows only, no text) at 0.5 s and 3.0 s | 2.0–4.5, 0.3–2.8 (mirrored) | 17, 21 |
| shot15 train at night | 4.86 | **Flag:** at 0.5 s the locomotive bottom-left shows semi-legible lettering. From 3.2 s only a sliver at the bottom edge remains, under the dark lower scrim | 3.2–5.7 only | 18 |
| shot17 school children | 3.48 | **Flag:** a cow walks in from the right and grows; from ~4 s a child reaches toward it | 0.0–2.5 only, 1.14× shifted right to trim the right edge (mirrored use 1.18× shifted left) | 19, 23 |
| shot20 chai pour | 6.48 | Pour starts ~1.0 s, stream and splash physics fine | 1.5–4.0, 3.0–5.5 (mirrored) | 9, 15 |
| shot22 emblem, push-in then pull-back | 5.09 | Clean; largest at ~3–4 s | 1.5–4.0, 0.5–3.0 (mirrored) | 3, 16 |

Slots are numbered 1–24 here (slot n = (n−1)×2.5 s); the `SHOTS` table in `site/index.html` counts from 0.

**For the finishing session's eye check on the delivered MP4:** confirm the shot09 band blur hides every packet (slots 10 and 20), that no locomotive lettering shows in slot 18, and that no cow head or child reaching shows in slots 19 and 23. If the cow still shows at the edge, raise `sc` or `ox` for those two rows.
