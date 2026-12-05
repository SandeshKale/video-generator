# QA scorecard and stage report — Hanuman Chalisa × सूरज की दूरी (final candidate: 7 clips incl. re-rolled 3/4/6, spoken CTA)

**VERDICT: NOT SHIPPABLE. Three independent reviewer passes (fresh agents, frames only) all said DO NOT SHIP; no axis reaches 8 except Story.** `reel.mp4` is a complete, valid 60 s cut kept as a **candidate**. Nothing below was audioed by a human.

## 7-axis scorecard (independent reviewer; round 3 on the final cut, rounds 1 and 2 in brackets)
| Axis | Score | Evidence |
|---|---|---|
| Hook (first 3 s) | **6** (7, 7) | Big Sun + "15 करोड़ km" plate from frame 0, voice at 0.00 s. Reviewer: no Earth or question in frame 0, plate near the top safe edge; I changed the headline so it no longer repeats the caption, which the reviewer did not rate as an improvement. |
| Story / clarity | **8** (7, 7) | Verse → 12,000 × 1,000 × 8 → 9.6 crore mi → 15.4 vs 14.96 → ~3 % → honesty line is clear. |
| Motion / camera | **6** (6, 6) | Counters roll, bars grow, highlights sweep, clips move; the observatory/leaf/Earth-chain scenes still read as slow. |
| Voice | **7, wording only** (7, 7) | Reviewers cannot hear. **No take has been listened to by a person, and I cannot listen.** Machine evidence in `Voice QC` below. |
| Mix | **not judged by reviewers**; my measurements: earshot "close" (84 %), picture-sync 91 %, −14.2 LUFS, −1.0 dBTP, realness p_real 0.82 | Two earshot majors remain: music presence 58 % (limit 62 %) and salient-hit density 1.97/s (limit 1.66). Voice over music+SFX median 22.0 dB, min −32 dB on near-silent word tails. Not auditioned. |
| Polish / branding / CTA | **6** (5, 6) | Spoken CTA now ends the reel ("लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को"); card with larger chips held ≥ 3.5 s on top of the Sun echo. Reviewer: tag/plates inconsistent, chips still small, a stacked plate covers the phone at ~52 s. |
| Realism | **6** (6, 6) | Re-rolled toddler is natural; the Earth chain reads as a tile, the road clip as an AI beam, the observatory shot is static. |

## What changed in this pass
- Clips: 03 (leap), 04 (road), 06 (Earths in the Sun) replaced with the re-rolls; gates in `qa/clip-gates.md` (all PASS-LABELLED; flagged: a stray flare in the leap clip, Earth count not 109 in the Sun clip, stylised scale).
- Captions paginated to at most 2 lines (fixes the four-line 43–46 s caption); the "AI VIDEO" tag moved clear of captions and the brand card.
- Hook headline no longer repeats the caption; larger equation and honesty chip; rolling counters and moving highlights on chips and bars.
- **Spoken like/share/subscribe ask added** (new take g11); the numbers sentence was split into g6 + g6b after earshot flagged the original g6 (`p_real` 0.63, one window leaning synthetic).

## Gates
- **overlay-lint:** **0 findings** at 0.1 s steps (600 samples), final page.
- **Decode check:** `ffmpeg -v error -xerror -i reel.mp4 -map 0:v:0 -map 0:a:0 -f null -` is clean; 1080×1920, 30 fps, H.264 High, AAC, 60.000 s.
- **Voice QC:** per-take Whisper gate (coverage 0.93–1.08 NOT met on g6 [1.00–1.46 over eight tries, chosen take by score], g6b [1.00 ✓], g8 [0.91]); heard text carries every script word for g3/g6/g6b/g7/g8/g11 (prompted and plain decodes in this log); pause injection; `voice_pause_report`: silence 29 %, a stop ≥ 0.4 s every 4.3 s; per-take earshot realness: g1 0.83, g3 0.87, g5 0.76, g6 0.63 (original; leaning synthetic), g7 0.84, g8 0.87, g11 0.80; voice track alone p_real 0.63 with only the silent tail flagged; final film p_real 0.82, 0 of 15 windows leaning synthetic. **Pronunciation was judged by Whisper's heard text only. "No take ships unheard" is NOT satisfied.**
- **Physics/realism/contact:** clips 1–7 reviewed by eye on stills (one reviewer) — `qa/clip-gates.md`.
- **Safe zone:** measured by the lint (x 146–922, y 138–1540, caption band) — clean. The reviewer's comments about eyebrows and the top plate being inside the top 140 px refer to elements whose measured top is y ≥ 150, so I treat them as a misreading of a 432 px frame, but I did not re-measure with an independent tool.

## Left open (in order)
1. A human listen to the whole mix and especially g3, g6, g6b, g7, g8, g11 (new CTA brand: Whisper writes "nerdlogic.co" when prompted and a garbled variant when not).
2. Score ≥ 8 on Hook, Motion, Polish, Realism requires: a frame-0 with the Earth or a question, a livelier observatory/leaf shot, the Earth-chain and road clips replaced, bigger LIKE/SHARE/SUBSCRIBE chips, and the "भेजो" plate off the phone.
3. Two earshot majors (music presence, hit density).
4. "Hanuman's Leap" is not in the repo; no side-by-side.
