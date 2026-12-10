# RBI repo hike — "EMI kitna badhegi?" (nerdlogic.co · Shastra ya Science model · Hindi, ~60 s)

**Two-sentence story:** RBI raised the repo rate to 6.00%, so a ₹50 lakh home loan's EMI can go up by ₹1,595 a month — about ₹3.83 lakh over 20 years — but only if the bank passes it all on and the loan is floating. Savers get a smaller, slower gain.

## Why this reel (growth playbook)
Question-first hook with the number in the first 2 s; one verified calculation, assumptions on screen; scaled down to ₹10 lakh / ₹1 lakh so a village viewer can find their own loan; FD twist as the last beat, not the headline; one send prompt + one comment question that sets up the follow (next reel: FD).

## Style (Lemo record)
To be fixed at mockup: Lemo `data-physical` / `caption-news` family adapted to a bright, warm "rupee ledger" look with meaning-coded colour (red = loan costs up, green = FD gain, amber = rate). Final slug + palette recorded before the first MG build. Own palette/fonts (not any prior reel). Captions plain 40 px.

## Facts
See `research/sources.md` (every number traced, tier-marked; EMI figures recomputed).

## Script (script.json is the source; spoken = Devanagari TTS text with numbers spelled)
- **g1** — RBI ने रेपो रेट बढ़ाया — आपके लोन की EMI ₹1,595 महीना बढ़ सकती है। कैसे?
  - spoken: आर बी आई ने रेपो रेट बढ़ाया — आपके लोन की ई एम आई, पन्द्रह सौ पंचानवे रुपये महीना बढ़ सकती है। कैसे?
- **g2** — 4 दिसंबर को रेपो रेट 6% हो गया।
  - spoken: चार दिसंबर को रेपो रेट, छह प्रतिशत हो गया।
- **g3** — रेपो रेट वो ब्याज है, जिस पर बैंकों को पैसा मिलता है। बैंक को महँगा, तो आपको भी महँगा।
  - spoken: रेपो रेट वो ब्याज है, जिस पर बैंकों को पैसा मिलता है। बैंक को महँगा, तो आपको भी महँगा।
- **g4** — 50 लाख का होम लोन। ब्याज 8.5% से 9%। EMI ₹43,391 से ₹44,986। यानी ₹1,595 महीना ज़्यादा।
  - spoken: पचास लाख का होम लोन। ब्याज साढ़े आठ से नौ प्रतिशत। ई एम आई, तैंतालीस हज़ार तीन सौ इक्यानवे से, चौवालीस हज़ार नौ सौ छियासी। यानी पन्द्रह सौ पंचानवे रुपये महीना ज़्यादा।
- **g5** — साल में ₹19,000। बीस साल में, पौने चार लाख।
  - spoken: साल में उन्नीस हज़ार। बीस साल में, पौने चार लाख।
- **g6** — छोटा लोन? हर 10 लाख पर ₹319 महीना।
  - spoken: छोटा लोन? हर दस लाख पर, तीन सौ उन्नीस रुपये महीना।
- **g7** — ये तब, जब बैंक पूरा 0.5% बढ़ाए। फिक्स्ड लोन नहीं बदलता। फ्लोटिंग, रीसेट पर।
  - spoken: ये तब, जब बैंक पूरा आधा प्रतिशत बढ़ाए। फिक्स्ड लोन नहीं बदलता। फ्लोटिंग, रीसेट पर।
- **g8** — और FD? फ़ायदा होगा, पर देर से — बैंक FD का रेट धीरे बढ़ाते हैं।
  - spoken: और एफ डी? फ़ायदा होगा, पर देर से — बैंक एफ डी का रेट धीरे बढ़ाते हैं।
- **g9** — भेजिए उसे, जिसकी EMI चल रही है। आपका लोन फिक्स्ड है या फ्लोटिंग? कमेंट में बताइए — अगले रील में FD। लाइक, शेयर, सब्सक्राइब — nerdlogic.co।
  - spoken: भेजिए उसे, जिसकी ई एम आई चल रही है। आपका लोन फिक्स्ड है या फ्लोटिंग? कमेंट में बताइए — अगले रील में एफ डी। लाइक, शेयर, सब्सक्राइब — नर्ड लॉजिक डॉट सी ओ।

