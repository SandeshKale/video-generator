# reel-gukesh-shannon — "ताज गया" (Gukesh dethroned × the Shannon number)

Channel: nerdlogic.co · Hindi voice-over, Hindi on-screen text · 60.00 s, 1080×1920, 30 fps · publish target 16 Dec 2026.
Look: **"Endgame Slate"** — ink `#0A0B0D`, bone `#EEE9DD`, games = coral `#FF4D5E`, atoms = ice-cyan `#5EE0FF`, caveat = gold `#FFC247`; lime `#A6FF00` is reserved for the call to action. Baloo 2 800 (Devanagari headlines), Noto Sans Devanagari 700 (captions), Instrument Serif italic (big numerals), JetBrains Mono (notation, zeros). Components: bone "scoresheet slips" with checker-notch corners, a scrolling notation ticker, a four-node calculation rail.

## Benchmark to beat
Previous vertical reel in this series, `reel-govardhan-weight` (nine fresh review rounds, never shippable: Hook 7, Motion 7, Text 7). Its ceiling was museum paintings with a slow push, so "frame 0 shows no visible subject" and "the holds move only by rain and a push". What this reel does that it did not:
1. **Real motion footage in every scene** (12 supplied clips, all moving) instead of animated stills; one clip per beat, hard-checked by a pixel-diff gate.
2. **The "zero wall"** — a signature technique: the 1 + 120 zeros of 10¹²⁰ fill an 11×11 grid on the spoken word, then the first 81 cells turn cyan (10⁸⁰ atoms) and the 40 left over pulse coral. The ratio between the two numbers is a picture, not a sentence.
3. **A calculation rail** (30 → ≈1,000 → 10¹²⁰ → 10⁸⁰) that stays on screen from the Shannon scene on, so the arithmetic is one visible chain.
4. Frame 0 is fully composed (headline, two counting log-bars) and the voice starts at 0.00 s.

## Facts ledger (verified 11 Dec 2026)
Tiers: A = two or more independent sources, B = one source, C = not said on screen.

| # | Claim in the reel | Tier | Source / note |
|---|---|---|---|
| 1 | Sindarov beat Gukesh 7.5–5.5 over 13 games; match in Geneva (Cologny, Fondation Martin Bodmer), Nov–Dec 2026 | A | Wikipedia "World Chess Championship 2026", Chess.com, Outlook (game 13 drawn). Brief says 69 moves in game 13: not used on screen |
| 2 | Sindarov is the new world champion (19th undisputed) | A | Wikipedia, Chess.com |
| 3 | Gukesh won the title in Dec 2024 (beat Ding Liren) | A | brief + Wikipedia — **not stated in the voice-over**, only in the caption |
| 4 | Shannon, 1950, estimated chess game count | A | Shannon, "Programming a Computer for Playing Chess", Philosophical Magazine, March 1950 (Wikipedia "Shannon number") |
| 5 | ≈30 legal moves per position | B | MathWorld / Shannon's estimate; Wikipedia gives ≈10³ per move pair |
| 6 | 30 × 30 = 900 ≈ 1,000 per move pair; ≈40 move pairs per game; 1,000⁴⁰ = 10¹²⁰ | A | Wikipedia "Shannon number" (lower bound on game-tree complexity) |
| 7 | Observable-universe atoms ≈ 10⁸⁰ | A | standard estimate (order of magnitude) |
| 8 | 10¹²⁰ / 10⁸⁰ = 10⁴⁰ games per atom, = 10⁴⁰ universes' worth of rice grains | derived | arithmetic, checked |
| 9 | "Three sensible moves per ply, 80 plies ⇒ 3⁸⁰ ≈ 1.5×10³⁸" | derived, **illustrative assumption**, labelled on screen | the brief's "10⁴⁰" was wrong; computed 3⁸⁰ = 1.48×10³⁸ → "10³⁸" |
| 10 | Chess is not solved by computers | A | Wikipedia "Solving chess" |

Corrections made to the brief while verifying: Gukesh is 20 (born 29 May 2006), not 19; he held the title about two years (Dec 2024 → Dec 2026), not one; "30×30" is 900 so the reel says "करीब हज़ार" (about a thousand); one rice grain per atom does not make "a mountain" so the reel says "10⁴⁰ universes' worth of rice"; the "second-youngest champion" claim is **not** supported by Wikipedia and is omitted. Match end date differs between sources (10 vs 12 Dec) so no exact date is shown.

