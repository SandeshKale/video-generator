# qa/scorecard.md — "एल नीनो वाली सर्दी" (60 s, Hindi, nerdlogic.co)

**Shippable: NO.** (1) The voice and the final mix have never been heard by a person (no audio playback here; earshot is a numeric analyser, not ears), which caps Voice and Mix at 7. (2) The last measured Motion and Polish scores are 7 and the fixes after that review have not been re-scored by a fresh reviewer.

## Final file
`reel.mp4`: 1080×1920, 30 fps, H.264 CRF 18, +faststart, 60.000 s, 1800 frames, AAC stereo, −14.0 LUFS, −1.5 dBTP, decodes with no errors.

## Independent 7-axis reviews (fresh agents each round; frames at 1 fps, a strip at every scene boundary, full size and ~360 px)
| Axis | Round 1 (5ae027e1) | Round 2 | Round 3 (47bb6de8→96fb7a90) | Round 4 (last review) |
|---|---|---|---|---|
| Hook | 8 | 8 | 8 | **8** |
| Story | 7 | 8 | 8 | **8** |
| Motion | 7 | 7 | 7 | **7** |
| Voice | 7 | 7 | 7 (cap) | **7 (cap: not heard)** |
| Mix | 7 | 8 | 8 | **7 (cap: not heard)** |
| Polish | 6 | 7 | 7 | **7** |
| Realism | 6 | 8 | 7 | **8** |
Every round's verdict: **NOT CLEAN**. The last review (round 4) found no pixel blockers; its remaining items were the cut-centre dip, the intermediate thermometer numbers, a map-edge collision at 17–19 s, small source lines, chat-card emptiness, photo reuse and the unheard voice.

**Fixes made after round 4 (render `reel.mp4` in this commit; NOT re-reviewed, so the scores above are the last measured ones, not claims about this render):**
- Cut grammar (whip / rise / push) now overlaps the outgoing and incoming scene by ±35 ms so the single near-empty frame is gone; measured luma at cut centres is ~33–40 against 55–100 around it (a short blurred partial-overlap dip, no longer black).
- Thermometer counter appears only during the real fall (no intermediate numbers); fill and readout are ice-blue (cold) instead of ember orange.
- 17–19 s: headline/sub-headline moved off the map border; the formula note is one line inside the map and the arithmetic moved to the credit line.
- Source lines enlarged from 24 to 28 px (measured: no overflow on any scene); colour-scale ticks 24 px.
- Chat card: typing dots from 0.6 s into the scene. Verdict image tag no longer says "कोहरा नहीं" next to a "कोहरे" chip.

## Cut and end-card changes requested this round
- Transitions: 15 of 19 cuts use whip (L/R), rise or push; 4 map-continuous cuts keep the plain fade.
- End card: creator photo (200 px) + **@sandesh_explains** + nerdlogic.co + LIKE/SHARE/SUBSCRIBE, held ~3.9 s, panel inside x 150–918. The handle choice (underscore form) is the repo's standing note; confirm it with the creator.

## Fixed after that review (verified on stills, overlay lint, change-cadence; NOT re-scored)
- Measuring scene (13–17 s): "10°" moved inside the box and no longer starts left of x 150; "5°S"/"170°W" separated; the clipped "भूमध्य रेखा" fragment at the left edge removed.
- Western-disturbance scene: "करीब −80%" no longer overlapped by the bar; clouds no longer cover the "7".
- ONI chart footnote no longer touches the year labels (moved under the eyebrow).
- End card: panel inside x ≤ 918, profile/handle appear within 0.2 s instead of 0.6 s.
- First map eyebrow now says it is a sea-level map ("समुद्र-सतह की ऊँचाई, 1997 (तापमान नहीं)").
- Earlier in the session: ONI stamp, TOPEX/MISR relabelling, "forecast, not a guarantee" tag, send card, Delhi bars, caption trimmed to ~640 chars.

## Not fixed (reviewer should-fix items left open)
- Voice: "ग्यारह से चौदह पर" is spoken as fact (screen says estimate); g7 omits "हफ़्तों तक"; "नोआ" and "शीतलहर" unconfirmed. Needs re-takes and a native ear.
- ISS-70 Himalaya and ISS-73 photos are reused (29 / 43.5 / 49.7 s and 23.5 / 36 / 49.7 s).
- 20–24 px source labels are unreadable at phone size.
- The 45.8–47.5 s western-disturbance card is top-heavy until "0" lands.
- `qa/asr_large_v3.json` and `qa/coverage.json` predate the final voice; the reviewer re-ran large-v3 on `audio/voice.wav` (numbers correct) but the files were not regenerated.
- ISS photos are still reused (ISS-70/72/73/74/46 each 2–3 times) and ISS hardware is visible in some backgrounds. The CTA voice line says nerdlogic, not "Sandesh Explains".
- Overlay lint reports only background-photo overlaps and four deliberate highlight pills / the MISR on-image tag (41.5 s); it did not catch the collisions above, so it is too lenient for text-box collisions.

## earshot verdicts (numeric, not listening)
- Narration alone (`qa/earshot-narration.txt`): "needs work" (2 critical, 1 major), caused only by the file having no music and a −18.7 LUFS level, both expected before mixing. Realness 0.59 (cloned voice; below the 0.77 bar).
- Final mix, audio only (`qa/earshot-final-mix.txt`): launch-grade, 19/22 in range (91%), 0 critical, 0 major.
- Final mix with video (`qa/earshot-final-mix-video.txt`): launch-grade, 20/23 in range (92%), 0 critical, 0 major. Minor: mono-like stereo (L/R correlation 0.99), low sub-bass, realness 0.57, 28 stop-downs/min.

## Other validation
`change-cadence`: 0 stretches over 2 s (longest 1.5 s). `tools/overlay-lint.mjs` and `tools/text-audit.mjs` outputs in `qa/`. Script is 169 spoken words (brief asked 170–175). Several images are NASA/NOAA public-domain stand-ins (Wikimedia and Openverse were rate-limited), labelled "सांकेतिक".
