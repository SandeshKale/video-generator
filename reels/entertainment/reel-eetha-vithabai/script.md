# Eetha / Vithabai — "ईथा: किसकी कहानी?" (60 s, Hindi, Tamasha Handbill)

Build only, **not posted**. Branch `claude/reel-eetha-vithabai`. Publish target Tue 15 Dec 2026 (the director posts). Box-office line re-voiced 15 Dec with Sacnilk day-11 figures.

## Why this reel
Brief supplied by the creator (film released 4 Dec 2026, still in theatres, family dispute in the news). Entertainment-first, zero maths, scene change every 2–3 s, small on-screen text, both sides of the dispute, no verdict.

## Benchmark to beat
Previous reel in this repo: `reel-gukesh-shannon` ("Chess Clock", 7/7/7/7/8/8/8 — NOT SHIPPABLE). Its weaknesses: a static-feeling hook, no bridge between the news and the idea, voice pace above the target, double-dissolves. This reel:
1. **Visible attribution on every claim** (a haldi "फ़िल्म में दिखाया गया है" chip or a teal "कहा जाता है" chip, rani-pink = the family's side, indigo = the makers' side) — the sensitivity rule is a design element, not a footnote.
2. **New technique: film-strip wipe cuts.** A sprocketed ink bar sweeps across and reveals the next shot through a clip-path; the other cuts are hard cuts with a 4 % camera punch. No dissolves, no double exposure.
3. **A projector film-strip chapter ribbon** (the through-line) with 7 frames; the current chapter is lit.
4. **Pure-footage scenes:** every scene is full-bleed moving video (12 Grok clips, 20+ placements with varied offsets, flips and scales) under handbill components.
5. Voice: same cloned voice, speed 1.0, 11 breath-group takes, ~2.9 words/s average including pauses; no tempo change after generation.

## Facts ledger (tiers: A = court record or the makers' own statement via a major outlet; B = multiple outlets; C = single outlet / reported account)
| claim (as voiced / shown) | wording on screen | tier | source |
|---|---|---|---|
| Film *Eetha*, released 4 Dec 2026, Maddock Films, dir. Laxman Utekar | "फ़िल्म · 4 दिसंबर 2026" | A/B | Wikipedia "Eetha", NDTV Profit, News18 |
| Raj Kapoor offered her a film; she is said to have declined | chip "कहा जाता है" | C | Shantanu Ghule remark via Indian Express / ET |
| Declined because the troupe supported dozens of families | chip "फ़िल्म में दिखाया गया है"; "दर्जनों" (no exact number) | C | same |
| Lead role played by Shraddha Kapoor as the character Vithabai | cast chips say "फ़िल्म में"; cast chips sit over a studio-camera shot with no performer; every clip carries the "AI-ANIMATED · ILLUSTRATIVE" tag (no performer is captioned as the cast or the character) | A | cast listings, day-8 reports |
| "Tamasha Samradnyi" of Pandharpur | "कहा जाता है" | B | Indian Express, ET |
| Box office: India net total ₹91.50 cr after day 11 (Mon 14 Dec; day-11 net ₹5.25 cr; India gross ₹108.89 cr; worldwide ₹121.39 cr, not used on screen) | "भारत नेट कलेक्शन · 11 दिन · स्रोत: Sacnilk, 15 दिसंबर · दिन 11 = 14 दिसंबर"; 11 equal day-blocks, no invented daily values | B | Sacnilk, 15 Dec (director-supplied) |
| 1962 war: performed for soldiers on the frontier | chip "कहा जाता है"; "सांकेतिक रास्ता, माहौल की तस्वीर · असली नक्शा नहीं" (no map outline) | C | ET Now, NDTV Profit, Jagran Josh |
| Family says some things were shown wrongly | pink "परिवार का कहना है" | A (their public statement, via ET) | ET 12 Dec |
| Makers: film inspired by the book | indigo "निर्माताओं का कहना है" | A | ET / Indian Express 12 Dec |
| Court did not stop the release; final decision on the allegations pending (the Centre decides the complaint) | "रिलीज़ नहीं रुकी", "आरोपों पर अंतिम फ़ैसला बाक़ी" | A | Bombay High Court order via The Legal Alpha, India.com, ET |
| Not used: stage-childbirth story, Maatrubhumi (any angle or totals), any named actor beyond the lead, anyone not in the film | — | — | — |

