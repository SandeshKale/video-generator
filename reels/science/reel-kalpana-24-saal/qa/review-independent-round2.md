# Independent review, round 2: reel-kalpana-24-saal (reel.mp4, 60.00 s)
Reviewer: independent, round 2 (the round-1 review is kept in `qa/review-independent-round1.md`). Method: ffprobe, ffmpeg ebur128, full-size frames at 28 timestamps (all those requested plus extras), 1 fps contact sheet at 180 px, 14-frame strips inside 7 cuts, a 270 px phone-size check, per-frame luma/difference scan of all 1800 frames, crops of both counters every 0.3 s, read of script.md, script.json, caption.md, qa/*, audio/timeline.json, qc3.json, mix-report.json. No render or Chromium run. **I have not heard the audio. Voice and Mix are scored from measurements only and are capped for that reason; nothing here is a human listen.**

## Scorecard (ship bar: every axis >= 8)
| Axis | Round 1 | Round 2 | Note |
|---|---|---|---|
| Hook | 8 | 8 | frame 0 composed, voice at 0.05 s |
| Story/Script | 7 | 8 | arm overstatement fixed; foam beat still weakly shown |
| Motion | 8 | 8 | every second changes; 16-18 s and end card are the slowest |
| Voice (measured only) | 6 | 6 | pronunciation of key nouns still unproven; groups still slowed, not speed 1.0 |
| Mix (measured only) | 7 | 7 | numbers pass, file is effectively mono |
| Polish | 6 | 7 | most overlaps fixed, small-text and one glitch remain |
| Realism | 6 | 6 | 480p AI, and the two replacement shots are repeats of earlier clips |

**Shippable: NO.** Voice, Mix, Polish and Realism are under 8. Single most important blocker: **Realism**, specifically the 32.5-35.0 s foam sentence, which now shows no foam at all (an airliner wing already used at 5-10 s, with a dim parallelogram and a 5 px dot), and the contact-lost beat at 35-40 s, which is the Earth clip used for the third time. Voice cannot pass without a native Hindi listen regardless of anything else.

## Container (pass)
1080x1920, 30 fps, 60.000 s, H.264 + AAC stereo, 46.2 MB. Re-measured on reel.mp4: -14.1 LUFS, LRA 4.4 LU, true peak -1.7 dBFS. earshot: launch-grade, 20 of 23 metrics in range; low only on stereo width (-34 dB, effectively mono), sub-bass share and realness p_real 0.70.

## Verification of the fix pass (frames of reel.mp4)
| Fix claimed | Status | Evidence |
|---|---|---|
| g4b re-voiced "सोलह दिन के उस मिशन में रोबोटिक आर्म चलाना उन्हीं की ज़िम्मेदारी थी।" | **Fixed** | qc3/coverage: g4 cov 0.982, heard "सोला दिन के उस मिशन में रोबोटिक आरम चलाना उन्हीं की जिम्मिदारी थी"; on-screen caption matches; claim traces to ledger rows 4, 5 (16-day mission, operated the arm). The 16-cell bar is labelled "मिशन के 16 दिन" (mission length), but that label is tiny orange text on bright cloud at 22.5-24.5 s: illegible at phone size. |
| Foam clip s14 replaced by mirrored/zoomed wing s03 under a symbolic diagram | **Partly fixed** | No whipped-cream shot any more; the label "बायाँ पंख · जाँच बोर्ड (CAIB) का निष्कर्ष · चित्र प्रतीकात्मक" now sits on a dark plate and is readable (33.2 s). But the picture is an ordinary airliner wing (same clip as 5-10 s), the "foam" is a small dot that drifts onto a dim wing parallelogram, and at 34.9-35.0 s the diagram fades into the dip exactly on the word "टकराया". The story beat is carried by the voice, not the picture. |
| Contrail clip s15 replaced by mirrored Earth s09 at 35-40 s | **Fixed for sensitivity, new repetition** | No jagged trail, no breakup echo; calm Earth under the 1 Feb 2003 plate (36 s, 38.5 s). But s09 is now on screen in 20-25, 30-32.5 and 35-40 s (three separate visits, plus the 8-9 slot logged in clip-gates): the same cloud bank is recognisable each time despite mirroring. |
| Arm headline moved clear of arm and life line | **Fixed** | 22.5, 23.7, 24.5 s: headline at y~170-230, arm schematic below y~290, no crossing; headline sits directly under the "KALPANA CHAWLA · 1962 – 2003" line with ~15 px air: tight but not touching. |
| Counters land on spoken words | **Fixed (slightly early)** | "80" word at 29.78 s (timeline); counter is 0 at 28.4 s, 49 at 28.8, 77 at 29.2, 80 from ~29.4 s: lands 0.3-0.4 s before the word, no longer 0.7 s after. Odometer: "24" word at 48.33 s; display reads 21 at 48.0 and 24 by 48.3 s: on the word. |
| Crew-roll names dark plates, larger type | **Mostly fixed** | Names are legible on plates (28.8, 30.4 s), "प्रयोग" now on a dark plate. "7 · क्रू" is still small pale-blue with no plate and is unreadable on the white station panels at 28.8 s. Names are still Latin monospace (see below). |
| Seven lights persist through the lamp slot | **Fixed** | Seven dots with one amber and "सातों अंतरिक्ष यात्री" visible at 40-41 s and onward through the lamp slot. They do not appear during 35-40 s, and the planned "flame on the life line at 1 Feb 2003" is still just a dot (script.md still lists "flame on life line"). |
| CTA headline given a scrim | **Fixed** | 52.5-55.2 s: "उस बच्चे तक पहुँचाइए" on a dark plate, high contrast over the lantern. |
| Karnal plate shrunk | **Fixed** | 3.7 s: plate spans x~150-620, rings at x~710-890; no overlap. |

## New or remaining defects
1. **Foam beat shows no foam (32.5-35.0 s), Story/Realism.** See above. This is the sentence the tragedy turns on and the viewer sees a wing and a faint outline.
2. **Footage repetition (Polish/Realism).** Wing s03 at 5-10 s and 32.5-35 s; Earth s09 three times; schoolgirls s02 at 0-5 s and 50-52 s (the latter is a deliberate bookend). The film has 12 clips for 13 slots and reads thinner than round 1.
3. **Lantern glitch inside the CTA, 54.9 -> 55.2 s (Polish).** The lantern is large at 54.9 s, gone at 55.0 s (a dip cut inside the same clip), and back smaller at 55.2 s, while "लाइक," is being spoken. A pop on the ask.
4. **Hook visual leaves mid-sentence (2.47 s dip)**, unchanged from round 1: lantern replaced by schoolgirls while "अंतरिक्ष देखा" is spoken. Acceptable but noted.
5. **45.3-47.4 s headline "आज भी ऊपर देखने वाले"**: second line amber on the lantern's orange glow, weak contrast for ~1 s; lantern overlaps the 2003/2027 marker on the life line.
6. **Small text at phone size:** "मिशन के 16 दिन", "7 · क्रू", "उनका नाम" label above the name plate, and the end-card line "एक फ़रवरी को कल्पना चावला को याद करें" (grey, ~22 px) are below readable size at 360 px.
7. **Laser/hand overlaps the "1 फ़रवरी 2003 → 1 फ़रवरी 2027" line at 49.8 s** (footage under a label); minor.
8. **Latin text on a Devanagari film:** crew roll (7 names), KALPANA CHAWLA, STS-87/STS-107, CAIB, coordinates, "Kalpanachawla" (asteroid designation, acceptable). The crew names are the only large Latin block.
9. **Plume at 16-19 s** still curls into a hairpin arch with spectators' raised hands at the bottom (optional re-roll from round 1, not done). Slowest stretch of the film (difference 0.5-0.6).
10. **Brass lamp 40-45 s:** flames/streaks spill from a dark finial and read as fire pouring down at the line "सातों अंतरिक्ष यात्री नहीं रहे" (41 s). Not breakup imagery and culturally a vigil lamp, but the shape is odd; low-res.
11. **Spelling consistency:** the film uses गयीं/पायीं, caption.md uses पाईं. Both are valid; pick one. All strings in qa/onscreen-text.txt otherwise proofread clean; "आर्लिंगटन" is a non-standard spelling of Arlington.

## Voice (measured only, not heard): 6
- Coverage gate 0.941-1.018 on all ten groups (g8 0.941, g3 1.018): pass 0.93-1.08.
- Words per second (script words / take duration, spoken numbers counted as words): g1 3.4, g2 3.2, g3 3.2, g4 3.1, g5 3.5 (3.7 if display tokens are counted; the borderline group), g6 3.3, g7 3.4, g8 3.2, g9 3.3, g10 2.7: all at or under 3.6 on the spoken-word count, g5 borderline.
- **Not at speed 1.0:** script.json slows g1 and g6 and g9 to 0.85, g4 to 0.88, g5 to 0.93 (slowing only, never faster). The brief says speed 1.0 cloned from the opening take. This is a deviation to disclose, not a speed-up.
- Internal pauses: g1 0.58 s and g9 0.57 s (slightly over the 0.55 s flow rule).
- **Pronunciation gate still not demonstrably passed.** Whisper heard "कर्पना" for कल्पना (g2), "वडाना" for उड़ाना (g3), "माये पंक" for बाएँ पंख (g6, ratio 87.5), "शुद्र ग्रा" for क्षुद्रग्रह (g8), "कर्णाल/कर्नाल" for करनाल, "नर्ड लोजिक" for नर्डलॉजिक (g10). These may be Whisper errors; only a native Hindi listener can say. caption.md flag 4 already asks for it. Until then Voice stays at 6.
- g4b specifically: heard text matches the script; the "सोला" for सोलह is Whisper's spelling.

## Mix (measured only, not heard): 7
voice over music+SFX median 27.5 dB, p10 22.7, min 13.4 dB (gate median >= 19, min >= 13: pass, minimum only 0.4 dB over). -14.1 LUFS, -1.7 dBTP. Stereo width -34 dB (mono in practice), sub-bass thin, one visual event at 4.90 s without a sound, SFX in audio/sfx have no licence record (caption.md flag 2: resolve before posting). Not auditioned.

## Other checks (pass unless noted)
- Safe zones: text and plates inside x 150-918, y 140-1536; captions at y~1380-1445; AI label top-left at y 155-197. Full-bleed clips only cross.
- AI label "AI दृश्य · असली फुटेज नहीं" on every frame. No real person presented as Kalpana Chawla; schoolgirls and the stargazer are generic and faceless/small. No breakup, wreckage or fireball imagery in this cut.
- End card (57.2-60.0 s): nerdlogic atom-bracket logo ring, "nerdlogic.co", LIKE/SHARE/SUBSCRIBE cycling highlight; no personal photo anywhere. Verified by eye at 58.5 s.
- Cuts: 13 dip-through-dark cuts (2.47, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 32.5, 35.0, 40.0, 45.0, 52.5, 55.0 s), 4-7 frames each, no double exposure in the strips examined. Frame-difference scan: no second below 0.48; no still frames; no Ken Burns stills.
- Caption.md: exactly 5 hashtags, Facebook caption within 250 characters (qa/caption-lengths.txt), alt text under 1000, AI disclosure, sources, YouTube altered-content = Yes.
- Facts discipline: every spoken fact traces to script.md ledger rows 4, 5, 7, 9, 11 plus date arithmetic. Displayed "1962" (tier B) and the Karnal coordinates are not voiced; the coordinates are not in the ledger (low risk).

## Cheapest fixes without new clips (could lift Polish to 8)
Add a plate and 28 px to "7 · क्रू", "मिशन के 16 दिन", and the end-card line; place a dark scrim behind "आज भी ऊपर देखने वाले"; remove the 55.0 s dip inside the CTA (extend the lantern window or cross-hold); fade the foam diagram out after "टकराया" ends (35.7 s) instead of at 34.9 s; render the crew names in Devanagari. These do not touch Realism or Voice.

## Exact Grok re-roll prompts (9:16, 6 s, ultrarealistic live-action, no text/logos, no recognisable real person)
These are also in `qa/reroll-prompts.md` ("Added 23 Dec 2026"). Replace only these two; drop into `clips/`, run `tools/prep_clips.sh`, repoint slots 13 and 14-15, re-render and re-mix.
1. **Foam shot (32.5-35 s), required.** "Ultrarealistic documentary video, bright blue sky, a rigid chunk of pale orange-tan closed-cell insulating foam, hard-edged and dry like cork or polystyrene, about the size of a suitcase, falling and tumbling end over end away from the camera, shedding small crumbs that fall with gravity, strong sun with a hard moving shadow on the foam, slight motion blur, 24 mm lens, handheld micro-vibration, film grain. No cream, no liquid, no food, no glossy surfaces, no text, no people, no spacecraft, no flames."
2. **Contact-lost sky (35-40 s), required to remove the third Earth repeat.** "Ultrarealistic video, calm golden-hour sky seen from the ground, two or three perfectly straight, parallel white jet contrails slowly spreading and fading, soft warm clouds drifting, no smoke, no jagged or branching trails, no fire, no glow, gentle slow tilt up, film grain. No text, no people."
3. Optional launch (16-19 s): the existing shot 07 prompt plus "the smoke trail rises in one straight, slightly wind-bent line; it never loops or curls".

## Verdict
Not shippable. Round-1 content defects (arm claim, whipped-cream foam, breakup-echo trail, arm-headline overlap, crew-roll legibility, counter lag, CTA contrast, Karnal overlap, seven lights) are fixed or mostly fixed, which lifts Story to 8 and Polish to 7. Remaining gates: Realism 6 (needs the two new clips above), Polish 7 (small-text and the 55.0 s pop), Voice 6 and Mix 7 (measurement-only; a native Hindi listen is required before posting, and the 0.85-0.93 speeds should be disclosed).
