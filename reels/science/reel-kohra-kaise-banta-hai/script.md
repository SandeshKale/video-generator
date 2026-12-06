# Kohra kaise banta hai? — "कोहरे में कितना पानी?" (Shastra ya Science, 60 s, Hindi VO, nerdlogic.co)

Folder: `reels/science/reel-kohra-kaise-banta-hai/`. One scale question, one calculation with stated assumptions, one comparison.
**Scale question:** how much water is actually in the fog above one hectare of field? **Answer (our calculation):** about 50 litres, under three buckets.

## Honesty frame
- **Revision after the independent review (6 Dec 2026):** the first cut said three buckets make the field vanish and tied 0.05 g/m³ to "you can't see 50 m". Kunkel's relation (extinction ≈ 144.7·LWC^0.88 /km) gives visibility ≈ 290–380 m at 0.05 g/m³; 50 m needs ≈ 0.37–0.5 g/m³ (≈ 370–500 L here). The reel now says 50 L is for ordinary fog (hook: "...और पूरे खेत पर कोहरा", question: "आम कोहरे में"), drops the causal "50 मीटर" line, and shows an on-screen note that the densest fog holds "कई गुना" more (labelled our estimate). Voice lines g1, g4, g12 were re-recorded.
- The 50 L is **our calculation**, not a measurement. It stacks one textbook liquid-water-content value (0.05 g/m³) on two stated assumptions (fog 100 m deep, a 100 m × 100 m field). Both assumptions are said in the voice ("मान लो") and shown on screen ("माना").
- Real fogs differ a lot. Published ranges for fog water content run from about 0.01 to 0.5 g/m³ (a Paris-fog paper's literature range, seen in a search snippet, not opened) and 0.2–0.4 g/m³ in the core of a Polish radiation-fog study (also snippet). At those values the same field holds ~10–500 L. This is in caption.md as a caveat; the reel states the 0.05 g/m³ value it used.
- No "authority confirmed it" claims. IMD is cited only for its own visibility readings and categories.

## Fact ledger (read 5–6 Dec 2026; A = primary / official, B = encyclopedia page read in full by a sub-agent, C = our arithmetic or textbook physics)
| Claim in the reel | Tier | Source |
|---|---|---|
| 18 Dec 2025: Agra (IAF stn) and Kanpur (IAF stn) reported visibility 0 m | A | IMD all-India press release 18-12-2025, "Visibility reported (≤200 m)": "West Uttar Pradesh: Agra(Iaf) & Bareilly(Iaf)-0 Each … East Uttar Pradesh: … Kanpur(Iaf) … -0 Each" (mausam.imd.gov.in/Forecast/marquee_data/Press Release 18-12-2025.pdf; text extracted with pdftotext) |
| "Very dense" fog = visibility < 50 m; dense = 50–199 m | A | same IMD release: "Dense to very Dense fog (visibility <50 m) … dense fog (visibility 50-199 m)" |
| Fog = visibility below 1 km | B | Wikipedia "Fog": "By definition, fog reduces visibility to less than 1 km (0.62 mi), whereas mist causes lesser impairment of visibility." |
| Fog is a low-lying cloud | B | Wikipedia "Fog": "Fog can be considered a type of low-lying cloud" |
| Radiation fog: clear, calm night; ground radiates heat away | B | Wikipedia "Fog": "Radiation fog is formed by the cooling of Earth's surface and lower atmosphere after sunset, in clear and calm conditions … The ground reradiates heat absorbed during the day" |
| Fog layer can be several hundred feet deep (so 100 m is a fair round value) | B | Wikipedia "Fog": "a layer of fog several hundred feet in depth" |
| Fog forms when air temperature is within 2.5 °C of the dew point; condensation on dust/ice/salt nuclei | B | Wikipedia "Fog" |
| Dew point = temperature at which air reaches 100 % relative humidity; without nuclei vapour stays supersaturated | B | Wikipedia "Dew point" |
| Nucleus ≈ 0.2 µm (0.0002 mm); droplet ≈ 0.02 mm | B | Wikipedia "Cloud condensation nuclei" ("typically 0.2 μm", "a typical cloud droplet is on the order of 0.02 mm") |
| Fog liquid water content ≈ 0.05 g/m³ | B | Wikipedia "Liquid water content" table (fog .05), citing Thompson 2007 |
| 1 drop ≈ 0.05 mL | B | Wikipedia "Drop (unit)": "a drop is typically considered to be approximately 0.05 mL" |
| 1 hectare = 100 m × 100 m | B | Wikipedia "Hectare" |
| Bucket ≈ 18 L | ASSUMED | a common household bucket is 10–20 L; shown on screen as "माना" |
| Fog 100 m deep | ASSUMED | consistent with "several hundred feet" above |

## The calculation (checked in code: `site/index.html` constants)
- Volume = 100 m × 100 m × 100 m = **1,000,000 m³** (दस लाख घन मीटर)
- Water = 1,000,000 m³ × 0.05 g/m³ = 50,000 g = **50 kg ≈ 50 L** (1 g water ≈ 1 mL)
- Buckets = 50 / 18 = **2.8**, "तीन बाल्टी से भी कम"
- One m³ of fog = 0.05 g = 0.05 mL = **one drop** (the comparison)
- One drop split into 0.02 mm droplets: 0.05 mL ÷ (π/6 × (0.02 mm)³) = **1.19 × 10⁷**, "एक करोड़ से ज़्यादा"
- Sensitivity (caption only): 0.01–0.5 g/m³ → 10–500 L.

## Why this topic (data rule)
`insights/` holds only old-account data (suspended account), so no report could be refreshed here. The pick follows the brief; hook pattern copied from the top reels' approach: the number in frame 0, voice at 0.00 s, question by 8 s.

## Script (177 spoken words, speech 49 s at OmniVoice speed 1.0 + designed pauses = 60 s)
| # | Beat | Line (spoken = caption, except "शे यर" respelling for the TTS) |
|---|---|---|
| g1 | HOOK | तीन बाल्टी पानी, और पूरे खेत पर कोहरा! |
| g2 | STAKES | पिछले साल अठारह दिसंबर, आगरा और कानपुर में दृश्यता शून्य मीटर। |
| g3 | STAKES (scale) | मौसम विभाग के लिए, पचास मीटर से कम मतलब बहुत घना कोहरा। |
| g4 | QUESTION | पर आम कोहरे में कितना पानी होता है? |
| g5 | HOW IT FORMS | कोहरा ज़मीन पर उतरा बादल है। सर्दी की साफ़, शांत रात में, ज़मीन गर्मी छोड़कर ठंडी होती है। |
| g6 | HOW IT FORMS | हवा ओस बिंदु तक ठंडी होती है, और भाप धूल और धुएँ के कणों पर बूँदें बनाती है। |
| g7 | CALC 1 | अब हिसाब। एक हेक्टेयर खेत, सौ गुणा सौ मीटर, कोहरा सौ मीटर ऊँचा मान लो। |
| g8 | CALC 2 | यानी दस लाख घन मीटर। हर घन मीटर में, एक ग्राम का बीसवाँ हिस्सा पानी। |
| g9 | THE NUMBER | कुल मिलाकर सिर्फ़ पचास लीटर, तीन बाल्टी से भी कम! |
| g10 | COMPARISON | ग्राम का बीसवाँ हिस्सा, लगभग एक बूँद। हर घन मीटर कोहरे में, बस एक बूँद पानी! |
| g11 | WHY IT STILL BLINDS | पर वो एक बूँद, एक करोड़ से ज़्यादा बारीक बूँदों में बँटी है। |
| g12 | PAYOFF | रोशनी इन बूँदों से टकराकर बिखरती है, इसलिए कोहरे में दूर का कुछ साफ़ नहीं दिखता। |
| g13 | SEND PROMPT (named) | उस दोस्त को भेजो, जो कोहरे में बाइक चलाता है। |
| g14 | CTA (Hindi → YouTube) | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। |
Loop echo: the end card ends on "3 बाल्टी पानी = पूरे खेत का कोहरा" and the clip cuts back to frame 0's headline "3 बाल्टी पानी".
Note: g12's "इसलिए कोहरे में दूर का कुछ साफ़ नहीं दिखता" is the explanatory claim "droplets scatter light". It is textbook optics, not quoted from a source I could open (tier C). It is explanatory only; no number depends on it.

## Visual plan (every scene a real photo + a bespoke drawn object; no AI video)
| Scene | Group | Photo (Wikimedia Commons, credited on screen) | Drawn object (pure function of t) |
|---|---|---|---|
| A | g1 | foggy mustard field with palm (Aryan paswan, CC BY-SA 3.0) | three buckets on a ledge, headline |
| B | g2 | Taj Mahal from Agra Fort in fog (Rounik Ghosh, CC BY-SA 4.0) | IMD card, visibility counts down 1000 → 0 m |
| C | g3 | Taj gardens in fog (Siddhant Vohra221, CC BY-SA 4.0) | IMD visibility ladder that fills |
| Dq | g4 | Delhi path in fog (AdyaUp, CC BY-SA 4.0) | drop outline with water sloshing and "?" |
| E | g5 | — (night diagram) | cloud descending to the ground, heat arrows, thermometer |
| F | g6 | — (diagram) | thermometer vs dew-point line; nucleus grows a droplet shell |
| H | g7 | foggy field (Saikumar45, CC BY-SA 4.0) | isometric hectare, 100 m cube of fog builds |
| I | g8 | Humayun's Tomb in fog (Sudipta Maulik, CC BY-SA 4.0) | 10,00,000 counter, 1 m³ cube, 1/20 g |
| J | g9 | foggy field (Aryan paswan) | 50 L counter filling three buckets |
| K | g10 | Delhi street (Rohit Agarwal, CC BY-SA 4.0) | cube + one drop falling in |
| L | g11 | Taj in fog | one drop → particle burst of droplets |
| M | g12 | Delhi path in fog | headlight beam, scattered rays, 0–50 m ruler |
| N | g13 | foggy field | send card |
| O | g14 | foggy field | end card: profile, nerdlogic.co, LIKE · SHARE · SUBSCRIBE |
**Families used (9):** real photographs (Commons), SVG data objects, Canvas2D particles, drifting fog layer (canvas) as the through-line, kinetic Devanagari type + counters, isometric diagram, cut-out brand end card, cloned voice, synth score + earshot-bank SFX. Photoreal parallax, Blender and mocap are not used: this reel's brief is image-based.

## Benchmark to beat
Previous reel in this series (`reel-govardhan-weight`, round 3) scored NOT SHIPPABLE: data scenes were small vectors in dead areas, near-static holds at 14–17 s and 53–60 s, voice-over-rest min 4.5 dB, no real hero imagery. This reel:
1. fills y 300–1200 with a hero object in every scene (no 3-second holds with only a label);
2. real fog photos behind every calculation scene, so the picture is always the thing the voice is about;
3. a persistent drifting fog layer that gets denser exactly when the story says so (the through-line);
4. every counter and drawing is a pure function of the same constants that compute the answer.

## Audio brief
One continuous score (cold A-minor drone, soft pulse, glassy plucks, lead only in voice gaps), voice-ducked; fog-air bed that thickens with the fog; earshot-bank SFX on every cut and every counted number (ticks while the counter runs, sub hit on the answer).