## Script (11 breath groups; ≈178 words spoken, speed 1.0)
| id | time (real, from `audio/timeline.json`) | Hindi (as spoken and captioned) | picture (family) |
|---|---|---|---|
| g1 | 0.0–2.7 s | राज कपूर का ऑफ़र ठुकराया, ऐसा कहा जाता है। पर क्यों? | bright dancer close-up from frame 0 (face under the ticket) → blue-saree stage dancer; handbill headline "एक ‘ना’ के पीछे की वजह?" (no longer repeats the caption words), teal "कहा जाता है" chip, "क्यों?" stamp |
| g2 | 3.3–7.5 s | फ़िल्म ईथा में दिखाया गया है, तमाशा कलाकार की कहानी, जिसने सिनेमा छोड़कर, मंच चुना। | studio gate + vintage camera (AI still) → village stage; "ईथा" title card, सिनेमा→मंच chips |
| g3 | 8.2–12.7 s | फ़िल्म में श्रद्धा कपूर, विठाबाई बनी हैं, जिन्हें पंढरपुर की तमाशा सम्राज्ञी कहा जाता है। | studio-camera shot → Pandharpur street/temple (shot02 punch-cropped to gate + devotees, no lettering legible); cast chips sit over the camera, never over a performer |
| g4 | 13.3–15.4 s | फ़िल्म ग्यारह दिन में इक्यानवे करोड़ पार कर गई। **(re-voiced 15 Dec: seed 3 of 4, coverage 1.04, passed)** | yatra crowd; box-office ticket, counter lands on ₹91.50 at "करोड़", 11 day-blocks light one by one |
| g5 | 16.2–21.5 s | कहानियों में कहा जाता है, वो बचपन से घुमंतू मंडली संग, गाँव गाँव घूमीं। ढोलकी बजी, घुँघरू बजे, भीड़ रुक गई। | bullock cart → dholki → ghungroo feet → crowd; dotted route, word chips |
| g6 | 22.3–27.5 s | फ़िल्म में दिखाया गया है, उन्होंने बड़े ऑफ़र ठुकराए, क्योंकि दर्जनों परिवारों की रोज़ी, उसी मंच से चलती थी। | studio gate / village stage; stamp, 12-house row that lights up |
| g7 | 28.3–32.5 s | कहा जाता है, बासठ की जंग में, बर्फ़ीली सरहद पर, जवानों के लिए प्रस्तुति दी। | Himalaya mood (never a 1962 location) + snow particles; "1962" stamp, dotted route |
| g8 | 33.5–39.1 s | पर परिवार का कहना है, कुछ बातें ग़लत दिखाई गईं। निर्माता कहते हैं, फ़िल्म किताब की घटनाओं से प्रेरित है। | seated-women street shot (family side) → makers' side shot; two-sided ticket, no verdict |
| g9 | 40.1–45.4 s | कोर्ट ने रिलीज़ नहीं रोकी, पर आरोपों पर अंतिम फ़ैसला बाक़ी है। लोक कलाकार की कहानी, कौन कहेगा, और कैसे? | Pandharpur crowd + shot02 crop; court card with pulsing dots → ghungroo-skirt shot with question handbill, "?" |
| g10 | 46.5–52.0 s | अगर परिवार राज़ी न हो, तो क्या ऐसी फ़िल्म बननी चाहिए? कमेंट में बताओ। ये लोक संगीत वाले दोस्त को भेजो। | village stage → chai stall (two friends, phone); comment / send slips |
| g11 | 53.1–56.2 s | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | loop-echo dancers (dim) → end card: nerdlogic logo, nerdlogic.co, LIKE · SHARE · SUBSCRIBE pulsing |

**Words:** the draft was ~159; the build is ~178 (slightly over the ~165 budget) because each life claim needs its attribution phrase. Pace stays natural (never sped up).

## Asset families used (≥ 5–6) and mix audit
| scene | primary family | also |
|---|---|---|
| 1 hook | Grok AI-animated footage of openly licensed photo | handbill DOM + kinetic caption |
| 2 | AI-image-to-video (studio gate, village stage) | typographic title card, GSAP-style pops |
| 3 | footage (cast beat on the studio camera, no performer under the cast chips; then Pandharpur, tight reframe) | tabler icons, ticket chips |
| 4 | footage (yatra) | bespoke odometer + bar object |
| 5 | footage ×4 (cart, dholki, ghungroo, crowd) | bespoke dotted-route SVG |
| 6 | footage + stamp | 12-house row (tabler) |
| 7 | Himalaya footage + canvas snow particles | bespoke 1962 route SVG with moving dot |
| 8 | footage | two-sided perforated ticket (no verdict) |
| 9 | footage | court card, pulsing dots, giant "?" |
| 10 | footage (chai friends) | comment / send slips |
| 11 | footage (dim) + real-footage dust/grain overlays | end card: logo ring, buttons |
Families (≥ 7): (1) Grok image-to-video footage; (2) DOM handbill / ticket components; (3) kinetic type + word-highlight captions; (4) tabler icons; (5) real-footage overlays (dust webm) + procedural film grain, flicker, gate weave; (6) bespoke SVG/canvas objects (odometer, route, houses, snow); (7) synth score (tanpura drone, dholki, ghungroo, pentatonic pluck) + earshot SFX + cloned voice. No cartoon humans, no 3D (not needed for this story). No scene uses more than two footage clips from the same source back to back.

## Physics / realism notes
Footage is AI-animated; each clip was checked for ground contact (cart on the track, feet on boards with contact shadow, tripod on the ground), perspective and light direction by contact sheets. The Himalaya clip is mood only. Every scene shows the "AI-ANIMATED · ILLUSTRATIVE" tag.