Count: **165 spoken words** (≈55 s at ~3.0 w/s, speed 1.0) — see "Pace risk" in the report.
Display uses Latin RBI / EMI / FD / ₹ and numerals; spoken text spells them. Open question for follows: "आपका लोन फिक्स्ड है या फ्लोटिंग? कमेंट में बताइए — अगले रील में FD का हिसाब।" Send prompt: "भेजिए उसे, जिसकी EMI चल रही है।" Loop echo: shot 22 re-stamps ₹1,595 on the loan paper (hook object).
Hindi CTA rule (repo standing rule, YouTube): spoken "लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट सी ओ" + end-card buttons (the brief did not list it; flagged for the creator).

## Shot list — 24 × 2.5 s (times are the plan; re-timed to the real breath groups after the voice exists, shot length stays 2.5 s)
CLIP = Grok Imagine 480p clip from a reference still, supplied by Muse (upscaled to 1080×1920 / 30 fps). MG = my HTML/GSAP motion graphics (numbers, charts, diagrams). CLIP+MG = clip with MG overlay. 12 stills needed from Muse; no legible text/logos/real bank names in any clip (numbers are always MG).
| # | time | type | voice | visual (motion) | reference still for Muse |
|---|---|---|---|---|---|
| 1 | 0.0–2.5 | CLIP+MG | g1 | Hook. Dim warm kitchen at night: father and mother at a table, loan paper + phone between them, anxious, slow handheld push-in. Big ₹1,595 slams on at 0.3 s with a rolling counter; headline 'RBI ने रेपो रेट बढ़ाया' top. | Middle-class Indian family at home at night discussing a loan paper — warm lamp, couple at a wooden table, phone and papers, shallow DOF, medium shot. |
| 2 | 2.5–5.0 | CLIP+MG | g1 | RBI headquarters, daytime wide, slow push-in with a few people/cars passing. Chip 'रेपो रेट ↑'. | RBI headquarters building, Mumbai, daytime wide shot (no logos needed, exterior only). |
| 3 | 5.0–7.5 | CLIP+MG | g1 | Close-up: a thumb scrolls a paper loan statement / EMI notice; focus racks onto the amount. Overlay 'कैसे?' wipes in. | Close-up of a hand holding a generic loan statement paper (no real bank name), desk, shallow DOF. |
| 4 | 7.5–10.0 | MG | g2 | Rate dial / digital meter ticks 5.50% → 6.00% with a click, '+0.50%' stamp; small timeline '7 अक्टूबर +0.25 · 4 दिसंबर +0.50'; date chip '4 दिसंबर 2026'. | — |
| 5 | 10.0–12.5 | CLIP | g3 | Bank branch counter: teller handing a customer a form, customer nods, ceiling fan turning. Slow lateral dolly. | Bank branch counter interior in India, daytime, teller + customer behind glass (generic, no logos). |
| 6 | 12.5–15.0 | MG | g3 | Flow diagram: RBI → बैंक → आप; coins travel the arrows; the pipe label 'रेपो रेट' gets thicker/redder on the second hop ('बैंक को महँगा → आपको महँगा'). | — |
| 7 | 15.0–17.5 | CLIP+MG | g3 | Rupee notes counted / flipped on a table, coins tumbling into a stack; price-tag overlay ticks up. | Close-up of Indian rupee notes and coins on a table, warm side light. |
| 8 | 17.5–20.0 | CLIP+MG | g4 | Apartment block in golden hour, slow tilt-up/push-in; chips '₹50 लाख होम लोन · 20 साल बाकी'. | Indian residential apartment building exterior, golden hour, wide low-angle. |
| 9 | 20.0–22.5 | CLIP+MG | g4 | Hands on a handheld calculator, thumb tapping keys (no legible digits in the clip — numbers added in motion graphics), rate chip '8.5% → 9%'. | Calculator close-up, a hand tapping keys on a desk with a loan paper, shallow DOF. |
| 10 | 22.5–25.0 | MG | g4 | EMI odometer rolls ₹43,391 → ₹44,986; rate chips 8.5% → 9.0%; footer 'पूरा 0.5% लागू मानकर · 4 दिसंबर 2026'. | — |
| 11 | 25.0–27.5 | MG | g4 | Two bars (43,391 vs 44,986), the gap grows and flashes '+₹1,595 / महीना'. | — |
| 12 | 27.5–30.0 | CLIP+MG | g4/g5 | Mother checks the phone calendar, lips tight, then looks up; stamp '+₹1,595 महीना'. | Indian woman at home looking at a phone, concerned, soft window light, medium close-up. |
| 13 | 30.0–32.5 | MG | g5 | Calendar pages flip 12 times, each dropping ₹1,595 coins → '≈ ₹19,000 / साल' (1,595 × 12). | — |
| 14 | 32.5–35.0 | MG | g5/g6 | 240 tiles stack into a tower → '≈ ₹3.83 लाख · 20 साल' (1,595 × 240). | — |
| 15 | 35.0–37.5 | CLIP+MG | g6 | Small-town man beside his tractor / at his shop, hands on hips, evening light; ladder chip '₹10 लाख → ≈ ₹319/महीना · ₹1 लाख → ≈ ₹32'. | Indian farmer beside a tractor in a field, golden light, medium shot. |
| 16 | 37.5–40.0 | MG | g7 | Assumption cards drop in: (a) बैंक पूरा 0.5% आगे बढ़ाए (switch ON); (b) अवधि 20 साल वही — कई बैंक EMI वही रख अवधि ~27 महीने बढ़ाते हैं (हमारी गणना, ≈₹11.82 लाख ज़्यादा ब्याज). | — |
| 17 | 40.0–42.5 | MG | g7 | Split: FIXED (flat line, padlock) vs FLOATING (line steps up at a 'RESET' date marker). | — |
| 18 | 42.5–45.0 | CLIP+MG | g8 | Older couple at a table with an FD passbook/paper, tea cups, warm light; chip 'FD'. | Elderly Indian couple at a table with a bank passbook and tea, warm home light, medium shot. |
| 19 | 45.0–47.5 | MG | g8 | Two lines: loan rate climbs fast, FD rate climbs in slow small steps; labels 'लोन: जल्दी' / 'FD: धीरे' (illustrative, no numbers). | — |
| 20 | 47.5–50.0 | CLIP+MG | g9 | Two friends at a chai stall, one shows the phone to the other; MG send-arrow flies out: 'भेजिए उसे जिसकी EMI चल रही है'. | Two Indian men at a roadside tea stall, one holding a phone toward the other, evening, medium shot. |
| 21 | 50.0–52.5 | MG | g9 | Comment card: two pulsing buttons 'फिक्स्ड?' / 'फ्लोटिंग?', comment bubbles popping; 'अगले रील में: FD का हिसाब'. | — |
| 22 | 52.5–55.0 | CLIP+MG | g9 | Loop echo: slow push onto the loan paper on the wooden table, ₹1,595 re-stamps on the page. | Loan document, pen and glasses on a wooden table, warm lamp, shallow DOF (different angle from shot 1/3). |
| 23 | 55.0–57.5 | MG | g9 | लाइक · शेयर · सब्सक्राइब icons animate in sequence; teaser 'अगला: FD का हिसाब'. | — |
| 24 | 57.5–60.0 | MG | end | End card: nerdlogic profile (circular, lime ring, ≥200 px), 'nerdlogic.co', LIKE · SHARE · SUBSCRIBE; pulse/typed handle so it keeps moving. | — |

