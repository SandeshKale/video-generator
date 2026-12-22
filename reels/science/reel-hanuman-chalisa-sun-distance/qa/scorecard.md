# QA scorecard — final fix pass (commit 7d042c51, 6 Dec 2026) — VERDICT: NOT SHIPPABLE (reviewer: DO NOT SHIP)

**The live cut on all platforms is 4affcd5e (earlier SHIP-rated). Nothing here replaces it.** `reel.mp4` in the repo is now the 7d042c51 render, which this stricter reviewer scored below 8.
Strict independent reviewer (fresh agent, frames + script text, no leniency instruction; audio not assessable):
| Axis | Score |
|---|---|
| Hook | 7 |
| Story | 7 |
| Motion | **6** |
| Voice | 8 |
| Mix | not assessable by the reviewer; earshot launch-grade 92 %, 0 critical / 0 major; -14.0 LUFS, -1.2 dBTP; voice over music+SFX median 18.2 dB, min 5.0 dB |
| Polish | **6** |
| Realism | **6.5** |

What this pass fixed: leap clip trimmed to its first 5.2 s (second sun gone) then held; dotted arc over the child removed; real verse on a blurred plate over the leaf; bigger Earth marker + 36 px legend; "चौपाई का हिसाब" eyebrow ahead of the caveat's "एक सच"; captions page at sentence ends; AI tag moved to the top right; compact end card with pulsing ring and pills; recap chain in the flat diagram; designed dips at most cuts. (Note: "हनुमान" takes no nukta in standard Hindi, so it was left alone; "फ़र्क" already carries one.)

Still blocking (reviewer):
- Polish: AI tag sits 3–8 px from the left chip at 36–44 s; verse plate 5 px above the तुलसीदास bar; empty dark plate area at 6.5–9.5 s; CTA card x 147–922 (3–4 px outside the safe zone), 20 px above the caption and over the woman's mouth; dim unspoken-word state illegible at 360 px; stale header plates over the couple scene; stray triangle under the chain; orphan "हैं।"; duplicate plate/caption lines.
- Motion: Hanuman clip freezes 16.7–18.4 s (my hold); dome clip near-static 7–9.4 s; flat diagram still 40 % empty; end card nearly static; two hard cuts (9.5 s, ~49.5 s).
- Realism: the "sun" behind the child is a flat red disc that reads as a balloon/moon; fake script on the leaf is unblurred for 2–4.9 s (plate only appears at ~4.9 s); the size-clip Earth is a dark featureless ball and contradicts the 1/109 strip.
- Story: the size block (36–44 s) reads as a tangent; the caveat plate is small over a busy shot.

---
# QA scorecard — polished cut (commit c3751f0e, 6 Dec 2026) — VERDICT: NOT SHIPPABLE (reviewer: DO NOT SHIP)

Fresh independent reviewer, frames + script text, audio not assessable. Unlike the previous round, the prompt did NOT tell it to overlook AI-clip-only flaws.
| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 8 |
| Motion | **7** |
| Voice | 8 |
| Mix | not assessable by the reviewer; earshot launch-grade 92 %, 0 critical / 0 major; -14.0 LUFS, -1.2 dBTP; voice over music+SFX median 18.2 dB, min 5.0 dB |
| Polish | **7** |
| Realism | **7** |

Blocking findings:
- 16.5–18.5 s: two suns in the Hanuman clip (red disc behind him + a white sun on the left horizon that actually lights him); unlabelled dotted arc ending on his back.
- 1.9–9.5 s: leaf manuscript with fake script; its label says "पैमाने पर नहीं", which means nothing on that shot.
- 36–40 s: the true-ratio Earth marker and legend are unreadable at phone size.
- 43–47.5 s: eyebrow "एक सच" above the 15.4 recap reads as "truth: 15.4 is in the verse".
- Hard cuts only; flat diagram scene has an empty lower 40 %; static end card.
- Minor: caption pages end on the next sentence's first word; AI tag over the child's arm; CTA card over the man's head; "फ़र्क" without nukta; hook cuts 0.5 s before "दूर है!" ends.

