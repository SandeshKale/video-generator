# Independent review, round 3: reel-kalpana-24-saal (reel.mp4, commit 6de25a3b)
Reviewer: independent, did not build it. The previous review (of an older render) is kept as `qa/review-independent-round2.md`; round 1 is `qa/review-independent-round1.md`.
Method: ffprobe, ffmpeg ebur128, full-size frames of the delivered reel.mp4 at all 27 requested timestamps, a 1 fps 180 px contact sheet, 8-frame strips inside the cuts at 2.47, 35.0-35.7, 39.8-40.5 and 54.8-55.4 s, a 360 px phone-size check of the crew roll and end card, and a decode of all 1800 frames (luma at 108x192) for per-second frame difference and dip detection. Read: script.md, script.json, caption.md, qa/semantic-qc.md/json, qa/earshot.txt, qa/coverage.json, audio/mix-report.json, audio/qc3.json, audio/timeline.json, audio/CREDITS.md, qa/onscreen-text.txt (stale, dated 22 Dec; I judged the on-screen text from frames), qa/reroll-prompts.md, qa/scorecard.md. No render, no Chromium.
**Voice and Mix are scored from earshot's verdict and the measurements (Whisper coverage, words/s, LUFS, voice-over-rest). I did not listen to anything; this is measurement/earshot-based, not a human listen.** Per the 23 Dec ruling, earshot is trusted and no cap is applied for "unheard".

## Scorecard (ship bar: every axis >= 8)
| Axis | Round 2 | Round 3 | Basis |
|---|---|---|---|
| Hook | 8 | 8 | Frame 0 fully composed (lantern, headline, "1 / 2" rings), voice from 0.0 s (earshot time to first sound 0.06 s). The life line is nearly invisible at 0.2 s and the hook picture changes to schoolgirls at 2.47 s mid-sentence, minor. |
| Story/Script | 8 | 8 | Every spoken fact traces to ledger rows 1-2, 4-7, 9-12; no "seventeen" or other unsupported claim. The foam beat is now on the word but is carried by an icon (see defect 1). |
| Motion | 8 | 8 | No still frames (min frame diff 0.04 on 2 frames only, at cuts), per-second diff 0.7-8.3, nothing static over 1 s. Slowest: 16-19 s plume (0.7-0.9), end card (~1.0). |
| Voice | 6 | 8 | Earshot-based. Coverage 0.941-1.018 on all ten takes (gate 0.93-1.08); words/s 2.7-3.5, none above 3.6 (g5 borderline, 3.5); no sped-up narration. Earshot: launch-grade, 0 critical / 0 major; its voice-related metrics are in range. Not a human listen. |
| Mix | 7 | 8 | Earshot-based. -14.1 LUFS, true peak -1.5 dBTP (re-measured on reel.mp4: I -14.1, LRA 4.4, peak -1.5); voice over music+SFX median 27.6 dB, p10 22.7, min 13.4 dB; earshot launch-grade, 20 of 23 metrics in range, only minor flags (nearly mono -34 dB, thin sub, p_real 0.71). Not a human listen. |
| Polish | 7 | 7 | Defects 2-4 below. Most round-2 items are fixed, but the key arm visual and the foam icon still read weak. |
| Realism | 6 | 6 | 480p AI, wing and Earth clips re-used, airliner wing standing in for a shuttle wing, looping launch plume (defects 1, 5, 6). |

**Shippable: NO.** Realism 6 and Polish 7 are under 8; the other five axes pass.
**Single most important blocker: Realism of the 32.5-40 s sequence.** The tragedy's cause is shown as an airliner wing (the same clip as 5-10 s, mirrored and zoomed) with a flat 40 px hexagon icon, and the contact-lost beat (35.7-40 s) is the third visit to the same Earth clip. Re-roll prompts are at the end.

## Container (pass)
1080x1920, 30 fps, exactly 60.000 s, H.264 + AAC stereo, 45.9 MB (< 100 MB). Cover and caption checks as in round 2 (caption.md: exactly 5 hashtags, Facebook caption < 250 chars per qa/caption-lengths.txt, alt text < 1000, AI disclosure, sources). I did not re-count them this round.

