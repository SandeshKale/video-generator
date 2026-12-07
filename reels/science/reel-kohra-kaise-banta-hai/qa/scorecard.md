# Scorecard — "कोहरे में कितना पानी?" (reel.mp4, 60.00 s, 1080x1920, 30 fps, H.264 CRF 18, stereo, -14.0 LUFS, -1.5 dBTP)

Independent review: round 3 (`review-round3.md`; rounds 1-2 in `review-round1.md`, `review-round2.md`). Nobody has listened to the audio: Voice and Mix are scored from measurements only.

| Axis | R1 | R2 | R3 (independent) | Basis |
|---|---|---|---|---|
| Hook | 7 | 7 | **8** | frame review, mute test |
| Story | 7 | 8 | **8** | physics check, caption consistency |
| Motion | 6 | 7 | **8** | change-cadence 0 stretches (longest 1.0 s) |
| Voice | 7 | 7 | **7** | Whisper coverage gate 14/14; no human listen |
| Mix | 7 | 7 | **7** (reviewed before the last remix) | measurements only |
| Polish | 6 | 7 | **8** | frames, safe zone, credits |
| Realism | 5 | 7 | **8** | honest labels, Kunkel-based dense-fog note |

## Mix after the round-3 remix (measured on reel.mp4)
- earshot (`earshot-final.txt`): **launch-grade**, 21/23 metrics in range, 0 critical, 1 major (sync: 42% of visual events have an onset within ±100 ms vs a 45% floor; a few events have sound under them but no new attack). Music presence 75% (was 42%/58%). Realness p_real 0.54 (minor: synthesised score and SFX).
- voice over music+SFX on voiced windows: median 20.9 dB (target ≥ 19 met), p10 15.7, **min 8.5 dB (target ≥ 13 NOT met)**. The five weakest windows sit at the first word of a sentence (13.5, 19.5, 24.5, 34.5, 43.0 s) where a scene-cut whoosh/tap and the music bed overlap the onset. Raising music for earshot's presence check and keeping the cut sounds for sync both cost margin; a lower music level meets the 13 dB floor but fails earshot's music-presence check. Not resolved.
- Loudness −14.0 LUFS, true peak −1.5 dBTP, clean decode.

## Verdict: NOT SHIPPABLE by the brief's rule — picture axes pass, audio gates do not
Why: the rule needs every axis ≥ 8 and the voice heard. Voice/Mix are 7 on measurement alone, one mix floor (min 8.5 vs 13 dB) and one earshot sync flag remain, and no human has listened.

## What is needed to ship
1. One native-Hindi listen to the whole reel. Check g1 "तीन" (first word may be clipped), g4/g6 pace (~4.3 / 3.9 words/s), "ओस बिंदु", "बीसवाँ", "कोहरा". Re-take any failing group (OmniVoice, no tempo change).
2. Decide on the mix trade-off: accept min 8.5 dB at five sentence starts, or lower the cut SFX/music (`MUS`, `TAP`, `TOFF`, `WOFF` env params in `tools/mix.py`) and accept earshot's music-presence flag.
3. Optional picture polish (needs an 11-minute re-render): raise credit/footnote text to ≥ 28 px; say ~300 m visibility for the 50 L fog on screen; end card shows the nerdlogic.co mark (no profile photo/@handle): confirm that is intended.

## Disclosures
- 0.05 g/m³ (≈50 L per hectare × 100 m) is ordinary fog with visibility ≈ 300 m; dense fog (< 50 m) needs ≈ 370-500 L. That figure is our Kunkel-based estimate, not a measurement, and is labelled so in caption.md.
- The 0.01-0.5 g/m³ range was read from search snippets; counts and the IMD card are labelled illustrative.
- Voice is an OmniVoice clone; narration critique (earshot) = needs work (TTS realness).
- Render is 30 fps per the brief (the repo's default contract is 60 fps).
- Nothing was posted. No PR was opened.
