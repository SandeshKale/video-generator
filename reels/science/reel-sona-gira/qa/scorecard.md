# Sona gira — QA scorecard (8 Dec 2026)

**Verdict: DO NOT SHIP as it stands.** Two independent reviews (sub-agent, fresh eyes, own frames from `reel.mp4`) both returned DO NOT SHIP. Full reports: `review-independent.md` (first render) and `review-independent-v2.md` (after the caption fix).

| Axis | v1 (first render) | v2 (after fixes) | Need |
|---|---|---|---|
| Hook | 7 | 8 | ≥ 8 |
| Story | 7 | 7 | ≥ 8 |
| Motion | 5 | 5 | ≥ 8 |
| Voice | 7 | 7 | ≥ 8 |
| Mix | 7 | 7 | ≥ 8 |
| Polish | 3 | 6 | ≥ 8 |
| Realism / honesty | 7 | 7 | ≥ 8 |

Voice and Mix are judged from transcripts and measurements only: **nobody has listened to the audio.**

## Fixed since v1
- Captions were hidden under the scene layers for ~46 % of the speech (z-index). Now above all scenes; v2 saw them on every sampled frame.
- 22-carat jewellery footnote now larger and states ≈ ₹12,800 (280 × 91.6/99.9 × 50).
- Bar photo tag reads "10 ग्राम · तस्वीर सांकेतिक" (the photo's weight is not known).
- Remixing line in `caption.md` corrected (a CC BY-SA photo is in use).
- Cuts are sequential dips (no double-exposed text); safe-zone overflows fixed; calendar scene enlarged.

## Still open (blockers)
1. **Motion / variety:** only 3 real photos exist (gold bars, chip gold bar, bangles). Wikimedia has rate-limited this sandbox for the whole session (10 of 13 requested photos never arrived; Openverse, Flickr, Unsplash, Pexels were refused). The same 3 fill ~50 s, and many card scenes leave 40–50 % of the lower frame empty. Needs the missing photos (or a redesign of the card scenes).
2. **Spoken honesty:** the voice says "₹14,000 कम" for 50 g of jewellery without a spoken 22-carat caveat (only on screen); the RBI scene says on screen, not aloud, that the hike is not given as the cause.
3. **Credit line** can show over plain-ground scenes in transitions (about 9–10 s and 48 s).
4. **Voice needs one human listen:** the CTA ("शेयर", "नर्डलॉजिक डॉट सी ओ"), g5 "ग्यारह", g6 "कागज़" (Whisper heard "कागच"), g9 "रिज़र्व".
5. **Mix:** voice over music + SFX median 17.2 dB, p10 12.4, minimum 7.1 dB at 26.75 s (a stamp on a word); the 13 dB minimum is not met. Earshot: final moment 8.6 LU below the body (the ending is a music-only ring-out) and salient hits 1.90/s against a 1.86 limit.
6. **Fact tier:** the repo rate 6.00 % rests on several outlets; RBI's own page could not be opened from here. The Delhi price is PTI / All India Sarafa (tier B). No price after 4 Dec is used.

## Automated checks
- `reel.mp4`: H.264 1080×1920 30 fps, AAC stereo, exactly 60.000 s, decodes clean (`ffmpeg -xerror`), 28 MB.
- Loudness −14.2 LUFS, true peak −2.2 dBTP, measured on the delivered MP4.
- Earshot critique on the final mix: realness p_real 0.87 (real or pro-produced), music 100 %, sync 89 % (≥ 45 %), dead air at the end 0.05 s; majors as listed above. Narration alone: `qa/earshot-narration.txt`.
- `overlay-lint` (0.25 s steps): remaining items are deliberate overlays (drawn note stack, stamp over card) or line-box touches checked on frames; text over the background photo is by design.
- Arithmetic re-computed by the reviewer: 2,800/1,28,300 = 2.18 %; ₹280/g; 280 × 11.66 = ₹3,265; 280 × 50 = ₹14,000; 1 kg = ₹2,80,000.
