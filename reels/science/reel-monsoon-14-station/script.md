# Reel: मानसून "आया", ये कौन तय करता है? (14 stations rule), Shastra ya Science

**Slot claimed:** May 2027 slate, **Slot 8**, rank 3 (28/30), publish **Sat 29 May 2027** (floats; see "Publish rule"). Source: Drive "may-2027-reel-slate-2026-12-22.md" (locked by the creator 22 Dec 2026). The other May climate slot is Slot 6 (Nautapa, rank 8, 25/30, 25 May); this one is the highest-value unclaimed climate slot. No remote branch named for May existed on 24 Dec 2026 (checked `git branch -r`). **Branch:** `claude/reel-monsoon-14-station` (from main 3f29feac). **Status: PROXY CUT (draft), not shippable**: all pictures are ink graphics standing in for clips that are owed (see `clip-prompts.md`).

**Two-sentence line:** Rain in Kerala does not mean the monsoon has arrived, because the weather department declares onset only when 14 named stations pass a rain count (plus wind and cloud checks). That rule is why the date swings by two weeks between years, and why 2026's forecast missed by nine days.

## Why this reel (evidence)
- Slate rank 3, 28/30 (data-rich, rule-based, evergreen, a village-level stake: "when will my rain come").
- Creator Instagram data (`insights/`): explainers built on one named rule with real numbers outperform news-style reels; monsoon/rain topics have not been done as a rule explainer (petrichor reel is about smell, a different angle).
- El Niño context (my own earlier research for the winter reel): 2026 was an El Niño year and the season finished at 87% of normal; NOAA CPC (10 Dec 2026) expects the event to weaken through spring 2027. The reel uses 2026 only as a *past* example and never forecasts 2027.

