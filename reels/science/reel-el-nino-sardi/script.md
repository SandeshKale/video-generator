# El Niño sardi — "एल नीनो वाली सर्दी" (Shastra ya Science series, 60 s, Hindi VO, nerdlogic.co)

Folder: `reels/science/reel-el-nino-sardi/`. One scale question (how big is the warm patch of Pacific?), one verified calculation (its area on a sphere vs India), one felt-temperature conversion (what "5–8 °C below normal" did to a Delhi January day), one honest twist (El Niño winters bring warm nights and fewer cold waves, yet 2023-24 still froze the plains under fog).

## Honesty frame
- **Everything is a forecast or a past observation, attributed by name** (NOAA CPC, IMD). Nothing says "El Niño guarantees" anything: IMD's own outlook says the effect is regional, and CPC writes "impacts ... higher, though not guaranteed".
- The ONI record is worded as CPC's own table: **"नोआ के रिकॉर्ड में, उन्नीस सौ पचास से अब तक का सबसे ऊँचा"**. Caveats in the ledger: CPC now uses the relative index (RONI) for official monitoring, and ONI values can still be revised for up to two months.
- **Assumptions are stated:** the box area uses a spherical Earth (R = 6,371 km); the Delhi conversion applies IMD's plains-wide "5–8 °C below normal" to Delhi's normal January maximum.

## Fact ledger (all read first-hand on 6 Dec 2026 unless marked)
| # | Claim (as said / shown) | Tier | Source |
|---|---|---|---|
| F1 | El Niño Advisory; "strong-to-very strong El Niño likely through Jan–Mar 2027 (>79 %)"; Niño-3.4 +2.5 °C, Niño-3 +3.6 °C, Niño-1+2 +4.4 °C; SST anomalies exceeded 4.0 °C; ~60 % chance of a historic event (3-month RONI ≥ +2.5 °C) | A | NOAA CPC ENSO Diagnostic Discussion, 12 Nov 2026 — cpc.ncep.noaa.gov/products/analysis_monitoring/enso_advisory/ensodisc.txt |
| F2 | ONI (ERSSTv6) for Sep–Oct–Nov 2026 = **+2.7 °C**; previous highest in the 1950–present table: 2.6 (2015), 2.5 (2016), 2.4 (1997) | A | CPC ONI table v6 — cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/ (read and scanned for max) |
| F3 | El Niño definition: ONI = 3-month running mean of SST anomaly in Niño-3.4 (5°N–5°S, 120°–170°W); threshold +0.5 °C for ≥ 5 consecutive overlapping seasons | A | same ONI page |
| F4 | Niño-3.4 box area ≈ **61.7 lakh km² ≈ 1.88 × India** (said: "करीब बासठ लाख वर्ग किलोमीटर, लगभग दो भारत") | CALC | our calculation (below) |
| F5 | India's area 3,287,263 km² | B | Wikipedia "India" (government figure) |
| F6 | IMD winter outlook (Dec 2026–Feb 2027): above-normal **minimum** temperatures over most of the country; below-normal cold-wave duration over large parts of NW India; maximum temperatures normal-to-below over many parts of the Indo-Gangetic plains; "very strong El Niño conditions prevail" | A | IMD/MoES press release, 30 Nov 2026 — internal.imd.gov.in/press_release/20261130_pr_5536.pdf |
| F7 | December 2026: "negative anomalies of around **2 to 3 days**" of cold wave over parts of Rajasthan, Punjab, Haryana, Delhi, Uttar Pradesh | A | same release, §5 |
| F8 | Winter 2023-24 (an El Niño winter): maximum temperatures "below normal by **5–8 °C** over plains of North India since 29 December"; zero visibility "from Amritsar to Dibrugarh" on 14 Jan; usually **5–7 WDs** affect NW India Dec–Jan, "this winter no such WD"; Western Himalaya December precipitation ≈ −80 %; IMD links the lack of active WDs partly to El Niño; "During El-Nino years the Cold Wave days over North India happen to be less than normal" | A | IMD press release, 18 Jan 2024 — internal.imd.gov.in/press_release/20240118_pr_2760.pdf |
| F9 | 2023-24 was an El Niño (ONI ≥ +0.5 from AMJ 2023, peak 2.0 in NDJ) | A | CPC ONI table v6 |
| F10 | Delhi normal January maximum **19.2 °C** (1991–2020) | B | IMD climatological table for New Delhi (Ayanagar), via Wikipedia "Climate of Delhi" weather box |
Not used on screen (checked but left out to keep the count): South Peninsula December LPA 43.0 mm, forecast < 69 % (F6 release, §6). Ratnam et al. 2016 (Sci. Rep. 6:37657) could not be read (publisher login redirect blocked), so none of its numbers are used.

