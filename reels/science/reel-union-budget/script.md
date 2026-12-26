# Union Budget: "आपके हिस्से रोज़ ₹99?" (Shastra ya Science, nerdlogic.co, Hindi, 60 s)

Publish **31 Jan or 1 Feb 2027**. Budget 2027-28 is *expected* Mon 1 Feb 2027, 11 AM IST (Economic Times, Dec 2026; the official schedule was not out when this was staged). Arithmetic only: no investment advice, no political commentary, Centre only. Build only: nothing posted.

## The 6-step order (and where each step stands)
1. **Research:** facts ledger below. Done.
2. **Script:** `script.json`, 160 words, 9 breath groups. Done (g2 is the Budget-day placeholder line).
3. **Visual strategy:** "Bahi-Khata" identity and the 24-slot shot list below. Done.
4. **Build:** `site/index.html`, `site/timing.js` (provisional), `cover.html`, captions. Done, never seen rendered.
5. **Render:** voice, timing, page render, mix. **Handoff** (see `HANDOFF.md`).
6. **Validate:** gates, eyes-on frames, end-card check, independent scorecard. **Handoff.**

## Facts ledger (checked 13 Dec 2026)
| Claim on screen / in voice | Tier | Source |
|---|---|---|
| Last year's (FY2026-27) total expenditure, Budget Estimate: ₹53,47,315 crore ("53 लाख करोड़") | A | PRS Legislative Research, Union Budget 2026-27 Analysis (PDF read directly) |
| Interest payments FY27 BE: ₹14,03,972 crore = 26.3% of total expenditure ("हर ₹100 में ₹26") | A | PRS, same PDF (expenditure table). 39.7% of revenue receipts; not used on screen |
| Capital expenditure FY27 BE: ₹12,21,821 crore (22.85% → "₹23 of every ₹100") | A | PRS, same PDF |
| Population ~147.7 crore (shown and voiced as "लगभग 148 करोड़") | A (stated as an estimate) | UN World Population Prospects 2024, mid-2026: 1,476,625,576 |
| Budget 2027-28 expected 1 Feb 2027, 11 AM IST | B | Economic Times (Dec 2026). The page was blocked from this sandbox and a search only returned 2026-27 coverage, so I could not re-read it. Voice says only "कल / आज", never a date |

**Our arithmetic (illustrative, stated on screen as "सांकेतिक", "नकद नहीं", "UN अनुमान", "सिर्फ़ केंद्र"):**
- 53,47,315 crore ÷ 147.7 crore = ₹36,204 a year (shown ₹36,200, voiced "लगभग छत्तीस हज़ार") ÷ 365 = ₹99.19 a day (shown and voiced "लगभग ₹99").
- Interest ÷ same = ₹26.04 a day. Capex ÷ same = ₹22.66 a day (voiced "लगभग तेईस").
- The ₹100 strip: 26 ब्याज + 23 निर्माण + 51 बाक़ी सब = 100 (26.3 + 22.85 + 50.85, rounded).
- Never mixed with the Budget-at-a-Glance "rupee goes to" pie (20 paise interest), whose rupee includes the states' share of taxes.

Never voiced or shown: any FY2027-28 figure before the speech, any prediction, any party or minister, "good/bad budget" judgements, tax or investment tips.

## Changes from the brief's draft (for Sandesh's ear)
- **₹99, not "sau rupaye", in the voice.** The brief's headline said "lagbhag ₹100 roz". The screen shows the honest ₹99, so the voice says "लगभग निन्यानवे रुपये" too, and g9's question becomes "रोज़ के निन्यानवे रुपये, आपको लगता है उतना मिलता है?" (spoken = shown).
- **g1 says "पिछले साल के बजट में सरकार का ख़र्च"** instead of "Sarkar ek saal mein 53 lakh crore kharch karti hai", so the very first figure is already labelled last year's and as a Budget figure, not money already spent.
- **g4 "हर इंसान"** instead of "har aadmi".
- **g8 drops "school"** and says "सड़क, रेल जैसे निर्माण पर": capex is mostly roads, rail and defence assets; school buildings are mostly state spending. The school-children clip (slot 19) carries "सिर्फ़ केंद्र का ख़र्च", not a capex claim.
- **g2 has three variants** (`g2_variants` in `script.json`): `eve` (31 Jan, "कल"), `day` (1 Feb before 11 AM, "आज"), `post` (after the speech, with [FY28_TOTAL]). The staged voice line is `eve`.
- CTA follows the series: "लाइक, शेयर, सब्सक्राइब, नर्डलॉजिक डॉट को" (as in Quadrantids).