## Style record (Lemo-Opuscar, required before mockup)
- **Slug:** `flow-field` (Flow-field Wind Lines), runner-up `dataviz`. Read `assets/lemo-styles/styles/flow-field/STYLE.md` in full.
- **Why it fits:** monsoon is a flow (westerly winds meeting a coast) measured against thresholds (2.5 mm, 60%, 200 W/m²); the style prints an invisible field as ink streamlines on warm paper and colours it by magnitude.
- **Three invariants kept:** warm paper `#ECE0C4` + blue-black ink `#262C38` with one ink→vermilion ramp (vermilion only for the verdict); every line is a streamline of a field function `field(x,y)` (never hand-placed) with comet strokes running along it; printed labels with leaders, readings in mono.
- **Adapted:** the style forbids photographs; this reel keeps that for the proxy cut (all graphics) and plans real rain footage windows for the final cut (owed clips) as inset plates, which is a deliberate departure. Wind field is analytic (labelled "सांकेतिक", not model output). Fonts: Tiro Devanagari Hindi (headings), Mukta 800 (numerals), IBM Plex Mono (readings), Newsreader italic (English), all vendored.
- **Our rules win:** own palette (paper/ink/vermilion, not any earlier reel's), plain 40 px captions with no background, safe zones, honesty labels.

## Benchmark to beat (previous reels' visual ceiling)
Union Budget (ledger slips over AI footage, variable cuts on word onsets, 3 chart interludes) and Perihelion. This reel does what neither did: **a field made visible** (analytic streamlines that bend at a coast), a **seven-year forecast-vs-actual dot plot built row by row**, and **a physical unit object** (2.5 mm = two and a half 1-litre bottles on a 1 m² tray). New technique: streamline engine with comet strokes as a pure function of t.

## Story (But/Therefore beat sheet, open-loop ledger)
| # | Beat | Connector | Open loop |
|---|---|---|---|
| g1 | Rain falls in Kerala, yet "monsoon arrived" is not declared; the government counts 14 places | **But** it should have arrived | Which 14? what count? |
| g2 | Rule: 60% of 14 (at least 9) get 2.5 mm two days running | **Therefore** a number decides, not the sky | what is 2.5 mm? |
| g3 | 2.5 mm = 2.5 litres on a 1 m x 1 m patch | **So** it is a real amount of water | are there other tests? |
| g4 | Two more checks: westerly wind, dense cloud on satellite | **Therefore** date is a judgement of three things | so how much does the date vary? |
| g5 | Normal 1 June; 2025: 24 May, 2023: 8 June (15 days apart) | **But** the forecast is hard too | how good is the forecast? |
| g6 | 2026: forecast 26 May ±4, actual 4 June (9 days late) | **And** that year... | what kind of year? |
| g7 | The year was El Niño; season at 87% of normal | **But** Kerala is not your village | when does it reach me? |
| g8 | Kerala onset is not your field; north India takes weeks | **So** your own first rain is the real date | ask the viewer |
| g9 | CTA + loop: "when did your first rain fall?" | loop to hook: rain ≠ monsoon | |
Mini-payoff at ~25 s (the 15-day swing), second at ~36 s (the 9-day miss), loop = the closing question echoes the hook (rain vs "arrived").

## Script (162 spoken words, final voice timings in `site/timing.js`; "पिछले साल" = 2026 because the clone mangled the spoken year; the year is on screen, `script.json` is the source of truth)
| time (target) | line (Hindi, as shown) | picture | families |
|---|---|---|---|
| 0.0-5.5 | केरल में बारिश हो जाए, तब भी मानसून आया नहीं माना जाता। सरकार 14 जगह की बारिश गिनती है। | frame 0: printed coast map, ink rain, headline; 14 pins light on "14" | map + streamlines, kinetic type |
| 5.5-12 | नियम सीधा है। 14 में से 60 प्रतिशत जगह, यानी कम से कम 9 जगह, लगातार 2 दिन 2.5 मिलीमीटर बारिश। | pins turn blue one by one to 9/14; "60%" ring; two calendar cells; "हमारा हिसाब: 8.4 → 9" tag | data object, calendar |
| 12-18 | 2.5 मिलीमीटर मतलब क्या? 1 मीटर बाई 1 मीटर ज़मीन पर, 2.5 लीटर पानी। | 1 m² tray in perspective; 2 full + 1 half 1-litre bottles pour in | physical unit object |
| 18-24 | बारिश के साथ दो जाँच और होती हैं। हवा पश्चिम से बहे, और सैटेलाइट में घने बादल दिखें। | westerly streamlines strengthen toward the coast; cloud-cell grid darkens | flow field |
| 24-31 | इसीलिए तारीख़ हर साल बदलती है। सामान्य तारीख़ 1 जून है। पर 2025 में मानसून 24 मई को आया, और 2023 में 8 जून को। | date axis, normal marker, two dots, "15 दिन" bracket | dot plot |
| 33-39 | पिछले साल अनुमान 26 मई का था, 4 दिन आगे पीछे। पर मानसून आया 4 जून को। | 7-year forecast vs actual rows build; 2026 band and the 9-day gap in vermilion | dot plot |
| 39-44 | अल नीनो वाला साल था, और पूरे मौसम में बारिश औसत की 87 प्रतिशत रही। | gauge: 87 of 100 | gauge |
| 43-50 | और केरल में आया, मतलब आपके गाँव में आया नहीं। उत्तर भारत तक पहुँचने में हफ़्ते लग जाते हैं। | onset front line travelling north from Kerala, week ticks | map + front |
| 50-58 | आपके यहाँ पहली बारिश कब गिरी थी? कमेंट में बताओ। लाइक, शेयर, सब्सक्राइब, nerdlogic.co | comment bubble, then end card (nerdlogic logo) at 57.5 s | type, end card |
Asset families in the proxy: map/streamline engine, data objects (pins, tray+bottles, dot plot, gauge), kinetic type, audio (cloned voice, score, SFX) = 4 of the 5-6 required; **the real/AI footage families (rain footage, Blender plates) are the owed clips**. This is stated, not hidden.

## Honesty / uncertainty (read before publishing)
- **Nothing here forecasts 2027.** The reel states the rule and past dates. NOAA CPC (10 Dec 2026, read first-hand): El Niño Advisory, strong-to-very-strong El Niño likely through Jan-Mar 2027 (>81%), weakening through the Northern Hemisphere spring. What ENSO will be in June 2027, and what IMD will forecast, is unknown in December; both are publish-day checks.
- "At least 9 stations" is **our rounding** of IMD's 60% of 14 (= 8.4); shown as "हमारा हिसाब".
- 2.5 mm = 2.5 litres per m² is a textbook equivalence (1 mm of rain = 1 litre per square metre).
- 15 days (24 May to 8 June) and 9 days (26 May to 4 June) are our arithmetic.
- "Weeks" for the climb north is qualitative: IMD's normal-date map for other states was not opened this round; no state dates are voiced.
- The wind lines and coast outline are **schematic**; station positions are approximate (labelled).

## Publish-day checklist (29 May 2027, IST)
1. IMD's 2027 Kerala onset forecast (due mid-May): if out, add a Slot-8 insert line and a chip; if onset has already been declared, change the hook to the past tense and swap g9. Move the publish date to 2 days before the forecast onset (24-25 May if IMD forecasts 26 May or earlier; then swap with Nautapa).
2. Re-read IMD's current onset criteria page (the 2020 release and the website differ on a wind-speed clause; this reel voices neither number).
3. NOAA CPC May 2027 ENSO update and IMD's season outlook: only if you add an El Niño/La Niña line; otherwise leave g7 as a past-year statement.
4. Confirm the 2026 onset date (4 June) and the 87% figure against IMD's final season report (press summaries were used).
5. Re-run `voice/coverage_gate.py` for any re-voiced group; keep speed 1.0.
