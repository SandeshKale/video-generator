# Independent review, round 4: reel-kalpana-24-saal (reel.mp4, commit b46200bb)
Reviewer: independent, did not build it. Round 3 is kept as `qa/review-independent-round3.md`; rounds 1-2 as before.
Method: ffprobe, ffmpeg ebur128 and a full decode (clean, `-xerror`), full-size frames of the delivered reel.mp4 at all 26 requested timestamps, a 1 fps 180 px contact sheet, 6-frame strips (0.05 s apart) inside the dip cuts at 35.55 and 40.0 s, 600-900 px crops of the polish items, and a luma decode of all 1800 frames for per-second frame difference and dip detection. Read script.md/json, caption.md, qa/onscreen-text.txt (regenerated; I judged text from frames), earshot.txt, coverage.json, mix-report, scorecard, reroll-prompts, round 3. No render, no Chromium.
**Voice and Mix are scored from earshot's verdict and measurements (Whisper coverage, words/s, LUFS, voice-over-rest). I cannot hear audio and did not.** Per the 23 Dec ruling earshot is trusted; earshot says launch-grade, 20/23 in range, 0 critical, 0 major (only minor: nearly mono, thin sub, p_real 0.71), so there is no cap for "unheard".

## Scorecard (ship bar: every axis >= 8)
| Axis | Round 3 | Round 4 | Basis |
|---|---|---|---|
| Hook | 8 | 8 | Frame 0 fully composed (lantern, headline "दो बार अंतरिक्ष गयीं।", 1/2 rings), voice at 0.06 s; picture swap to schoolgirls at 2.47 s mid-sentence, minor. |
| Story/Script | 8 | 8 | Every spoken fact maps to the ledger; foam sentence is neutral and attributed; no breakup imagery. |
| Motion | 8 | 8 | No stills. Per-second diff 0.7-8.3, slowest 16-19 s (0.7-0.9) and the end card (~1.0); 13 near-duplicate frames (<0.1) only inside the 57.7-59.8 s end card pulse; all cuts are dips (luma minimum at 2.47, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 32.5, 35.7, 40.0, 45.0, 52.5 s). |
| Voice | 8 | 8 | Earshot/measurement only: coverage 0.941-1.018, <= 3.5 w/s, nothing sped up (g1/g4/g5/g6/g9 generated slower, disclosed). |
| Mix | 8 | 8 | Earshot/measurement only: re-measured on reel.mp4 I -14.1 LUFS, LRA 4.4, peak -1.5 dBFS; voice over rest median 27.6, p10 22.7, min 13.4 dB. |
| Polish | 7 | 8 | Round-3 items verified fixed on frames (below). Remaining items are minor. |
| Realism | 6 | 6 | Unchanged: no new clips. See blocker. |

**Verdict: NOT SHIPPABLE. Realism 6 is under the bar; six of seven axes pass.**
**Single most important blocker: Realism of the foam beat 32.5-35.7 s and the contact-lost beat 35.7-40 s.** The pivotal sentence shows an airliner wing (the same clip as 5-10 s, flaps visible, not a delta shuttle wing) with a 40 px amber hexagon as the "foam" (honestly labelled "चित्र प्रतीकात्मक", lands on the word "टकराया" at ~35.3 s), and the next beat is the third visit to the same Earth-from-orbit clip. Only new footage fixes it; the 480p AI source also caps Realism around 7.

## Container (pass)
1080x1920, 30 fps, exactly 60.000 s, H.264 + AAC stereo, 45.88 MB, decode clean. Caption: exactly 5 hashtags, Facebook caption 202 chars (<250), alt text 771-825 chars (<1000), AI disclosure and sources present. AI label "AI दृश्य · असली फुटेज नहीं" is on every sampled frame including the end card.

## Polish items verified on frames
| Item | Result |
|---|---|
| Arm headline on dark plate (22.8 s) | **Fixed**: "रोबोटिक आर्म चलाना / उन्हीं की ज़िम्मेदारी" on a dark plate, high contrast over bright cloud; schematic sits clear below. |
| "मिशन के 16 दिन" label and cells (22.8-24.5 s) | **Fixed**: enlarged, on a plate, readable. |
| "7 · क्रू" (29-30.4 s) | **Fixed**: on a dark plate, readable. Crew names, 80+ counter on plates, readable at phone size. |
| Study-route year (8.2 s) | **Fixed**: "1982" sits above "चंडीगढ़" with clear spacing, no touching. |
| Safe zone x150-918 / y140-1536, caption band y~1380-1445 | Clear on all sampled frames; no caption collisions. |
| Cuts | 6-frame strips at 35.55 and 40.0 s show dip-through-dark, no ghosting or double exposure. |
| End card (58.5 s) | nerdlogic atom-bracket logo (lime on navy, amber ring), "nerdlogic.co", tagline, LIKE/SHARE/SUBSCRIBE, "एक फ़रवरी को कल्पना चावला को याद करें"; no personal photo anywhere. |
| Sensitivity | No breakup, wreckage, fireball or jagged trail; no person shown as Kalpana (faceless schoolgirls, stargazer). |

