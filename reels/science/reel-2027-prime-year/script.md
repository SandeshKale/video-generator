# 2027 is a prime year — "Ek saal jise koi nahi baant sakta" (Hindi voice-over, English-free on-screen except numerals, 1 Jan 2027 slot)

Build-only. Nothing posted or scheduled. Facts and checks: `research/facts.md`, `research/verify.py`.

## Why this topic (and its honest limit)
New-year slot. The number 2027 is a real mathematical curiosity (a prime year; the twin of 2029). It is NOT luck or astrology; the reel says so (g11). It is a short, countable idea a viewer can check on a phone.

## Story gate (docs/STORYTELLING-GUIDE.md section 3 filter)
- Protagonist: the number 2027, drawn as 2027 cubes.
- Obstacle: it tries to hide in equal rows, the way last year (2025 = 45×45) formed a perfect square.
- Reversal: 2025 was the tidiest year possible; 2027 is the opposite, 45×45 plus two spare cubes that fit nowhere.
- Showable mechanism: cubes re-sort into n rows; the leftovers (vermilion) are the remainders.
- Honest ending: it is arithmetic, not fortune; the next such year is 2029 (twin), then a 10-year wait.
One-sentence test: *2027 tries every row size from 2 to 43 and always has cubes left over, so it is prime, and the next prime year, 2029, arrives only two years later.*

### But/Therefore beat sheet (connectors)
1. Hook: a year no number can divide evenly (g1).
2. BUT last year was a perfect 45×45 square; THEREFORE two cubes are left over this year (g2, g3).
3. THEREFORE try rows: 2→1 left, 3→2, 5→2, 7→4 (g4); BUT keep going 11…43, always leftovers (g5).
4. THEREFORE 14 tries, none work (g6); WHY stop at 45? 45×45 is already 2025 (g7).
5. THEREFORE 2027 is prime (g8). Open loop "when next?" closes in g9: 2017, 2029 (twin), 2039.
6. BUT the calendar year itself divides (365 = 5×73, begins Friday) (g10); honest close (g11); CTA (g12).
Open-loop ledger: "why do we stop at 45?" opened g6, closed g7; "when is the next one?" opened g8, closed g9.

## Style block (docs/LEMO-STYLE-INDEX.md, "numbers shown as shapes to scale")
- Slug: `bauhaus-shapes`. Why: every quantity is a shape drawn to scale (a cube is one unit; 2027 cubes literally are the year), no characters.
- Invariants kept: (1) shapes are amounts (area is count), (2) colour roles never change (teal = fits, vermilion = leftover/remainder, brass = the prime result), (3) a visible construction grid that draws first and retracts.
- Adapted: the style is flat Canvas2D; here the same shapes are matte clay cubes lit in Blender (Cycles) on warm paper, because the repo requires Blender-rendered, lit 3D worlds. Few words, large type; text is DOM at final resolution.
- Runner-up: `oscilloscope-math` (rejected: dark, no shapes-as-quantities).
- Palette (new for this repo): paper `#EDE4D0`, teal `#0E6E6B`, vermilion `#E4572E`, brass `#C9962A`, ink `#1B2733`. Type: Bricolage-free pair, Noto Sans Devanagari + Inter + DM Mono (vendored).

## Benchmark to beat (repo floor: docs/QUALITY-FLOOR.md)
Previous bar for number reels here = flat data animation (`reel-rbi-surplus-may`, Realism 6-7 for having no footage). This reel does three things that one did not: (1) a lit, camera-travelling Blender 3D world of 2027 real instanced cubes (the data object is physical), (2) a mechanism the viewer can verify by eye (rows and leftovers), (3) a two-year/ten-year timeline built as 3D pillars. New technique: per-frame vertex re-layout of one 2027-cube mesh as a pure function of t.