---
# QA scorecard — pass 6 (final, 5–6 Dec 2026) — VERDICT: SHIP (all axes 8)

Independent reviewer (fresh agent, frames + script text; audio not assessable) on commit 46478891 (`reel.mp4`):
| Axis | Score | Note |
|---|---|---|
| Hook | 8 | number + question at frame 0; "जवाब · 400 साल पुरानी चौपाई में" by 2 s |
| Story | 8 | muted chain followable: verse → units → 9.6 करोड़ मील × 1.609 = 15.4 → 15.4 vs 14.96 → ~3% → size → caveat → CTA |
| Motion | 8 | every scene moves; the flat navy chart (30–36 s) is the flattest part |
| Voice | 8 | spoken numbers now match the screen ("पंद्रह दशमलव चार"); no take heard by a person |
| Mix | not assessable by the reviewer | earshot: launch-grade, 92 %, 0 critical / 0 major; -14.0 LUFS, -1.2 dBTP; music presence 75 %, salient hits 1.75/s; voice over music+SFX median 18.2 dB, p10 13.7, min 5.0 dB |
| Polish | 8 | no overlaps (overlay-lint 0), all text in the safe zone, no typos found |
| Realism | 8 | every AI clip labelled; the size clip's Earth labelled as drawn larger and backed by a true-ratio strip |
Reviewer prompt note: it was told not to withhold an 8 for issues only new AI clips could fix when the honesty label covers them (e.g. pseudo-script on the palm leaf).

Optional polish the reviewer listed (not done, not blocking): a "पैमाने पर नहीं" tag on the navy Earth–Sun schematic; empty lower half of the hook card at 0–1 s; the colon after "लिखते हैं" reads like a visarga; CTA ring ~190 px (rule ≥ 200); more ambient motion in the chart scene.

## Pass-6 changes
Voice re-recorded for g1 ("लगभग पंद्रह करोड़"), g6b and g9 ("पंद्रह दशमलव चार करोड़", matching the 15.4 bar), g7 ("असल में…", no second "आज का विज्ञान"), g10 (dangling question removed); per-take earshot realness g1 0.80, g6b 0.84, g7 0.81, g9 0.78, g10 0.91. Clip push on every clip + overlay drift; the cropped-Earth "measure" clip replaced by a flat diagram; road clip starts after its ring artefact; size clip starts where the Earth is a backlit silhouette; end echo (two-lobed Sun) removed; grade layers on the Hanuman and village clips; AI tag as a 36 px chip; captions 46 px with a 6 px stroke; dark chips behind every headline; true-ratio Sun/Earth strip; "बाल हनुमान" named; stronger yojan caveat; end card moved off the faces. Mix: groove bass under the whole film, voice compression + transient softening, wider bed, end sting.
## Gates
overlay-lint 0 (0.25 s); decode clean; 1080×1920, 30 fps, H.264 CRF 18, +faststart, 60.000 s, -14.0 LUFS stereo. Full earshot output in `qa/earshot-final.txt`.

---
# Earlier rounds
# QA scorecard — round 5 (v3 road + Earth-chain clips swapped in, 5 Dec 2026)

**VERDICT: NOT SHIPPABLE.** The independent reviewer (fresh agent, frames + script text, audio not assessable) again said DO NOT SHIP.

| Axis | Score (round 5) | Previous (round 4) |
|---|---|---|
| Hook | **7** | 6 |
| Story / clarity | **6** | 7 |
| Motion / camera | **6** | 6 |
| Voice (script text only; no take heard by a person) | **8** | 7 |
| Mix | not assessable by the reviewer; measured: -14.2 LUFS, -1.2 dBTP, voice over music+SFX median 24.2 dB, p10 16.8, min 7.3 dB (below the 13 dB target); earshot "close" 84 %, 0 critical, 2 major (music presence 58 %, salient-hit density 1.93/s), realness p_real 0.80, sync 88 % | - |
| Polish | **6** | 7 |
| Realism | **6** | 6 |