## 1. Earlier defects, verified on reel.mp4 frames
| Item | Result | Evidence |
|---|---|---|
| Foam beat = real wing clip + animated tumbling foam piece landing on "टकराया" | **Delivered, but weak.** | 34.4 s: an amber hexagon (about 40 px, flat vector) in mid-air above the wing; 35.3 s: it sits on the wing surface. Word "तकराया" spans 35.22-35.66 s, so the landing is on the word. The label "बायाँ पंख · जाँच बोर्ड (CAIB) का निष्कर्ष · चित्र प्रतीकात्मक" is readable on a plate. But the wing is an airliner wing with flaps, not a delta shuttle wing, the "foam" is a cartoon polygon about the size of a coin against a wing, and it is the same clip as 5-10 s. The diagram fades with the dip at 35.7 s, so the strike is visible for about 1 s. |
| Contact-lost beat = Earth from orbit | **Calm, no sensitive imagery; repetition.** | 36.5 s and 38.5 s: Earth limb under a "1 फ़रवरी 2003" plate. Same clip s09 as 20-25 s, 30-32.5 s (three visits, mirrored/darkened). No breakup, fireball or jagged trail. |
| Crew names in Devanagari | **Fixed** | 28.8, 30.4 s: रिक हसबैंड, विलियम मैक्कूल, माइकल एंडरसन, इलान रामोन, कल्पना चावला (amber), डेविड ब्राउन, लॉरेल क्लार्क on dark plates, legible at 360 px. Latin text remains only in "KALPANA CHAWLA · 1962 – 2003", STS-87/107, CAIB, "Kalpanachawla" (the asteroid's designation), coordinates. |
| Arm headline clear of arm | **Fixed** | 22.5, 23.7, 24.5 s: headline y~370-430 (full res), schematic below ~y 580; no crossing. The amber second line sits directly under the "KALPANA CHAWLA" line with about 30 px air and is low contrast on bright cloud. |
| Counters on words | **Fixed** | 80+ counter reaches 80 at about 30.4 s ("80" is spoken ~29.8-30.2 s per the timeline); odometer hits 24 at 49.6 s, "24" spoken 48-49 s: within about 0.5 s, no longer lagging. |
| Seven lights | **Fixed** | Seven dots with one amber and "सातों अंतरिक्ष यात्री" at 39.8-41 s, remain through the lamp. They begin at the cut, not at 1 Feb 2003 (36 s). |
| CTA scrims | **Fixed** | 52.8, 55, 56.5 s: "उस बच्चे तक पहुँचाइए" on a dark gradient plate, high contrast; like/share/subscribe boxes highlight in turn. |
| End-card wording | **Fixed and legible** | 58.5 s: nerdlogic atom-bracket logo ring (lime on navy), "nerdlogic.co", "विज्ञान और टेक की कहानियाँ", three buttons, "एक फ़रवरी को कल्पना चावला को याद करें" now readable at 360 px. No personal photo anywhere. |
| No lantern pop at 55 s | **Fixed** | 8-frame strip 54.8-55.4 s shows one continuous lantern, no dip, no size jump. The 55.0 s dip is gone from the luma scan. |

## 2. New or remaining defects
1. **Foam beat is symbolic and thin (Story/Realism).** See above: icon-sized hexagon, airliner wing used for a shuttle claim, visible for ~1 s. Honestly labelled, but it is the pivotal sentence of the film.
2. **Arm schematic and amber headline on bright cloud (22.5-24.5 s, Polish).** The schematic's white/pale-blue lines on white cloud are faint at 360 px; the amber second headline line is low contrast on cloud.
3. **Small text at phone size (Polish):** "7 · क्रू" (pale blue, no plate, over bright station panels at 28.8 s), "1982" tags tight against "चंडीगढ़" (8 s, touching the ascender, not overlapping), "KALPANA CHAWLA · 1962 – 2003" kicker. All are secondary.
4. **Hook life line nearly invisible at 0.2 s and the picture swap mid-sentence at 2.47 s** (carried over; acceptable).
5. **Launch plume at 16-19 s (Realism/sensitivity, optional):** the smoke trail curls into a closed hairpin arch with a second straight contrail beside it (18.7 s). Physically implausible and it can echo the look of a failed ascent right before the "first woman" line. Not breakup imagery by itself, but it is the weakest launch image and the slowest second of the film (diff 0.7). Round 1 already offered a re-roll (prompt 3 below).
6. **Footage repetition (Realism/Polish):** 12 clips over 13 slots: wing s03 twice, Earth s09 three times, lantern s01/s22 three times, schoolgirls s02 twice (the second is a deliberate bookend). Propeller blade count shifts between 2 and 4 (spinning-prop AI artefact, 12 s).
7. **Brass lamp 40-45 s:** a dark finial with streaks reads oddly (flames-on-brass), low-res; acceptable for a vigil lamp, not sensitive.
8. **Minor:** laser line crosses the left edge of "24" (48.9 s); "आर्लिंगटन" is a non-standard spelling of Arlington; film uses गयीं/पायीं, caption.md uses पाईं (valid both ways). qa/onscreen-text.txt is stale (22 Dec) and should be regenerated; the AI label "AI दृश्य · असली फुटेज नहीं" is present on every frame I examined, including the end card.

## 3. Semantic clip checklist (as seen in the film)
Checked: warped face/hands, floating feet/contact shadows, gravity/momentum, light consistency, likeness/logo/text, ultrarealism, motion, sensitivity.
| Clip (time in film) | Verdict | Note |
|---|---|---|
| s01 lantern (0-2.5, 45-47, 52.5-57) | PASS | buoyant, embers move, consistent light; nothing to contact. |
| s02 schoolgirls (2.5-5, 50-52) | PASS | backs only, braids swing, feet grounded; no face, no likeness; no person presented as Kalpana. |
| s03 airliner wing (5-10, 32.5-35.7) | PASS as a clip; **mis-used for a shuttle-wing claim** | stable geometry, parallax; the second use needs a different picture. |
| s05 propeller (10-15) | PASS (note) | plane grounded with contact shadow; blade-count flicker partly hidden by blur. |
| s07 launch plume (15-20) | **PASS only with a note; re-roll recommended** | smoke loops into an arch, unrealistic trajectory. |
| s09 Earth (20-25, 30-32.5, 35.7-40) | PASS | coherent limb and clouds; repetition is the cost. |
| s12 station/EVA fisheye (25-30) | PASS (note) | structure stable, no morphing, gloved hand coherent; looks like an ISS interior, disclosed as generic AI. |
| s17 brass lamp (40-45) | PASS (note) | flames flicker, light moves on brass, odd finial, soft. |
| s20 stargazer (45-50) | PASS | man seated with laser and telescope, feet contact stool/grass, face in shadow, no likeness. |
| s22 lantern push-in (52.5-57.5) | PASS | continuous; internal soft change to a smaller lantern is now used as the cut, no pop. |
s14 (foam) and s15 (contrails) are out of the cut; their reasons are documented in qa/semantic-qc.md.

## 4. Facts check
All spoken claims trace to script.md ledger rows: Karnal (1, tier B), Chandigarh/US studies (2, B), flying (3, B), STS-87 19 Nov 1997 and the 16-day mission (4, A), arm operator (5, A), first woman of Indian origin (6, B), 16 Jan 2003 / seven crew / 80+ experiments (7, A), foam strike on the left wing (9, B; CAIB report not read first-hand, stated as one neutral sentence), 1 Feb 2003 loss of contact, all seven died (10), asteroid and medical college (11), 24 years (12, arithmetic). "Seventeen" or any figure not in the ledger: none found. Not in the ledger but not voiced: the Karnal coordinates (29.69 N, 76.99 E), "1982/1984/1988" study years shown on screen (ledger row 2 supports them). The hook line "लौटीं सिर्फ़ एक बार" (flew twice, returned once, from STS-87) is consistent with rows 4 and 10.

## 5. Voice rule: slowed groups g1, g4, g5, g6, g9
`script.json` sets per-group speed 0.85 (g1, g6, g9), 0.88 (g4), 0.93 (g5); all others default. These are model-native slow-downs requested at generation, not post-hoc tempo changes and nothing is sped up; the aim was to stay under 3.6 words/s. **Acceptable**, with a disclosure: the pace is not a single constant 1.0, so a listener may notice g1/g6/g9 being a touch slower than g2/g3/g7. Earshot raised nothing about voice pace or delivery (no critical/major), and the user's ruling is that earshot-measured items are not blockers. Internal pauses of 0.57-0.58 s in g1 and g9 are deliberate rhetorical pauses. Whisper's odd spellings ("कर्पना", "माये पंक", "शुद्र ग्रा", "नर्ड लोजिक") are recorded in qa/coverage.json and are not blockers under the ruling; they remain worth one human listen before posting, which I cannot supply.

## 6. Other checks
- Safe zone x 150-918, y 140-1536: text, plates and buttons are inside; AI label at y~155-197; captions y~1380-1445 clear of all components. Full-bleed footage crosses the zone as expected.
- Cuts: dip-through-dark at 2.47, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 32.5, 35.7, 45.0, 52.5 s (luma minimum 16.6-20.7); 40.0 s is a short dip as well. 8-frame strips at 35.7, 40 and 55 s show no double exposure or ghosting.
- No Ken Burns stills; every slot is video.
- Sensitivity: no breakup, wreckage, fireball or jagged trail; no real person shown as Kalpana; schoolgirls and stargazer are faceless.
- Earshot "no sound" tips: 4.90 s and 35.73 s (the dip into the Earth clip); minor, 35.73 s could take a soft sub-drop.
- Audio provenance (audio/CREDITS.md): SFX are earshot-made with command lines, music synthesised, voice is a CC-BY-NC-weights OmniVoice clone (creator decision of 1 Dec 2026), AI footage disclosed.

## 7. Cheapest remaining fixes without new clips (Polish to 8)
Add a dark plate behind the amber arm headline and thicken the arm schematic strokes; plate and enlarge "7 · क्रू"; move the "1982" tag 8 px clear of the place name; extend the foam icon (larger, with the label placed next to it, held until 35.9 s so it is visible for more than a second); regenerate qa/onscreen-text.txt. These do not lift Realism.

## 8. Exact Grok re-roll prompts (9:16, 6 s, ultrarealistic live-action, 24 fps minimum, no text/logos, no recognisable real person)
Drop into `clips/`, run `tools/prep_clips.sh`, repoint the slots in `site/index.html`, re-render and re-mix. Also in `qa/reroll-prompts.md` ("Added 23 Dec 2026").
1. **Foam / wing (replaces the airliner-wing reuse at 32.5-35.7 s), required.** "Ultrarealistic documentary video, bright blue sky, a rigid chunk of pale orange-tan closed-cell insulating foam, hard-edged and dry like cork or polystyrene, about the size of a suitcase, falling and tumbling end over end away from the camera, shedding small crumbs that fall with gravity, strong sun with a hard moving shadow on the foam, slight motion blur, 24 mm lens, handheld micro-vibration, film grain. No cream, no liquid, no food, no glossy surfaces, no text, no people, no spacecraft, no flames."
   Companion shot if one more clip is possible (so the wing is the right one): "Ultrarealistic video, close view of the leading edge of a white delta-shaped spacecraft wing with a black heat-resistant tile pattern, sharp sunlight against a deep blue sky, a small piece of pale foam bounces off the wing's front edge and spins away behind it, the wing flexes very slightly, camera mounted on the fuselage looking along the wing, handheld micro-vibration. No text, no logos, no people, no flames."
2. **Contact-lost sky (replaces the third Earth visit at 35.7-40 s), required.** "Ultrarealistic video, a calm dusk sky seen from the ground, thin soft clouds slowly drifting, first stars appearing, a single steady aircraft light crossing very slowly, gentle slow tilt up, film grain, quiet mood. No smoke, no trails, no fire, no glow, no text, no people." (Safer than the earlier contrail prompt: a plain stargazing sky cannot echo a breakup trail.)
3. **Launch (optional, 15-20 s).** "Ultrarealistic video, a rocket launch seen from a public viewing area about three kilometres away, a tall white smoke trail rising steadily into a blue sky in one straight, slightly wind-bent line (it never loops or curls), a few spectators in the foreground seen from behind photographing it with phones, calm ordinary mood, handheld camera with gentle drift, golden morning light. No text, no logos, no faces."

## Verdict
Not shippable. Five of seven axes pass at 8 (Hook, Story, Motion, Voice and Mix on measurement/earshot evidence). Realism (6) and Polish (7) are below the bar. Round-2 content defects (foam shown as a real wing clip with an animated piece landing on the word, Earth contact-lost beat, Devanagari crew names, arm headline, counters on words, seven lights, CTA scrims, end-card wording, no lantern pop) are all fixed. What remains is footage quality and repetition at 32.5-40 s, a looping launch plume and a few small-text details; the blocker needs new clips (prompts above).
