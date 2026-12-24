# April 01 — "सारे जहाँ से अच्छा · 43 साल" (Rakesh Sharma → Shubhanshu Shukla → the next Indian)

**Slot:** April 2027 plan item 01 (publish **Sat 3 Apr 2027**, the 43rd anniversary of the Soyuz T-11 launch). Claimed on `claude/reel-rakesh-sharma-saare-jahan` (marker commit `3159159e`). No other April branch existed on the remote on 24 Dec 2026 (see the claim note in `CLAIM.md`).

**Two-sentence line (make-the-film test):** An Indian pilot went up in 1984, was asked what India looks like from space and gave a four-word answer everyone still knows; 41 years later the next Indian went up, and this time India's own spacecraft is being readied — so who says the line next?

## Status: BUILD WITH PROXIES (read first)
The twelve Grok clips for this reel have **not** been generated (no clips in the Drive folder). Every figure on screen is therefore a **line-drawing proxy** (blueprint drafting, labelled on screen "ड्रॉइंग · सांकेतिक · PROXY: असली क्लिप बाक़ी") except figures 1 and 12, which use **real NASA imagery** (Blue Marble, Black Marble) in a drawn frame. This is a rehearsal cut that proves timing, voice, mix and layout; **it is not shippable** until the proxies are replaced by the real clips (see `qa/proxy-map.md`, with the exact prompts) and re-QC'd. The "ultrarealistic video only" standing rule is therefore **knowingly not met by this cut**, and says so on screen.

## Why this reel (traction-first)
- Hook is a question the viewer can answer in their head ("अंतरिक्ष से भारत कैसा दिखता है?") with a famous four-word answer held back for 20 s (open loop: "इसका सबसे मशहूर जवाब 43 साल पुराना है").
- One cause chain about something the viewer owns (a national memory): question → the man → the exchange → the answer (the one red stamp) → the cost (190 h) → the 41-year wait → the next Indian → the daily distance → the next mission → the question handed to the viewer (comment CTA).
- Dated anniversary (3 Apr) gives a reason to share; comment-keyword style CTA plus Hindi like/share/subscribe (standing rule for Hindi reels).
- Disputed detail avoided: whether Indira Gandhi's question was a live call from orbit or a Moscow press conference is reported both ways, so the line says only that she **asked** him (g4).

