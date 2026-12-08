# QA scorecard — reel-bumrah-ball (60.00 s, 1080x1920, 30 fps)

Independent reviewer (separate agent, did not build it; frames at 1 fps, 360 px sheet, frame diffs, measurements). Full text: `qa/review-raw.md`.
Voice and Mix are **measured only, not heard** (no audio playback in this environment).

| Axis | Score | Note |
|---|---|---|
| Hook | 8 | Frame 0 composed, voice at 0.00 s, "0.52 सेकंड" + live clock |
| Story | 8 | Clean chain 22 yd -> 140 km/h -> 0.52 s -> blink -> 58% -> 153 -> 0.5 m -> 13 ms -> batters read the hand |
| Motion | 6 | Near-static holds at 1-4 s, 7-9 s, 25-34 s, end card |
| Voice | 6 (measured) | ~1 stop >=0.4 s per 3.9 s; Whisper ratio low on g1 (76.7) and g4 (59.7): may be noise, may be real mispronunciation |
| Mix | 6 (measured) | -14.0 LUFS, -1.0 dBTP; voice over rest median 20.3 / p10 13.1 / min 7.9 dB (below 13 dB target); earshot final mix: launch-grade 21/23 |
| Polish | 6.5 | Collisions, small chips, black band on portrait card at 5-9 s |
| Realism | 7 | Arithmetic all correct; bowler in photo is not Bumrah |

**Verdict: NOT SHIPPABLE** (axes < 8; voice never heard by a person).

## Fixed after the review (re-linted: box-lint 0 findings; re-rendered, re-mixed, decodes clean, 60.000 s)
- Bowler identity chip enlarged (22 -> 28 px) and reworded "फ़ोटो में बुमराह नहीं · मैच 2018".
- All info tags 28 px; two overflowing tags shortened.
- End bar: profile 120 -> 176 px, handle 68 px, pills 40 px text.
- "0.47 सेकंड में" headline brightened.
- Earlier: ending hit instead of fade (earshot: final moment +0.8 LU, no fade; mix verdict launch-grade).

## Still open (not fixed)
- Black band ~135 px at top of the portrait card (5-9 s); cyan swoosh crossing caption at 47-52 s; "हाथ पढ़ो" label ghosted at 42-44 s; speed gun "0 km/h" under wipe at ~28 s; stale FREEZE HUD on the final shot.
- Static holds (1-4 s, 25-34 s, final 3 s); lower 25% of frame empty on many scenes; no speech in the last 4.4 s.
- Voice: g1, g4 and the CTA brand "नर्डलॉजिक डॉट सी ओ" need one human listen. Mix min 7.9 dB at soft word tails; thin sub layer; last 4 s leans synthetic (earshot realness 0.57).
- Only 4 photos (Trent Bridge photo reused); no match footage. No re-review was run after the fixes.

Earshot: `qa/earshot-final.txt` (final mix, launch-grade); `qa/earshot-narration.txt` (narration alone; its "no music" flags are expected).
