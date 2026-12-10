# Sona gira — QA scorecard (final, 10 Dec 2026)

**Verdict: DO NOT SHIP.** Three independent reviews (sub-agent, fresh eyes, own frames from `reel.mp4`) all returned DO NOT SHIP. Reports: `review-independent.md` (first render), `review-independent-v2.md` (after the caption fix), `review-independent-v3.md` (final render).
Scope decision by the creator: a clearly dated explainer about the 4 Dec 2026 price move ("4 Dec 2026" is on the hook frame; `caption.md` opens with a dated line; no price after 4 Dec is used).

| Axis | v1 | v2 | v3 (final) | Need |
|---|---|---|---|---|
| Hook | 7 | 8 | 8 | ≥ 8 |
| Story | 7 | 7 | 8 | ≥ 8 |
| Motion | 5 | 5 | **5** | ≥ 8 |
| Voice | 7 | 7 | **7** | ≥ 8 |
| Mix | 7 | 7 | **7** | ≥ 8 |
| Polish | 3 | 6 | **7** | ≥ 8 |
| Realism / honesty | 7 | 7 | 8 | ≥ 8 |

Voice and Mix are judged from transcripts and measurements only: **nobody has listened to the audio.**

## What was done in this pass
- Voice lines 1 and 3 re-rolled and rephrased until they passed (g1 "सस्ता हो गया", g3 "आपके सोने में"); g9 rephrased ("रेपो रेट बढ़ाकर छह परसेंट") and re-recorded, coverage 1.00. No sentence was split.
- Dated: "4 Dec 2026 · दिल्ली का भाव" on the hook frame; caption line "4 दिसंबर 2026 का हिसाब (आज की ख़बर नहीं)".
- Captions fixed (were hidden under scene layers); sequential cuts; hook number and price label kept inside the safe zone / their bars; calendar enlarged; 22-carat footnote (≈ ₹12,800); Devanagari proofread (one awkward footnote reworded, सर्राफ़ा spelled one way).
- Mix rebalanced: voice over music+SFX median 20.0 dB, p10 14.8, minimum 7.9 dB (one window at 26.75 s, a stamp on a soft word); −14.2 LUFS, −2.2 dBTP on the delivered MP4.
- Delivered file: `reel.mp4`, H.264 High 1080×1920 30 fps yuv420p, AAC stereo 48 kHz, exactly 60.000 s, clean decode (`ffmpeg -xerror`), +faststart, 28 MB.

## Open blockers
1. **Photos (not done): only 3 of the 13 downloaded.** Wikimedia rate-limited this sandbox for the whole session and finally answered "does not comply with our robot policy" (it wants a contact address in the User-Agent, which I did not add without your OK). Pexels, Pixabay, Openverse, Flickr and Unsplash are refused by the sandbox network. The same 3 photos fill ~50 s and the blue "DAS / CERTIFICATE" plate reads as a glitch; many card scenes leave the lower half empty. **This is the main reason Motion stays at 5.**
2. **Audio not auditioned.** The CTA ("शेयर", "नर्डलॉजिक डॉट सी ओ"), g5 "ग्यारह / छह छह", g6 "कागज़" and g9 "रिजर्व … छह" need one human listen (Whisper heard "sher", "NuddLogic", "कागच", "च्या").
3. **Mix details:** earshot: final moment 7.7 LU below the body (a music-only ring-out after the last word); minimum voice-over margin 7.9 dB at 26.75 s.
4. **Small text:** footnotes and photo credits are ~16–20 px (hard to read on a phone); the RBI "not the cause" note is on screen only, not spoken. The hook's minus sign starts at x ≈ 144 during the entry slam (rest position is inside the safe zone).
5. **Fact tiers:** the Delhi price is PTI / All India Sarafa (tier B); the repo rate 6.00 % rests on several outlets because RBI's own page does not resolve from this sandbox.

## What I need to finish
Either (a) a go-ahead to send Wikimedia a User-Agent with a contact address of your choice (the fetcher is ready: one image per ~10 min), or (b) you drop the 10 photos into `research/photos/` (file names in `tools/prep_img.py`), or (c) approval to redesign the card scenes without more photos. Then re-run `tools/prep_img.py` and re-render.

## Automated checks
`overlay-lint` (0.25 s steps): remaining findings are deliberate overlays (drawn note stack, stamp over card), text over its own background photo, and line-box touches checked on frames. Earshot on the final mix: realness p_real 0.87, music present, sync to picture 87 %, dead air 0.05 s, effects density no longer flagged. Arithmetic re-checked by the reviewer: 2,800/1,28,300 = 2.18 %; ₹280/g; 280 × 11.66 = ₹3,265; 280 × 50 = ₹14,000; 1 kg = ₹2,80,000.
