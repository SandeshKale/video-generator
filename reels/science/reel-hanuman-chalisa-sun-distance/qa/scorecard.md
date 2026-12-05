# QA scorecard and stage report — Hanuman Chalisa × सूरज की दूरी (final cut with all 7 Grok clips)

**VERDICT: NOT SHIPPABLE.** The rule is "ship only when every score ≥ 8". Two independent reviewer passes (fresh agents, frames only) both said DO NOT SHIP. `reel.mp4` is a complete, valid 60 s cut kept as a **candidate**, not a release.

## 7-axis scorecard (independent reviewer, round 2 on the final cut; round 1 in brackets)
| Axis | Score | Evidence |
|---|---|---|
| Hook (first 3 s) | **7** (7) | Sun filling the frame, headline chip, voice from 0.00 s, pull-back to Earth and a child's hand. Reviewer: the headline repeats the caption word for word. |
| Story / clarity (10th-pass viewer) | **7** (7) | Verse → units → product → 3 % match → honesty line is clear; the 13-lakh-Earths scene muddies it (clip shows far fewer Earths, tagged). |
| Motion / camera | **6** (6) | Clips move; the data scenes (units 20–26 s, bars 32–38 s) read as overlays on slow clips. Pacing follows speech (2-second rule removed). |
| Voice | **7, wording only** (7) | Reviewers cannot hear. I cannot hear either: **no take has been listened to by anyone.** Whisper heard every script word; g6 and g8 missed the coverage gate (1.18, 0.91; number/word merging). |
| Mix | **not judged by reviewers**; my measurements: earshot "close" (86 %), picture-sync 100 %, −14.2 LUFS, −1.0 dBTP | Voice over music+SFX median 29.4 dB, min −31.8 dB on near-silent word tails. One earshot major remains: salient-hit density 1.87/s (limit 1.66). Not auditioned. |
| Polish / branding / CTA | **6** (5) | Card now held ≈ 3.8 s on top of the Sun echo; AI tag collides with the card's corner; subline tiny; the spoken script has **no like/share/subscribe ask** (brief's script ends on "सूरज कितना दूर है?"). |
| Realism | **6** (6) | Villagers and Sun good; the toddler reads stylised, the Earth cluster is blobby, road clip's Earth/Sun lighting is inconsistent. |

Only Hook and Story/Voice-wording reach 7; **no axis reaches 8.**

## Gates
- **Physics + realism/contact (clips 1–7):** `qa/clip-gates.md`. No re-roll was required by my pass; every stylised clip carries the on-screen "AI VIDEO · चित्रण…" tag. The reviewers still rate the toddler and Earth cluster below benchmark. **I did not re-roll any clip** (I cannot generate them; they come from you).
- **overlay-lint:** 0 findings at 0.25 s steps (240 samples). At 0.1 s steps (600 samples) one finding remains: the end card's avatar vs the AI tag at t = 55.3 s during the card's 0.5 s entrance (deliberate, transient). An earlier 0.1 s finding (honesty chip overshoot past x 146) was fixed.
- **Safe zone:** measured by `overlay-lint` (x 146–922, y 138–1540). The reviewer reports a four-line caption at ≈ 43–46 s reaching y ≈ 1550; I did not measure caption height in the lint's caption box beyond the band check, so treat that as **open**.
- **Mute test / layout:** frames at 24 times viewed; no typo seen by me or either reviewer.
- **Voice QC:** per-take Whisper gate, pause injection (9 pauses), `voice_pause_report` (silence 33 %, a stop ≥ 0.4 s every 4.6 s), earshot on the voice alone and on the final cut. **Not listened to.** The requirement to hear g3, g6, g7, g8 by ear was **not met**: I cannot play audio.
- **Final-frame echo:** the last 0.8 s dissolve to the opening Sun (separate untouched element showing frame 0 of the hook clip); the brand card stays on top.
- **Clip 7:** played at 1× (as you asked), wide → close-up cut at 5 s, last frame held under the end card.
- **Deliverable spec:** 1080×1920, 30 fps, H.264 CRF 18, +faststart, 60.00 s, −14.2 LUFS, stereo.

## What is left (in order of effect)
1. **Your decision:** add a spoken "लाइक, शेयर और सब्सक्राइब करें, nerdlogic dot co को" to the last group (the brief's script has none; the repo's Hindi-YouTube rule asks for it). Needs one re-voiced take (g10) and a re-time.
2. **Re-roll (by you in Grok):** the toddler (stiff/cartoonish), the Earths-in-Sun clip (blobby, ~40 Earths instead of 109), the road clip (Sun never grows, Earth lit from the wrong side).
3. **Mine, next pass:** keep captions ≤ 3 lines with the bottom ≥ 40 px above y 1536; separate the AI tag from the brand card; make the hook headline differ from the caption; enlarge the equation and the honesty chip; add motion to units and bars scenes.
4. **A human listen** to g3, g6, g7, g8 (and the whole mix).
5. "Hanuman's Leap" benchmark is not in the repository; no side-by-side comparison was possible.
