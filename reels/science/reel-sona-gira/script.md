# Sona gira — "₹2,800 एक दिन में: आपके सोने में कितना घटा?" (60.00 s, Hindi cloned voice, nerdlogic.co)

**Two-sentence story:** Delhi gold fell ₹2,800 per 10 g in one day (4 Dec 2026), so every family that keeps its savings in gold asks "how much did *mine* lose?". One division answers it: ₹280 per gram, the same 2.2 % for a gram or a kilo, and it is a loss only on paper until you sell.

Model: "Shastra ya Science" money explainer — one scale question, one verified calculation with its assumptions on screen. Facts and tiers: `research/sources.md`.

## Style record
- **Lemo style:** `caption-news` (real photos as the ground, huge captions slammed a chunk at a time, a source tag under every figure). Runner-up: `bauhaus-shapes` (quantities as shapes to scale) — borrowed only for the 2.2 % pie and the gram-vs-kilo bars.
- **Invariants kept:** reads with the sound off; every number carries its date and source; one idea per shot.
- **Adapted:** our own "Sarafa ledger" identity — lacquer-red bahi-khata cloth ground with a drifting weave, gold `#f2c14e`, cream ruled ledger paper with a red margin rule, ink `#24140f`, loss orange-red `#ff5b3a`, RBI teal `#3fc1a8`; Yatra One (display + numbers) + Noto Sans Devanagari 700 / Inter (captions) — a palette and type pair not used by any previous reel. Rubber-stamp chips ("काग़ज़ पर") instead of pills.
- **Brief overrides:** image-based (no Grok clips), Ken Burns on real Commons photos, a shot change every 2–3 s, captions 54 px (48 px for long lines).

## Benchmark to beat (vs `reel-hanuman-chalisa-sun-distance` final pass)
That reel's blockers were a static end card, hard cuts, empty plate areas and AI-clip realism. This one: no AI imagery at all (real photographs + drawn data objects, drawn items labelled), every shot moves (Ken Burns + a data object entering on its word), designed 0.22 s crossfades with a faint flash, an end card with a pulsing ring and word-synced pills, and a loop echo shot that mirrors frame 0.

## Script (Devanagari spoken text in `script.json` field `B`; on-screen captions field `cap`)
| # | Spoken | Picture (object built for the claim) |
|---|---|---|
| g1 | एक ही दिन में, सोना दो हजार आठ सौ रुपये सस्ता हो गया! | gold bars photo; −₹2,800 already on frame 0; date tag; then a price line crashing |
| g2 | चार दिसंबर को दिल्ली में, दस ग्राम सोना, एक लाख अट्ठाईस हज़ार तीन सौ से, एक लाख पच्चीस हज़ार पाँच सौ पर आ गया। | ledger rate board rolls 1,28,300 → 1,25,500 on the word; source tag; two to-scale columns with the 2,800 gap glowing |
| g3 | गाँव में, सोना ही बचत खाता है। तो आपके सोने में, कितना घटा? | village house + "बचत खाता" stamp "सोना"; mangalsutra + question |
| g4 | दस ग्राम पर दो हज़ार आठ सौ, यानी एक ग्राम पर, दो सौ अस्सी रुपये। | 10 g bar photo = a stack of drawn notes (5×500 + 3×100); ledger division → ₹280 / g |
| g5 | एक तोला, लगभग ग्यारह दशमलव छह छह ग्राम। उस पर, करीब तीन हज़ार दो सौ पैंसठ रुपये। | goldsmith photo + swinging tarazu; ledger 280 × 11.66 ≈ 3,265; chip "1 तोला ≈ ₹1,46,333 (4 Dec rate)" |
| g6 | घर में पचास ग्राम गहने हों, तो कागज़ पर, चौदह हज़ार कम। | bangles + "मान लीजिए" assumption chip; ledger 280 × 50 = 14,000; stamp "काग़ज़ पर"; footnote: 22 K jewellery loses a bit less |
| g7 | पर गिरावट सबके लिए बराबर थी: करीब दो दशमलव दो परसेंट, चाहे ग्राम हो, या किलो। | −2.2 % with a pie that settles to the true 2.2 % slice; 1 g bar vs 1 kg bar, same red band (drawn 3× taller, labelled) |
| g8 | गिरा क्यों? मुनाफ़ा वसूली, मज़बूत डॉलर, और कमज़ोर माँग। | three reason cards 1/2/3 on three photos (coins, dollar bill, a bazaar), "PTI: बाज़ार के जानकारों के मुताबिक" |
| g9 | उसी दिन, रिज़र्व बैंक ने रेपो रेट, छह परसेंट कर दिया। | RBI building; repo meter 5.50 → 6.00 %; "एक ही दिन की दो ख़बरें · यहाँ वजह नहीं जोड़ी गई" |
| g10 | याद रखिए, बेचा नहीं, तो नुकसान सिर्फ़ कागज़ पर है। भाव रोज़ बदलता है। | ledger "बेचा नहीं = घाटा सिर्फ़ काग़ज़ पर" + stamp; tear-off calendar 4→7 Dec, only 4 Dec carries a price |
| g11 | ये हिसाब, मम्मी या दादी को भेजिए, जिनके पास गहने हैं। | thali photo + share sheet, मम्मी / दादी rows light on their words |
| g12 | लाइक, शेयर और सब्सक्राइब करें, नर्डलॉजिक डॉट सी ओ। | end card: profile ring, nerdlogic.co, LIKE · SHARE · SUBSCRIBE pop on their words |
| g13 | क्योंकि अगली बार भी, सवाल यही होगा: एक दिन में, कितना गिरा? | loop echo: frame-0 composition returns ("एक दिन में / कितना गिरा?") |

