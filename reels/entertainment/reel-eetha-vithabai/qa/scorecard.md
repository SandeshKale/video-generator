# Scorecard — reel-eetha-vithabai (round 3, fix-pass cut)

Independent reviewer (fresh agent, 48 full-size frames of the delivered `reel.mp4`, 8-frame strip at 360 px). Voice and Mix are scored from numbers only: **nobody has auditioned the audio.** Full report: `qa/review_round3_full.md`.

| Axis | Score | Why |
|---|---|---|
| Hook | 7 | Headline and voice start at 0.0 s, but the first 2 s are dark with hooded dancers; headline ticket repeats the caption words 0–1.3 s and covers the close-up dancer's eyes at 2.6–3.3 s |
| Story | 8 | Clear chain, attribution chip on every life claim, both sides, no verdict; box-office beat (13–16 s) interrupts the character set-up |
| Motion | 8 | No dead second (mean frame diff 3–15.7 per second; gate min 4.70, 0 windows < 1.5; change-cadence 0 stretches > 2 s, longest 0.25 s); 8–13 s cast beat and 29–32 s Himalaya are low-motion |
| Voice | 7 | All 11 takes 3.15–3.56 words/s (≤ 3.6), coverage 0.96–1.02; average ~3.2 w/s still above the repo's 2.7–2.9 reference; **unauditioned**; ghungroo (~20 s) and "नर्डलॉजिक डॉट सी ओ" (~54 s) unconfirmed |
| Mix | 8 | −14.04 LUFS, −1.64 dBTP on the delivered file; voice over music+SFX median 19.2 dB, min 14.1 dB; **unauditioned** |
| Polish | 7 | Consistent system, clean cuts, no Devanagari typos found; cards cover two faces (6.5 s, 26 s), clips reused, empty scrim bottom 24 % |
| Realism | 7 | Soft 480×854 source upscaled; contact good in checked shots; oversized tanpura beam, hooded "headless" dancers, one teal ox horn survives at 16.5–17.8 s |

**Verdict: NOT SHIPPABLE under the every-axis-≥8 rule** (Hook, Voice, Polish, Realism = 7). **No blockers**: no Maatrubhumi, no Nana Patekar, no performer captioned as Vithabai/Shraddha Kapoor (cast chips sit on the empty studio-camera shot), every life claim carries "कहा जाता है"/"फ़िल्म में", both sides shown, no verdict, no legible garbled lettering, nerdlogic logo end card, ₹91.50 cr / 11 din on screen, safe zones respected, 5 hashtags, FB caption 181 chars, alt text 887.

## Open should-fix (not done this round)
1. Hook: brighten frame 0 or open on the close-up; drop the duplicated caption words 0–1.3 s; move the ticket off the eyes.
2. Move tickets off faces at 6.5 s and 26 s.
3. Fresh clips for the repeated studio-gate (3.8–7, 8.2–13, 22.5–27 s) and tanpura crowd (13–16, 20.5–22.5, 40–42 s) shots; the 40–42 s "court" beat shows an unrelated devotee.
4. 11.3–12.9 s: the chip above "तमाशा सम्राज्ञी" says "फ़िल्म में" but it is a "कहा जाता है" claim.
5. 37–39 s: seated devotee women under the "दोनों की बात" banner can read as "the family".
6. Voice: if it sounds rushed on listening, regenerate g1/g5/g6/g8/g9 slower (never time-stretch).

## Disclosed lint
Text audit: tilted-ticket and 1962-stamp bounding boxes at x≈145–147 (1–5 px, rotation corners); the "बड़े ऑफ़र ठुकराए" stamp's pop-in overshoots to x≈121 for a transient (not fixed; would need a slice re-render).
