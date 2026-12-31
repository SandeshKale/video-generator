# Scorecard — "पहला सूरज · अरुणाचल में नहीं?" (build of 31 Dec 2026 incl. the cross-session fix round; publish target was ~20:00 IST 31 Dec: the fix round finished after that, so Muse should pick the posting time)

**Verdict: NOT cleared at the 8-on-every-axis bar.** Hook, Story and Voice reach 8; Motion, Mix, Polish and Realism are 7 (self-scores). Nothing was posted, scheduled or sent from this session. Muse decides whether a 7 on those axes is acceptable (the Maa ki awaaz precedent: user accepted Realism 7); I have not assumed it.

Delivered file: `reel.mp4` — h264 1080×1920, 30 fps, 1800 frames, **60.000 s**, AAC stereo 48 kHz, 9,996,156 bytes (~10.0 MB), clean decode (`ffmpeg -xerror`). **−14.2 LUFS, true peak −1.7 dBFS** (measured on the delivered file, after the fix round). Cover `cover.png` ("पहला सूरज / अरुणाचल नहीं?", 4 words, checked at 3:4 tile size, nerdlogic logo chip inside the crop).

## Scores (all self: the independent-reviewer subagent is not available in this session, so no independent review ran)
| Axis | Score | Why |
|---|---|---|
| Hook | 8 | Frame 0 is composed (headline, 05:25:37 vs 05:53:14, two pins, voice starts at 0.00 s); the contradiction ("first sunrise… not Arunachal?") lands in 3 s. |
| Story | 8 | One cause chain: two sunrises → the clock is one (IST) while the sun cares about east *and* north → Dong is ~13 min east but its January day is 10 h 24 m vs 11 h 45 m → south leads 14 Oct–28 Feb, Dong from 1 Mar → honest hedge (calculation, not a guarantee, access reportedly restricted) → New Year line + CTA. |
| Motion | 7 | Continuous Blender camera/sun motion in every scene, looping pulses and moving beads on the globe, plate and chart scenes. Frame-difference check (`qa/motion-check.json`, caption band and UI zones masked): mean step 5.5, but 5 half-second windows under 0.6 (20.5–23 s), the settled arc plate hold. Not optical flow. |
| Voice | 8 | OmniVoice clone, one reference take, never sped up (g4 re-rolled at 0.94, g3/g5/g8 at 0.9); every take ≤ 3.6 words/s (2.93–3.51); earshot launch-grade. Whisper-heard coverage (my script-letter skeleton check) is 0.92–1.00 on eight takes and 0.85 on g3: the misses are Whisper spelling Devanagari numerals and names loosely ("तिर्पन", "सूरच"), which cannot be told apart from a slight mispronunciation without a native listen. **No human listened**; per the 23 Dec ruling earshot is the gate, so this is not a blocker. |
| Mix | 7 | Earshot launch-grade (0 critical, 0 major, 1 minor: realness p_real 0.74, "pro-produced" band starts at 0.77). Voice over music+SFX: median 15.7 dB, p10 12.3, **min 8.8 dB** (n=115, 250 ms windows inside words) — min is under the 13 dB target at soft word tails, so Mix stays 7. Music is audible by design (creator preference). |
| Polish | 7 | Plain 40 px captions inside the safe zone, overlay-lint 0, Devanagari lint 0, nerdlogic end card (atom logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE on their words) held ≈6 s. Known blemishes: the "नया साल मुबारक" headline sits under the end card as it fades in; empty bottom third on the plate and chart scenes; several mono labels at 24–30 px; the lighthouse beam end is rounded. |
| Realism | 7 | Real NASA Blue/Black Marble globe with true sun geometry, but the island close-up (NASA GIBS) was unreachable so the dawn scene is a drawn lighthouse and flat-shaded clouds, labelled as drawn. No generated or stock footage, so semantic clip QC is N/A. |

