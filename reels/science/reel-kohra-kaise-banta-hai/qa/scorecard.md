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

## Verdict: SHIPPABLE — approved by the creator (8 Dec 2026)
The creator listened to the reel and said it is good: **the voice-over and the mix are approved as-is.** Both human decisions the review was waiting on are resolved:
1. **Native listen: done** (creator). This closes round-3 blocker B2 (Voice). The creator's approval replaces the "no human listened" caveat for Voice and Mix; the measured numbers above are unchanged.
2. **Mix trade-off: accepted** (creator). The remaining measured shortfalls are accepted knowingly: voice-over-rest minimum 8.5 dB (target 13) at five sentence starts, and earshot's sync flag (42% vs 45% floor). This closes round-3 blocker B1 (Mix).
Nothing was re-rendered or re-voiced after the approval.

Axis status: Hook 8, Story 8, Motion 8, Polish 8, Realism 8 (independent round 3); Voice and Mix were scored 7 on measurements alone before the listen and are now creator-approved. The independent reviewer's own scores were not re-run after the approval, so 7 stays on record for those two axes as the measured score.

Left open (optional, minor, none block shipping): credit/footnote text under 28 px at phone size; the ~300 m visibility of the 50 L fog is stated only in caption.md; the end card shows the nerdlogic.co mark (no profile photo/@handle); 30 fps per the brief instead of the repo's 60 fps contract.

## Final file
`reels/science/reel-kohra-kaise-banta-hai/reel.mp4`, H.264 1080x1920 30 fps, AAC stereo, 60.000 s, -14.0 LUFS integrated, true peak -1.5 dBTP at the mix (-1.3 dBTP on the decoded AAC), 27.7 MB, clean decode. Do not post without the creator's go-ahead; nothing has been posted and no PR was opened.

## Disclosures
- 0.05 g/m³ (≈50 L per hectare × 100 m) is ordinary fog with visibility ≈ 300 m; dense fog (< 50 m) needs ≈ 370-500 L. That figure is our Kunkel-based estimate, not a measurement, and is labelled so in caption.md.
- The 0.01-0.5 g/m³ range was read from search snippets; counts and the IMD card are labelled illustrative.
- Voice is an OmniVoice clone; narration critique (earshot) = needs work (TTS realness).
- Render is 30 fps per the brief (the repo's default contract is 60 fps).
- Nothing was posted. No PR was opened.
