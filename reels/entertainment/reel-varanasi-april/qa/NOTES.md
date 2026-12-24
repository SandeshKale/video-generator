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


## Round-1 independent review (24 Dec) and code-side fixes
Independent reviewer scores: Hook 5, Story 6, Motion 4, Voice 5, Mix 6, Polish 4, Realism 2. NOT SHIPPABLE; the earlier self-scores above (7/8/7/7/8/7/3) were too generous and are superseded by these.
Blocking defect found on the delivered file: the caption (`#cap`) and the "code-drawn" label (`#lab`) never rendered (the CSS had no `position:absolute`), so my earlier note that the label is on screen was false for that render. Fixed in the next render (caption and label verified on frames); the earlier lint could not see it because the elements were out of flow.
Other fixes applied (no clips, no new voice): frame-0 calendar fully in frame and headline from t=0; cast plates re-spaced (rings inside the safe zone, ticker hidden in the cast scene so it cannot strike the third plate); date-scene ring label moved off the ring and the month strip replaced by a 30 Jan 2026 → 7 Apr 2027 timeline inside the safe zone; stamp moved off the "7"; bull label made honest (trident symbol only, no bull is drawn); equal-height budget bars; "DIRECTOR'S POST" changed to "AS REPORTED" because the post was not opened in this session; mix: stronger music bed with a sub layer and a wider stereo image.
`qa/coverage.json` marks g5 `ok:false`: cov 1.10 (above the 1.08 ceiling) because Whisper wrote Latin words ("trade reports", "film"); reading the heard text, every script word is present. Treated as a spelling artefact, flagged here rather than hidden.
Still open: six photoreal clips (Realism), native listen to names (वाराणसी, राजामौली, तारीख़) and the CTA brand, and the date re-check on the posting day. The 15 Nov 2025 line is spoken without the year.

## Round-2 independent review (24 Dec) — PARKED
Delivered file after the fixes above (47.00 s, 1080x1920, 30 fps, stereo, -13.8 LUFS). Independent r2 scores (r1 in brackets): Hook 5 (5), Story 7 (6), Motion 5 (4), Voice 7 capped, names unheard (5), Mix 6 (6), Polish 5 (4), Realism 2 (2). NOT SHIPPABLE. Earshot: launch-grade, 95 % weighted, 0 critical / 0 major (minor: thin low end, near-mono). Stem check: voice over rest median 27.4 dB, min 18.1 dB. The reviewer measured a true/sample peak of about -0.8 dBFS on the file, while the mix report says -2.1 dBTP; treat the mix report's peak figure as unverified.
Verified fixed: captions and label render, ticker no longer strikes the cast plate, cast rings inside the safe zone, ring label off the ring, stamp off the "7", frame 0 fully in frame, equal budget bars.
Open, code-side (not done: the cut is parked): month strip still outside x150-918 (18.6-24.9 s), timeline end labels near the edges (5.4-8.4 s), red cast ring touching the caption, trident shaft/dots through the caption band (13-18 s), hard water-rectangle edge at y~1710, ticker unreadable at phone size and "DATE OFFICIAL" unattributed, 432-day ring reads like days remaining (real figure from 24 Dec 2026 is 104), poll card B empty ~3.5 s, empty lower half of the end card, voice says "बैल" while only a trident is drawn, stamp "NO OFFICIAL CHANGE" firmer than the voice (use "NOT ANNOUNCED"), mix near-mono.
Parked on the creator's decision (24 Dec): no clip generation, no spend, no posting. Resume only when clips are approved and the 7 Apr vs August question is settled enough to post.
