# कितने में एक? — Vaikuntha Ekadashi token lottery (Tirupati) · Hindi voice-over, English-free on screen (Hindi + numerals)

Mode: **Shastra ya Science** — one scale question ("33 लाख लोग, ~1.59 लाख टोकन: कितने में एक?"), one verified calculation, stated assumptions, one concrete visual comparison (21 diyas, one lit), honest caveats kept.
Target: 60.00 s, 1080×1920, 30 fps. Publish 19 Dec 2026 (event: Sun 20 Dec 2026). Voice: OmniVoice clone of the liked opening take; no avatar.

## Benchmark to beat
Previous reel in this series of builds: `reel-kohra-kaise-banta-hai` (science, Hindi, cloned voice; reviewer scores H8 S8 M8 V7 Mx7 P8 R8; ~12 scene families; "wall-clock" through-line).
This reel does what Kohra did not:
1. **A counting object that is the answer itself** — 21 brass diyas in a row, one lit, that stay on screen through the whole reel and light up all at once only at the CTA ("1 in 21" is seen, not read).
2. **A live-count dot field**: 3,300 dots (1 dot = 1,000 applicants) with exactly 159 marigold ones (1 = 1,000 tokens) drawn by `t`, plus a 10×10 grid of 100 people (5 chosen / 95 not) — two scales of the same ratio.
3. **Real temple footage as the world** — 12 supplied clips with a shared grade and a diya-light band, cut on match moves (zoom/pan), instead of cards on a background.
4. A **calendar ledger** (20–29 Dec) where the lottery days and the no-token days are visibly different objects.
Reuses proven: voice pipeline (cloned take, coverage gate, pause injection), timeline DSL, change-cadence gate, earshot.

## Why this reel
`insights/report.md` for the new account is not available in this sandbox (no fetch possible, 429 history). Evidence used instead: (a) an event with a hard date (publish 19 Dec, event 20 Dec) and a number nobody has done the division for; (b) the account's own earlier numbers-first explainers (`reel-ai-reads-tokens`, `reel-kohra`) which used one verified calculation per reel. Treat as a hint, not a measured pick. Re-run `scripts/ig_insights.py report` 48 h after posting.

## Honesty frame (what the reel claims and does not claim)
- It claims **only** the ratio of registered names to free Special Entry Darshan (SED) tokens for **20–21 Dec** and that it averages ≈ 1 in 21 (≈ 4.8%).
- It says in the voice (g8) and on screen: "21 में 1 ≠ दर्शन" — people without a token can still queue for darshan (22–29 Dec Sarva Darshan); a registration is not a person (see caveat C2).
- It does **not** use the per-day token split (sources conflict) and does **not** claim early registration helped (a lottery gives no such edge).
- The Dwara is never shown; the gopuram clip is never labelled "Vaikunta Dwara". Gita Jayanti is not mentioned.
- All footage is AI-animated from stills or AI-generated; credit line on screen all the time (see `site/index.html` `CRED`).

## Fact ledger (tiers: A = TTD/official page read first-hand, B = ≥2 independent outlets, C = single outlet / not read first-hand)
This sandbox cannot open TTD or news pages (all hosts blocked; WebFetch DNS errors; the environment edit to allow them was declined). Every number below was confirmed only at **search-result level** from the outlets named. **Nothing is tier A.** The brief's own verification (supplied by the creator) is the second source. **Re-verify everything on 19 Dec — see `verify-on-19-dec.md`.**

| # | Fact (as used) | Where used | Tier | Sources seen |
|---|---|---|---|---|
| F1 | Vaikuntha Ekadashi = Sun 20 Dec 2026 (Parana Mon 21 Dec) | g2, B | B | Drik Panchang, Redbus calendars (and the brief) |
| F2 | Vaikunta Dwara darshan open 20–29 Dec (10 days) | g2, B, J | B | Hans India, Deccan Chronicle, brief |
| F3 | e-DIP lucky-dip registration 1–5 Dec; result 7 Dec 3 PM IST | g3, C | B | TTD release via Hans India / ttdseva.org / brief |
| F4 | 33,00,000+ registrations: 21.35 lakh app + 11.66 lakh website + 2,701 WhatsApp ≈ 33.04 lakh | g1, g4, D | B | Hans India, Hindutone (33,04,564), brief |
| F5 | ≈ 1,59,000 free SED tokens in total for 20–21 Dec | g1, g4, E | B | Hans India, ttdseva.org ("1,59,132 names"), brief |
| F6 | 33,00,000 ÷ 1,59,000 = 20.75 ≈ 21 → ~4.8% (=100/20.75 = 4.82%) | g5, g6, E, F | calc | ours; stated as an **average** |
| F7 | Tokens cover 20–21 Dec only; Rs 300 / VIP break darshan cancelled on those days | g3, g7, H | C | brief; one outlet |
| F8 | Sarva Darshan (no token) resumes 22–29 Dec | g7, g10, H, K | C | brief / travel blog; **not read from TTD** |
| F9 | TTD plan ≈ 8.34 lakh devotees over the 10 days (92% of darshan time for common devotees) | g9, J | C | Deccan Chronicle 18 Nov; shown on screen as "TTD की योजना (अनुमान)" |
| F10 | **CONFLICT** per-day tokens: 91,000 + 68,000 (Moneycontrol early report) vs 77,000 + 82,000 (ttdseva.org counts) | **not used** | — | only the sum 1.59 lakh used |

