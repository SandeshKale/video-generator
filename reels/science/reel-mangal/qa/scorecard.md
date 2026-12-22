# Scorecard — reel-mangal ("Kal raat jo laal bindu dikhega, wo taara nahi, Mangal hai")

Branch `claude/reel-mangal`. Build only; nothing was posted or uploaded anywhere. Voice and mix have **not been heard by a human**.

## Independent review (second review, on render `994c06dd`; first review on `897334e8`-era render)
| Axis | Review 1 | Review 2 | Basis |
|---|---|---|---|
| Hook | 7 | 7 | dot still ~4 px at 360 px wide; quiet first 5 s (frame diff 2.0); "मंगल" word lands 3.6 s |
| Script | 8 | 8 | one scale question, verified numbers, assumptions on screen, honest caveats |
| Motion | 8 | 8 | footage windows 9–16 frame diff in scenes 2/3/4/10; dead stretches at 41–43 s, 26–29 s, 5–6 s |
| Voice (proxy) | 7 | 7 | every take ≤ 3.6 words/s but at the ceiling; "2220" and the brand needed a prompted ASR pass; no human listen |
| Mix (proxy) | 8 | 8 | −14.0 LUFS, −1.2 dBTP, voice over music median 20.1 dB, strict min 14.2 dB; earshot launch-grade |
| Physics | 7 | 8 | Moon ≈97.5 % lit, limb direction recomputed and matching; bars proportional; ×200 exact |
| Realism | 7 | 7 | AI clips at 480p softness; all labelled; selfie faces smooth |

## Fixes made after review 2 (render `ea086dc3`+, NOT re-reviewed)
Larger pulsing dot glow, reticle line from the headline to the dot, ring contracting to the lock size by 1.5 s; scene-2 compass labels separated; chart grid, horizon and lane placeholder live from scene start; "पूरब" unified to "पूर्व"; alt text says ×200; events note says ×200. These target the Hook and Motion findings; their effect has been viewed on frames (0 / 0.6 / 1.5 / 3.7 s, scene 6 and 9) but has no independent score, so Hook and Motion are expected to be 7–8, not proven.

## Delivered file (final render)
60.000 s, 1080×1920, 30 fps, h264 + aac stereo, 12.8 MB, −14.0 LUFS, −1.2 dBTP. overlay-lint 0 findings at 0.25 s. Voice gates: `qa/voice-gates.md`. Clip gates: `qa/clips.md`. Packaging: `qa/package-check.txt` (5 hashtags, Facebook 224 chars, alt text 793, cover 5 words). End card verified by eye on frames: nerdlogic roundel (logo), @nerdlogic.co, LIKE/SHARE/SUBSCRIBE, recap rows readable > 2.5 s, no person in the slit.

## Shippable? **No — not on the bar "all axes ≥ 8".**
Single biggest blocker: **no human has heard the voice-over** (g3 "दस करोड़ चौदह लाख", g5 "एक सौ तिरानवे / दो हज़ार दो सौ बीस", g9 "बृहस्पति", g11 "नर्डलॉजिक डॉट सी ओ"); Voice cannot honestly be scored ≥ 8 until then. Secondary: Hook (7) and Realism (7) need the re-roll prompts in `qa/reroll-prompts.md` and a re-review.

## Publish-week re-checks (by 13–17 Feb 2027)
Opposition 19 Feb 21:13 IST; closest approach "around 05:30 IST ±20 min" (engines differ; the video never states it); Moon phase; Jupiter 10° from Mars; ISRO/NASA primary pages for Mangalyaan dates and the ~78 crore km path (tier B now).
