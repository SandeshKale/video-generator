# GTA 6 vs Avengers: "एक दिन > पूरी ज़िंदगी" (60 s, Shastra ya Science scale question)

Fresh build on branch `claude/reel-gta6-vs-avengers-fresh`, made from the creator's `research-and-script.md` (in this folder) and the six Grok clips in `clips/` (01 and 04 are the v2 re-rolls). This replaces the earlier draft on the other branch. That draft reworded the script, and its scorecard said do not ship.

Build order, as the creator fixed it: (1) script, (2) visual strategy, (3) character consistency, (4) ultra realism, (5) physics, (6) deep QA.

## 1. Script (final, 6 Dec 2026; numbers unchanged)
The source of truth is `voice/script.json`: `text` is what appears on screen and in captions, and `tts` is a phonetic respelling sent only to the TTS. **165 words** (the creator's draft was 173).

| # | Beat | Line (on screen) |
|---|---|---|
| L1 | hook | एक गेम ने एक दिन में तीन अरब उनासी करोड़ डॉलर कमा लिए! |
| L2 | stakes | GTA 6 — उन्नीस नवंबर को लॉन्च हुआ। |
| L3 | stakes | लॉन्च से पहले ही तीन करोड़ पच्चीस लाख कॉपियाँ बिक गईं। |
| L4 | stakes | इसीलिए ये सबसे बड़ा लॉन्च बना। |
| L5 | a | पहले दिन की कमाई — तीन अरब उनासी करोड़ डॉलर। |
| L6 | a | ये Take-Two का अपना हिसाब है। |
| L7 | a | एक दिन में इतना पैसा — ना फिल्म ने कमाया, ना खेल ने। |
| L8 | b | अब Avengers Endgame को देखो — दुनिया की सबसे ज़्यादा कमाने वाली फिल्म। |
| L9 | b | पूरी ज़िंदगी में लगभग दो अरब चौरानवे करोड़ डॉलर कमाए। |
| L10 | b | GTA 6 ने एक दिन में उससे पचासी करोड़ डॉलर ज़्यादा कमाए। |
| L11 | b | GTA 6 ने Endgame के पहले वीकेंड — एक अरब इक्कीस करोड़ — से भी तीन गुना ज़्यादा कमाया। |
| L12 | c | मतलब — एक गेम ने एक दिन में, Hollywood की सबसे बड़ी फिल्म को पीछे छोड़ दिया। |
| L13 | c | आज गेम, फिल्म से बड़ा है। |
| L14 | payoff | एक सच — ये तीन अरब उनासी करोड़ कंपनी का अपना अनुमान है। |
| L15 | payoff | ये उस दोस्त को भेजो जो कहता है गेम सिर्फ़ टाइम-पास है। |
| L16 | payoff | अगला रिकॉर्ड कौन तोड़ेगा? |

**Wording changes from the creator's draft** (numbers and facts unchanged):
- **L3:** says "कॉपियाँ", not "लोगों ने खरीद लिया". Take-Two's 32.5 M is copies, not people.
- **L11:** now has a subject ("GTA 6 ने … से भी तीन गुना ज़्यादा कमाया"); the creator approved this.
- **Shortened:** L2, L3, L4, L6, L7, L9, L10 and L14 each lose 1–2 words, so the read can run at speed 1.0 with real pauses.
- **Kept as written, by creator decision:**
  - **L8 and L13.** L8's "highest-grossing film" is verified: Endgame retook the top spot with the Oct 2026 re-release ($2.925B vs Avatar's $2.923B, Deadline 4 Oct and THR), and "लगभग" covers the thin margin.
  - L13 stays as is.

**Honesty** (all on screen): the $3.79B is Take-Two's own estimate, both voiced (L6, L14) and shown. The independent Sensor Tower estimate (~$2.36B) appears on screen, not voiced. "Retail sales, not profit" also appears on screen. The Endgame figure includes the Oct 2026 Encore re-release. The clips carry an "AI वीडियो · प्रतीकात्मक दृश्य" tag.