## Gates actually run on the delivered file (tools/gates.sh)
- ffprobe/decode/loudness: above. overlay-lint: **0 findings over 240 samples** (0.25 s step). Devanagari lint: **0 findings** on 38 strings. earshot: **PASS launch-grade, critical 0, major 0, minor 1, 22/23 in range**.
- Semantic clip QC: N/A (no clips; Blender graphics + NASA textures only).
- Frame review of the delivered MP4 (14-frame sheet every 4.2 s + end frame, dips at 19.5/26.5/32.9 s checked earlier): captions break per sentence, spoken word highlighted, dips clean, end card correct.
- Facts discipline: IST sunrise 05:25:37 (Indira Point / Great Nicobar) vs 05:53:14 (Dong), flat sea-level horizon, "by the clock, calculated"; east lead ~13 minutes (the earlier "12" was a wrong rounding); never "official", "easternmost", "first in the world"; no invitation to visit ("पाबंदियों की ख़बरें हैं, स्क्रीन से देखिए", on screen "रिपोर्ट के मुताबिक · आदेश हमने नहीं देखा"); lighthouse only "लाइटहाउस आज भी है".

## Cross-session fix round (31 Dec, 13:15 UTC note from another session)
Applied: Great Nicobar island named before Indira Point (the island has points up to ~3 s earlier: Galathea Bay 05:25:34, Indira Point 05:25:37, Campbell Bay 05:25:43, so the voice says "करीब 5:26" for the island); "कल" removed; east lead 13 min (already); the 14 Oct window now carries "समतल क्षितिज" on the chart title and "सर्दियों में" in the voice; digits spoken in full; "डॉट सी ओ" restored in the CTA; lighthouse line is only "लाइटहाउस आज भी है"; captions (FB 215 characters incl. 4 hashtags, IG 5 hashtags with #GreatNicobar instead of #IndiraPoint, YT title) updated. Re-taken: g1, g2, g5, g6, g7, g8, g9 (g3, g4 unchanged); gaps shortened (0.7–1.2 s, dawn hold 2.2 s) so the voice ends at 57.47 s inside the 60 s film; film and page re-rendered.
**Checks today (web search only, tool results not primary pages):** no December 2026 report on Indira Point access found; latest items are March–April 2026 local news (movement restrictions after an FIR; official order not opened) and a 2026 item about DGLL seeking clearance for work at Indira Point; no IMD forecast for 1 Jan 2027 was found (the Nov 2026 bulletin is too early). So the access line stays "reports say" and the cloud line stays "calculation, not guarantee". Both need a look at the IMD Port Blair page and A&N Administration on the morning of posting.

## Voice table (final takes)
| take | words | sec | words/s | note |
|---|---|---|---|---|
| g1 | 9 | 3.07 | 2.93 | cov 1.00 |
| g2 | 19 | 6.19 | 3.07 | numerals/"छब्बीस" spelt loosely by Whisper |
| g3 | 12 | 3.97 | 3.02 | unchanged take; Whisper wrote "27", "5", "तिर्पन" |
| g4 | 14 | 4.40 | 3.18 | unchanged take (re-rolled at 0.94 earlier) |
| g5 | 24 | 7.20 | 3.33 | spoken digits as words, "मिनट" added |
| g6 | 19 | 5.54 | 3.43 | "सर्दियों में", no "14 अक्टूबर" in voice (still on the chart) |
| g7 | 24 | 6.83 | 3.51 | "पर लाइटहाउस आज भी है"; Whisper "इंद्रा पॉइंट" |
| g8 | 24 | 7.23 | 3.32 | "इंदिरा पॉइंट जाने पर पाबंदियों की ख़बरें हैं, इसलिए स्क्रीन से ही देखिए" |
| g9 | 20 | 6.70 | 2.99 | "…सब्सक्राइब, नर्डलॉजिक डॉट सी ओ" (Whisper: "नर्डलोजिक डौट सियो") |

## Discovery worth carrying forward
`audio_mix.py`'s `tone()` used a scalar frequency when no glide was given, so `cumsum` produced a constant phase and every pad/pluck/chime was a DC blip: the music bed was effectively silent and the DC inflated the limiter. Fixed here (`ff = np.full(n, f)`). The same bug is in the copies in older reels (e.g. reel-pumice-raft); their mixes may have had less music than reported.

## Human-only items (none of these were done)
1. Native Hindi listen + cold read: check "ग्रेट निकोबार", "डोंग", "तिरपन", "चौदह अक्टूबर", "नर्डलॉजिक".
2. 31 Dec checks that cannot be made from this container (hosts blocked): IMD forecast for the Nicobars, A&N Administration access notice, DGLL lighthouse page, Business Today article text.
3. Set the platform's AI/altered-content toggle by hand (the caption carries the disclosure).
4. Independent visual review, and the decision whether Motion/Mix/Polish/Realism at 7 is acceptable to ship.