## Calculations (checked in Python)
- **Box area on a sphere:** A = R² · Δλ · (sin φ₂ − sin φ₁) = 6371² × (50° in radians = 0.8727) × (2 × sin 5° = 0.1743) = **6,174,312 km² ≈ 61.7 lakh km²** → said "करीब बासठ लाख". Flat check: 1,113 km × 5,566 km = 6.20 M km² (agrees within 0.4 %).
- **Versus India:** 6,174,312 / 3,287,263 = **1.88** → "लगभग दो भारत".
- **Felt temperature:** 19.2 − 8 = 11.2 °C; 19.2 − 5 = 14.2 °C → "ग्यारह से चौदह" (assumption: Delhi had the plains-wide anomaly; shown as "अनुमान").

## Script (169 spoken words, below the brief's 170–175: two lines were trimmed so the cloned voice, with its designed pauses, ends at 59.5 s of the 60.00 s runtime)
Text lives in `script.json` (B = spoken = caption). One breath group per row, one take each.
| # | Beat | Line |
|---|---|---|
| g1 | HOOK (the number, frame 0) | प्रशांत महासागर का एक टुकड़ा, दो दशमलव सात डिग्री गरम! असर, आपकी सर्दी पर। |
| g2 | STAKES (name + record) | इसे एल नीनो कहते हैं। नोआ के रिकॉर्ड में, उन्नीस सौ पचास से अब तक का सबसे ऊँचा। |
| g3 | SCALE QUESTION | पर कितना बड़ा? |
| g4 | THE NUMBER (calc) | भूमध्य रेखा के दोनों तरफ़ पाँच डिग्री, पचास डिग्री चौड़ा। करीब बासठ लाख वर्ग किलोमीटर, लगभग दो भारत! |
| g5 | EFFECT (IMD) | मौसम विभाग कहता है, इस सर्दी रातें सामान्य से गरम रहेंगी। |
| g6 | EFFECT (IMD, Dec) | दिसंबर में दिल्ली, पंजाब, हरियाणा, यूपी, राजस्थान में, शीतलहर के दो से तीन दिन कम। |
| g7 | COMPARISON (2023-24) | पर रज़ाई मत समेटो। पिछले एल नीनो, दो हज़ार तेईस में, उत्तर भारत के दिन, पाँच से आठ डिग्री ठंडे रहे। |
| g8 | FEEL IT | दिल्ली का उन्नीस डिग्री वाला जनवरी का दिन, ग्यारह से चौदह पर। अमृतसर से डिब्रूगढ़ तक, शून्य दृश्यता वाला कोहरा। |
| g9 | WHY | कारण? पश्चिमी विक्षोभ नहीं आए। आम तौर पर पाँच से सात, उस बार एक भी सक्रिय नहीं। |
| g10 | PAYOFF | गरम रातें, कम शीतलहर, पर कोहरे में काँपते दिन भी। |
| g11 | NAMED SEND | उस दोस्त को भेजो, जो कहता है, इस बार सर्दी नहीं पड़ेगी। |
| g12 | CTA (Hindi → YouTube rule) | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। |
Loop echo: the end card sits on the same November 2026 SST map as frame 0, with "+2.7°" pulsing, so the replay's first line reads as the answer.

## Visual identity — "Ocean Heat / Winter Fog"
- **Meaning-coded colour:** ember orange `#ff7a2f` = Pacific heat and warm nights; fog ice-blue `#9fd4ff` = cold days and fog; off-white `#eef3f7` text; deep ocean navy `#06121d` ground; IMD/forecast green `#7be0a6` only on forecast chips.
- **Type:** Teko 700 (Devanagari + Latin) for numbers and headlines, Noto Sans Devanagari 700 for captions (54 px; 48 px for long lines), Martian Mono for coordinate readouts.
- **Signature through-line:** a thin **latitude/longitude graticule** that every image sits under; the Niño-3.4 box drawn on the real map at frame 0 becomes the measuring frame in g4 and returns on the end card.