Spoken-number notes: hook says "डेढ़ लाख" (approx. of 1.59 lakh); g4 says the rounded "करीब एक लाख साठ हज़ार" (the TTS + Whisper could not reliably render/verify "उनसठ" vs "उनहत्तर"; the exact 1,59,000 stays on screen). 33 lakh = "तैंतीस लाख"; 95 = 100 − 4.8 rounded (95.2).

## Caveats kept in the reel
- C1 (g8): the 1-in-21 is only for the **free tokens of the first two days**, not darshan overall.
- C2 (on-screen note in D): "आवेदन ≠ अलग व्यक्ति" — registrations may include several family members or multiple sign-ups; the ratio is names per token, an upper-bound style estimate. (TTD's e-DIP lets one person register a group; ttdseva.org: "1,59,132 names in 63,791 registrations" shows a registration can cover several names.)
- C3 (g9/J): 8.34 lakh is TTD's **plan**, not a count.
- C4 (g10/K): dates must be checked on TTD's official site.

## Script (12 breath groups, ≈ 167 spoken words, ~2.7 w/s) — hook words at 0.00 s
| g | Hindi (spoken) | Picture (family) | Asset families |
|---|---|---|---|
| g1 | तैंतीस लाख नाम, सिर्फ़ डेढ़ लाख टोकन! | A: clip01 gopuram push-in; 33,00,000 vs 1,59,000 headline slips; 21 lamps | footage + kinetic type + SVG diyas |
| g2 | वैकुंठ एकादशी, बीस दिसंबर। तिरुमला में वैकुंठ द्वार दस दिन खुलता है, उनतीस तक। | B: clip02→03, 20–29 Dec calendar | footage + calendar object |
| g3 | पहले दो दिन के टोकन सिर्फ़ लॉटरी से, टी टी डी की ई-डिप। नाम एक से पाँच दिसंबर, नतीजा सात दिसंबर। | C: clip05 phone → three slips | footage + slips + icons |
| g4 | तैंतीस लाख लोग, टोकन करीब एक लाख साठ हज़ार। | D: odometer to 33,00,000, 3,300-dot field, channel slips | canvas dots + odometer + slips |
| g5 | भाग दो, तो करीब इक्कीस आता है। यानी इक्कीस में सिर्फ़ एक को टोकन। | E: clip09 lamps, 33,00,000 ÷ 1,59,000 = 20.75, stamp ≈ 21 में 1 | footage + division card + diya row |
| g6 | चांस? सिर्फ़ पौने पाँच प्रतिशत। सौ में लगभग पंचानवे को टोकन नहीं मिला। | F: 4.8% + 100-person grid (5/95) | dot grid + big number |
| g7 | ये टोकन सिर्फ़ बीस, इक्कीस दिसंबर के हैं। बाईस से उनतीस, सर्व दर्शन, बिना टोकन। | H: clip12→14, LOTTERY vs NO TOKEN calendar | footage + calendar |
| g8 | ध्यान रहे, ये हिसाब सिर्फ़ पहले दो दिन के मुफ़्त टोकन का है, दर्शन का नहीं। | I: clip15 + "21 में 1 ≠ दर्शन" caveat | footage + stamp |
| g9 | पूरे दस दिन में टी टी डी की योजना, आठ लाख चौंतीस हज़ार भक्तों के दर्शन की है। | J: clip17, odometer 8,34,000, 10 day bars | footage + bars |
| g10 | नाम नहीं आया? तो बाईस से उनतीस की कतार बची है। तारीख़ें टी टी डी की साइट पर जाँच लीजिए। | K: clip07 stairs, slip + check pill | footage + slip |
| g11 | आपने कभी तिरुपति का टोकन आज़माया? कमेंट में बताइए, और ये उसे भेजिए, जो जाना चाहता है। | L: clip20, question slip, comment/send chips | footage + chips |
| g12 | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | M: clip22 loop echo, profile ring, nerdlogic.co, LIKE·SHARE·SUBSCRIBE, all 21 diyas light | end card |

Asset families used: **9** — (1) supplied footage (AI-animated stills), (2) AI-generated stills-as-video, (3) Canvas2D dot-field/particle engine, (4) SVG diya row + bespoke slips/calendars/bars (data objects), (5) tabler icons, (6) kinetic type/odometers, (7) real-footage-style light band & embers (procedural), (8) logo/profile (nerdlogic mark), (9) synth score + CC0 SFX + cloned voice. No scene is "photo + panel + text" only: D is canvas-dots, F is a person-grid, H/B are calendars, E is a division card.

## Credits & licences (open flag)
Eight clips were animated from Wikimedia Commons photos (CC BY-SA / PD) and four are AI-generated stills. The exact Commons file names/authors were **not supplied** — the on-screen line says "मूल फ़ोटो: Wikimedia Commons (CC BY-SA / PD)". CC BY-SA requires per-author attribution and share-alike for derivatives: **creator must supply the file list** or accept the risk. See `caption.md` credits block and the scorecard.