## Shot list (time | line | camera | object | label)
| t | Line | Camera | Object | Label (DOM, anchored to projected 3D points) |
|---|---|---|---|---|
| 0–3 | g1 | low push-in over a 45×45 teal square + 2 vermilion cubes | 2027 cubes | "2027", "1 जनवरी 2027" |
| 3–10 | g2–g3 | pull-back to top view; the square is tinted to show 2025 | the square | "2025 = 45×45", "+2" |
| 10–19 | g4 | cubes re-sort into 2, 3, 5, 7 rows; whip along each strip to the short last column | strips | "2 पंक्तियाँ → बचा 1" … ledger |
| 19–27 | g5–g6 | rapid sweep of 11…43; ledger fills to 14/14 | strips | ledger "14 में से 14 फ़ेल" |
| 27–34 | g7–g8 | cubes reform the 45×45 square (ghost grid), then pull into one long brass line to the horizon | line | "45×45 = 2025", "सिर्फ़ 1 × 2027" |
| 34–46 | g9 | glide along a number line of pillars | pillars 2017, 2027, 2029, 2039 | gaps "10", "2 (जुड़वाँ)", "10" |
| 46–53 | g10–g11 | calendar block: 73 columns × 5 rows of day cubes | 365 cubes | "365 = 5 × 73", "शुक्रवार" |
| 53–60 | g12 | the square settles; end card (DOM) over it | square | nerdlogic ring, LIKE/SHARE/SUBSCRIBE |

## Asset families (≥5): Blender Cycles 3D (cubes, pillars, calendar), construction-grid line art (Blender curves), DOM numerals/labels at final res, caption rig (plain), cloned Hindi voice (OmniVoice), earshot-composed score + SFX, nerdlogic brand end card. No footage, no people, no stills.

## Audio brief
Score: one continuous bed (soft marimba/pluck, 96 BPM) ducked under voice; a click/tick for each remainder reveal, a bright chord on "अभाज्य", a soft pitched pair on the twin primes; no music louder than the voice (target voice-over-bed median ≥ 15 dB, min ≥ 10 dB per memory contradiction "clearly audible bed"). Sources: code-made SFX (earshot bank); no Openverse files used.

## Delivery notes
Not auditioned by ear (no playback here); earshot is the voice/mix gate (user ruling 23 Dec).


## Final script and measured timing (from `audio/timeline.json`)
No tempo change anywhere: OmniVoice speed 1.0 cloned from the liked opening take; where a raw take ran above 3.45 words/s, `voice/build_voice.py` inserted just enough designed silence at its clause boundaries (auto-pause). Last word ends at 54.99 s; the end card holds from 51.99 s.

| Group | Start–end (s) | Words | w/s (first→last word, incl. designed pauses) | Spoken Hindi (as TTS reads it) | On-screen caption |
|---|---|---|---|---|---|
| g1 | 0.00–3.93 | 14 | 3.45 | दो हज़ार सत्ताईस, ऐसा साल है, जिसे कोई भी नंबर बराबर नहीं बाँट सकता। | 2027, ऐसा साल है, जिसे कोई भी नंबर बराबर नहीं बाँट सकता। |
| g3 | 10.40–14.57 | 15 | 3.45 | इस साल दो डिब्बे ऊपर से बच गए। तो इन्हें बराबर पंक्तियों में सजाकर देखें। | इस साल 2 डिब्बे ऊपर से बच गए। तो इन्हें बराबर पंक्तियों में सजाकर देखें। |
| g4a | 14.87–18.77 | 14 | 3.45 | दो पंक्तियाँ बनाओ, तो एक डिब्बा बचता है। तीन पंक्तियाँ, तो दो बचते हैं। | 2 पंक्तियाँ बनाओ, तो 1 डिब्बा बचता है। 3 पंक्तियाँ, तो 2 बचते हैं। |
| g4b | 19.07–21.22 | 8 | 3.45 | पाँच पंक्तियाँ, तो दो। सात पंक्तियाँ, तो चार। | 5 पंक्तियाँ, तो 2। 7 पंक्तियाँ, तो 4। |
| g5 | 21.52–24.22 | 10 | 3.45 | ग्यारह से तैंतालीस तक, हर बार कुछ बच जाता है। | 11 से 43 तक, हर बार कुछ बच जाता है। |
| g6 | 24.52–26.74 | 8 | 3.45 | चौदह अभाज्य अंक आज़माए, एक भी नहीं चला। | 14 अभाज्य अंक आज़माए, एक भी नहीं चला। |
| g7 | 27.04–31.30 | 15 | 3.39 | पैंतालीस पर रुकना काफ़ी है, क्योंकि पैंतालीस गुणा पैंतालीस, पहले ही दो हज़ार पच्चीस है। | 45 पर रुकना काफ़ी है, क्योंकि 45 × 45, पहले ही 2025 है। |
| g8 | 31.59–35.20 | 13 | 3.45 | यानी दो हज़ार सत्ताईस अभाज्य है: सिर्फ़ एक और ख़ुद से बँटता है। | यानी 2027 अभाज्य है: सिर्फ़ 1 और ख़ुद से बँटता है। |
| g9 | 35.50–42.24 | 24 | 3.45 | पिछला ऐसा साल दो हज़ार सत्रह था। अगला सिर्फ़ दो साल बाद, दो हज़ार उनतीस। ये जुड़वाँ अभाज्य हैं। फिर दस साल रुकना है। | पिछला ऐसा साल 2017 था। अगला सिर्फ़ 2 साल बाद, 2029। ये जुड़वाँ अभाज्य हैं। फिर 10 साल रुकना है। |
| g10 | 42.54–46.62 | 14 | 3.45 | साल के दिन तो बँट सकते हैं: तीन सौ पैंसठ, यानी पाँच गुणा तिहत्तर। | साल के दिन तो बँट सकते हैं: 365, यानी 5 × 73। |
| g11 | 46.92–51.74 | 17 | 3.45 | सच कहें तो ये बस गणित है, क़िस्मत नहीं। पर नंबर पसंद आया, तो ये वीडियो भेजिए। | सच कहें तो ये बस गणित है, क़िस्मत नहीं। पर नंबर पसंद आया, तो ये वीडियो भेजिए। |
| g12 | 52.04–54.99 | 9 | 2.98 | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ। | लाइक, शेयर और सब्सक्राइब करिए, nerdlogic.co। |

