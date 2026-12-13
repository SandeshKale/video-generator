# reel-perihelion — "सूरज सबसे पास, फिर भी सर्दी क्यों?" (60 s, Hindi, nerdlogic.co, Shastra ya Science)

Publish target **Sat 2 Jan 2027**. Perihelion is **Sun 3 Jan 2027, 02:33 UTC = 08:03 IST**. The hook word "कल" (g1) is true only for a 2 Jan publish: if publish moves to 3 Jan, change it to "आज" and re-take g1.

**Status (13 Dec 2026): staged, not rendered.** Voice and render are blocked in the session that staged this (see `HANDOFF.md`). `script.json` is the source of truth for the spoken text.

## Numbers ledger (re-derived 13 Dec from the brief's source figures; sources not re-opened here)
| Claim | Value on screen / spoken | Working |
|---|---|---|
| Perihelion time | 3 Jan, 8:03 AM IST · "आठ बजकर तीन मिनट" | 02:33 UTC + 5:30 (USNO/Britannica/EarthSky per brief; Astronomy Engine ≈ 02:07 UTC, re-check 2 Jan) |
| Perihelion distance | 14.71 करोड़ km · "चौदह करोड़ इकहत्तर लाख" | 147,104,592 km (JPL Horizons via SciQuest; EarthSky 147,104,598) |
| Aphelion distance | 15.21 करोड़ km · "पंद्रह करोड़ इक्कीस लाख" | 152,100,481 km, 5 Jul 2027 |
| Difference | ≈ 50 लाख km · "लगभग पचास लाख" | 4,995,889 km |
| Percentage (screen only) | ≈ 3.3% **July के मुक़ाबले** | 4,995,889 ÷ 152,100,481 = 3.28%. Never "average से". |
| Equator laps | ≈ 125 चक्कर · "लगभग एक सौ पच्चीस" | 4,995,889 ÷ 40,075 = 124.7 |
| Light time | 8 min 11 s vs 8 min 27 s · "लगभग सत्रह सेकंड" | 490.7 s vs 507.4 s, Δ 16.7 s |
| Tilt | **23.5°** on screen and spoken "साढ़े तेईस"; small footnote "(23.44°)" | keep screen and voice the same number |
| Cause of seasons | "मौसम की असली वजह दूरी नहीं" | Never "doori ka koi asar nahi": distance has a small real effect. Screen caveat: "दूरी का असर छोटा है, पर है". |

## Script (Devanagari, 16 sentences, 10 breath groups, 154 words; voice never sped up)
| g | text | picture |
|---|---|---|
| g1 | कल धरती सूरज के सबसे पास होगी। फिर इतनी ठंड क्यों है? | shot 01 winter path + headline from frame 0 |
| g2 | तीन जनवरी, सुबह आठ बजकर तीन मिनट पर, दूरी होगी लगभग चौदह करोड़ इकहत्तर लाख किलोमीटर। | shot 02 Earth push-in (chip 3 Jan · 8:03 AM IST) → shot 03 Sun (chip 14.71 करोड़ km, tag "पराबैंगनी तस्वीर, रंग सांकेतिक") |
| g3 | जुलाई में, जब यहाँ गर्मी होगी, दूरी होगी पंद्रह करोड़ इक्कीस लाख किलोमीटर। | MG orbit ellipse, Jan vs Jul points stamp in → shot 05 fog sun (chip जुलाई: 15.21 करोड़ km) |
| g4 | यानी जनवरी में हम, जुलाई से लगभग पचास लाख किलोमीटर ज़्यादा पास होते हैं। | MG subtraction counter 15.21 − 14.71 = 50 लाख km, small "≈ 3.3% · July के मुक़ाबले" |
| g5 | ये फ़ासला, धरती के चारों ओर लगभग एक सौ पच्चीस चक्कर के बराबर है। | shot 07 globe → MG equator wrap counter rolls to 125 |
| g6 | फिर भी सूरज की रोशनी सिर्फ़ लगभग सत्रह सेकंड पहले पहुँचती है। | MG light-time bars 8:11 vs 8:27, "सिर्फ़ ~17 सेकंड" |
| g7 | तो मौसम की असली वजह दूरी नहीं है। असली वजह है धरती का साढ़े तेईस डिग्री झुकाव। | MG tilt diagram 23.5°, caveat "दूरी का असर छोटा है, पर है" |
| g8 | जनवरी में उत्तरी हिस्सा सूरज से दूर झुका होता है। दिन छोटा, किरणें तिरछी, ठंड ज़्यादा। | shot 12 frost → MG slanted-vs-straight rays → shot 14 low sun |
| g9 | उसी वक़्त ऑस्ट्रेलिया जैसे दक्षिणी हिस्से में गर्मी होती है। एक ही दूरी, दो उल्टे मौसम। | shot 09 Bondi (chip ऑस्ट्रेलिया: गर्मी) → shot 15 ISS horizon (chip एक ही दूरी) → MG split card ऊपर सर्दी / नीचे गर्मी |
| g10 | आपको क्या लगता था — सर्दी दूरी से होती है, या झुकाव से? कमेंट में बताइए, दोस्त को भेजिए। लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट को। | shot 17 campfire → question card "दूरी या झुकाव?" → shot 20 tea stall (tag "1985 की B&W तस्वीर से बना AI क्लिप") → shot 22 loop echo "50 लाख km पास" → end card (nerdlogic logo, never the creator photo) |

Changes from `brief-draft.md`: g4 "आज हम" → "जनवरी में हम" (states a seasonal fact, not a claim about the publish day); g7 "सर्दी दूरी से नहीं आती" → "मौसम की असली वजह दूरी नहीं है" (the brief's own caveat wording); the Bondi clip moves from g6 to g9 so "ऑस्ट्रेलिया: गर्मी" appears while the voice says it.

## Clip windows (in-points chosen from the clip gate, `qa/clip-gate.md`)
| clip | use | why |
|---|---|---|
| s01 | 0.8–3.3 s | cow has entered by 0.8 s; face not yet filling frame |
| s02 | 1.0–3.5 s | steady push-in |
| s03 | 2.0–4.5 s | push-in with limb flares; teal false colour |
| s05 | 3.0–5.5 s | sun breaks through fog |
| s07 | 0.5–3.0 s | globe orbit before the meridian ring crosses the front |
| s09 | 1.0–3.5 s | surf and crowd moving, no legible signs |
| s12 | 0.0–2.5 s | frost path; a smoke-like puff drifts in from the left at about 2.5 s with no source, so stop before it |
| s14 | 0.5–3.0 s | low winter sun through bare trees, slow forward push; sun flare at its strongest here |
| s15 | 1.0–3.5 s | slow drift, arm moving |
| s17 | 3.0–5.5 s | avoids the blown-out floodlight at 0–1.5 s |
| s20 | 1.0–3.5 s | pouring action, monochrome kept |
| s22 | 0.4–2.9 s | **hard cut inside the clip at 3.75 s**: never use a window that crosses it |
