# Kailash reel scorecard, fix round (23 Dec 2026)

Independent reviewer (read-only subagent, 43 frames of the final MP4, zoomed Devanagari proofread). Voice and Mix are judged from transcripts, earshot and measurements; nobody has listened.

| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Headline, altimeter and bracket composed at 0.3 s, voice at 0.0 s; hedged footnote now wraps inside the safe zone. Hut at bottom right still wobbles (shot01). |
| Story / Script | 8 | g6 question pays off in g8; g10 now says "छह मार्च को महाशिवरात्रि है" (no "कल"); height hedged (card "≈6,638 मी", footnote "स्रोतों में 6,638–6,714"). |
| Motion | 8 | cadence lint 0 stretches over 2 s (longest 0.75 s); clip motion, odometer, shutter cuts, snow layer throughout. |
| Voice | 8 | Takes unchanged except g10 (Whisper coverage 0.97, no tempo change, x-vector sim 0.976). Pace 3.09–3.47 w/s first-to-last word; the reviewer's whole-line measure is 3.2–3.6 (g3 3.61, g9 3.60: a hair over by that measure). Earshot per-line realness: g4 0.64, g10 0.72 (uncertain, not code-synthesized), g11 0.772 (real or pro-produced). Pronunciation of स्पेनिश, महाशिवरात्रि and "नर्डलॉजिक डॉट सी ओ" was not heard by a person. |
| Mix | 8 | −14.0 LUFS, −1.5 dBTP; voice over music+SFX median 21.9 dB, min 13.7 dB (music bed raised from 25.8/17.1 to answer earshot). Earshot on the mix: **"close"**, 19 of 22 metrics in range, 1 major (music presence 58% of 5 s windows against ≥62%), minor realness 0.52 and wide stereo. Not launch-grade. |
| Polish | 8 | Every Devanagari string proofread zoomed; end card shows the nerdlogic logo ring, nerdlogic.co and LIKE/SHARE/SUBSCRIBE (no @handle, no personal photo). |
| Realism | **7** | g7 yak still a large flank close-up (lake only readable at the right edge at the end), g8 pilgrim a faceless fur hood, hut morph in the hook. |

**Verdict: DO NOT SHIP (not ready to post).** Single blocker: footage realism. The official clip gate (`scripts/semantic_clip_qc.py`, 3649ace6) gives 7 PASS and 2 RE-ROLL (shot01 hut morph, shot06s faceless hood); both RE-ROLL clips are still in the cut because no replacement exists and no new clip spend was authorised. Re-windowing/slowing the yak (PASS) and pilgrim (RE-ROLL) is only a partial fix. Exact re-roll prompts: `qa/reroll-prompts-blocker.md` (also in the Drive folder as `KAILASH-REROLL-PROMPTS-v2.md`). After new clips arrive: encode VP9 WebM 540x960 `-g 12` into `site/clips/`, re-render, mux `audio/final.wav`.

Earshot ruling (23 Dec: earshot launch-grade = voice gate passed): the final-mix critique is "close", not launch-grade, so by that ruling the voice gate is **not formally passed**. Voice-specific metrics all pass (loudness, true peak, silence gap, onset density, ending); the only major is music presence, not the voice. Evidence: `qa/earshot-mix-audio.txt/json`, `qa/earshot-lines.txt`, `qa/earshot-voice.txt`.

Other open items: height 6,638 m stays tier B (no primary survey reachable; 6,714 m is the older figure per mirrored French Wikipedia, 6,656 m has no source); river-fan overlay sits over the yak's head at 33 s; g8 ring label overlaps the pilgrim's torso; g10 chat bubble low contrast on snow.