Voice gates: Whisper coverage (`cov`) 0.92–1.11 on the chosen takes (see `audio/qc3.json` and `qa/voice-gates.md`); pronunciation check by Whisper term-hit plus earshot on the final mix. Hindi number words are often heard by Whisper as digits or near-words (ASR limit), so number/term hits below 100 are not by themselves errors.


## Final spoken script (third fix pass; supersedes earlier tables)
- g1: दो हज़ार सत्ताईस, ऐसा साल, जिसे एक और अपने आप के अलावा कोई भी नंबर बराबर नहीं बाँट सकता।
- g2: इसके दो हज़ार सत्ताईस डिब्बे हैं। जबकि दो हज़ार पच्चीस के डिब्बे, पूरा चौकोर बनाते थे, पैंतालीस गुणा पैंतालीस।
- g3: इस साल दो डिब्बे ज़्यादा हैं। तो अब इन्हें बराबर समूहों में बाँटकर देखें।
- g4a: दो के समूह बनाओ, तो एक बचता है। तीन के समूह, तो दो बचते हैं।
- g4b: पाँच के समूह, तो दो। सात के समूह, तो चार।
- g5: ग्यारह से तैंतालीस तक, हर बार कुछ बच जाता है।
- g6: कुल चौदह अभाज्य संख्याएँ आज़माईं, एक भी नहीं चली। बाक़ी नंबर इन्हीं से बनते हैं।
- g7: पैंतालीस पर रुकना काफ़ी है, क्योंकि छियालीस गुणा छियालीस, दो हज़ार सत्ताईस से बड़ा है।
- g8: यानी दो हज़ार सत्ताईस एक अभाज्य संख्या है। वो सिर्फ़ एक और अपने आप से बँटता है।
- g9: पिछला ऐसा साल दो हज़ार सत्रह था। अगला सिर्फ़ दो साल बाद, दो हज़ार उनतीस। ऐसी जोड़ी को ट्विन प्राइम कहते हैं। फिर दस साल रुकना है।
- g10: साल के दिन तो बँट सकते हैं: तीन सौ पैंसठ, यानी पाँच गुणा तिहत्तर।
- g11: सच कहें तो ये बस गणित है, क़िस्मत नहीं। पसंद आया, तो ये वीडियो भेजिए।
- g12: लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ।


## Final spoken script (fourth fix pass, 26 Dec 2026) — supersedes all earlier versions

