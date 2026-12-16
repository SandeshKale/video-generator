# Scorecard — reel-dune-stillsuit ("Stillsuit ka paani ka hisaab")

Final file: `reel.mp4` — 1080×1920, 30 fps, exactly 60.000 s, H.264 + AAC 48 kHz stereo, faststart, 46.9 MB, decodes clean, −14.1 LUFS, −1.2 dBFS peak. Build only; nothing posted.

## Independent 7-axis review (fresh reviewer agents; frames of the delivered MP4, audio NOT heard)
| Axis | Round 1 (checkpoint 560ef971) | Round 2 (after fixes, 458a76ee) | Note |
|---|---|---|---|
| Hook | 7 | **8** | Frame 0 now carries the claim, the "हमारी मान्यता" chip and the ≈6,600 mL line (our model) |
| Story | 8 | **8** | Mute test passes; every number matches the ledger; Herbert's heat exchange acknowledged |
| Motion | 7 | **8** | No static stretch ≥ 1.5 s; `motion_audit` PASS on all 20 shots |
| Voice | 7 | **7** (provisional) | Unheard; g10 re-rolled to 3.43 w/s; g10 cov 0.933, g11 cov 0.897 (Whisper writes the brand in Latin) |
| Mix | 8 | **8** | −14.0 LUFS, voice over bed median 17.9 / p10 15.5 / min 14.0 dB (audible-bed preference); unheard |
| Polish | 7 | **8** | After round 2 two small items were fixed and re-checked on frames by the builder (हर्बर्ट spelling on the caption, shot-8 label nudge; card line now "हर्बर्ट ने हीट-एक्सचेंज भी लिखा था") |
| Realism | 7 | **7** | Shot 16 glossy skin; shot 13 blown sun disc; clips 03/12/15/17 animate real people's photos (disclosed) |

## Verdict: NOT SHIPPABLE (two axes at 7)
1. **Realism 7 (blocker needing new assets):** shot 16 (43.3–46.1 s) has plasticky, glossy skin; the shot-13 sun is blown. Re-roll prompt for shot 16 (image-to-video from the same bench still): *"Slow natural push-in on a man sitting in shade on a park bench, gentle chest rise, one hand wipes the brow. Matte skin with visible pores and uneven fine sweat beads, no airbrushed gloss, real fabric texture, photoreal documentary look. No text, no logos. 6 s, 9:16, no audio."* A calmer sunset for shot 13: *"Locked-off wide shot of a low orange sun over a desert horizon, soft haze, visible disc edge with slight atmospheric flattening, no lens-flare blowout, slow cloud drift, 6 s, 9:16, no audio."* Or the creator can accept labelled-AI realism explicitly.
2. **Voice 7 (needs one human listen, cannot be done here):** "भेजिए" (g10, Whisper hears "भेजी"), the brand "नर्ड लॉजिक डॉट सी ओ" and "शेयर" (g11), "ड्यून", "अंगुश्ताना", "साढ़े छह", "निन्यानवे दशमलव नौ दो", "अट्ठानवे", "हर्बर्ट".

## Gates run
- Voice: OmniVoice speed 1.0, every group cloned from the accepted opening take; no tempo change; Whisper gate per group in `qa/voice-report.md` (all 0.93–1.08 except g11 0.897 = Latin brand spelling, all words present); every take ≤ 3.55 words/s; pause report: silence 33 %, 15 stops ≥ 0.4 s (one every 4.0 s), none over 1.5 s.
- Overlay/layout lint (`tools/lint.mjs 0.25`): 0 findings (192 samples). Motion audit: PASS (no shot below 1.0/255 frame difference). Frames of the delivered MP4 viewed at contact-sheet size for every scene, cuts and the end card.
- Devanagari proofread of every on-screen string exactly as rendered: no typos (हर्बर्ट spelling unified).
- End card: nerdlogic atom-bracket profile logo in a lime ring + typed `nerdlogic.co` + LIKE/SHARE/SUBSCRIBE inside the safe zone — verified by eye on a frame of the delivered file; no personal photo.
- Earshot: only `earshot measure` runs here (torch is blocked): final mix 60.000 s, −14.0 LUFS, −1.5 dBTP, LRA 2.8 LU. No listening verdict.
- Cover ≤ 5 words (4: "ड्यून का सूट: मुमकिन?" + 99.92%), 3:4 grid crop checked; caption exactly 5 hashtags; Facebook caption 168 chars; alt text 643 chars (`qa/caption-checks.txt`).

## Honesty notes (carry to posting)
6.6 L/day is our model; the 5 mL thimble is an assumption; 99.92 % follows from both and is never a measured spec; ISS 98 % is a station system, not a suit; 132 mL / 26 thimbles is our arithmetic (the card says "हमारा हिसाब"); the book describes heat exchange (never claimed otherwise). Re-check the 18 Dec India release date and the ISS figure on posting morning. Clips 03/12/15/17 animate real people's photos (credits and likeness flag in `caption.md`). Voice and mix were not auditioned by ear.