## Script (≈174 words, 9 breath groups, speed 1.0, never sped up)
| g | Hindi (spoken = shown) | Picture | Asset families |
|---|---|---|---|
| g1 | शतरंज के एक खेल के तरीके, ब्रह्मांड के परमाणुओं से ज़्यादा! सच या कहानी? | black king footage (shot 01), headline + two counting log-bars from frame 0, "सच या कहानी?" stamp | footage, data object, kinetic type |
| g2 | जिनेवा में सिंदारोव ने गुकेश से ताज छीन लिया। पर इससे बड़ा, एक सवाल है। | Sindarov clip → Gukesh clip (framed so the shirt text is off screen) → gold trophy clip; score slip 7.5–5.5, name slips, giant "?" | footage ×3, slips, numerals |
| g3 | उन्नीस सौ पचास में क्लॉड शैनन ने शतरंज गिनना शुरू किया। हर चाल पर, करीब तीस तरीके। | board + clock clip, name slip, fan of 30 lines counting to ≈30, rail node 30 | footage, SVG data object |
| g4 | सफ़ेद और काली चाल, तीस गुणा तीस, यानी करीब हज़ार। एक खेल में, ऐसी करीब चालीस जोड़ी। | king clip, 30×30 dot matrix (900 ≈ 1,000), 40-tick bar | footage, canvas data object |
| g5 | हज़ार को चालीस बार गुणा करो, तो एक के आगे एक सौ बीस शून्य। इतने संभव खेल। | **zero wall** fills on the spoken zeros; 10¹²⁰ slip | footage, signature object |
| g6 | और ब्रह्मांड के परमाणु? बस एक के आगे अस्सी शून्य। यानी हर परमाणु पर, एक के आगे चालीस शून्य खेल। | Milky Way clip under the wall; 81 cells go cyan, 40 coral cells pulse | footage, signature object |
| g7 | हर परमाणु को चावल का दाना मानें, तो खेल गिनने के लिए, एक के आगे चालीस शून्य ब्रह्मांड चाहिए। | rice-pour clip, "1 परमाणु = 1 दाना", "10⁸⁰ दाने = 1 ब्रह्मांड", counting × 10⁴⁰ | footage, numerals |
| g8 | ये संभव खेल हैं, खेले गए नहीं। बस तीन समझदार चालें मानें, तब भी एक के आगे अड़तीस शून्य। कंप्यूटर शतरंज आज तक सॉल्व नहीं कर पाया। | laptop clip with the "illustrative" 3⁸⁰ ≈ 10³⁸ slip, then board clip + "शतरंज अब तक सॉल्व नहीं" | footage, slips |
| g9 | कंप्यूटर कभी शतरंज सॉल्व कर पाएगा? कमेंट में बताओ। ये उस दोस्त को भेजो, जो शतरंज खेलता है। लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | question slip + chai-stall clip as a framed card; end card: nerdlogic profile ring, nerdlogic.co, LIKE · SHARE · SUBSCRIBE | footage, brand |

Eyebrows are content-specific (`10¹²⁰ बनाम 10⁸⁰`, `जिनेवा · विश्व चैंपियनशिप 2026`, `1950 · पहली गिनती`, `चाल की जोड़ी · 30 × 30`, `चावल का पैमाना`, `संभव ≠ खेले गए`, `अनसुलझा सवाल`).

## Asset-family audit — families used: 9 (≥ 6)
1. Real-photo-derived AI-animated video clips (Grok image-to-video from CC-licensed photos): shots 01, 02, 03, 07, 09, 22
2. Photoreal AI-generated image-to-video: shots 12 (rice), 14 (laptop), 15 (trophy), 20 (chai stall)
3. Canvas2D data objects (30×30 dot matrix, ambient checker background, film grain)
4. DOM/SVG data objects (zero wall, fan of 30 lines, log-bars with counting exponents, 40-tick bar, calculation rail)
5. Kinetic type + word-highlight captions
6. Scoresheet "slip" components with checker-notch corners
7. Notation ticker + scan band (ambient motion layers)
8. Brand end card (nerdlogic profile, Like/Share/Subscribe)
9. Synth score + earshot-bank SFX + cloned Hindi voice
Scenes never repeat a primary family back to back with the same footage: king clip is used three times (hook, g4, g5 flipped) with three different tints and overlays, and the board+clock clip twice (g3, g8 second half, flipped).

## Honesty and credits
- All people and object clips are **AI-animated** (image-to-video); the page prints "AI-ANIMATED · ILLUSTRATIVE" in the top-right for the whole reel. They are not live match footage; the caption says so.
- Source photos (from the brief): Flickr CC-BY (shots 01, 07, 09), Wikimedia CC-BY-SA (Sindarov, Gukesh). **Author names and URLs were not in the hand-over**; they must be added to the caption before posting (listed under "Open items" in `caption.md`). Shot 05 (licence unknown) and shot 17 (2019 low-res photo with shirt text) are not used.
- No sponsor text, shirt text, logos or legible numbers appear from the footage: shot 03 is zoomed and the bottom 22 % of every frame is covered by the ink scrim; shot 20 is cropped to its crisp picture area and shown as a framed card.
- The score (7.5–5.5) and "Sindarov, new world champion" are stated as fact (result known 10 Dec).
