# QA scorecard — reel-bumrah-ball, round 2 (11 Dec 2026; 60.000 s, 1080x1920, 30 fps, clean decode)

Independent reviewer (a fresh agent, did not build it). Full text: `qa/review2-raw.md`. First review (before this round): `qa/review-raw.md`.
**Voice and Mix are measured only, not heard** (no audio playback exists in this environment).

| Axis | Round 1 | Round 2 | Needed |
|---|---|---|---|
| Hook | 8 | 8 | 8 |
| Story | 8 | 8 | 8 |
| Motion | 6 | **6.5** | 8 |
| Voice | 6 | **6.5** (measured, not heard) | 8 |
| Mix | 6 | **6.5** (measured, not heard) | 8 |
| Polish | 6.5 | **7** | 8 |
| Realism | 7 | 8 | 8 |

**Verdict: NOT SHIPPABLE as scored.** Four axes are below 8, and the reviewer states Voice and Mix cannot honestly exceed ~7 until a person listens.

## What was done this round
- **Real voice error found and fixed:** the TTS says both "उनतालीस" (39) and "उनचास" (49) as 49 (second ASR large-v3 heard 49 in 8 of 8 test takes), so the shipped voice said 49 m/s where the screen shows 38.9. g4 and g5 now say "अड़तीस दशमलव नौ" (large-v3 reads back 38.9). g3 and g13 re-taken too (g3 now reads back 20.12; before it dropped "एक"). Full narration readback (`qa/lv3-fullvoice.txt`): every number matches (20.12, 38.9, 0.52, 0.3, 153, 0.47, 13) and the brand reads back as "nerdlogic.co". g1 reads back clean in large-v3 (the earlier "आदा सेकंट" was medium-model noise).
- **Mix minimum fixed:** gain riding holds music+SFX >= ~14.7 dB under the voice: voice over rest median 22.0, p10 15.4, **min 14.7 dB (was 7.9; target >= 13)**, n=364 windows; -14.0 LUFS, -0.9 dBTP. Earshot final mix: launch-grade (20 of 23, 0 critical, 0 major); music present in every window.
- Visual: header chip widened, ring moved off the caption (49 s), "हाथ पढ़ो" label fades in faster, end bar larger, voice now ends at 57.1 s so the end card has less dead air. box-lint 0 findings.

## Why each axis is below 8
- **Motion 6.5:** ~13 s of near-static picture (2–5 s frozen card, 28–32 s the 58% card lingers about 1 s past its line, 34–37 s the 0.5 m board, 53–56 s end card). Not changed this round; fixing needs new animation layers and a re-review.
- **Voice 6.5:** all numbers verified by two ASR models, flow gates pass, but nobody has heard it. Silence is 24% with a stop >= 0.4 s every 4.3 s (brief asked ~30% / every ~3 s; the 2.9 s of slack before the end card was kept for the CTA hold). g1, the "अड़तीस दशमलव नौ" line and the CTA brand need one human listen. g13 reads back "याद रखें" where the caption says "रखिए" (one word).
- **Mix 6.5:** numerically strong (min 14.7 dB, launch-grade), unheard; remaining earshot minors: thin sub layer, near-mono, synthetic lean at 8–12, 32–36, 52–56 s.
- **Polish 7:** after the reviewer's list I fixed the header chip, the 49 s ring and the label fade; not re-reviewed. Still open: photo credit chip near the caption at ~44 s; "RELEASE POINT" ring and speed gun sit on a non-Bumrah bowler under a Bumrah voice line (chip says "फ़ोटो में बुमराह नहीं"); voice says "बीस मीटर" while the screen shows 20.12 m.
