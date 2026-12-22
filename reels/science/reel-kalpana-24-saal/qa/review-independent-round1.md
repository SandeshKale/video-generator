# Independent review: reel-kalpana-24-saal (reel.mp4, 60.00 s)
Reviewer: independent, 22 Dec 2026. Method: ffprobe/ffmpeg ebur128, 29 full-size frames plus contact sheets (full size and 360 px), frame-difference motion scan of all 1800 frames, cut-dip scan, read of script.md, script.json, caption.md, qa/*, audio/*. No render or Chromium run. **I have not heard the audio**: Voice and Mix are scored from measurements only and are capped for that reason.

## Scorecard (ship bar: every axis >= 8)
| Axis | Score | Verdict |
|---|---|---|
| Hook | 8 | passes |
| Story/Script | 7 | below bar |
| Motion | 8 | passes |
| Voice (measured only) | 6 | below bar |
| Mix (measured only) | 7 | below bar |
| Polish | 6 | below bar |
| Realism | 6 | below bar |

**Shippable: NO.** Four of seven axes are under 8. Single most important blocker: the 32.5-35 s foam shot (reads as whipped cream / ice-cream scoop, the symbol overlay is illegible on it, and it is the sentence the whole tragedy turns on). Second hard blocker: the "16 days" robotic-arm claim.

## Container checks (all pass)
1080x1920, 30 fps, 60.000 s, H.264 + AAC stereo, 46 MB. Integrated -14.1 LUFS, LRA 3.9 LU, true peak -1.7 dBFS (mix-report says -2.0, the encoded file measures -1.7, both pass). Caption lengths verified: Facebook 202 chars (<250), alt text 771 (<=1000), Instagram caption has exactly 5 hashtags; AI disclosure present; YouTube sheet present.

## Defects with timestamps
### Blockers / major
1. **32.5-35.0 s, foam shot (Realism, Polish, Story).** Clip s14 is a white, dimpled, glossy mass with a paste-like strand extruding at the bottom: it reads as whipped cream / yoghurt / ice cream, not insulating foam. It does not tumble or fall (no gravity cue), scale is unreadable. The "wing" diagram (grey parallelogram) sits on top of the blob at y 510-680 and the sub-label "बायाँ पंख · जाँच बोर्ड (CAIB) का निष्कर्ष · चित्र प्रतीकात्मक" (y ~810) is small orange text on white foam: illegible at phone size. The headline "उड़ान भरते ही" is white on white foam: low contrast. clip-gates.md itself marks this shot WEAK; it was shipped anyway.
2. **Fact framing, 20.7-24 s (g4b + on-screen "मिशन के लगभग 16 दिन" bar).** The voice says "करीब सोलह दिन तक रोबोटिक आर्म उन्हीं के हाथ में थी" and the arm schematic fills 16 mission-day cells. The ledger supports only "mission specialist who operated the arm (RMS)" and "16-day mission". Saying she held the arm for about 16 days overstates it (she operated it during part of the mission). Fix wording: "रोबोटिक आर्म चलाना उनकी ज़िम्मेदारी थी" (needs g4b re-voiced) and drop the day-cell fill, or keep the cells as "mission length" only.
3. **Voice pronunciation gate not clean (measured).** Hindi Whisper transcripts of the takes (qa/coverage.json): "कर्पना" for कल्पना (g2), "वडाना" for उड़ाना (g3), "माये पंक" for बाएँ पंख (g6), "शुद्र ग्रा" for क्षुद्रग्रह (g8), "कर्णाल/कर्नाल" for करनाल. The English-forced pass (qa/pron_en.json) back-translates क्षुद्रग्रह as "holy planet", the foam sentence as "a piece of foam hit the wing with a wing", and g5 as "The team of 7 people was more than 80 people". These may be Whisper errors, but the pronunciation gate for proper nouns (कल्पना, क्षुद्रग्रह, करनाल, नर्डलॉजिक) is not demonstrably passed. A Hindi speaker must listen (caption.md flag 4 already says this). Until then Voice cannot score above 6.
4. **Sensitivity, 35.0-40.0 s.** The "contact lost / seven died" line is played over a dusk sky with a jagged, forking brown trail (clip s15). A jagged diverging trail at that exact line echoes the well-known Columbia breakup photographs; the brief says no wreckage/fireball/breakup imagery. Also 16.2-19 s: the launch plume curls into a hairpin arch (18.7 s) with spectators holding heads at the bottom edge (clip-gates already notes the hands). Replace both (prompts below).

### Polish / overlaps (all exactly as they appear on screen)
5. **23.7 s:** the robotic-arm schematic's white arm line runs straight through the headline "रोबोटिक आर्म / उन्हीं के हाथ में" (cuts the letters "टि" and "के"). Overlap.
6. **26.0-32.4 s crew roll:** seven Latin monospace names (RICK HUSBAND ... LAUREL CLARK) on a bright, busy ISS clip; the counter caption "प्रयोग" is grey and "7 · क्रू" is tiny pale blue on near-white station panels: illegible at 360 px (28.7 s, 31.2 s).
7. **Counter vs voice, 28.7-30.4 s:** the "0+" counter still shows 0 while the voice has reached "80 से ज़्यादा प्रयोग"; it reaches 80+ at 30.4 s, about 0.7 s after the word (30.0 s). Same at 47.8-49.6 s: the odometer shows 8 (48.7 s) while the caption/voice says "24 साल"; it reads 24 at 49.6 s, about 0.7-1.0 s late.
8. **53.7-57.2 s:** the headline "उस बच्चे तक पहुँचाइए" (amber second line) sits directly on the lantern's yellow-orange glow (56.2 s): "पहुँचाइए" is amber on yellow, weak contrast.
9. **3.7 s:** the Karnal coordinates plate overlaps the "1"/"2" flight rings (right edge of plate meets the rings).
10. **46.2 s:** the lantern overlaps the 2003 marker on the life line; the headline "आज भी ऊपर देखने वाले" fades in grey over the lantern's bokeh (low contrast for ~0.4 s).
11. **Planned objects missing:** "seven lights" and the flame on the life line at 1 Feb 2003 (screenplay slot 14-15, 35-40 s) are not visible in any frame sampled at 35.4, 36.2, 36.8, 37.6, 38.7, 39.4 s. The 2003 marker is a plain dot. The 1 Feb plate and a faint "सातों अंतरिक्ष यात्री" label are all that remain.
12. **Latin text on screen** despite "English-free Devanagari": KALPANA CHAWLA and the crew names, STS-87/STS-107, "Kalpanachawla", CAIB, 29.69° N · 76.99° E, "AI" in the label, nerdlogic.co (brand, acceptable). The crew roll is the visible offender.
13. **Spelling consistency:** video uses गयीं/पायीं; caption.md uses पाईं. Both are valid; pick one. Proofread of every string in qa/onscreen-text.txt found no wrong matras; "आर्लिंगटन" is a non-standard spelling of Arlington (अर्लिंग्टन more common); not wrong enough to block.
14. **Karnal coordinates plate and "1962" on the life line** are not in the facts ledger (1962 is, as tier B; the birth-year dispute is listed under "not used" but 1962 is still displayed on every frame). Low risk; note it.

### Realism / physics (clip gates, my eyes)
15. **Resolution:** every clip is 480p upscaled; soft in every frame, visible even at 1080 wide (lantern edges, propeller, lamp). Caps Realism at about 6-7 whatever else is fixed.
16. **25-30 s station clip (s12):** strongly fisheye / distorted, station geometry warps; it is shown under the "STS-107" plate, so the viewer sees the ISS-like interior rather than a shuttle (disclosed as generic AI scene, so not dishonest, but poor match).
17. **40.0-45.0 s brass lamp (s17):** the dark finial reads as a vase with fire spilling from it; low-res, odd shape (already noted in clip-gates).
18. **22 s lantern:** clip-gates says an internal dissolve to a smaller lantern at 3.9-4.3 s; avoided by windowing, fine.
19. **Cuts:** 12 dip-through-dark cuts, 4-7 frames, no ghosting. Good. But the first dip lands at 2.45-2.55 s, inside the hook's second sentence, so the hook visual (lantern) leaves the frame at the 2.5 s mark, mid-word.

## Axis notes (cause and cheapest fix for each below 8)
### Story/Script: 7
Cause: (a) the "16 days arm" overstatement (defect 2); (b) the foam sentence is dropped with no context (what foam, from where) and the next beat jumps to "1 फ़रवरी": acceptable for tone, but a viewer who does not know the story gets "foam hit the wing" and "contact lost" with no link; (c) "आज भी ऊपर देखने वाले" at 45.3-47.4 s is a fragment with two seconds of silence after "कॉलेज भी" (45.4 to 47.6 s). Otherwise the arc is clean, respectful, facts match the ledger (no quote, no breakup detail, no unverified claim apart from 2 and 14), and the close lands on a calm human line.
Cheapest fix: re-voice g4b with the corrected wording and relabel the cell bar "मिशन: 16 दिन". Optional: add a half-sentence to g6 ("लॉन्च के वक़्त फ़ोम...") only if the 3.6 w/s cap still holds.

### Voice: 6 (measurements only, not heard)
Rates (script words / voiced span from audio/timeline.json): g1 about 2.5, g2 3.1, g3 2.8, g4 3.1, g5 3.0, g6 3.6, g7 3.0, g8 3.5, g9 3.0, g10 3.1 words/s. By Whisper word count (audio/qc3.json, which splits Hindi words and over-counts) the highest are g8 3.72 on the timeline span (3.48 on the take), g1 3.57 and g6 3.57: borderline against the 3.6 cap but acceptable by script-word count. No take sped up; script.json slows g1, g4, g5, g6, g9 to speed 0.85-0.93, so the clone is not at one constant speed 1.0 as the brief states (slowing only, never faster). Coverage gate (qa/coverage.json): 1.000 on 7 groups, g3 1.018, g8 0.941, g10 0.979: all inside 0.93-1.08. Longest internal pause 0.58 s (g1) and 0.57 s (g9) from qc3: slightly over the 0.55 s flow rule. Onset: voice reaches speech level at 0.05 s (first word present at 0.00 s, take had its 0.2 s lead trimmed): good for the hook; a clipped consonant on "करनाल" cannot be ruled out without listening.
Cause of the score: unverifiable pronunciation of कल्पना / क्षुद्रग्रह / करनाल / नर्डलॉजिक (defect 3) plus the g8 "holy planet" back-translation.
Cheapest fix: a native Hindi listen to g2, g6, g8, g10; re-roll only the failing group via `RETRY=gN python3 voice/build_voice.py 1.0` with phonetic spelling in `B` (e.g. "क्षुद्रग्रह" written "क्षुद्र ग्रह").

### Mix: 7 (measurements only, not heard)
Good: -14.1 LUFS, TP -1.7 dBFS, LRA 3.9 LU, voice over music+SFX median 27.5 dB, p10 22.7, min 13.4 dB (gate >=19 median / >=13 min: pass, the minimum is only 0.4 dB over). earshot verdict launch-grade, 20 of 23 metrics in range. Weak: L/R correlation 1.00 (the file is stereo in container only; it is effectively mono, side -33.7 dB vs mid); sub-bass share -41 dB (thin low end); one visual event at 4.90 s without a sound; p_real 0.69 (nothing flagged synthetic). Not auditioned. SFX in audio/sfx came from an earlier reel with no licence record (caption.md flag 2): must be resolved before posting.
Cheapest fix: widen the music/ambience stereo (haas or a stereo pad) and add a sub layer under the 2003 plate; record SFX provenance.

### Polish: 6
Cause: defects 1, 5-10 and 11 (overlap on the arm headline, illegible crew-roll captions, foam labels, headline on lantern, missing seven lights, counter lag, Latin crew names).
Cheapest fix (no new clips): move the arm schematic below the headline or shorten the arm line so it clears y 370-490; set crew names in Devanagari at 28 px bold with a plate behind; raise "प्रयोग" / "7 · क्रू" contrast and size; time the counter to finish on the spoken word (80 at 29.9 s, 24 at 48.9 s); put a scrim behind the CTA headline over the lantern or shift the lantern clip right; implement or delete the "seven lights" claim in script.md.

### Realism: 6
Cause: defects 1, 15, 16, 17 plus the sensitivity concerns in 4. It is AI at 480p; the cap is acknowledged in clip-gates.md.
Cheapest fix: re-roll shot 14 and shot 15 (below); if no re-roll, re-use the s03 wing clip for 32.5-35 s with the wing diagram (the sentence says "बाएँ पंख", the wing is the honest picture) and relabel "चित्र प्रतीकात्मक".

### Hook: 8 (pass)
Frame 0 is fully composed (lantern, headline "दो बार अंतरिक्ष गयीं। लौटीं सिर्फ़ एक बार।", rings 1/2, life line), voice reaches speech level at 0.05 s, caption highlights word by word. Watch-outs: the lantern is a slow, quiet image (fits the tone), and the first dip-to-dark lands at 2.5 s mid-sentence.

### Motion: 8 (pass)
Frame-difference scan: every second of the 60 s has frame-to-frame change above 0.7 (mean abs diff on 108x192 gray); no still frames, no Ken Burns, clips move in every slot; slowest seconds are 16-18 s (0.7-0.9, the plume) and 36-38 s (0.8, drifting sky): present but gentle. End card 57.2-60.0 s (2.8 s, >=2.5 s) has ambient motion (orbiting dots, button highlight cycle) but no video; acceptable.

## Other checks
- Safe zones: all text and plates inside x 150-918, y 140-1536; caption band at y ~1380-1445; AI label at y 155-197, x 150-464; OK. The only things crossing are the full-bleed clips (allowed).
- End card (57.2-60 s): nerdlogic logo (code-atom emblem), "nerdlogic.co", "विज्ञान और टेक की कहानियाँ", Like/Share/Subscribe buttons cycling; no personal photo anywhere. Passes. Empty lower 45 % of the card is fine.
- Cover (cover.png): "24 साल कल्पना चावला" (4 words), lantern in the centre, readable when squinted; the 3:4 centre crop (y 240-1680) keeps everything. The lantern source is soft/low-res; the orange 24 over the yellow glow is slightly low contrast; passes.
- caption.md: exactly 5 hashtags (#KalpanaChawla #STS107 #SpaceHistory #ScienceInHindi #nerdlogic), FB caption 202 chars, alt 771 chars, AI disclosure, sources and first comment, YouTube sheet complete (altered-content = Yes). No comment-keyword CTA (intended). Open items it lists itself: SFX licence, Claude-written end-card wording, human listen.
- Facts discipline: all spoken facts trace to the ledger except the "16-day arm" framing (defect 2) and displayed Karnal coordinates (not in ledger). No quote, no breakup detail, no Spartan story, no hours/orbits: good.

## Exact re-roll prompts (Grok, 9:16, 6 s)
Use the style header from qa/reroll-prompts.md. Replace these two, then re-assemble:
1. **Shot 14 (foam), required.** "Ultrarealistic documentary video, bright blue sky, a rigid chunk of pale orange-tan closed-cell insulating foam, hard-edged and dry like cork or polystyrene, about the size of a suitcase, falling and tumbling end over end away from the camera, shedding small crumbs that fall with gravity, strong sun with a hard moving shadow on the foam, slight motion blur, 24 mm lens, handheld micro-vibration, film grain. No cream, no liquid, no food, no glossy surfaces, no text, no people, no spacecraft, no flames."
2. **Shot 15 (sunset contrails), replace for sensitivity.** "Ultrarealistic video, calm golden-hour sky seen from the ground, two or three perfectly straight, parallel white jet contrails slowly spreading and fading, soft warm clouds drifting, no smoke, no jagged or branching trails, no fire, no glow, gentle slow tilt up, film grain. No text, no people."
3. **Shot 07 (launch), optional.** Keep the existing prompt in qa/reroll-prompts.md and add "the smoke trail rises in one straight, slightly wind-bent line; it never loops or curls".
4. **Shot 12 (station), optional.** "Ultrarealistic video, a gloved hand in a white pressurised suit resting on a handrail outside a space station module, Earth curving slowly below, steady camera with gentle drift, no wide-angle distortion, sharp 4K detail, sunlit side with hard shadows. No text, no logos, no face visible."

## Verdict
Not shippable as is. Without new clips (cheap): fix defect 2 wording, overlaps 5-10, counters, and swap the 32.5-35 s shot to the existing wing clip; with the two re-rolls above plus a native listen to the Voice, Polish and Realism can plausibly reach 8, Voice/Mix still need a human ear.
