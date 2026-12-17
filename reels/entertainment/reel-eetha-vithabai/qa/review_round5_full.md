# Independent review, round 5 — reel-eetha-vithabai (reel.mp4, cc1fd3e3 round-4b cut)

Method: 60 one-per-second full-size frames (t=0..59), 33 full-size frames inside the 11 cuts/wipes (3 each), 8-frame 360 px phone strip, edge-strip crops, per-second motion diff, ebur128 on the delivered file. Voice and Mix NOT heard (nobody has auditioned; scored from numbers/ASR only, no audition credit).

File: 1080x1920, 30 fps, 60.00 s, stereo AAC, 82 MB (<100). ebur128 on delivered file: -13.8 LUFS integrated, true peak -2.0 dBFS, LRA 2.6 (builder reports -14.02 by its own gate; both within tolerance).

## Scores
| Axis | Score | Single item stopping 8 (if <8) |
|---|---|---|
| Hook | 8 | - |
| Story | 8 | - |
| Motion | 8 | - |
| Voice | 7 | A person has not heard घुँघरू (~20.6 s), ठुकराया (~1.6 s), "नर्डलॉजिक डॉट सी ओ" (~54 s). Numbers cannot certify pronunciation; घुँघरू has been unresolved since round 2 |
| Mix | 8 | - (numbers only, unauditioned) |
| Polish | 8 | - (nits below; repeated footage is the weakest part) |
| Realism | 7 | AI-warped/smeared faces on the lavani-group and close-up clips (25 s, 26 s, 46 s, 48-49 s) plus soft 480p source; needs sharper/re-rolled windows for those shots |

Verdict: NOT SHIPPABLE under every-axis >= 8 (Voice 7, Realism 7). No content blockers.

## Round-4 findings verified on the delivered file
- (a) Ticket over dancer's brows/eye 44.5-46.8 s: FIXED. Ticket bottom edge y~510; brows/eyes sit below it at 44, 45, 46 (brows at 46.0 touch the ticket edge, eyes clear). 
- (b) Dark clip-edge strips: FIXED. 10.5-13.4 s right edge is the gate post/camera (real content, checked on crops), 21.3-22.9 s left/right clean. One 6 px dark right-edge strip on a single frame at 29.0 s (transition frame, gone by 29.3) — nit.
- (c) End-card SUBSCRIBE pulse past x918: FIXED (max x~891). The LIKE button pulses to x~144 (<150 by ~6 px) — nit, undisclosed.
- (d) Warped faces at 3.0-3.3 s, 24 s, 26-28.5 s: PARTLY. 3.0 s blue-saree dancer is clean; 24 s OK; but 25 s central dancer has a smeared nose/lip, 26 s red-saree dancer face is a blob (small, wide shot), and new/other windows show warps (see Realism).
- (e) g5 take: round-4 note says both ASRs write घुंगरू. I could not re-run ASR (faster-whisper not installed here). Note qa/coverage.json (Dec 15) still shows the OLD g5 heard text ("गुंगु") and the first table in qa/voice-gates.md still lists the old g5 take (seed 1, 3.42 w/s); only the Round 4 section describes the replacement. Stale evidence files; tidy before sharing.

## Sensitivity / rules checklist
- No Maatrubhumi, no Nana Patekar anywhere on screen/caption/alt text. PASS.
- Every life claim attributed ("कहा जाता है"/"फ़िल्म में दिखाया गया है"); both sides (परिवार / निर्माता) side by side, "दोनों की बात · कोई फ़ैसला नहीं"; no verdict. PASS.
- Cast chips (श्रद्धा कपूर / किरदार विठाबाई) 8.3-12 s sit over the empty film-camera/gate shot, no performer. PASS.
- SHOULD-FIX: at 8.0-8.2 s the caption already reads "फ़िल्म में श्रद्धा कपूर," while the lavani dancers are still on screen (cut lands ~8.2 s). 0.2 s, dim/not yet highlighted, AI-ANIMATED tag present, but it is literally a performer shot under the name. Move the cut ~0.25 s earlier or delay the caption.
- No legible garbled lettering seen in any of the 93 frames (shot02 pseudo-script avoided). PASS.
- Devanagari proofread on what is visible: no typos found. "सम्राज्ञी" ticket (12 s) renders the ज्ञ ligature in a slightly compressed way — verify by eye on a phone (nit).
- Box-office chip: ₹91.50 करोड़, 11 दिन, "स्रोत: Sacnilk, 15 दिसंबर · दिन 11 = 14 दिसंबर", counter lands 14.9 s. PASS.
- End card: nerdlogic logo ring (<x> atom mark on navy, not a personal photo) + nerdlogic.co + LIKE/SHARE/SUBSCRIBE, held 53.3-60 s. PASS.
- Safe zones: overlays within x150-918, y150-1270, caption band ends ~y1455, nothing below y1536 / right of x918 (rotated tickets at x~147-152 as disclosed). Slight exceptions: LIKE pulse x~144, one transient at 29.0 s.
- Cover: 4 words "ईथा किसकी कहानी?", ईथा fully inside its ticket, nerdlogic ring bottom-right inside 3:4 crop; the bulb lamps read as smileys (fine).
- Caption/hashtags: exactly 5 hashtags; Facebook caption 181 chars; alt text 887 chars; sources/credits present.

