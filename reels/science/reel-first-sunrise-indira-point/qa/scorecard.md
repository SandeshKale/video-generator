# Scorecard — "पहला सूरज · अरुणाचल में नहीं?" (build of 31 Dec 2026, publish target 31 Dec ~20:00 IST)

**Verdict: NOT cleared at the 8-on-every-axis bar.** Hook, Story and Voice reach 8; Motion, Mix, Polish and Realism are 7 (self-scores). Nothing was posted, scheduled or sent from this session. Muse decides whether a 7 on those axes is acceptable (the Maa ki awaaz precedent: user accepted Realism 7); I have not assumed it.

Delivered file: `reel.mp4` — h264 1080×1920, 30 fps, 1800 frames, **60.000 s**, AAC stereo 48 kHz, 9904878 bytes (~9.9 MB), clean decode (`ffmpeg -xerror`). **−14.2 LUFS, true peak −1.7 dBFS** (measured on the delivered file). Cover `cover.png` ("पहला सूरज / अरुणाचल नहीं?", 4 words, checked at 3:4 tile size, nerdlogic logo chip inside the crop).

## Scores (all self: the independent-reviewer subagent is not available in this session, so no independent review ran)
| Axis | Score | Why |
|---|---|---|
| Hook | 8 | Frame 0 is composed (headline, 05:25:37 vs 05:53:14, two pins, voice starts at 0.00 s); the contradiction ("first sunrise… not Arunachal?") lands in 3 s. |
| Story | 8 | One cause chain: two sunrises → the clock is one (IST) while the sun cares about east *and* north → Dong is ~13 min east but its January day is 10 h 24 m vs 11 h 45 m → south leads 14 Oct–28 Feb, Dong from 1 Mar → honest hedge (calculation, not a guarantee, access reportedly restricted) → New Year line + CTA. |
| Motion | 7 | Continuous Blender camera/sun motion in every scene, looping pulses and moving beads on the globe, plate and chart scenes. Frame-difference check (`qa/motion-check.json`, caption band and UI zones masked): mean step 5.5, but 7 half-second windows under 0.6 (20.0–22.5 s and 29.5–30.5 s), the settled arc plate and the chart hold. Not optical flow. |
| Voice | 8 | OmniVoice clone, one reference take, never sped up (g4 re-rolled at 0.94, g3/g5/g8 at 0.9); every take ≤ 3.6 words/s (3.02–3.50); earshot launch-grade. Whisper-heard coverage (my script-letter skeleton check) is 0.92–1.00 on eight takes and 0.85 on g3: the misses are Whisper spelling Devanagari numerals and names loosely ("तिर्पन", "सूरच"), which cannot be told apart from a slight mispronunciation without a native listen. **No human listened**; per the 23 Dec ruling earshot is the gate, so this is not a blocker. |
| Mix | 7 | Earshot launch-grade (0 critical, 0 major, 1 minor: realness p_real 0.74, "pro-produced" band starts at 0.77). Voice over music+SFX: median 16.7 dB, p10 13.3, **min 9.8 dB** (n=94, 250 ms windows inside words) — min is under the 13 dB target at soft word tails, so Mix stays 7. Music is audible by design (creator preference). |
| Polish | 7 | Plain 40 px captions inside the safe zone, overlay-lint 0, Devanagari lint 0, nerdlogic end card (atom logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE on their words) held ≈6 s. Known blemishes: the "नया साल मुबारक" headline sits under the end card as it fades in; empty bottom third on the plate and chart scenes; several mono labels at 24–30 px; the lighthouse beam end is rounded. |
| Realism | 7 | Real NASA Blue/Black Marble globe with true sun geometry, but the island close-up (NASA GIBS) was unreachable so the dawn scene is a drawn lighthouse and flat-shaded clouds, labelled as drawn. No generated or stock footage, so semantic clip QC is N/A. |

## Gates actually run on the delivered file (tools/gates.sh)
- ffprobe/decode/loudness: above. overlay-lint: **0 findings over 240 samples** (0.25 s step). Devanagari lint: **0 findings** on 38 strings. earshot: **PASS launch-grade, critical 0, major 0, minor 1, 22/23 in range**.
- Semantic clip QC: N/A (no clips; Blender graphics + NASA textures only).
- Frame review of the delivered MP4 (14-frame sheet every 4.2 s + end frame, dips at 19.5/26.5/32.9 s checked earlier): captions break per sentence, spoken word highlighted, dips clean, end card correct.
- Facts discipline: IST sunrise 05:25:37 (Indira Point / Great Nicobar) vs 05:53:14 (Dong), flat sea-level horizon, "by the clock, calculated"; east lead ~13 minutes (the earlier "12" was a wrong rounding); never "official", "easternmost", "first in the world"; no invitation to visit ("पाबंदियों की ख़बरें हैं, स्क्रीन से देखिए", on screen "रिपोर्ट के मुताबिक · आदेश हमने नहीं देखा"); lighthouse only "लाइटहाउस आज भी है".

## Voice table (final takes)
| take | words | sec | words/s | note |
|---|---|---|---|---|
| g1 | 12 | 3.44 | 3.49 | cov 1.00 |
| g2 | 12 | 3.76 | 3.19 | cov 0.97 (numerals spelt loosely) |
| g3 | 12 | 3.97 | 3.02 | cov 0.85: "दोंग/तिरपन/सत्ताईस" spellings |
| g4 | 14 | 4.40 | 3.18 | re-rolled at 0.94 |
| g5 | 23 | 7.00 | 3.29 | re-rolled at 0.9 |
| g6 | 18 | 5.29 | 3.40 | |
| g7 | 22 | 6.28 | 3.50 | |
| g8 | 21 | 6.28 | 3.34 | re-rolled at 0.9 |
| g9 | 19 | 6.27 | 3.03 | CTA; Whisper heard "शेर" for "शेयर" and "नर्ड लोजिक" for "नर्डलॉजिक" |

## Discovery worth carrying forward
`audio_mix.py`'s `tone()` used a scalar frequency when no glide was given, so `cumsum` produced a constant phase and every pad/pluck/chime was a DC blip: the music bed was effectively silent and the DC inflated the limiter. Fixed here (`ff = np.full(n, f)`). The same bug is in the copies in older reels (e.g. reel-pumice-raft); their mixes may have had less music than reported.

## Human-only items (none of these were done)
1. Native Hindi listen + cold read: check "ग्रेट निकोबार", "डोंग", "तिरपन", "चौदह अक्टूबर", "नर्डलॉजिक".
2. 31 Dec checks that cannot be made from this container (hosts blocked): IMD forecast for the Nicobars, A&N Administration access notice, DGLL lighthouse page, Business Today article text.
3. Set the platform's AI/altered-content toggle by hand (the caption carries the disclosure).
4. Independent visual review, and the decision whether Motion/Mix/Polish/Realism at 7 is acceptable to ship.