| start | end | voice (Hindi) |
|---|---|---|
| 0.00 | 5.29 | दो हज़ार सत्ताईस, ऐसा साल, जिसे एक और अपने आप के अलावा कोई भी नंबर बराबर नहीं बाँट सकता। |
| 5.35 | 12.38 | एक डिब्बा मतलब एक, तो कुल दो हज़ार सत्ताईस डिब्बे। जबकि दो हज़ार पच्चीस डिब्बे, पूरा चौकोर बनाते हैं, पैंतालीस गुणा पैंतालीस। |
| 12.44 | 15.75 | इस साल दो डिब्बे ज़्यादा हैं। अब इन्हें बराबर समूहों में बाँटें। |
| 15.81 | 19.96 | दो के समूह बनाओ, तो एक बचता है। तीन के समूह, तो दो बचते हैं। |
| 20.08 | 24.53 | पाँच के समूह बनाओ, तो दो बचते हैं। सात के समूह बनाओ, तो चार बचते हैं। |
| 24.59 | 27.29 | ग्यारह से तैंतालीस तक, हर बार कुछ बच जाता है। |
| 27.33 | 31.55 | कुल चौदह अभाज्य संख्याएँ आज़माईं, एक भी नहीं चली। बाक़ी नंबर इन्हीं से बनते हैं। |
| 31.59 | 35.83 | पैंतालीस पर रुकना काफ़ी है, क्योंकि छियालीस गुणा छियालीस, दो हज़ार सत्ताईस से बड़ा है। |
| 35.87 | 40.59 | यानी दो हज़ार सत्ताईस एक अभाज्य संख्या है। वो सिर्फ़ एक और अपने आप से बँटता है। |
| 40.71 | 48.33 | पिछला ऐसा साल दो हज़ार सत्रह था। अगला सिर्फ़ दो साल बाद, दो हज़ार उनतीस। ऐसी जोड़ी को ट्विन प्राइम कहते हैं। फिर दस साल रुकना है। |
| 48.45 | 52.52 | साल के दिन तो बँट सकते हैं: तीन सौ पैंसठ, यानी पाँच गुणा तिहत्तर। |
| 52.64 | 56.25 | सच कहें तो ये बस गणित है, क़िस्मत नहीं। पसंद आया तो भेजिए। |
| 56.37 | 59.33 | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ। |


## Final spoken script (fifth fix pass, 27 Dec 2026) — supersedes all earlier versions

| start | end | voice (Hindi) |
|---|---|---|
| 0.00 | 4.17 | दो हज़ार सत्ताईस को, कौन सा नंबर बराबर बाँट सकता है? ज़रा अंदाज़ा लगाइए। |
| 4.77 | 10.96 | एक डिब्बा मतलब एक, तो कुल दो हज़ार सत्ताईस डिब्बे। पैंतालीस गुणा पैंतालीस का चौकोर, दो हज़ार पच्चीस का होता है। |
| 11.08 | 13.77 | दो डिब्बे बच गए। अब इन्हें बराबर समूहों में बाँटें। |
| 13.90 | 18.05 | दो के समूह बनाओ, तो एक बचता है। तीन के समूह, तो दो बचते हैं। |
| 18.31 | 22.76 | पाँच के समूह बनाओ, तो दो बचते हैं। सात के समूह बनाओ, तो चार बचते हैं। |
| 22.89 | 25.59 | ग्यारह से तैंतालीस तक, हर बार कुछ बच जाता है। |
| 25.88 | 31.75 | अगर छह से बँटता, तो दो से भी बँट जाता। इसलिए सिर्फ़ अभाज्य संख्याएँ आज़माना काफ़ी है, और वो चौदह हैं। |
| 32.13 | 39.49 | पैंतालीस पर क्यों रुकें? अगर दोनों हिस्से पैंतालीस से बड़े हों, तो कम से कम दो हज़ार एक सौ सोलह डिब्बे लगेंगे। इतने हैं ही नहीं। |
| 40.30 | 44.89 | तो जवाब है: एक और ख़ुद के अलावा, कोई नहीं। यानी ये एक अभाज्य संख्या है। |
| 45.74 | 52.03 | पिछला ऐसा साल दो हज़ार सत्रह था। अगला सिर्फ़ दो साल बाद, दो हज़ार उनतीस। ऐसी जोड़ी को ट्विन प्राइम कहते हैं। |
| 52.59 | 55.37 | ये बस गणित है, क़िस्मत नहीं। पसंद आया तो भेजिए। |
| 55.96 | 59.29 | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ। |
