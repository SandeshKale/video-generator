# reel-perihelion — "सूरज सबसे पास, फिर भी सर्दी क्यों?" (60 s, Hindi, nerdlogic.co, Shastra ya Science)

Publish target **Sat 2 Jan 2027**. Perihelion is **Sun 3 Jan 2027, 02:33 UTC = 08:03 IST**. The hook word "कल" (g1) is true only for a 2 Jan publish: if publish moves to 3 Jan, change it to "आज" and re-take g1.

**Status (15 Dec 2026): built and rendered** (`reel.mp4`, 60.000 s). `script.json` is the source of truth for the spoken text. See `qa/scorecard.md` for gates and scores.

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

## Script (Devanagari, 18 sentences, 13 breath groups, 173 spoken words; voice never sped up)
| g | text | picture |
|---|---|---|
| g1 | कल धरती सूरज के सबसे पास होगी। फिर ठंड क्यों है? | shot 01 villager + cow, headline from frame 0 → thermometer "ठंड क्यों?" |
| g2 | तीन जनवरी, सुबह आठ बजकर तीन मिनट पर, दूरी होगी लगभग चौदह करोड़ इकहत्तर लाख किलोमीटर। | shot 02 Earth push-in (chip 3 Jan · 8:03 AM IST) → shot 03 SDO Sun (counter 0 → 14.71 करोड़ km, tag "पराबैंगनी तस्वीर · रंग सांकेतिक") → orbit ellipse (exaggerated, labelled) |
| g3 | जुलाई में, जब यहाँ गर्मी होगी, दूरी होगी पंद्रह करोड़ इक्कीस लाख किलोमीटर। | shot 05 fog sun (counter 15.21) → subtraction card 15.21 − 14.71 |
| g4 | यानी जनवरी में हम, जुलाई से लगभग पचास लाख किलोमीटर ज़्यादा पास होते हैं। | "50 लाख km" card + "~3.3% पास · जुलाई के मुक़ाबले" bars |
| g5 | ये फ़ासला, धरती के चारों ओर लगभग एक सौ पच्चीस चक्कर के बराबर है। | shot 07 simplified globe (40,075 km) → 125-dot lap counter |
| g6 | फिर भी सूरज की रोशनी सिर्फ़ लगभग सत्रह सेकंड पहले पहुँचती है। | light-time bars 8:11 vs 8:27 → stopwatch "~17 सेकंड" |
| g7 | तो मौसम की असली वजह दूरी नहीं है। असली वजह है धरती का साढ़े तेईस डिग्री झुकाव। | "दूरी ✕ मुख्य वजह नहीं" + stamp "दूरी का असर छोटा है, पर है" → tilt diagram 23.5° (सटीक 23.44°) |
| g8 | जनवरी में उत्तरी हिस्सा सूरज से दूर झुका होता है। दिन छोटा, किरणें तिरछी, ठंड ज़्यादा। | shot 12 frost → shot 14 low sun → rays beams straight vs slanted (exaggerated, labelled) |
| g9 | उसी वक़्त ऑस्ट्रेलिया जैसे दक्षिणी हिस्से में गर्मी होती है। एक ही दूरी, दो उल्टे मौसम। | shot 15 ISS horizon → shot 09 Bondi (गर्मी) → split card उत्तर·सर्दी / दक्षिण·गर्मी |
| g9b | जुलाई में सूरज सबसे दूर होता है, फिर भी उत्तर में गर्मी रहती है। | July far-Sun card 15.21 करोड़ km → thermometer rising "गर्मी" |
| g9c | दूरी का असर छोटा है, झुकाव का असर बड़ा। | balance: दूरी (small) vs झुकाव (big), stamp "छोटा है, पर है" |
| g10 | आपको क्या लगता था, दूरी या झुकाव? कमेंट में बताइए, दोस्त को भेजिए। | shot 17 campfire question "दूरी या झुकाव?" → shot 20 1985 tea stall, "कमेंट में जवाब लिखिए" |
| g11 | लाइक, शेयर और सब्सक्राइब करिए — नर्डलॉजिक डॉट को। | end card: nerdlogic logo, @sandesh_explains, recap, LIKE · SHARE · SUBSCRIBE |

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

## Build changes after the first voice pass (15 Dec)
- Spoken words: 173 (16 Dec fix pass: g1, g9b, g9c, g10 shortened and re-rolled so every breath group is <= 3.6 words/s after pause injection; s13c has a 0.5 s contrast pause at its comma), above the brief's ~165 budget. The voice was never sped up (speed 1.0, one take per breath group); with the original 156-word cut the voice ended at 46 s and left a 14 s end card, so a myth-bust (g9b: July, Sun farthest, north still warm) and a recap (g9c: "दूरी का असर छोटा है, झुकाव का असर बड़ा") were added. Voice ends at 56.25 s, the end card holds the last 7 s.
- g11 CTA is now "लाइक, शेयर और सब्सक्राइब करिए — नर्डलॉजिक डॉट को।" (Hindi reel → YouTube rule).
- **Shot s22 is not used** (echo scene removed). 11 of the 12 supplied clips are used.
- The hook "कल" in g1 is correct only for a 2 Jan publish; for 3 Jan re-take g1 as "आज".
- The `reel-render-guardrails` skill named in HANDOFF.md does not exist in this environment; the repo's own CLAUDE.md render contract and gates were applied instead.

## Why this reel
Evergreen-but-timely seasons myth tied to a real 3 Jan 2027 event; one honest cause chain about the viewer's own January cold (distance → "closer yet cold" → tilt → Australia summer → July check). The Instagram performance refresh (`insights/`) was not re-run in this session.

## Benchmark to beat
Previous science reels (`reel-04-shot-right-now`, Quadrantids) were dark particle/HUD looks. This reel: (1) a light "Almanac Sundial" identity with an always-on orbit HUD that updates live with the spoken distance, (2) bespoke data objects on every claim (subtraction counter, 125-dot lap counter, light-time bars, stopwatch, tilt diagram, beam-spread diagram, balance), (3) a new match-cut grammar (iris / whip / dive / streak) chosen per cut, (4) real footage-like clips alternating with paper cards so every neighbouring pair differs in family.

## Asset families (≥5)
| scene group | primary family |
|---|---|
| hook, frost, low sun, Bondi, campfire, tea stall | AI image-to-video clips from real photos (s01, s12, s14, s09, s17, s20) |
| Earth, Sun, fog, globe, ISS | AI clips from NASA/Flickr stills (s02, s03, s05, s07, s15) |
| orbit, subtract, laps, bars, tilt, rays, balance | bespoke SVG/DOM data objects |
| thermometer, snow | SVG/Canvas animated objects |
| HUD, step-free orbit dial, captions | kinetic type + live counters |
| background | Canvas orbit engraving, amber sweep, paper grain |
| end card | nerdlogic logo + brand card |
| audio | cloned voice (OmniVoice), synth almanac score, CC0/earshot SFX |
Families used: 7. No cartoon humans; no frightening imagery.