## Visual plan (image-based, no AI clips; scene change every 2–3 s)
| t (approx) | Lines | Image (real, open licence) | Overlay / diagram |
|---|---|---|---|
| 0–5 | g1 | CPC Nov 2026 relative SST anomaly map (NOAA, public domain), Ken Burns into the warm tongue | Niño-3.4 box drawn to the map's own grid; "+2.7°C" odometer |
| 5–10 | g2 | same map → 1997 TOPEX globe crop (NASA/JPL, PD, logos cropped) | ONI bar ladder 1997 2.4 · 2015 2.6 · 2026 2.7 drawn to scale |
| 10–17 | g3–g4 | equatorial Pacific from space (NASA STS-54, PD) → map | box dimensions 10° × 50°; India silhouette ×1.88 laid over the box at the same map scale |
| 17–25 | g5–g6 | North India night lights + Himalayas from the ISS (NASA, PD); Commons winter scenes | IMD chips "रातें: सामान्य से गरम", state chips with "−2 से −3 दिन" |
| 25–37 | g7–g8 | Commons/Openverse photos of dense fog on North Indian roads/cities | thermometer 19.2 → 11–14 °C, "−5 से −8°C"; Amritsar→Dibrugarh line on India outline |
| 37–45 | g9 | Himalaya snow (NASA ISS) | WD counter "5–7 → 0 सक्रिय", −80 % precipitation bar |
| 45–53 | g10–g11 | split: warm city night / fog day | two-column verdict: गरम रातें · कम शीतलहर | काँपते दिन |
| 53–60 | g12 | SST map returns (loop) | LIKE · SHARE · SUBSCRIBE + nerdlogic.co end card ≥ 2.5 s |

## Audio brief (earshot + Openverse)
- One continuous low bed (soft pad + slow pulse), ducked under voice; a wind/fog ambience under g7–g9.
- SFX: rising tone on "+2.7" (g1), map-tick on the ONI ladder (g2), whoosh + click as the India silhouette lands (g4), soft chime on IMD chips (g5–g6), low thud on "रज़ाई मत समेटो" (g7), wind gust for the fog (g8), counter ticks for WDs (g9), whoosh into the end card.

## Benchmark to beat
`reel-govardhan-weight` (same series) scored NOT SHIPPABLE: Hook 7, Motion 6, Visual 6 (small data vectors in dead space, static holds, no carry-over moves). This reel must: (1) open on the real map with the box and number at frame 0; (2) make every data object fill y 300–1200; (3) keep the camera moving through every hold, with carry-over Ken Burns across cuts; (4) secondary labels ≥ 26 px.

## Asset-family audit (final build)
Families used (≥5 required): (1) NOAA CPC real SST-anomaly map with a registered box/measuring overlay; (2) NASA/JPL TOPEX globe + NASA STS Pacific photo; (3) NASA ISS night/Himalaya photography with Ken Burns; (4) NASA MISR satellite data panel; (5) bespoke SVG/DOM data objects (ONI bar ladder, area tiles, dimension lines, state bars, cold-wave day cards, thermometer, Delhi bars, WD cloud counter, visibility bar, precipitation bar); (6) kinetic type + word-highlighted captions; (7) chat-card + end card with profile photo; (8) cloned voice + synthesized score + earshot-made SFX. 8 families; no scene is photo + panel + text only (every scene carries a different primary object).

## Deviations from the brief (stated honestly)
- **Fog photographs:** Wikimedia Commons and Openverse throttled this sandbox (HTTP 429, Retry-After 600 s, then a 7.6 h Openverse block), so no Indian fog street/city photographs could be fetched. The 2023-24 shots use NASA/NOAA public-domain imagery and are labelled "सांकेतिक" (illustrative: right region, different date). The NASA MISR panel shows 2016 smoke/aerosol, not fog, and is credited with its date.
- **Word count:** 169 vs 170–175.
- **Openverse audio bed:** unavailable (throttled); score is synthesized, SFX are earshot-made.
- **Voice and final mix were not auditioned by ear here** (no audio playback in this sandbox); gates are numeric + Whisper (coverage 12/12 in-range, large-v3 pronunciation proxy) plus the earshot report in `qa/scorecard.md`.