## Devanagari proofread (as it appears)
OK: "दो बार अंतरिक्ष गयीं। लौटीं सिर्फ़ एक बार।", "लौट नहीं पायीं।" (गयीं/पायीं valid; caption.md uses पाईं), "उनका नाम कल्पना चावला", "चंडीगढ़ पंजाब इंजीनियरिंग कॉलेज", "टेक्सास", "कोलोराडो", "पायलट बनने की ट्रेनिंग", "भारतीय मूल की पहली महिला अंतरिक्ष यात्री", "रोबोटिक आर्म चलाना उन्हीं की ज़िम्मेदारी", crew names (रिक हसबैंड, विलियम मैक्कूल, माइकल एंडरसन, इलान रामोन, कल्पना चावला, डेविड ब्राउन, लॉरेल क्लार्क), "बायाँ पंख · जाँच बोर्ड (CAIB) का निष्कर्ष · चित्र प्रतीकात्मक", "सातों अंतरिक्ष यात्री", "क्षुद्रग्रह · 51826 Kalpanachawla" (the official designation), "करनाल कल्पना चावला गवर्नमेंट मेडिकल कॉलेज", "आज भी ऊपर देखने वाले", "उस बच्चे तक पहुँचाइए", "विज्ञान और टेक की कहानियाँ". No matra errors found. Nit: "आर्लिंगटन" (in the study route) is a non-standard spelling of Arlington (अर्लिंग्टन/आर्लिंगटन both seen; acceptable). Captions in the film use "फ़ोम", "फ़रवरी" with nukta correctly.

## Still-open defects (none new)
1. **Realism blocker above** (foam = airliner wing + hexagon; Earth clip used three times: 20-25, 30-32.5, 35.7-40 s).
2. Launch plume 16-19 s curls into a hairpin arch (slowest second, diff 0.7); optional re-roll.
3. Small mono kickers ("STS-87 · अंतरिक्ष शटल कोलंबिया", "STS-107 · उतरने से कुछ ही मिनट पहले", the CAIB label, "KALPANA CHAWLA · 1962 – 2003") are about 5-6 px tall at 360 px width: secondary information, legible full-size, not blocking.
4. Footage repetition: lantern x3, wing x2, Earth x3; propeller blade count flickers (12 s); brass lamp finial odd (40-45 s); 480p AI source.
5. Earshot minor: nearly mono, thin sub, no sound at the 4.90 s and 35.73 s dips (a soft sub-drop at 35.73 s would help).
6. Wording by Claude to be approved by Sandesh: end-card tagline and "एक फ़रवरी को कल्पना चावला को याद करें". Re-check "24 years" on 31 Jan 2027; CAIB report not read first-hand (tier B).

## Exact Grok re-roll prompts (9:16, 6 s, ultrarealistic live-action, 24 fps minimum, no text/logos, no recognisable real person)
Drop into `clips/`, run `tools/prep_clips.sh`, run the semantic gate, repoint the slots in `site/index.html`, re-render, `python3 tools/finish.py out/page.mp4 reel.mp4`, re-run the gates. Also in `qa/reroll-prompts.md`.
1. **Foam / wing (replaces the airliner-wing reuse at 32.5-35.7 s), required.** "Ultrarealistic documentary video, bright blue sky, a rigid chunk of pale orange-tan closed-cell insulating foam, hard-edged and dry like cork or polystyrene, about the size of a suitcase, falling and tumbling end over end away from the camera, shedding small crumbs that fall with gravity, strong sun with a hard moving shadow on the foam, slight motion blur, 24 mm lens, handheld micro-vibration, film grain. No cream, no liquid, no food, no glossy surfaces, no text, no people, no spacecraft, no flames."
   Companion (so the wing is the right one): "Ultrarealistic video, close view of the leading edge of a white delta-shaped spacecraft wing with a black heat-resistant tile pattern, sharp sunlight against a deep blue sky, a small piece of pale foam bounces off the wing's front edge and spins away behind it, the wing flexes very slightly, camera mounted on the fuselage looking along the wing, handheld micro-vibration. No text, no logos, no people, no flames."
2. **Contact-lost sky (replaces the third Earth visit at 35.7-40 s), required.** "Ultrarealistic video, a calm dusk sky seen from the ground, thin soft clouds slowly drifting, first stars appearing, a single steady aircraft light crossing very slowly, gentle slow tilt up, film grain, quiet mood. No smoke, no trails, no fire, no glow, no text, no people."
3. **Launch (optional, 15-20 s).** "Ultrarealistic video, a rocket launch seen from a public viewing area about three kilometres away, a tall white smoke trail rising steadily into a blue sky in one straight, slightly wind-bent line (it never loops or curls), a few spectators in the foreground seen from behind photographing it with phones, calm ordinary mood, handheld camera with gentle drift, golden morning light. No text, no logos, no faces."

## Verdict
Not shippable: Realism 6 (<8). The polish pass worked (arm headline plate, mission-day label and cells, crew plate, route-year spacing all verified), lifting Polish to 8. Voice and Mix pass on earshot/measurement evidence (not a human listen). Shipping needs the two required re-rolls; even then Realism likely lands at 7-8 given the 480p source.