**Not voiced, on purpose:** the YouTube CTA "like, share, subscribe" is not spoken, because the creator gave a fixed script ending on the question. The end card shows LIKE · SHARE · SUBSCRIBE next to the nerdlogic.co logo instead.

## 2. Visual strategy (scale-zoom explainer over real-looking clips)
- **One clip per beat**, joined by 0.30 s dissolves at sentence boundaries. Each clip is used only where it passes the physics gate (§5).
- **Deterministic overlay layer** (`site/app.js`, a pure function of t, rendered to transparent PNG and composited):
  - **Hook:** a $ odometer runs from frame 0 and lands on the spoken "उनासी" with a slam.
  - **Stakes:** a date chip on "उन्नीस", a 3.25 करोड़ counter that lands on "पच्चीस", and a record chip on "सबसे".
  - **Beat a:** $3.79 अरब slams in on "उनासी", followed by a Take-Two estimate tag on "टेक" and two ✕ chips on "फिल्म" and "खेल".
  - **Beat b (the centrepiece):** a to-scale panel where one scale applies to every bar (1 billion $ = 150 px).
    - The Endgame lifetime bar grows to $2.94B on "चौरानवे".
    - The GTA 6 bar grows to $3.79B, landing on "पचासी", with a coral gap bracket labelled "+$85 करोड़" and "1.29×".
    - On "वीकेंड" the Endgame bar shrinks to its $1.21B opening weekend. On "तीन", three weekend-sized blocks stack beside the GTA 6 bar (3 × 1.21 = 3.63 < 3.79), and "3.13×" lands on "गुना".
  - **Beat c:** the chips "GTA 6 · 1 दिन" and "Endgame · पूरी ज़िंदगी", then "$3.79 अरब > $2.94 अरब" and the line "आज गेम, फिल्म से बड़ा है".
  - **Payoff:** an honesty card on "अनुमान", the send chip on "भेजो", the question, then the nerdlogic.co end card with LIKE · SHARE · SUBSCRIBE.
- **Captions:** small (40 px), plain, with a thin dark outline and no background box. The spoken word is tinted gold. They sit in the 1340–1450 px band inside x 150–918.
- **Palette** (meaning-coded): gold = GTA 6 / money (matches the clips), violet = Endgame, coral = the gap and the multiplier, off-white text with dark outline. Brand lime appears only on the end-card ring and buttons.
- **Fonts:** Baloo 2 800 (Devanagari display and numbers), Noto Sans Devanagari 600/700 with Inter (captions and labels).

## 3. Character consistency
The reel has no recurring character. Each clip has its own cast (queue crowd, cinema-hill man, two rooftop friends), and none appears twice. Identity was checked inside each clip frame by frame:
- Clip 06: the two friends keep the same faces, shirts, phone and hand.
- Clip 05: the man keeps the same jacket and build through his turn to profile.
- Clip 02: crowd faces are stable for the 0–7.5 s used.

Avengers characters are never shown; only a generic cinema screen stands in for the film side (Marvel IP rule from the research file).

## 4. Ultra realism
- **Clip handling:** clips are upscaled 704×1280 → 1080×1964 (lanczos), cropped to 1080×1920, given a light unsharp and one shared grade. The Grok watermark is removed with delogo; the clips are disclosed on screen as AI video, and Grok is credited in the caption.
- **Clip 02:** the "GYRE" storefront sign is a generated word, so it is not a real store.
- **Clip 05:** the curved screen fades in out of nowhere during the first 2 s, so the cut starts at 2.0 s.