## Style record (Lemo-Opuscar)
- **Style:** `blueprint` (white line work on Prussian-blue cyanotype, drafted/drawn-on by `t`, one non-blue colour used once: the vermilion stamp on the answer). Runner-up: `archive-lighttable`.
- **Why it fits:** an archival, factual, hand-drafted register suits a 1984 event and a date-and-number chain; line art is also the honest register for proxies (no fake photography).
- **Invariants kept:** blue ground with grid, white line work drawn on, one accent used once, hard cuts on downbeats, figure frames with FIG numbers.
- **Adapted:** plain 40 px captions (our rule) instead of note boxes; Devanagari faces; end card in brand lime/navy roundel.
- **Our standing rules win:** distinct palette (cyanotype blue/white/vermilion — not used by Mangal's ink-night/rust/cyan, Sankranti or earlier), fonts Mukta 800 + Hind 600 + Share Tech Mono (+ Noto Sans Devanagari captions), safe zones, honesty labels.

## Benchmark to beat (previous reel: Mangal render 10)
Mangal's ceiling: real AI clips in slits + data layer, Observing Log look, hook strike-through open loop + radar pings, 8/8 axes (Realism borderline).
New here: (1) **a new asset family — orthographic Earth sphere rendered per frame in the page from real NASA textures** (Blue/Black Marble, rotating, with the India outline drawn on by `t`); (2) **drafted-on blueprint grammar** (every line is drawn by stroke offset as a pure function of `t`) with FIG-numbered progress ticks; (3) **the single-colour rule** (one vermilion stamp slams on the word "अच्छा"); (4) a counter-driven scene per number (190 h clock, 1984→2025 calendar flip, 6.7 lakh km odometer). Where it is behind Mangal: no real footage yet (proxies).

## Shot list (hard cuts; the camera is locked inside each figure, so no drift)
| # | time | spoken (B) | figure | families |
|---|---|---|---|---|
| 1 | 0.00 | अंतरिक्ष से भारत कैसा दिखता है? इसका सबसे मशहूर जवाब 43 साल पुराना है। | FIG 01 | NASA Blue Marble (real) + SVG |
| 2 | 4.93 | 3 अप्रैल 1984। राकेश शर्मा सोयूज़ टी-11 यान में अंतरिक्ष गए। | FIG 02 | SVG line art |
| 3 | 9.85 | उम्र सिर्फ़ 35 साल। वो सोवियत स्पेस स्टेशन सैल्यूत-7 पर पहुँचे। | FIG 03 | SVG line art |
| 4 | 14.07 | प्रधानमंत्री इंदिरा गांधी ने उनसे पूछा कि ऊपर से भारत कैसा दिखता है। | FIG 04 | SVG line art + CRT |
| 5 | 20.06 | जवाब था, सारे जहाँ से अच्छा। सिर्फ़ चार शब्द, और पूरा जवाब। | FIG 05 | real NASA Earth + SVG + kinetic type |
| 6 | 24.28 | वो अंतरिक्ष में 7 दिन, 21 घंटे और 40 मिनट रहे। यानी करीब 190 घंटे। | FIG 06 | SVG line art + gauge |
| 7 | 30.26 | फिर लंबा इंतज़ार। अगले भारतीय नागरिक को अंतरिक्ष पहुँचने में 41 साल लगे। | FIG 07 | SVG calendar |
| 8 | 34.83 | 2025 में शुभांशु शुक्ला इंटरनेशनल स्पेस स्टेशन पहुँचे, 18 दिन के मिशन पर। | FIG 08 | SVG line art |
| 9 | 40.11 | उस मिशन में रोज़ करीब 6 लाख 70 हज़ार किलोमीटर का सफ़र हुआ। | FIG 09 | SVG + counter |
| 10 | 44.69 | और अब भारत का अपना मिशन तैयार हो रहा है, गगनयान। | FIG 10 | SVG line art |
| 11 | 48.56 | तो सवाल ये है, सारे जहाँ से अच्छा कहने वाला अगला भारतीय कौन होगा? | FIG 11 | SVG line art |
| 12 | 53.48 | कमेंट में बताइए। लाइक, शेयर और सब्सक्राइब कीजिए, nerdlogic.co | FIG 12 | NASA Black Marble (real) |
| end | 57.00–60.00 | (no voice) | nerdlogic roundel + @nerdlogic.co + LIKE·SHARE·SUBSCRIBE | brand |

**Asset families used (7):** real NASA imagery (Blue/Black Marble), per-frame orthographic globe, SVG line-drawing figures, kinetic Devanagari type + counters, CRT/clock/calendar data objects, synth score + SFX, cloned voice. (Real-footage and Blender families arrive with the Grok clips.)

## Voice
OmniVoice clone of the one liked opening take (`voice/ref/h1_ref.wav`), speed 1.0, 12 breath groups, Whisper coverage gate 0.93–1.08 (a primed second pass when the unprompted pass is spelling noise, recorded), ≤ 3.6 words/s, pauses injected only by `pause_after`; never sped up. g12 speaks "नर्डलॉजिक डॉट सी ओ"; display text stays `nerdlogic.co`.

## Hook notes (0–3 s)
Frame 0 is composed: headline "अंतरिक्ष से भारत कैसा दिखता है?" in the frame, a real Earth turning in the porthole, India's outline drawn on at the word "भारत", chip and caption already visible, voice from 0.00 s. The famous answer is deliberately **not** on screen until the stamp at ~22 s.