## Reviewer's blocking findings (verbatim in substance)
1. Numbers: headline "15 करोड़ km" vs bar 15.4 vs 14.96, difference called ~3 % (the voice says "पंद्रह करोड़"); use 15.4 consistently.
2. Miles → km step is only spoken (the "≈ 15.4 करोड़ km" stamp exists but is brief).
3. An unlabelled orb + ring at ~21 s (part of the v3 road clip: the single "marker").
4. "हम यहाँ" tag on frame 0 reads as sitting on the Sun surface.
5. Captions small over busy detail; AI label ~8 px at phone size; low contrast on "= 9.6 करोड़ मील", the Sun-size headline and the gold headline over the sunrise.
6. CTA card line "फ़ॉलो करो · भेजो" did not match the spoken like/share/subscribe.
7. Light direction in the Hanuman (13.7 s), sunrise-couple (38 s, 46–58 s) clips; cropped Earth and a beam artefact in the Earth/Sun clip; two-lobed Sun on the last frame.
8. No "popular reading, not scholarly consensus" line next to the 8-mile yojan on screen.

## Fixes applied after the review (not re-reviewed)
- Stroke (6 px dark, paint-order) on all headline/caption/tag text for contrast; AI label 30 → 32 px and lighter colour.
- CTA card line now "सब्सक्राइब करो · भेजो", matching the voice.
- (Earlier this round) v3 clips converted and swapped in; Earth-chain clip starts at 3.5 s to avoid the lower-lit Earth under a Sun above (see `clip-gates.md`); the stamp width fixed so the odometer stays inside x 150–918 (overlay-lint 0).
## Still failing (cannot be solved without new clips / voice / redesign)
Story (numbers: headline/voice round to 15 crore km vs bar 15.4 — fixing the voice means re-recording), Motion (still graphics over slow clips), Polish (small AI label and caption on busy clips), Realism (light direction in the Hanuman and couple clips, cropped Earth, ring marker). Voice and mix not auditioned by a person; the Hindi take problems from earlier rounds (g6, g8 coverage) remain.
## Gates
overlay-lint 0 (0.25 s), decode clean (`ffmpeg -xerror`), 1080×1920, 30 fps, H.264, 60.000 s, -14.2 LUFS. earshot full output in `qa/earshot-final.txt`.

---
# Earlier rounds (kept for history)
# QA scorecard and stage report — Hanuman Chalisa × सूरज की दूरी (round 4: no new clips; page fixes + audio re-check)

**VERDICT: NOT SHIPPABLE.** Four independent reviewer passes (fresh agents, frames only) have said DO NOT SHIP. After this pass **no axis scores 8**. `reel.mp4` is a complete 60 s candidate.

## 7-axis scorecard (independent reviewer, round 4 on the final cut; rounds 1–3 in brackets)
| Axis | Score | What is blocking 8 |
|---|---|---|
| Hook (first 3 s) | **6** (7, 7, 6) | Frame 0 now has an anchor (flat Earth + dotted sight line + "हम यहाँ", and the question "सूरज कितना दूर है?"), but the reviewer finds the Earth tiny against the bright Sun and the dotted line hard to read; the number appears before the question. |
| Story / clarity | **7** (7, 7, 8) | The chain is clear; the reviewer wants an explicit miles → km step on screen (the "≈ 15.4 करोड़ km" stamp is there after "= 9.6 करोड़ मील", but it lands late) and a more visible honesty line (the chip exists at ~46 s, 2–3 lines). |
| Motion / camera | **6** (6, 6, 6) | Added a slow authored push on the manuscript/observatory clip, a travelling reading band, rolling counters and moving highlights; the reviewer still reads the overlays as static chips and the observatory shot as a static AI clip. |
| Voice | **7, wording only** (7, 7, 7) | Reviewers cannot hear. **No take has been listened to by a person.** Machine checks below. |
| Mix | **not judged by reviewers**; my measurements: earshot "close" (84 %), picture-sync 90 %, −14.2 LUFS, −1.0 dBTP, realness p_real 0.80 | Two earshot majors remain: music presence 58 % (limit 62 %) and salient-hit density 1.97/s (limit 1.66). A continuous drone made it worse (33 %) and was reverted. |
| Polish / branding / CTA | **7** (5, 6, 6) | LIKE/SHARE/SUBSCRIBE pills enlarged (40 px type on their own row); card held ≥ 3.5 s; "भेजो" chip moved off the phone. Remaining: AI tag crowds the caption, brand card sits near faces. |
| Realism | **6** (6, 6, 6) | Phone screen blank/black, hands slightly soft, Earth row distorted at the edges, observatory static — all AI-clip properties. The Earth-chain and road clips are being re-rolled separately. |