## 5. Physics gate (per clip; details in `qa/clip-gates.md`)
| Clip | Verdict | Use |
|---|---|---|
| 01 vault/controller | Partial pass. Door swing, light spill and coins pouring down are fine. From ~5 s the controller floats in mid-air for ~5 s with no support, which fails "nothing floating". | src 1.2–5.6 s only (no floating controller) |
| 02 midnight queue | Pass for 0–7.5 s: feet grounded, wet-pavement reflections, consistent neon light. 8–10 s fails: warped raised hands, smeared phone. | src 0–7.5 |
| 03 vault gold | Pass: hinged door swing, piles rest on the floor, consistent warm key light and contact shadows. | full |
| 04 coin bars v2 | Pass for gravity and contact: stacks sit on a reflective table with matching reflections. **Scale: the stacks are ~1.9× tall, not 1.29×.** Kept only as background: a dark scrim plus the opaque to-scale panel cover them, and before the panel a line says "वीडियो के सिक्के पैमाने पर नहीं · नीचे के बार पैमाने पर हैं". No re-roll was possible (no generator access in this sandbox). | background only |
| 05 cinema hill | Pass after 2 s: backlit sun, shadows fall toward the camera from both legs, feet grounded in the grass, screen on a ground ring. | src 2.5–7.5 (the cut is a hard cut as the to-scale panel ends, so the 3.13× panel holds) |
| 06 rooftop | Pass: phone held with correct grip, consistent dusk light and parapet contact. | full |

## 6. Audio brief
- **Voice:** OmniVoice clone of the one liked opening take (`reels/tech/reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav`), 11 breath groups. Pause injection uses room tone (§ voice/README.md).
- **Bed:** a code-made, steady news bed (100 BPM, A minor progression, soft kick and 8th hats, no lead melody). It is ducked under every word with a 1.2–4.5 kHz carve.
- **SFX (earshot bank, peak-aligned to the page's own cue times):**
  - sub hit + shimmer at frame 0
  - blip riser under the odometer
  - impact on each $3.79B landing
  - pops on chips
  - roll risers under the bar growth
  - punches on +$85 करोड़ and 3.13×
  - wood notify on the honesty line
  - logo sting on the end card
  - a tight whoosh on every clip cut

## 7. QA fixes after the first full render (5 Dec 2026)
- **3.13× payoff held.** It used to be visible for only ~0.4 s before the cut. The to-scale panel now stays up until 1.45 s into L12, and the clip 4 → 5 cut moved from 41.4 s to 43.0 s.
- **Off-scale coins recede.** A full-frame dark scrim sits behind the panel, so clip 4's ~1.9× coin stacks fade back. Captions and the AI tag stay above the scrim.
- **Honesty card readable.** It now holds ~2.8 s, the Sensor Tower line is larger, and it hands over to the send line without overlapping.
- **Mix (earshot fixes).** The pad is Haas-widened, hats are panned, pops and kicks are softer, and a sub drop sits under the reveals.

## 8. Round-2 fixes (6 Dec 2026, after the second independent review)
- **Hook:** starts on src 1.8 s of clip 01 (the door is already open onto gold light). The caption is fully visible at frame 0. The $3.79 headline ends on a hard cut into the queue clip.
- **Cut list:** generated from the voice timing (`tools/make_cuts.py`). The panel → hill cut is hard, so clip 04's off-scale stacks never appear without the panel over them.
- **Clips:**
  - GYRE sign: blurred with a feathered mask (`tools/pre02.txt`).
  - Clip 05: uses src 2.5–7.5 s, so the sun never shows through the screen.
  - Controller: airborne for only the last ~0.8 s of the hook.
- **End card:** moved up clear of both heads, with an AI-disclosure line ("AI वीडियो · AI आवाज़").
- **Captions:** lines over 64 characters set at 35 px, so every caption stays on 2 lines.
- **Mix floor guard:** every voiced 250 ms window sits ≥ 13.5 dB over music + SFX. The bed dips there and the voice is never touched.
- **Cover:** rebuilt on a sharp vault frame from clip 03, with the bars on a dark plate.

## 9. Final state (6 Dec 2026)
- **Voice:** re-generated at speed 1.0 (g4 alone at 0.9); see `voice/README.md`.
- **Cut list:** generated from the voice timing by `tools/make_cuts.py`; the two hard cuts are hook → queue and panel → hill.
- **End card:** appears on the last spoken word and holds ≥ 3.2 s.
- **Audio ending:** a full-level bed after the last word, a bigger logo sting, a closing hit at 59.0 s. earshot on the final MP4 says "launch-grade" (qa/earshot-final.txt).
