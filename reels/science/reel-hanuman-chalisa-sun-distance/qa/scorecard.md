# QA scorecard and stage report — Hanuman Chalisa × सूरज की दूरी (round 4: no new clips; page fixes + audio re-check)

**VERDICT: NOT SHIPPABLE.** Four independent reviewer passes (fresh agents, frames only) have said DO NOT SHIP. After this pass **no axis scores 8**. `reel.mp4` is a complete 60 s candidate.

## 7-axis scorecard (independent reviewer, round 4 on the final cut; rounds 1–3 in brackets)
| Axis | Score | What is blocking 8 |
|---|---|---|
| Hook (first 3 s) | **6** (7, 7, 6) | Frame 0 now has an anchor (flat Earth + dotted sight line + "हम यहाँ", and the question "सूरज कितना दूर है?"), but the reviewer finds the Earth tiny against the bright Sun and the dotted line hard to read; the number appears before the question. |
| Story / clarity | **7** (7, 7, 8) | The chain is clear; the reviewer wants an explicit miles → km step on screen (the "≈ 15.4 करोड़ km" stamp is there after "= 9.6 करोड़ मील", but it lands late) and a more visible honesty line (the chip exists at ~46 s, 2–3 lines). |
| Motion / camera | **6** (6, 6, 6) | Added a slow authored push on the manuscript/observatory clip, a travelling reading band, rolling counters and moving highlights; the reviewer still reads the overlays as static chips and the observatory shot as a static AI clip. |
| Voice | **7, wording only** (7, 7, 7) | Reviewers cannot hear. **No take has been listened to by a person.** Machine checks below. |
| Mix | **not judged by reviewers**; my measurements: earshot "close" (84 %), picture-sync 90 %, −14.2 LUFS, −1.0 dBTP, realness p_real 0.80 | Two earshot majors remain: music presence 58 % (limit 62 %) and salient-hit density 1.97/s (limit 1.66). A continuous drone made it worse (33 %) and was reverted. |
| Polish / branding / CTA | **7** (5, 6, 6) | LIKE/SHARE/SUBSCRIBE pills enlarged (40 px type on their own row); card held ≥ 3.5 s; "भेजो" chip moved off the phone. Remaining: AI tag crowds the caption, brand card sits near faces. |
| Realism | **6** (6, 6, 6) | Phone screen blank/black, hands slightly soft, Earth row distorted at the edges, observatory static — all AI-clip properties. The Earth-chain and road clips are being re-rolled separately. |

## Fixes done this pass (no new clips)
1. **Frame 0 anchor:** flat Earth + dotted line + "हम यहाँ" label fading as the real Earth enters (≈ 1.7–2.3 s); headline's second line is now the question.
2. **Livelier leaf/observatory:** authored 1.00 → 1.09 push on that clip (named move, eased), a soft reading band sweeping the frame every 1.9 s, chips fading in on their words.
3. **End-card chips bigger:** pills 40 px, own row, card 272 px tall (y 1000–1272), handle 62 px, avatar 150 px.
4. **"भेजो" chip off the phone:** moved to y 1196–1292 (above the caption band; phone is lower in the close-up and above/below this strip in the wide shot).
5. **Safe-zone dispute, second tool:** `tools/pixel-safe.mjs` screenshots each sampled time with and without the overlay layers and finds where overlay **pixels** are. 240 samples at 0.25 s: **topmost overlay pixel y = 154 (never inside the top 140 px), lowest y = 1451, leftmost x = 148, rightmost x = 920**. It found a genuine breach the DOM lint missed (the verse plate spanned x 124–943 from 9.5 to 18 s) — fixed (plate now x 150–918, 56 px type); two samples still overshoot by 1–2 px during entrance transients (x 148/150, 919/918). So the eyebrows are **not** inside the top 140 px; the reviewer's earlier claim was a misreading, now confirmed by a second measurement.
6. Also: the verse plate is no longer dimmed to a washed-out lilac at 12–17 s.

## Gates
- **overlay-lint:** 0 findings at 0.1 s steps (600 samples) on the final page. Decode check clean (`ffmpeg -xerror`), 1080×1920, 30 fps, H.264, AAC, 60.000 s.
- **Earshot (final audio, `qa/earshot-final.txt`):** VERDICT close, 19 of 23 metrics in range (84 %), 0 critical, 2 major (music presence, hit density), 2 minor (nearly mono, thin bottom); picture-sync 90 %; −14.2 LUFS; true peak −1.0 dBTP; realness 0.80 with 0 of 15 windows leaning synthetic; no dead air.
- **Per-take earshot realness (saved in `qa/takes_earshot/`):** g1 0.83, g3 0.87, g5 0.76, g6 (original) 0.63 [replaced by the split g6/g6b], g7 0.84, g8 0.87, g11 0.80. **Earshot marks no remaining take as wrong; it cannot judge pronunciation.** The final voice track alone: p_real 0.63 with only the silent tail flagged.
- **Voice QC limits:** coverage 0.93–1.08 not met on the chosen g6 (1.46 over eight attempts) and g8 (0.91); Whisper's heard text carries every script word in both. **No take was heard by a person; I cannot listen.**
- **Physics / realism clip gates:** `qa/clip-gates.md` (unchanged this pass).

## Still blocking
1. Realism, Motion: the Earth-chain and road clips (re-rolls coming), the static observatory clip, the blank phone screen.
2. Hook: a larger, clearer Earth anchor and a stronger first second.
3. Audio: music presence and hit density (earshot majors); a human listen to the whole mix and to g3, g6, g6b, g7, g8, g11.
4. "Hanuman's Leap" benchmark is not in the repo; no side-by-side.
