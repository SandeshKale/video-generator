# reel-geminids — "एक घंटे में 150 टूटते तारे?" (Shastra ya Science model, 60.00 s, Hindi cloned voice, nerdlogic.co)

**Two-sentence story:** Every December the Earth runs through the dust that asteroid 3200 Phaethon left behind, so up to ~150 grains an hour burn up as "shooting stars". Under a truly dark sky that is one every 24 seconds; city light hides ~9 in 10 of them, so the village roof is the best seat in India.

**One scale question, one calculation:** 3,600 s ÷ 150 = 24 s per meteor (2–3 a minute). Assumptions stated on screen: ZHR = ideal dark sky with the radiant overhead (IMO); city ≈ 15/h is our estimate from IMO's population index r = 2.6 and a limiting magnitude of 4 vs 6.5. Full ledger: `research/sources.md`; Moon and radiant times computed in `research/sky_check.py`.

Publish window: 12–13 Dec 2026. The voice says "इसी हफ़्ते" (not "आज रात") and gives both peak nights: **13 और 14 दिसंबर की रातें, आधी रात के बाद** — see the ledger for why both (the brief asked for 14–15 only; IMO's high-activity window is 14 Dec 02:30–23:30 IST).

## Style
- **Slug:** `caption-news` (Lemo-Opuscar), adapted to 9:16. Runner-up: `visual-investigation`.
- **Why:** a sound-off, share-first "go and look tonight" piece built on real photographs, one number per beat with its source tag.
- **Invariants kept:** (1) the hook number is on frame 0 (150); (2) every figure has a source tag in the same shot (असली फ़ोटो / आरेख / हमारी गणना / हमारा अनुमान); (3) one keyword per headline on a solid block.
- **Adapted:** no channel bug; captions are small plain subtitles (54/48 px, brief) under the picture, the big type is the headline above; 9:16 full-bleed photos (NASA public domain) with Ken Burns pushes; ledger card for the calculation.
- **Palette (own):** night ink `#070A18`, ice `#EAF3FF`, Geminid gold `#FFC23D` (the point), sodium orange `#FF8A3D` (city light, losses), dark-sky violet `#9C8CFF`, teal `#5FE0D0` (Earth, dark-sky places). Mukta 800 (Devanagari) + Inter 800 numbers.

## Script (Devanagari exactly as voiced; captions identical except the brand)
| g | line | picture | source tag |
|---|---|---|---|
| g1 | एक घंटे में, डेढ़ सौ टूटते तारे! इसी हफ़्ते, आपके आसमान में। | real meteor photo, gold ring on the streak, 150 at frame 0; punch into a second real streak | असली फ़ोटो · NASA/Bill Ingalls |
| g2 | इसे जेमिनिड उल्का बौछार कहते हैं। पर ये तारे नहीं हैं। | radiant diagram (streaks from Castor/Pollux); real streak + ✕ तारा chip | आरेख / असली फ़ोटो |
| g3 | ये फ़ेथॉन नाम के एक क्षुद्रग्रह की धूल है। हर दिसंबर, धरती इस धूल में से गुज़रती है। | Arecibo radar sheet of 3200 Phaethon; to-scale orbit (a 1.271 AU, e 0.890) with dust, Earth moving into the crossing | असली रडार चित्र; पैमाने पर आरेख |
| g4 | रेत जितने कण, पैंतीस किलोमीटर प्रति सेकंड से हवा में घुसते हैं, और जल उठते हैं। | grain (magnified inset) enters the air and glows, 35 rolls; real streak | आरेख · रफ़्तार IMO |
| g5 | अब हिसाब। एक घंटा, यानी छत्तीस सौ सेकंड। डेढ़ सौ से भाग दीजिए। | ledger card: 1 घंटा = 3,600 सेकंड, ÷ 150 | — |
| g6 | हर चौबीस सेकंड में, एक टूटता तारा! यानी एक मिनट में, दो से तीन। | 60-s dial sweeps (time-lapse 1 min = 4 s, labelled), flashes at 0/24/48 s | तेज़ किया · औसत |
| g7 | लेकिन ये गिनती, पूरे अँधेरे आसमान की है। शहर की रोशनी में, शायद पंद्रह ही दिखें। | real dark-sky photo; Delhi from the ISS with bars 150 vs ~15 | हमारा अनुमान |
| g8 | और यहीं गाँव जीत जाता है। गाँव का आसमान, शहर से कहीं ज़्यादा अँधेरा है। | NASA Black Marble India: lights = cities, dark = villages | असली उपग्रह चित्र |
| g9 | लद्दाख का हानले, भारत का पहला डार्क स्काई रिज़र्व है। स्पीति, कच्छ, जैसलमेर भी, या आपके गाँव की छत। | pins appear on their words; Kutch from the ISS; real dark sky | असली फ़ोटो |
| g10 | कब देखें? तेरह और चौदह दिसंबर की रातें, आधी रात के बाद। तब तक चाँद डूब चुका होगा। | 18:00→06:00 timeline, radiant altitude curve, after-midnight window, the crescent Moon setting | हमारी गणना |
| g11 | बीस मिनट अँधेरे में रुकिए, और बस ऊपर देखिए। | real dark sky tilting up, 20-minute ring | असली फ़ोटो |
| g12 | जिस दोस्त के साथ तारे गिनने हैं, उसे ये भेजिए। लाइक, शेयर, सब्सक्राइब, नर्डलॉजिक डॉट सी ओ। | end card: profile, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, loop echo "हर 24 सेकंड में एक" | — |

Named send prompt: "जिस दोस्त के साथ तारे गिनने हैं" (the rooftop friend). Loop echo: the end card's "हर 24 सेकंड में एक" plus the opening 150 frame. Hindi reel → YouTube rule: like/share/subscribe in voice and on the card.

## Asset families (7)
NASA real photographs (meteor photos, ISS Delhi/Kutch, Arecibo radar), NASA Black Marble satellite map, to-scale orbit diagram (computed), procedural data objects (dial, bars, timeline with computed radiant curve and moonset), kinetic Devanagari type + rolling numbers, earshot SFX bank, synth score + cloned voice.

## Audio brief
Score: soft marimba/pad in A minor at 84 BPM with a quiet bass pulse, ducked under the voice. SFX (earshot bank): sub drop + shimmer on frame 0; crisp whoosh into every cut; glass tap on each headline slam; celesta ping at each 24-s mark on the dial; pop on each rolling number; short impact on the ✕ तारा chip; air riser into the calculation; soft bloom on the CTA; sub drop on the last word. Openverse not used: the API was rate-limited (429) from this sandbox.

## Image sourcing note
Wikimedia Commons and Openverse returned HTTP 429, and ESO/NOIRLab/Flickr/Pexels were unreachable from this sandbox, so every photo is NASA public domain via images-api.nasa.gov. The meteor photos are **Perseids (Aug 2021 / Aug 2025)**, not Geminids, and are labelled with that date; no Geminid photo was reachable. No meteor is drawn onto a photograph; drawn streaks appear only on diagram cards labelled "आरेख".
