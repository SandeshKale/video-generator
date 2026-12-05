# QA scorecard and stage report — Hanuman Chalisa × सूरज की दूरी

**Status: NOT SHIPPABLE YET.** The 7-axis rule says ship only when every score ≥ 8. Axes that depend on the Grok clips cannot be scored until the clips are in the cut, and no one has listened to the voice. Scores below are my own and honest; "n/s" = not scorable yet. What exists today is an **overlay-only cut** (`reel.mp4`: flat-shape visuals, no AI-video clips).

## 7-axis scorecard (overlay-only cut, self-assessed, no independent reviewer ran)
| Axis | Score | Evidence / what blocks ≥ 8 |
|---|---|---|
| 1 Hook (first 3 s) | 8 | Frame 0 is composed: Sun filling frame, headline chip, caption, voice from 0.00 s, Sun pulls back to reveal Earth. Not yet the Grok child-hand shot. |
| 2 Story / clarity (10th-pass audience) | 8 | One question, one calculation, units drop on their words, to-scale bars, honesty line on screen and in voice. |
| 3 Visual realism & physics | n/s | Needs the Grok clips; physics gate not run (no clips). The flat overlay layer has no physics claims. |
| 4 Motion / camera | 6 | Overlay motion is eased and word-timed, but there is no camera move beyond the Sun pull-back; scenes 5–10 are mostly static plates. Clips will carry this. |
| 5 Voice | 7 (unverified) | OmniVoice cloned from the liked opening take (sim 0.94–0.98), no tempo change, 9 pauses injected; coverage gate 0.93–1.08 met on g1–g5, g7, g9, g10; **missed on g6 (1.18) and g8 (0.91)**, the best-scoring take of 4 was kept and the heard text carries every word (Whisper writes numbers as digits). **Nobody has listened to it.** |
| 6 Audio mix | 8 | −14.2 LUFS, −1.2 dBTP, earshot "launch-grade" (92 %, 0 critical/major). Voice over music median 28 dB, min −32 dB on near-silent word tails. Not auditioned. |
| 7 Polish / branding / CTA | 7 | Devanagari captions 46 px, no plates; end card with logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE held ≈ 3.6 s; final frame does **not** yet echo the opening Sun (needs the village clip's last frame). |

## Gate results
- **Pace gate (before voice work):** 164 spoken words (brief said 173; the extra were symbols). 51.6 s voiced at 3.18 w/s + 7.2 s gaps = 58.8 s ≤ 60 s. **Actual:** speech ends at 56.41 s (faster than planned), 3.6 s left for the end card. Voice never sped up.
- **Voice QC:** per-take Whisper coverage/flow gate (table in `audio/qc3.json`); pause injection (`scripts/pause_inject.py`, 9 pauses, +3.4 s); `voice_pause_report`: silence 33 %, a stop ≥ 0.4 s every 4.6 s; earshot critique on the voice alone and on the final cut. **Pronunciation of every proper noun/number was checked only through Whisper's heard text** (तुलसीदास, चौपाई, जोजन, सहस्र, "पंद्रह करोड़", "छियानवे लाख", "तेरह लाख" all appear; g6 "आठ, नौ करोड़ साठ लाख मील" is heard garbled by Whisper in one pass and correctly in another). A human listen is required: g3 (Awadhi verse), g6, g7, g8.
- **Devanagari proofread:** every on-screen string was read on frames of the final MP4 (headline, eyebrows, verse, unit chips, formula, stamp, bar labels, 109/13 लाख lines, honesty chip, send card, end card, captions). No typo found. Captions are the script text verbatim.
- **Layout:** frames checked at 12 times and 3 rounds of fixes (yellow-on-yellow headline, chip vs caption, card overlaps, Sun behind cards, frame-0 headline). `overlay-lint` was **not** run (the page uses a different structure); the safe-zone check was by eye.
- **Physics / realism / contact gates:** **not run, no clips.** Procedure is in `script.md` stage 5.
- **Facts:** arithmetic re-checked (96,000,000 mi × 1.60934 = 154,496,640 km; +3.27 % vs 1 AU). Honesty line kept; NASA is not claimed anywhere.

## Stage report
1. Refined script: done (`script.json`, ledger in `script.md`).
2. Visual strategy: done (style record `flat-space-explainer`, scene table, 6 families, benchmark block).
3. Character consistency: plan done (child Hanuman cast rules); nothing to verify without clips.
4. Ultra realism: spec done; depends on clips.
5. Physics: gate defined; **pending clips**.
6. Deep QA: partial (see above).

## Pending / open
- **Grok clips** (not provided): hook, stakes, leap, road ×2, measure, sun, village ×2. Names in `site/index.html` `SLOTS`; the page has no video-seeking code yet — add it when the first clip lands (CLAUDE.md pattern: seek `(frame+.5)/fps` on `seeked`, VP9 webm).
- Human listen to the voice; independent 7-axis reviewers; physics gate.
- "Hanuman's Leap" (the benchmark named in the brief) is not in this repository; the comparison in `script.md` is against repo benchmarks only.
- No "pipeline skill" exists in the repo; I followed CLAUDE.md.
- Final deliverable spec: the current MP4 is 1080×1920, 30 fps, H.264 CRF 18, +faststart, 60.00 s, −14.2 LUFS stereo (meets the format; it is not the final cut).
