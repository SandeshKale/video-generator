# Scorecard — reel-eetha-vithabai (round 5, final cut of the 17 Dec fix pass)

Independent reviewer (fresh agent; 60 full-size frames one per second + 33 frames inside the 11 cuts + edge-strip crops + an 8-frame 360 px strip, on the delivered `reel.mp4` at commit cc1fd3e3). Voice and Mix are scored from numbers and ASR evidence only: **nobody has heard the audio.** Full report: `qa/review_round5_full.md`. Previous round: `qa/review_round4_full.md`.

| Axis | Round 3 | Round 4 | **Round 5** | Note |
|---|---|---|---|---|
| Hook | 7 | 8 | **8** | bright face close-up from frame 0, new ticket headline, eyes clear of the ticket |
| Story | 8 | 8 | **8** | attribution chip on every life claim, both sides, no verdict |
| Motion | 8 | 8 | **8** | no dead second (per-second diff ≥ 4.1 to 54 s, end card 2.5–2.9 and pulsing); motion gate 0 windows < 1.5; change-cadence 0 stretches > 2 s |
| Voice | 7 | 7 | **7** | all 11 takes 2.47–3.56 words/s, coverage 0.96–1.02, speed 1.0, no stretch; घुंगरू now written by two ASRs; **but घुँघरू (~20.6 s), ठुकराया (~1.6 s) and "नर्डलॉजिक डॉट सी ओ" (~54 s) have not been heard by a person** |
| Mix | 8 | 8 | **8** | −14.03 LUFS, −1.96 dBTP on the delivered file; voice over music+SFX median 19.2 dB, min 14.1 dB (numbers only) |
| Polish | 7 | 7 | **8** | face ticket, clip edges and SUBSCRIBE pulse fixed; footage repetition is the weakest part |
| Realism | 7 | 7 | **7** | AI-warped/smeared faces on lavani-group and close-up clips (≈25 s, 26 s, 46 s, 48–49 s) on the soft 480×854 source; physics/contact otherwise good; teal horns fixed |

**Verdict: NOT SHIPPABLE under the every-axis-≥8 rule.** No content or sensitivity blockers (no Maatrubhumi, no Nana Patekar, every life claim attributed, both sides, no verdict, cast chips on the person-free camera shot, no legible garbled lettering, nerdlogic logo end card, ₹91.50 cr / 11 din dated Sacnilk 15 Dec).

## The two items stopping 8
1. **Voice (needs a human, cannot be closed here):** one Hindi-speaking listen to three words — घुँघरू ≈20.6 s, ठुकराया ≈1.6 s, "नर्डलॉजिक डॉट सी ओ" ≈54 s. If all three sound right, Voice stands at 8 by the reviewer's own criterion.
2. **Realism (needs new footage, not a cheap re-cut):** the warped faces are inside the 480×854 AI clips. Re-roll s01 (lavani group, wide) and s07 (face close-up) and s22 with a prompt that keeps faces small/steady or shot from behind, e.g. "ultrarealistic 9:16 video, 6 s, lavani dancers on a lit stage, medium-wide, faces sharp and stable, no text or logos, slow push-in".

## Other should-fix (not done)
- 8.0–8.2 s: the caption "फ़िल्म में श्रद्धा कपूर," is already up while the lavani shot is still on screen (cut lands ≈8.2 s); shift cut or caption by ≈0.25 s.
- Nits: one 6 px right-edge strip at 29.0 s; LIKE pulse reaches x≈144 (6 px under 150); eyeball the "सम्राज्ञी" ज्ञ glyph at 11–12 s; footage repeats (lavani group at 3, 4–8, 23–25, 48–50 s; film camera at 8–16, 34–44, 53–60 s).

## Disclosed lint
Text audit: rotated-ticket bounding boxes at x≈137–147 (corner of the rotation, text inside the safe zone).
