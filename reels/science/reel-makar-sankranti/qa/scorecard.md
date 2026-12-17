# Scorecard — reel-makar-sankranti ("Makar Sankranti is 15 Jan, not 14 Jan")

Final file: `reel.mp4` — 60.00 s, 1080×1920, 30 fps, H.264 (CRF 18), AAC stereo, −14.0 LUFS, −1.2 dBTP, ~24.4 MB (<100 MB).
**Nothing has been posted or uploaded anywhere (build only).** Voice and Mix were **not auditioned** (no audio playback in this environment); they are scored from measurements only.

## Review history
1. Review 1 (render 1): Hook 8 · Story 6 · Motion 7 · Voice 6 · Mix 7 · Polish 6 · Realism 6 — not shippable.
2. Review 2 (render 2): Hook 8 · Story 6 · Motion 8 · Voice 7 · Mix 7 · Polish 7 · Realism 6 — not shippable (voiced holiday claim unverified; unreadable drift note).
3. Fix pass (creator decision: remove the holiday claim from the AUDIO): g2 re-recorded without it, new g7b (the "moment drifts ~6 h a year" line) and g9 recorded with long-word text so every take passes the ≤3.6 words/s gate; scene 3 redrawn without a holiday stamp; new scene 9b (drift strip); recap card moved earlier.
4. Review 3 (fresh independent reviewer, render of commit `b661fe90`): **Hook 7 · Story 8 · Motion 8 · Voice 7 (proxy) · Mix 8 (proxy) · Polish 7 · Realism 8**; "SHIPPABLE: yes, conditional on one native-ear check".
5. After review 3 I made small fixes (see "Changes after review 3") and re-rendered (commit `63c78e3b`). The same independent reviewer re-verified the changes on fresh frames: **Hook 8 · Story 8 · Motion 8 · Voice 7 (proxy) · Mix 8 (proxy) · Polish 8 · Realism 8** — see "Final re-score" below.

## Scores (7 axes) — independent reviewer, render `b661fe90`
| Axis | Score | Basis |
|---|---|---|
| Hook | 7 | Voice starts at 0.00 s; frame 0 composed, but the 14 was only struck at ≈2.3 s, so the first ~2 s asked nothing. **Fixed after review (strike now ≈1.1–1.4 s with a wobble before it).** |
| Story / script | 8 | Clean cause chain: Sun enters after sunset → panchang date 15 → day length +12 min → 24° drift → 6 h/yr moment drift → question CTA. No holiday claim anywhere. |
| Motion | 8 | No 2 s window below frame-diff 1.0; every 0.5 s window > 0.35 (caption band masked); `change-cadence` 0 stretches > 2 s (longest gap 1.25 s). |
| Voice (proxy) | 7 | Per take: words/s 2.67–3.50 (all ≤3.6); Whisper coverage within 0.93–1.08; pronunciation terms 80.6–100; speaker similarity 0.958–0.978; OmniVoice speed 1.0 cloned from the one liked take. **Not heard.** Risk words for a native listener: "सुबह संक्रांति" (g3), लोहड़ी, इकतीस, उन्नीस, नर्डलॉजिक. |
| Mix (proxy) | 8 | −14.0 LUFS, −1.2 dBTP, LRA 1.6 LU; voice over music + SFX on voiced frames: median 23.1 dB, p10 20.5, min 13.9 (targets ≥19 / ≥13). Earshot: "close", 19/23 metrics in range, 0 critical, 1 major (salient-hit density 2.00/s vs 1.86), realness 0.66. |
| Polish | 7 | System consistent; collisions and micro-text below. Recap card now readable ≈2.7 s; roundel/handle/buttons ≈4 s. |
| Realism | 8 | AI-clip footage reads real; no hand/string/contact artefacts found; clips disclosed on screen + caption. |

## Axes below 8 and the single blocker
- **Voice (7) is the single blocker to "all ≥ 8".** Nothing visible or numeric is wrong (all gates pass), but a score of 8 for a Hindi voice cannot be proven without a native-ear listen. **Exact next step:** have a native Hindi speaker listen once to `audio/voice.wav` (or the first 30 s of the MP4) and check g3 "सुबह संक्रांति", लोहड़ी, इकतीस/उन्नीस, नर्डलॉजिक and the "इसीलिए आसमान में पतंग" connective. If a take is off, re-roll only that group: `RETRY=g3 python3 voice/build_voice.py`, then `python3 tools/make_timing.py && bun tools/cuts.mjs`, re-render, `python3 tools/finish.py`.
- Hook and Polish (7 each at review 3) were addressed after the review; see below. They need a re-score before they count as 8.
- **No clip needs a re-roll.** Optional (lantern clip, 13–18 s, nearly still by 17–18 s). Exact prompt if you want to replace it: "Realistic vertical 9:16 shot, Indian rooftop at golden-hour dusk, many paper sky lanterns and a few kites rising, warm sun low on the horizon, gentle handheld drift, no text, no people close-up." (Not uploaded to any Drive folder: build-only, nothing was sent outside the repo.)

