# Scorecard — Buddha Purnima (reel.mp4, 60.000 s, 1080x1920, 30 fps, 28.6 MB)

Scored by an independent reviewer sub-agent twice (first pass found a factual hook problem, fixed; second pass on the revised file below). Voice and Mix are measured, not heard: the creator's 23 Dec ruling treats earshot launch-grade as the voice gate; the reviewer still capped both at 7 because the minimum voice-over margin is below target. No person has listened.

| Axis | Score | Why |
|---|---|---|
| Hook | 8 | Frame 0 is composed (2,589 counter over the prince at the gate, voice at 0.00 s); the line now says "born", matching the 563 BCE chip. Still a calm back view, captions start ~0.7 s in. |
| Story | 8 | Question -> sights -> Bodh Gaya -> Vaishakh Purnima -> route -> the sum -> no year zero -> tradition vs scholars -> 20 May -> lesson; the open loop (how is 2,589 computed) is paid at ~33 s; the dating caveat follows at once. |
| Motion | 7 | 0 static windows (min diff 1.89), crossfades instead of dips, stable clips; faint overlay ghost at ~4.6 s and a few near-empty lotus frames. |
| Voice | 7 (unheard) | 12 breath-group takes, all words present (large-v3 check), <= 3.6 heard words/s, no pause scaling or speed-up; "शेयर" heard as "शेर" by both Whisper models; g11 "सीख" slightly clipped. |
| Mix | 7 (unheard) | -13.8 LUFS / -1.9 dBFS on the file, earshot launch-grade, sync 93 %; voice-over margin median 16.5 dB, **min 9.4 dB** (below 13). |
| Polish | 7 | Calendar, sum box, route and range band fixed after review; small route/range labels (~20 px), empty lower third under captions. |
| Realism | **5** | Generic AI clips used as period stand-ins: East-Asian-looking monks and child with a Chinese-style pavilion, Tibetan prayer flags and wheels, modern clothing in the candle crowd. Labelled "AI से बना, सांकेतिक" on every clip scene, but still wrong for a 5th-century India story. |

**Shippable: NO.** Single blocker: Realism 5 (and Motion/Voice/Mix/Polish at 7). The page cannot fix period/ethnic mismatch in the footage; the five clips to re-roll (02, 04, 08, 09, 11) have exact prompts in `qa/reroll-prompts.md` and in the Drive folder (`BUDDHA-PURNIMA-REROLL-PROMPTS-25dec.md`).

## Gates on the delivered file
- ffprobe: h264 yuv420p 1080x1920 30 fps, aac 48 kHz stereo, 60.000 s, 28.6 MB; `ffmpeg -xerror` decode clean.
- Loudness: -13.8 LUFS, -1.9 dBFS peak (mix -14.0 / -1.87).
- Motion gate (`tools/motion_gate.py reel.mp4 1.5`): 0 windows below 1.5 (min 1.89 at 4.9 s).
- Earshot critique: launch-grade (0 critical, 0 major).
- Text audit (`qa/text-audit.txt`, `qa/onscreen-text.txt`): on-screen Devanagari proofread on frames; the only entries are the deliberate full-frame overlay containers.
- Semantic clip QC: 12/12 PASS, windows restricted for shot06 (2.2 s of source) and shot09 (3.4 s).
- End card verified by eye on a frame of the delivered file (`qa/end-card-frame.png`): nerdlogic logo ring, nerdlogic.co, LIKE / SHARE / SUBSCRIBE, held ~10 s; no personal photo; the generator watermark is cropped out.
- Cover: 5 tokens (2,589 / साल / पुराना / सवाल), AI tag, logo chip.
- Caption: exactly 5 hashtags, Facebook caption 210 chars, alt text 966 chars.

## Still owed / flags for a person
- The five re-rolls above; then re-run semantic QC, render, splice and gates.
- Listen once: "शेयर", "नर्डलॉजिक डॉट सी ओ", g1 "छोड़ा", g11 "सीख".
- Facts are Wikipedia-only (tier B): open Britannica/UNESCO/Drik Panchang and confirm 20 May 2027 before posting.