## Voice plan
OmniVoice clone from the creator's liked opening take, speed 1.0, 9 breath groups g1–g9 (1–2 sentences, 5–9 s), no tempo change; pauses by `pause_rules` (, 0.26 · sentence 0.55 · ? 0.90 · reveal 0.95, ±12%) over room tone matched to the take's noise floor; Whisper coverage 0.93–1.08 per take (rephrase + re-roll, never split); pronunciation listen on repo/EMI/₹1,595/₹43,391/₹44,986/floating/fixed. Status: **not started** — OmniVoice is not installed in this session and no reference take was supplied (see report).

---
## Build record (10 Dec 2026)

### Style (Lemo-Opuscar record)
- **Slug:** `caption-news` (runner-up `data-physical`, with `bauhaus-shapes` for the end-card geometry). Read `assets/lemo-styles/styles/caption-news/STYLE.md` in full.
- **Why it fits:** a money-news explainer whose whole job is "one number, shown, sourced, dated". Footage ground + slammed headline with one keyword block + rolling numbers with source tags + ledger-card data panels + hard cuts is exactly that grammar.
- **Invariants kept:** (1) real-footage-style ground on CLIP shots with a headline slam whose key word sits on a colour block; (2) every figure carries its source/date tag and rolls on its spoken word; (3) hard cuts on the beat (a slab wipe is the only transition).
- **Adapted:** 9:16 layout with the caption band at y 1330–1480 (plain 54 px Hindi, no background); own palette (ledger-green ground, amber = RBI/key number, red = what you pay extra, green = saver/FD, cream = paper, brand lime only on the end card); fonts Khand 700 (new, vendored) + Hind 600 (new, vendored) + JetBrains Mono; component language = clip-corner ledger cards with hard offset shadow, flag-shaped chips, a scrolling rate ticker.
- **Not copied:** no demo layouts or text.