173 spoken words (target ~170–175 at OmniVoice speed 1.0).

## Assumptions stated on screen
- Prices: PTI / All India Sarafa Association, Delhi, 99.9 %, 10 g, incl. taxes, **4 Dec 2026** (never called "आज का भाव").
- 1 tola = 11.66 g (11.6638 g rounded). 50 g of jewellery is an example ("मान लीजिए"); the per-gram figure uses the 99.9 % rate, so 22 K jewellery loses a little less (noted).
- RBI hike shown as same-day news only, not as the cause.

## Audio brief
- Bed: santoor-like plucks over a low drone (a sarafa-bazaar morning, not the marimba of the last reel), a soft bass pulse; a hole before "₹280"; ring-out over the end card.
- SFX (earshot bank renders): coin clink on the note stack and "₹280"; stamp thud on "सोना"/"काग़ज़ पर"/second stamp; whoosh into the crash line; tick on each reason card; soft click on the calendar flips; a tap on every shot change.


## Revision 11 Dec 2026 (replaces earlier visual/asset plan where they differ)
- **No photographs.** The Wikimedia route was dropped (rate-limited / robot-policy refusals). The picture is a three.js 3D animation (`site/bg3d.js`): gold bars, bangles, coins, balance, dust; one authored camera move per voice group; DOM cards, charts and captions on top. Every 3D shot is a pure function of t. Persistent tag: "3D illustration · सांकेतिक".
- **Spoken text now:** g5 "एक तोला, यानी लगभग साढ़े ग्यारह ग्राम। उस पर, तीन हजार दो सौ से ऊपर का फर्क।" (exact 11.66 g / ₹3,265 on screen); g6 "अगर घर में पचास ग्राम गहने हों, तो कागज पर, चौदह हजार कम; बाईस कैरेट में, करीब बारह हजार आठ सौ।" (the 22-carat qualifier is spoken and on screen); g7 ends at "करीब दो दशमलव दो परसेंट"; g10 ends at "...सिर्फ कागज पर है।"; g12 "लाइक, शेअर और सब्सक्राइब करें, नर्डलॉजिक डॉट सी ओ।" (heard terms 100).
- Dated explainer: hook frame carries '4 Dec 2026'; prices are NOT updated.
