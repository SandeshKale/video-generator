# Review 2 (independent): reel-bumrah-ball, 60.0 s, 1080x1920, 30 fps, h264+aac, decodes
Method: ffmpeg frames at 1 fps (full size), 0/0.5/1/1.5/2 s, 10x6 360 px sheet, per-second frame diff, lv3-fullvoice readback, mix-report, earshot-final. Voice and Mix are MEASURED, NOT HEARD.

## Scores
- Hook 8: frame 0 is composed (bowler, ball on hip, "0.52 सेकंड", 0.000 s clock, caption "आधा सेकंड!"); the delivery flies and freezes in ~1 s with a ring on the batter. Dip: the ring lands on the batsman, while the fielder in the foreground draws the eye; a second-1 wipe covers the first freeze.
- Story 8: clean cause chain (22 yd, 140 km/h, 0.517 s, blink, 58 %, 153 km/h, 0.5 m, 13 ms, read the hand), honesty labels in place, send prompt before CTA.
- Motion 6.5: stretches with frame diff < 1 for more than 3 s: 2-5 s (freeze card, only caption colour), 28-32 s (58 % card sits ~3.5 s, diff 0.4-2.6, and it is still on screen while the voice has moved on to the 153 line at ~31 s), 34-37 s (0.5 m board then 13 ms; 2.5 s), 53-56 s (end card, only the ball sweeps, ~3 s). Total ~13 s of near-static picture. The 2 s rule is not a gate, but 2-5 s is a dead hold right after the hook.
- Voice 6.5 (measured, not heard): the readback now carries every number as spoken = on screen: 20.1 2, 38.9, 0.52, 0.3, 153, 0.47, 13 ms, no 49. Whisper-style spellings (बुमरा, तेरा दिसम्बर, बल्लेबास) are ASR noise, not evidence of mispronunciation. Cannot exceed ~7 without a human listening (CTA brand heard as "nerdlogic.co", pronunciation of "अड़तीस दशमलव नौ" and the hook words unverified).
- Mix 6.5 (measured, not heard): -14.0 LUFS, -0.9 dBTP, voice over music+SFX median 22.0 / p10 15.4 / min 14.7 dB (the 13 dB target is now met on every window). Earshot: launch-grade, 20/23 metrics ok; minor: realness 0.61 (0:08-0:12, 0:32-0:36 and 0:52-0:56 lean synthetic), sub share -26.8 dB (thin), near-mono (side -16.5 dB), one visual event at 0:51 without a sound. Music is a code-made loop. Cannot exceed ~7 without listening.
- Polish 7: black band fixed, bigger identity chip and end card. Remaining: header chip text overflows the chip (see D1), caption/ring collision (D3), faded labels during wipes.
- Realism 8: arithmetic correct and the numbers match the voice; hedges kept (TV figures, "हमारा हिसाब", assumed full pitch); non-Bumrah photo now disclosed. Residual: "RELEASE POINT" ring on the non-Bumrah man while the voice says "बुमराह".

## First-review defects, verified
1. Bowler identity: PARTLY FIXED. 28 px chip "फ़ोटो में बुमराह नहीं · मैच 2018" is readable on the 40 s frame (also on 28-30 s gun photo). But the 153 gun (29 s) and the release-point ring (40 s) still sit on the same non-Bumrah man under a Bumrah voice line. Honest enough with the chip; stronger fix is a neutral graphic.
2. Black band on the portrait (5-9 s): FIXED (portrait fills the frame; blurred behind the fixture card).
3. Cyan swoosh across caption / dim "0.47 सेकंड में": swoosh mostly gone, but the cyan ring still sits behind the caption words "दोस्त को" at 49 s (STILL THERE, minor). The headline is now bright orange/white and readable (FIXED).
4. End card: FIXED. Profile ~190 px, handle large, three pills ~40 px text, no FREEZE HUD, inside the safe zone (x 150-918, y 1050-1290), ball keeps moving. Voice ends ~55.6 s so the last ~4 s of the card has no speech but carries the CTA text; acceptable.
5. Tiny chips: FIXED to 28 px (readable at phone size, though still the smallest text).
6. Holds 9-13 s and 24-27 s: PARTLY (list above).
7. "हाथ पढ़ो" label ghosted at 42-44 s: STILL THERE (44 s frame: the label is ~25 % opaque under the orange wipe, plus the photo-credit chip touches the caption block).
8. Photo cards outside x 150-918: still (x 90-990), content only, acceptable.
9. Speed gun "0 km/h" under a wipe: FIXED (gun starts at 60 km/h).
10. Stale FREEZE HUD on the end loop: FIXED.

## Defect list (timestamp, what, fix)
D1 all scenes: header chip text "ANALYSIS" / "TV विश्लेषण" runs past the chip's right edge (x 504 vs chip end 480). Widen the chip.
D2 2-5 s: three-second static hold on the frozen card. Add a second element on the word "बस इतने में" (e.g. highlight of the ball path, a ticking dial).
D3 47-52 s (49 s frame): cyan ring crosses the caption text. Raise the ring above y 1290 or move it to the batter's feet only.
D4 28-32 s: the 58 % card stays ~1 s after the voice starts the 153 line. Cut to the speed-gun shot on "उनकी सबसे तेज़".
D5 40 s: "RELEASE POINT" label touches its box bottom edge; dashed line crosses the top of the caption (y ~1300). Add 8 px padding and shorten the line.
D6 43-44 s: "हाथ पढ़ो" label is faded when the voice says it. Show it at full opacity on the word.
D7 spoken "बीस मीटर" vs on-screen "20.12 m" and "20.12 / 38.9" (g5): rounding is fine, but add "लगभग" or show 20 on the equation.
D8 0.52 is both rounded (voice/hook) and 0.517 on the freeze HUD: consistent with the script, no action.
D9 audio (measured): thin sub, near-mono, synthetic lean at 8-12 s, 32-36 s, 52-56 s; one unsounded event at 51 s.

## Axes that cannot reach 8 without a human listen
Voice and Mix. All measurements pass, but nobody has heard the clone, the numerals or the CTA brand. Honest ceiling for a measured-only score is ~7.

## Verdict
FIX FIRST (small): the visual and arithmetic work is shippable; fix D1, D3, D6 (30 minutes), then have one person listen to g1, g4/g5 numerals and the CTA brand. If the creator accepts the unheard-audio risk and D2/D4 holds, SHIP is defensible after D1/D3/D6.