### Benchmark to beat (previous finance/number reel: `reel-ipl-swap-purse`, `reel-ai-reads-tokens`)
What this reel does that they did not: (1) a hook where the real answer (₹1,595) is on screen and rolling at frame 0; (2) **every figure is dated and sourced on screen**, with the two assumptions printed as cards; (3) a **honest zoom-in** (bar chart with a labelled broken axis) instead of a misleading tiny gap; (4) **a live rate ticker (REPO / SDF / MSF / Bank Rate)** and a repo chip that flips 5.50% → 6.00% on the spoken word and stays as the through-line.

### Asset families used (8; ≥5 required)
1. AI video clips (Grok Imagine, 12 shots, graded/upscaled 480p → 1080p) — shots 1,2,3,5,7,8,9,12,15,18,20,22.
2. Canvas data objects built per claim: rate gauge (4), flow pipes (6), odometer (1,10), bars + zoom (11), calendar (13), 240-tile tower (14), ladder (15), switch cards (16), fixed/floating lines (17), slow-vs-fast lines (19), comment buttons (21).
3. Kinetic type: headline slam with keyword block, stamps with shake, rolling numbers.
4. Icons drawn in code (bank, house, ₹ coin, heart, send arrow, bell, lock).
5. Brand mark (nerdlogic profile) + end card.
6. Ticker/marquee texture (rate strip).
7. Audio: code-made score (4 sections), event SFX on picture moments, designed voice.
8. Captions (plain Hindi, word highlight).
Scene mix: no two neighbouring shots use the same primary family (clip ↔ data object alternate; the only same-type neighbours are 16→17 (cards→lines) and 13→14 (calendar→tiles), both different objects).

### Clip gate decisions
Muse flags handled: shot 7 uses its later window (4.2 s+, coins stacking, notes blurred; the first 2 s show a legible ₹2000 note with garbled text); shot 22 uses 0.0–2.5 s (paper text tiny); shot 15's tractor badge is covered by the ladder card for the whole shot; shot 9's edge numerals are blurred (box blur at x 0–170, y 1400–1630); shot 3's empty statement boxes are intended (numbers come from overlays). Clips are labelled "AI VIDEO · ILLUSTRATIVE" on screen.

### Audio brief (per section)
tense (0–7.5): kick every beat, riser; main (7.5–32.5): groove + marimba arps; calm (32.5–47.6): no drums, pad + marimba; build (47.6–57.5): drums return, riser into the end card; end (57.5–60): bright resolve chord + pings. SFX on moments: hook slam 0.05, EMI chip 3.05, "कैसे?" 6.4, gauge click 9.30 / swing 9.62 / stamp 9.80, flow nodes 13.0–13.4, pipe turns red 14.45, odometer ticks 21.3–23.3, bars 24.4, stamp 26.55, calendar 28.85–29.9, tiles 30.55–31.8, switch 38.4, send whoosh 48.4, stamp 55.05, like/share/subscribe pings on their words, end-card hit 57.55. No Openverse file was needed (all SFX are code-made, so there is nothing to credit).

### Worker pool
No cloud worker sessions were used or created for this reel (voice ran in this session; render is ~3.5 min).