## Axis notes
- Hook 8: frame 0 is a bright, warm close-up with the headline "एक ‘ना’ के पीछे की वजह?" (no longer repeating the caption), "कहा जाता है" chip, voice from 0.0 s, ticket clear of the eyes at 0-3 s, hard cut to blue-saree dancer at ~2.7 s with "क्यों?" stamp. Face at 0 s is mid-word and tilted; fine.
- Story 8: clear chain (hook, film, cast, box office, her life, dispute, court, question, CTA). Box-office beat still interrupts the character set-up (13-16 s) but is coherent.
- Motion 8: per-second mean frame diff 2.5-12.3 (10 fps, 108x192). Lowest = end card 54-60 s (2.5-2.9: pulsing buttons, drifting bg); all scenes before 54 s >= 4.1. No dead second; end card is the weakest but still pulses every ~1.5 s. 8-16 s (gate/camera, 3 shots) and 29-33 s (mountain) are low-energy but alive.
- Voice 7: numbers only. Rates 3.15-3.56 w/s (all <=3.6), coverage 0.96-1.04 inside 0.93-1.08, similarity 0.94-0.98, speed 1.0, no tempo change. Hindi Whisper still hears "आफर थुकराय", "ग्यारा", "सम्राग्गी" — recogniser weakness plausibly, but unproven. Cannot be scored 8 on evidence that excludes a human ear.
- Mix 8: -13.8 LUFS measured, -2.0 dBTP, voice over music+SFX median 19.2 dB, min 14.1 dB, one continuous score. Unauditioned. I give 8 only because every number is inside bar.
- Polish 8: consistent Tamasha handbill system, clean film-strip wipes/hard cuts, no double exposure, no overlaps in the frames viewed, all four round-4 visual findings addressed. Remaining weak spots: footage repetition (lavani group at 3, 4-8, 23-25, 48-50 s; film camera at 8-16, 34-40, 41-44, 53-60 s; close-up face 0-3, 43-47 s; village stage 4-6, 26-28), end-card lower third empty, nits above.
- Realism 7: clips are 480x854 AI-animated, upscaled (disclosed): soft, grainy. Contact is good where checked (cart on track, feet/dust at 35-37 s, tripod grounded, chai friends with phone are the best shots). Defects: 25 s central dancer nose/lip smear; 26 s dancer face blob; 5-8 s and 48-49 s group dancers with hooded/lumpy faces and a moustache-like shadow on the left dancer at 8 s; 46 s close-up face squashed by the hand with odd mouth; 29-33 s mountain peak morphs painterly between frames; oxen legs at 17-18 s soft. Teal ox horns: FIXED (cart now warm-neutral).

## Blockers
None (content/sensitivity clean).

## Should-fix
1. 8.0-8.2 s: caption names Shraddha Kapoor over lavani dancers (shift cut or caption by ~0.25 s).
2. Replace/re-window the worst face moments: 25 s, 26 s, 46 s, 48-49 s (or crop tighter/away from faces).
3. Tidy stale QA evidence: qa/coverage.json g5 and first table of qa/voice-gates.md still describe the old g5 take.
4. Have a Hindi speaker listen once to घुँघरू (~20.6 s), ठुकराया (~1.6 s), "नर्डलॉजिक डॉट सी ओ" (~54 s).

## Nits
- LIKE button pulse to x~144 (54-57 s); single 6 px dark right-edge frame at 29.0 s.
- "सम्राज्ञी" ज्ञ glyph rendering (12 s ticket and 11 s caption) — eyeball.
- Footage repetition (see Polish).