## Script (spoken = shown, 160 words, OmniVoice speed 1.0)
| g | slot (s) | voice (B) |
|---|---|---|
| g1 | 0.0 | पिछले साल के बजट में सरकार का ख़र्च, तिरपन लाख करोड़! आपके हिस्से रोज़ कितना? |
| g2 | 5.6 | **[BUDGET_DAY_LINE]** eve: कल नया बजट आएगा। उससे पहले, पिछले साल का हिसाब समझते हैं। |
| g3 | 9.8 | कुल ख़र्च, तिरपन लाख करोड़। भारत की आबादी, लगभग एक सौ अड़तालीस करोड़। दोनों को बाँटो। |
| g4 | 15.4 | हर इंसान के हिस्से, साल के लगभग छत्तीस हज़ार रुपये। यानी रोज़ के, लगभग निन्यानवे रुपये। |
| g5 | 21.4 | ध्यान दो, ये पैसे किसी को नकद नहीं मिलते। ये बस कुल ख़र्च को आबादी से बाँटने का हिसाब है। |
| g6 | 28.4 | अब असली ट्विस्ट। हर सौ रुपये के ख़र्च में, छब्बीस रुपये सिर्फ़ पुराने कर्ज़ का ब्याज है। |
| g7 | 34.3 | साल भर का ब्याज, चौदह लाख करोड़। ये नया काम नहीं, पुरानी उधारी की क़ीमत है। |
| g8 | 40.0 | सड़क, रेल जैसे निर्माण पर, रोज़ लगभग तेईस रुपये। और ये सिर्फ़ केंद्र का ख़र्च है, राज्यों का बजट अलग है। |
| g9 | 47.8 | रोज़ के निन्यानवे रुपये, आपको लगता है उतना मिलता है? कमेंट में बताओ। उसे भेजो, जो बजट की ख़बर देखता है। लाइक, शेयर, सब्सक्राइब, नर्डलॉजिक डॉट को। |

Captions (`cap`) are the same words with digits. At the estimated 2.9 words/s every group fits its window with 0.2–0.4 s to spare; the real voice decides.

## Visual identity: "Bahi-Khata" (new for this reel)
- **Palette:** bahi red #8E1B1B / #B8261F, haldi thread #E3A21A, ledger paper #F4EAD0, ink navy #1C2541, ledger green #2F6B4F.
- **Type:** Martel 800/900 for numbers and headings, Kalam 700 for the munim's handwriting, Noto Sans Devanagari 700 for captions (fonts and OFL licences in `site/fonts/`).
- **Components:** ruled ledger slips with a red double margin; rubber stamps that slam down; stitched red cloth tags; a perforated ₹100 strip that splits; a haldi stitch band across the top; warm lamp glow and paper grain.
- Shares nothing with Golmaal 5 (plum/magenta ticket stubs, Yatra One/Khand/Bungee) or Quadrantids (night ink/ember reticles, Rozha One).
- Persistent top-left label "AI वीडियो · सांकेतिक दृश्य".

