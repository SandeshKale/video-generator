# qa/scorecard.md — "एल नीनो वाली सर्दी" (60 s, Hindi, nerdlogic.co)

**Shippable: NO.** Two reasons, stated plainly: (1) the voice and the final mix have never been heard by a person (no audio playback in this build environment; earshot is a numeric analyser, not ears); (2) the independent reviewer gave Motion 7 and Polish 7 on the render it saw, and the fixes made after that review were checked by me on stills and lint only, not re-scored by a fresh reviewer.

## Final file
`reel.mp4`: 1080×1920, 30 fps, H.264 CRF 18, +faststart, 60.000 s, 1800 frames, AAC stereo, −14.0 LUFS, −1.5 dBTP, decodes with no errors.

## Independent 7-axis review (fresh agent, 1 fps + 4 fps frame scan, full-size and 360 px views; reviewed the render before the last fix round)
| Axis | Score | Note |
|---|---|---|
| Hook | 8 | Number, real NOAA map and Niño box on frame 0; voice at 0.0 s. Calm map, not a pattern interrupt. |
| Story | 8 | number → scale → IMD forecast → 2023-24 counter-example → cause → recap → send. |
| Motion | 7 | Never static ≥1.5 s, but every cut is the same dip-to-dark fade; thermometer scene (30.8–34.7 s) is one state with a slow zoom. |
| Voice | 7 | Scored from ASR/numbers only (not heard). Whisper large-v3 hears every key number correctly; "शीतलहर" (g6, g10) unconfirmed. |
| Mix | 8 | Numbers only (not heard): −13.99 LUFS; voice over music+SFX median 24.6 dB, min 14.6 dB (targets 19 / 13). |
| Polish | 7 | Old blockers fixed; collisions found in the measuring scene and the western-disturbance counter. |
| Realism | 8 | Illustrative images tagged on the image; ledger numbers match (6,174,312 / 3,287,263 = 1.88; 19.2−8…19.2−5 = 11.2…14.2). |
Reviewer verdict on that render: **NOT CLEAN**.

## Fixed after that review (verified on stills, overlay lint, change-cadence; NOT re-scored)
- Measuring scene (13–17 s): "10°" moved inside the box and no longer starts left of x 150; "5°S"/"170°W" separated; the clipped "भूमध्य रेखा" fragment at the left edge removed.
- Western-disturbance scene: "करीब −80%" no longer overlapped by the bar; clouds no longer cover the "7".
- ONI chart footnote no longer touches the year labels (moved under the eyebrow).
- End card: panel inside x ≤ 918, profile/handle appear within 0.2 s instead of 0.6 s.
- First map eyebrow now says it is a sea-level map ("समुद्र-सतह की ऊँचाई, 1997 (तापमान नहीं)").
- Earlier in the session: ONI stamp, TOPEX/MISR relabelling, "forecast, not a guarantee" tag, send card, Delhi bars, caption trimmed to ~640 chars.

## Not fixed (reviewer should-fix items left open)
- Voice: "ग्यारह से चौदह पर" is spoken as fact (screen says estimate); g7 omits "हफ़्तों तक". Needs a re-take or an edit of the script.
- All scene cuts use the same dip-to-dark fade; no whip/match-move variety.
- ISS-70 Himalaya and ISS-73 photos are reused (29 / 43.5 / 49.7 s and 23.5 / 36 / 49.7 s).
- 20–24 px source labels are unreadable at phone size.
- The 45.8–47.5 s western-disturbance card is top-heavy until "0" lands.
- `qa/asr_large_v3.json` and `qa/coverage.json` predate the final voice; the reviewer re-ran large-v3 on `audio/voice.wav` (numbers correct) but the files were not regenerated.
- End card shows the nerdlogic.co logo and "विज्ञान, हिसाब के साथ" per the brief, not a profile photo or @handle; the repo's @sandesh_explains end-card rule predates this nerdlogic brief. Needs the creator's confirmation.
- Overlay lint reports only background-photo overlaps and four deliberate highlight pills / the MISR on-image tag (41.5 s); it did not catch the collisions above, so it is too lenient for text-box collisions.

## earshot verdicts (numeric, not listening)
- Narration alone (`qa/earshot-narration.txt`): "needs work" (2 critical, 1 major), caused only by the file having no music and a −18.7 LUFS level, both expected before mixing. Realness 0.59 (cloned voice; below the 0.77 bar).
- Final mix, audio only (`qa/earshot-final-mix.txt`): launch-grade, 19/22 in range (91%), 0 critical, 0 major.
- Final mix with video (`qa/earshot-final-mix-video.txt`): launch-grade, 20/23 in range (92%), 0 critical, 0 major. Minor: mono-like stereo (L/R correlation 0.99), low sub-bass, realness 0.57, 28 stop-downs/min.

## Other validation
`change-cadence`: 0 stretches over 2 s (longest 1.5 s). `tools/overlay-lint.mjs` and `tools/text-audit.mjs` outputs in `qa/`. Script is 169 spoken words (brief asked 170–175). Several images are NASA/NOAA public-domain stand-ins (Wikimedia and Openverse were rate-limited), labelled "सांकेतिक".