## Defect list from review 3 and status
| # | Severity | Defect | Status |
|---|---|---|---|
| 1 | major | g3 "सुबह संक्रांति" pronunciation unconfirmed (needs a native listen) | **open — creator** |
| 2 | minor | "संक्रांति की मिठास" tag overlapped the CAVEAT plate header at 47.3 s | fixed (plate enters 0.3 s later) |
| 3 | minor | drift-strip labels crossed by dashed lines | partly fixed (cream halo on date labels); the leap-jump connector still crosses a label edge |
| 4 | minor | scene 6 "+12 मिनट" label appears after the voice says it | open (cosmetic) |
| 5 | minor | micro-text small at 360 px (½ cells, scene-4 sublabels, CAVEAT body, footnote, AI tag) | open |
| 6 | minor | recap card an empty skeleton for ~0.4 s | fixed (row 1 preloaded) |
| 7 | minor | headline "6 घंटे विलंब से" omits spoken "लगभग" (strip labelled ≈) | accepted |
| 8 | minor | cover mixed the digit 14 with the word पंद्रह | fixed (cover now "संक्रांति 14 नहीं, 15 को!") |
| 9 | minor | counter shows 9h33m while voice says 10h19m (count-up) | accepted |
| 10 | design | "इसीलिए आसमान में पतंग" connective reads loosely after the drift scene | open — needs a g8 voice re-take (creator call) |

## Gates (final)
- **Voice:** OmniVoice clone, speed 1.0, no tempo change or pause cutting; all takes ≤3.6 words/s; Whisper coverage 0.93–1.08; terms ≥80. g7b/g9 were rewritten with longer words because short-word text read at 3.8–4.1 words/s at the same syllable rate.
- **Cadence:** `change-cadence` 0 stretches > 2 s (longest 1.25 s). `overlay-lint`: 69 findings, 67 inside scene-cut wipes (deliberate); the other 2 are the calendar-card JAN labels at t=0 (rotation bounding boxes, no visible collision).
- **Layout:** content inside x 150–918 (drop shadows reach ≈x926–932), caption band y ≈1375–1520, bottom 20 % clear.
- **End card:** nerdlogic roundel (dark circle, green </> atom, never a personal photo) + @nerdlogic.co + LIKE / SHARE / SUBSCRIBE + recap card + "AI-GENERATED CLIPS · SOURCES IN CAPTION", checked by eye on frames.
- **Facts:** 17:45 sunset, ≈21:10 entry (sources 21:06–21:14; my own sidereal calculation ≈20:56), Delhi day 10h19m → 10h31m (+12 min, ≈30 s/day average), 24° ≈ 24 days, ≈1° per 72 years; drift chain from the sidereal year 365.25636 d. No government-holiday claim in the audio, graphics or caption. **13 Jan re-checks are in `research/sources.md` ("RE-CHECK ON 13 JAN 2027").**
- **Deliverables:** `cover.png` (4 words), `caption.md` (Hindi + English, exactly 5 hashtags, Facebook caption 236 chars < 250, alt text 759 chars, YouTube Shorts sheet with like/share/subscribe), `research/sources.md`.

## Changes after review 3 (re-rendered; see the re-score section)
Hook: the 14 is struck at ≈1.1–1.4 s instead of ≈2.3 s, after a small wobble. Caveat plate delayed 0.3 s (no overlap with the tag). Recap card opens with row 1 filled. Cover digits consistent.

## Known headroom
Voice and mix not heard; scenes 7–9b (27.7–45.3 s) are 17.5 s of diagram with no footage; the lantern clip is nearly still by 17–18 s; earshot salient-hit density is still 2.00/s (thinning the arp tin and cell clicks changed nothing, so it is probably counting speech onsets).

## Final re-score (independent reviewer, final render `63c78e3b`)
| Axis | Score |
|---|---|
| Hook | 8 |
| Story / script | 8 |
| Motion | 8 |
| Voice (proxy) | **7** |
| Mix (proxy) | 8 |
| Polish | 8 |
| Realism | 8 |

Verified on fresh frames: 14 wobbles from 0.25 s and is struck by 1.4 s, the 15 is circled at 1.8 s and the "कैलेंडर ग़लत नहीं" plate is in by 2.6 s; no tag/CAVEAT overlap at 47.1–47.7 s; recap row 1 shows from the first end-card frame and all four rows are readable from ≈57.3 s to 60 s (≈2.7 s); roundel, @nerdlogic.co, LIKE/SHARE/SUBSCRIBE, 15 जनवरी stamp, no personal photo; regression frames at 8.5, 21.5, 31, 40, 51 and 58.8 s clean. The reviewer did not re-run the motion frame-diff on this last render (the earlier render passed it, and `change-cadence` reported 0 stretches > 2 s on this page).

**Voice is the only axis below 8, and it is a single blocker: no one has listened to it.** All measured gates pass (every take ≤3.6 words/s, Whisper coverage 0.93–1.08, terms ≥80, speaker similarity 0.958–0.978). Note on the field names in `audio/qc3.json`: `ratio` is the Whisper text-match ratio with its own gate of ≥80 (the lowest take is 87.0); coverage is a separate figure and is inside 0.93–1.08. Exact next step is under "Axes below 8" above (native-ear check of g3 "सुबह संक्रांति", लोहड़ी, इकतीस/उन्नीस, नर्डलॉजिक and the "इसीलिए आसमान में पतंग" connective, then re-roll only a failing group with `RETRY=gN python3 voice/build_voice.py`).

**Verdict:** no visual, fact or numeric blocker. Ready to post **only after** that one listen (and the 13 Jan re-checks in `research/sources.md`). Nothing has been posted.