## Shot list (24 × 2.5 s, footage under every slot, overlays on top)
Clip windows and flags: `qa/clip-gate.md`.
| # | time | clip @ offset | overlay (numbers animate, readable on mute) |
|---|---|---|---|
| 1 | 0.0 | shot01 @0.1 emblem | slip "पिछले साल का बजट · 2026-27"; counter rolls ₹0 → ₹53 लाख करोड़, landing on "तिरपन" |
| 2 | 2.5 | shot07 @0.3 crowd | slip "आपके हिस्से रोज़ कितना?"; spinning ₹?? stamp |
| 3 | 5.0 | shot22 @1.5 emblem | tag "नया बजट: कल" (mode switch); slip "पहले, पिछले साल का हिसाब" |
| 4 | 7.5 | shot02 @0.3 ledger | ledger header "पिछले साल का हिसाब · केंद्र सरकार · 2026-27 · बजट अनुमान", rules draw in |
| 5 | 10.0 | shot03 @0.3 calculator | counter ₹53,47,315 करोड़; stamp "यानी लगभग 53 लाख करोड़"; source PRS |
| 6 | 12.5 | shot05 @0.3 coins | "÷ 148 करोड़ लोग · UN अनुमान, 2026"; tag "दोनों को बाँटो" |
| 7 | 15.0 | shot07 @3.2 mirrored | the sum written out: ₹53 लाख करोड़ ÷ 148 करोड़ |
| 8 | 17.5 | shot03 @2.6 mirrored | = ₹36,200 / साल (counter); tag "÷ 365 दिन" |
| 9 | 20.0 | shot20 @1.5 chai | stamp "लगभग ₹99 रोज़"; slip "हर इंसान का औसत, पिछले साल" |
| 10 | 22.5 | shot09 @0.3 kirana, band blurred | ₹99 slip struck through in red; stamp "नकद नहीं" |
| 11 | 25.0 | shot02 @3.0 mirrored | "कुल ख़र्च ÷ आबादी · बस समझाने का हिसाब"; green stamp "सांकेतिक" |
| 12 | 27.5 | shot12 @0.0 RBI | tag "अब असली ट्विस्ट"; ₹100 strip appears whole |
| 13 | 30.0 | shot05 @3.0 mirrored | strip splits: ₹26 ब्याज slides out / ₹74 बाक़ी; "26.3% · PRS" |
| 14 | 32.5 | shot12 @0.2 mirrored | stamp "पुराने कर्ज़ का ब्याज" |
| 15 | 35.0 | shot20 @3.0 mirrored | counter ₹14,03,972 करोड़ · यानी लगभग 14 लाख करोड़ |
| 16 | 37.5 | shot22 @0.5 mirrored | "नया काम" struck out; stamp "पुरानी उधारी की क़ीमत" |
| 17 | 40.0 | shot14 @2.0 highway | tag "पूंजीगत ख़र्च"; slips सड़क / रेल / निर्माण |
| 18 | 42.5 | shot15 @3.2 train | green stamp "लगभग ₹23 रोज़"; full strip 26 ब्याज · 23 निर्माण · 51 बाक़ी सब |
| 19 | 45.0 | shot17 @0.0 children (cow trimmed) | tag "सिर्फ़ केंद्र का ख़र्च"; slip "राज्यों का बजट अलग"; footnote "ये हिसाब समझने के लिए है, निवेश सलाह नहीं" |
| 20 | 47.5 | shot09 @2.8 mirrored, band blurred | slip "रोज़ के ₹99, उतना मिलता है?"; "?" stamp |
| 21 | 50.0 | shot14 @0.3 mirrored | speech bubble "कमेंट में बताओ" |
| 22 | 52.5 | shot01 @0.2 (loop echo) | ₹99 stamp re-lands; tag "उसे भेजो > जो बजट की ख़बर देखता है" |
| 23 | 55.0 | shot17 @0.0 mirrored | लाइक · शेयर · सब्सक्राइब light up as spoken |
| 24 | 57.5 | shot02 blurred | end card: `site/nerdlogic-logo.jpg` in a stitched ring, nerdlogic.co, the three buttons |

## Budget-day switch
Top of `site/index.html`: `var BUDGET = { mode: 'eve', ... }`.
- `eve`: tag "नया बजट: कल". Voice g2 `eve`.
- `day`: tag "नया बजट: आज". Voice g2 `day`.
- `post`: tag "नया बजट: ₹[FY28_TOTAL] लाख करोड़", plus chips "नए बजट में: ₹[FY28_PER_DAY] रोज़" (slot 9) and "नए बजट में ब्याज: ख़र्च का [FY28_INTEREST_PCT]%" (slot 15). Any value left `null` renders as a red dashed **[PLACEHOLDER]** box. Fill from Budget at a Glance 2027-28 and derive the same way: total ÷ 147.7 crore ÷ 365; interest ÷ total expenditure (the expenditure-table basis, never the 20-paise pie).

## Build steps
1. `tools/prep_clips.sh` (24→30 fps, lanczos 1080×1920, VP9 for headless Chromium). Already run; `site/v/` is committed.
2. Voice: `python3 voice/build_voice.py 1.0` → `audio/voice.wav` + `audio/timeline.json`; `python3 voice/coverage_gate.py` (0.93–1.08); `python3 voice/pron_check.py`. Until then `tools/est_timeline.py` writes a provisional `audio/timeline.json`.
3. `python3 tools/make_timing.py` → `site/timing.js`.
4. `bun ../../../scripts/render.mjs site out/page.mp4`.
5. `python3 tools/finish.py out/page.mp4 reel.mp4` (score + SFX, ducking, -14 LUFS, 30 fps, 60.00 s, faststart).
6. `bun cover-build.mjs` → `cover.png`.
