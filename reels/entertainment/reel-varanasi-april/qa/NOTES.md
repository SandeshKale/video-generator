# Varanasi April reel — QA notes (24 Dec 2026, build-only, nothing posted)

Deliverable: `reel.mp4` — 1080×1920, 30 fps, **47.00 s** (1410 frames; the April brief has no 60 s rule and the story needs no padding), stereo, −13.9 LUFS, −2.0 dBFS peak, 13 MB, decodes clean.

## What this cut is
A proxy cut. There is **no film or generated footage** in it: every picture is code-drawn (flip calendar, countdown ring, role rings, trident on ghat steps, month strip, stamp, conflicting-budget bars, poll, end card), over a drawn ghat-night background. All six clip slots from `clip-prompts.md` are held by these cards and are **PROXY, to be replaced** when the clips exist. A label on screen says "कोड से बना चित्र · असली फ़िल्म-फ़ुटेज नहीं" until then. No Varanasi trailer or glimpse frames are used (not licensed).

## Gates
| Gate | Result |
|---|---|
| Semantic clip QC (`tools/semantic_clip_qc.py`) | **Not applicable: no video clip is in the cut.** Each new clip must pass before it enters assembly. |
| Voice: OmniVoice clone of the liked take, speed 1.0, no tempo change | done; `qa/coverage.json`: all nine groups 0.95–1.06 after the number-word fix (g2 first read 0.77 only because Whisper writes "7 अप्रेल 2027" as digits) |
| Pace (caption tokens per voiced span, incl. designed pauses) | g1 3.45, g2 2.89, g3 3.04, g4 3.29, g5 3.32, g6 3.48, g7 3.28, g8 3.13, g9 2.77 (all ≤ 3.6) |
| Pronunciation evidence (`qa/pron_en.json`) | Whisper hears वाराणसी as "वारान्सी", राजामौली as "राजा मौली", तारीख़ as "तारिक": spelling noise on names, not checked by ear |
| Earshot on the final file | launch-grade, 20 of 23 metrics, 92 % weighted, 0 critical, 0 major; minors: nearly mono, thin low end, realness p_real 0.75 "low" |
| Mix stems (voiced 250 ms windows) | voice over everything else: median 33.6, p10 28.5, min 24.8 dB |
| Motion gate | 0 static windows, min frame diff 2.85, median 5.7 |
| Overlay lint (`site`, 0.25 s) | 0 findings (safe zone, caption band, overlaps) |
| Frames of the delivered file | 22 frames at every scene and the end card viewed (contact sheet) |
| End card | nerdlogic logo (circle, lime ring) + `nerdlogic.co` + LIKE · SHARE · SUBSCRIBE; the buttons land on their spoken words; held ≥ 2.8 s |

## Fixes made while building
- Whisper wrote the date as digits so g2 failed the coverage gate: the gate's digit map was extended, then the pass was confirmed at 0.967.
- Four groups read faster than 3.6 words/s: fixed with designed phrase pauses at real phrase ends (0.3–0.55 s, inserted between words, no speed-up, no tempo change).
- First render had almost no motion (median frame diff 1.8, 208 static windows): added an ambient diagonal light sweep and a slow camera push on the drawn set; median 5.7, 0 static.
- The canvas ticker text overlapped itself: replaced by a DOM marquee in the safe zone.

## Self-review scorecard (no independent reviewer allowed this session; my own scores, biased toward my work)
| Axis | Score | Evidence |
|---|---|---|
| Hook | 7 | the question "क्या यह सात अप्रैल को आएगी?" is spoken inside 4 s over a slamming calendar page; no live-action hook |
| Story | 8 | one honest reversal (official 7 Apr vs reported August, makers silent), a refusal to state the conflicting budget, a poll as the loop |
| Motion | 7 | 0 static windows, but all motion is drawn UI, no footage |
| Voice | 7 | gates pass, launch-grade audio; names unconfirmed by ear |
| Mix | 8 | stem median 33.6 dB, earshot launch-grade |
| Polish | 7 | lint 0, but plain flat design and an empty river in the lower third |
| Realism | 3 | no photoreal or live-action picture at all |
**Not shippable.** Single blocker: the six clips (`clip-prompts.md`). Open items for posting: the date can move (reports of August), the budget stays unstated, one native listen for the names, re-open every source in `sources-alt.md` first.
