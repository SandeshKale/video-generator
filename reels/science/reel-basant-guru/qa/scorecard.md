# Basant / Guru reel — independent 7-axis scorecard

Reviewed by fresh independent reviewer subagents (not the builder), on the delivered `reel.mp4`. Voice and Mix are judged from measured data only; **no human has listened**, so neither is scored above 8.

## Round 1 (first full cut) — scores
Hook 8 · Story 8 · Motion 7 · Voice 7 · Mix 8 · Polish 6 · Realism 7 → NOT shippable.
Fixed afterwards: illegible "knowledge." highlight (39–44 s), telescope clip under "binoculars" (34–38 s), AI tag vs ruler labels, hook headline now composed at frame 0.

## Round 2 (after those fixes) — scores
| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Frame 0 already shows a full Jupiter, 3-line headline, date chip and caption; voice starts at 0.00 s. |
| Story / Script | 8 | Clear chain (not a star → Guru → Basant Panchami → opposition → 652 M km / 36 light-min → size → how to spot → moons → astrology labelled belief → checklist → CTA); numbers match caption.md. |
| Motion | 7 | Data graphics move well (odometer, clock, counters, arc, bars, moons). Source clips are mostly push/pan; real in-picture motion only in diya flame, headlamp torch, chai steam, Jupiter bands. Counters lag the voice by ~1 s in two places. |
| Voice | 7 (measured, unheard) | Coverage 0.941–1.000 (gate 0.93–1.08), max 3.57 words/s, speed 1.0. Three words need a human ear: "लाख" (~16 s), second "बसंत पंचमी" (~42 s), "नर्डलॉजिक" (~52 s). |
| Mix | 7 (measured, unheard) | −14.0 LUFS, −1.4 dBTP; voice over music+SFX median 22.8 dB, p10 19.4, min 15.9. |
| Polish | 7 | Layout inside safe zone, captions clear; end card shows nerdlogic logo ring, nerdlogic.co, LIKE/SHARE/SUBSCRIBE. Defects: SIRIUS label contrast, AI tag touching eyebrow chip. |
| Realism | 7 | No garbled text/logos in any clip; clips plausible. Mismatches: sunrise clip under "rises in the east at sunset" and a dusk telescope behind "around midnight" (26–30 s). |

## Fixes made after round 2 (re-rendered slices r2, r3)
- SIRIUS bar label: its fade-in threshold was too high (label stayed ~30 % opaque); now fully opaque once the bar is wide enough.
- 26–30 s background: sunrise and telescope clips replaced by night-sky clips so nothing contradicts the narration.
- AI tag moved up 4 px, clear of the eyebrow chip.
Re-spliced delivered file: 60.000 s, 1080x1920, 30 fps, 73.8 MB, -14.0 LUFS, -1.4 dBFS true peak, motion gate 0 static windows (min diff 3.42). Frames at 27, 29.95, 30.1, 32.5 s checked by eye: night-sky background, Sirius label legible, seam clean. A ~0.5 s near-empty transition remains at ~34 s and ~48.8 s. A third independent review was NOT run on this last splice; the scores above are from round 2.

## Shippable? **NO**
**Single blocker: Motion 7.** Most of the 12 AI clips are slow digital push-ins on stills with little movement inside the picture, so the 8+ bar for Motion cannot be reached from the page side. Exact re-roll prompts (Jupiter, night sky ×2, marigolds, mustard, books) are in the Drive folder file `BASANT-REROLL-PROMPTS.md`.

Voice and Mix stay capped at 7–8 until a person listens to the three flagged words and the mix.

## Open items before posting
1. Re-roll the clips listed above, swap them into `site/v/`, re-render, re-score.
2. A Hindi speaker listens: "लाख", second "बसंत पंचमी", "नर्डलॉजिक".
3. Reference-still credits (photographer / licence) are not in the Drive folder; add if any is CC BY / CC BY-SA.
4. Verify Basant Panchami = Thu 11 Feb 2027 on drikpanchang (secondary sources only so far).
5. Counters lag the spoken number by ~1 s at 15.2 s ("65.2") and ~23.5 s ("1,300"): pull counter starts earlier (not yet done).
