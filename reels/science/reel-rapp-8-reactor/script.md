# RAPP-8 — "पूरा साल, 7 सेकंड" (Hindi, 60 s, @nerdlogic.co)

Build only. Nothing has been posted.

## Why this reel
Brief: the creator's "Shastra ya Science"-style Hindi science explainer on RAPP-8 (Rajasthan Atomic Power Project Unit 8), with one scale question (how many homes?) and one verified calculation with stated assumptions. The Instagram report was not refreshed for this reel (the brief fixed the topic); Hindi, scale-question and "one number the viewer owns" are carried over from the Hanuman reel structure.

## Benchmark to beat
Previous Hindi reel in this repo: `reel-hanuman-chalisa-sun-distance` (video clips, one calculation, flat-colour cards). This reel adds: (1) a **live meter on every scene** that is the answer to the hook, running in real time (a home's year of power at 630 MW = 6.9 s), (2) bespoke data objects per scene (neutron-chain cascade, 365-day downtime strip, 80% gauge, multiplication stack, odometer, 12-month bill bars, 37 house icons, power line with lost packets), (3) real credited photography (Wikimedia Commons, NASA Black Marble, Unsplash) with Ken Burns and a photo-panel layout, no AI video.

## Script (Devanagari, spoken text in `script.json`; caption text differs only in digits)
| t (s) | line | picture | fact |
|---|---|---|---|
| 0-4.6 | आपके घर की पूरे साल की बिजली? ये रिएक्टर सिर्फ़ सात सेकंड में बना देता है! | bulb, 1,200-unit plate, then stopwatch ring | F9/F9b, calc |
| 5.2-12.2 | नाम: RAPP-8, रावतभाटा, राजस्थान। तीस नवंबर को पहली बार चेन रिएक्शन शुरू हुआ, अभी परीक्षण जारी हैं। | Rana Pratap Sagar photo, India-at-night map with pin, neutron cascade, "not yet on grid" chip | F1, F3, F4 |
| 12.7-17.3 | भारी पानी वाला रिएक्टर, 700 MW, ग्रिड को ~630 | 700 MWe PHWR model, Kakrapar sister-unit photo, 700 vs 630 bars | F2, F5 |
| 17.9-20.0 | तो असली सवाल: इससे कितने घर रोशन होंगे? | "कितने घर?" over night city + 24 house icons | question |
| 20.9-28.9 | साल भर पूरी ताकत पर नहीं चलता… मानिए 80% | 365-day strip (fuel / inspection / repair, illustrative), 80% gauge with source | F8 |
| 29.5-36.0 | 630 MW × 8,760 घंटे × 80% = ~440 करोड़ यूनिट | multiplication stack, odometer 441 | calc |
| 36.9-40.4 | औसत घर ~100 यूनिट/माह, साल में 1,200 | meter photo, 12 bars | F9 |
| 40.9-43.6 | 440 करोड़ ÷ 1,200 = ~37 लाख घर | India at night, count-up, 37 house icons | calc |
| 44.6-50.4 | ग्रिड के नुकसान से पहले की गिनती, फिर भी लाखों घर; दोस्त को भेजिए | power line with lost packets, recap card, "भेजिए" | caveat + send prompt |
| 51.0-55.1 | लाइक, शेयर, सब्सक्राइब, nerdlogic.co; पूरा साल, सात सेकंड | profile photo, LIKE · SHARE · SUBSCRIBE, loop echo ring | CTA |

Asset families (≥5): (1) real photography (Commons, NASA, Unsplash) with Ken Burns, (2) bespoke SVG/DOM data objects, (3) kinetic type and odometers, (4) NASA Black Marble map composite with a located pin, (5) cloned voice + room-tone pause design, (6) earshot SFX + synth score. 3D and mocap were not used (no suitable asset for a reactor; see notes).

## Facts and honesty
Ledger: `research/sources.md` (tiers, calculation, sensitivity). Everything voiced is tier B (secondary reports of NPCIL/WNN/PIB/Wikipedia/Data for India); the primary pages should be opened once before posting. The reel never says RAPP-8 is generating power. Diagram scenes are labelled as illustrations. Voice: AI clone of the creator's voice.

## Notes
- The scene-change cadence is ~3.4 s average (15 cuts in 51 s); the longest hold is the chain-reaction cascade (5.6 s), which keeps moving.
- "7 सेकंड" = 1,200 kWh ÷ 630,000 kW = 6.86 s at full net power; the top meter runs this in real time.