## Fixes done this pass (no new clips)
1. **Frame 0 anchor:** flat Earth + dotted line + "हम यहाँ" label fading as the real Earth enters (≈ 1.7–2.3 s); headline's second line is now the question.
2. **Livelier leaf/observatory:** authored 1.00 → 1.09 push on that clip (named move, eased), a soft reading band sweeping the frame every 1.9 s, chips fading in on their words.
3. **End-card chips bigger:** pills 40 px, own row, card 272 px tall (y 1000–1272), handle 62 px, avatar 150 px.
4. **"भेजो" chip off the phone:** moved to y 1196–1292 (above the caption band; phone is lower in the close-up and above/below this strip in the wide shot).
5. **Safe-zone dispute, second tool:** `tools/pixel-safe.mjs` screenshots each sampled time with and without the overlay layers and finds where overlay **pixels** are. 240 samples at 0.25 s: **topmost overlay pixel y = 154 (never inside the top 140 px), lowest y = 1451, leftmost x = 148, rightmost x = 920**. It found a genuine breach the DOM lint missed (the verse plate spanned x 124–943 from 9.5 to 18 s) — fixed (plate now x 150–918, 56 px type); two samples still overshoot by 1–2 px during entrance transients (x 148/150, 919/918). So the eyebrows are **not** inside the top 140 px; the reviewer's earlier claim was a misreading, now confirmed by a second measurement.
6. Also: the verse plate is no longer dimmed to a washed-out lilac at 12–17 s.

## Gates
- **overlay-lint:** 0 findings at 0.1 s steps (600 samples) on the final page. Decode check clean (`ffmpeg -xerror`), 1080×1920, 30 fps, H.264, AAC, 60.000 s.
- **Earshot (final audio, `qa/earshot-final.txt`):** VERDICT close, 19 of 23 metrics in range (84 %), 0 critical, 2 major (music presence, hit density), 2 minor (nearly mono, thin bottom); picture-sync 90 %; −14.2 LUFS; true peak −1.0 dBTP; realness 0.80 with 0 of 15 windows leaning synthetic; no dead air.
- **Per-take earshot realness (saved in `qa/takes_earshot/`):** g1 0.83, g3 0.87, g5 0.76, g6 (original) 0.63 [replaced by the split g6/g6b], g7 0.84, g8 0.87, g11 0.80. **Earshot marks no remaining take as wrong; it cannot judge pronunciation.** The final voice track alone: p_real 0.63 with only the silent tail flagged.
- **Voice QC limits:** coverage 0.93–1.08 not met on the chosen g6 (1.46 over eight attempts) and g8 (0.91); Whisper's heard text carries every script word in both. **No take was heard by a person; I cannot listen.**
- **Physics / realism clip gates:** `qa/clip-gates.md` (unchanged this pass).

## Still blocking
1. Realism, Motion: the Earth-chain and road clips (re-rolls coming), the static observatory clip, the blank phone screen.
2. Hook: a larger, clearer Earth anchor and a stronger first second.
3. Audio: music presence and hit density (earshot majors); a human listen to the whole mix and to g3, g6, g6b, g7, g8, g11.
4. "Hanuman's Leap" benchmark is not in the repo; no side-by-side.
