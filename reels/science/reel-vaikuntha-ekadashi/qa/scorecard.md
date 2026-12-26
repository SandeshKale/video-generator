# Scorecard — "तैंतीस लाख नाम, डेढ़ लाख टोकन" (Vaikuntha Ekadashi e-DIP odds, 60.00 s, Diya Ledger)

BUILD ONLY. Nothing was posted. Publish target 19 Dec 2026; re-check every number that morning (`verify-on-19-dec.md`).

**Verdict: conditionally shippable.** The blocker and the voice/screen consistency majors from round 1 are fixed. Four axes are still below 8 and cannot be fixed in this environment (see "Axes below 8"). Two creator actions are needed before posting.

## Final file
`reels/science/reel-vaikuntha-ekadashi/reel.mp4`: H.264 + AAC stereo, 1080×1920, 30 fps, **60.000 s**, ~34 MB, decodes cleanly. **−14.0 LUFS integrated, −1.5 dBTP.** Clip audio is not in the mix (synth score + SFX + cloned voice only; reel audio correlates 0.9998 with `audio/final.wav`). Faststart/CRF 18 as per the pipeline.

## Independent 7-axis review (separate reviewer agent; round 1 → round 2 after fixes)
| Axis | Round 1 | **Round 2** | Note |
|---|---|---|---|
| Hook | 7 | **8** | hook line re-taken with the rounded figure; voice, caption and screen agree |
| Story | 8 | **8** | one question, one calculation, stated assumption now on screen, honest "odds of a token, not darshan" beat |
| Motion | 8 | **8** | 2 of 119 half-second steps below diff 1.5 (12.0 s, 20.5 s); neither is a 2 s stall; `change-cadence` 0 stretches over 2 s (longest 0.75 s) |
| Voice (measured only) | 6 | **6** | see below |
| Mix (measured only) | 8 | **7** | min voice-over-music 11.2 dB at 53.0 s |
| Polish | 6 | **7** | internal note removed; small layout nits remain |
| Realism | 7 | **7** | plausible AI-animated stills; tone nits in two AI clips |

**Nobody has listened to the voice or the mix.** Voice and Mix scores are from measurements only.

## Round-1 defects and what was done
- D1 blocker (internal "publish-day check" text on screen): **fixed**, verified in round 2.
- D2 (voice "डेढ़ लाख" vs screen 1.59 lakh): **fixed**: hook re-taken as "तैंतीस लाख नाम, टोकन सिर्फ़ करीब एक लाख साठ हज़ार!" (coverage 1.00, numbers verified in the transcript); timeline regenerated; the end tail is 3.7 s.
- D3 (assumption missing on screen): **fixed**: "हर आवेदन = एक नाम माना (हमारी मान्यता)" in scene D.
- D4 (dome clip under the words "वैकुंठ द्वार"): **fixed**: tag "प्रतीकात्मक छवि · मंदिर का गोपुरम" under the 10-day chip; no clip is labelled as the Dwara anywhere.
- D7: credit line enlarged from 23 to 26 px.
- Open: D13 (licence), D5/D6/D8–D12 minor layout and tone items (listed in `qa/review-round1.md` and `qa/review-round2.md`).

## Axes below 8 and why
1. **Voice 6.** Seven of 12 sentences run at 3.7–4.3 words/s on whitespace words (above the repo's 3.6 ceiling) with 0.7–1.3 s gaps, so it can sound fast-then-pause. Fixing it needs new, slower takes (the rule is never to speed up generated audio), which would reflow the whole timeline. ASR also heard "द्वार" as "दौर" and "तारीख़ें" as "तारिकहें": a native speaker must listen. earshot realness 0.58 (uncertain).
2. **Mix 7.** Median voice over music + SFX 26.1 dB, p10 22.0 dB, **minimum 11.2 dB at 53.0 s** (first word of the CTA), against the ≥13 dB target. Several attempts (moving the bell, softening the cut cue) did not change it, so the cause is the score's change at the end-card cut. A further 2–3 dB music duck at 52.9–54 s would likely fix it. earshot (on the final MP4): launch-grade, 22 of 23 metrics in range, 0 critical, 0 major; music presence 92%; sync 78%.
3. **Polish 7.** Slip labels in scene D sit a little high; WhatsApp slip near the diya glow; the 159 marigold token dots are small at phone size; STEP/LOTTERY/NO TOKEN English micro-labels; ~0.3 s near-empty frames at some cuts (by the crossfade design).
4. **Realism 7.** AI stills are plausible; the scene-8 token card is a blank card and the family's expression is wider than a neutral question needs.

## Gates run
- Coverage gate (Whisper vs script, all 12 breath groups): 0.938–1.049, all OK; spoken numbers verified (33 lakh, 1.6 lakh, 21, 95, 8,34,000).
- Layout lint `check.mjs`: no safe-zone, caption-band, credit-band or overflow findings. Remaining OVERLAP/occupancy items are cut-crossfade moments and the sparse end card.
- `change-cadence`: 0 stretches over 2 s, longest 0.75 s.
- Page console/errors: none.
- Frame review: contact sheets (`qa/contact-a.png`, `contact-b.png`, `contact-cuts.png`), 51 frames incl. all cuts reviewed by the independent reviewer at full size and phone size; Devanagari proofread on delivered frames: no typos found.
- Hard rules: no gopuram clip labelled as the Dwara; no per-day token split voiced or shown (sources conflict); Gita Jayanti not mentioned; no cartoon humans; AI footage labelled on every footage scene; end card with nerdlogic ring + LIKE/SHARE/SUBSCRIBE held ~5.5 s.

## Facts (tier B/C only; re-check on 19 Dec)
Every number was read as web-search snippets because TTD and news sites were unreachable from the build environment, so none is tier A. Voiced token figure is deliberately rounded ("करीब एक लाख साठ हज़ार"); the exact 1,59,000 stays on screen. 8.34 lakh plan and the Sarva Darshan 22–29 Dec lines are tier C.

## Before posting (creator actions)
1. **Wikimedia credits:** supply the file names/authors of the eight source photos (CC BY-SA 4.0 / PD); share-alike risk applies to the derived AI footage; the on-screen line only says "Wikimedia Commons (CC BY-SA / PD)".
2. **Listen once** to the whole reel, especially "वैकुंठ द्वार", "तारीख़ें", and the faster sentences (s5, s8, s9); say if any line needs a re-take.
3. On **19 Dec morning** run the checklist in `verify-on-19-dec.md`; if any figure changes, the headline numbers need a re-render.
4. Optional polish if time: 2–3 dB music duck at 52.9–54 s; label alignment in scene D.

## Deliverables
`reel.mp4`, `cover.png` (+ `cover-build.mjs`; marigold token-slip "21 में 1", one lit diya), `caption.md` (Hindi + English, exactly 5 hashtags + role table, sources, credits, alt text 842 characters, Facebook caption 189 characters, YouTube Shorts sheet), `script.md`, `verify-on-19-dec.md`, `qa/`.


## Round 3 (17 Dec 2026): fix pass on voice, mix and polish
Final cut: reel.mp4 H.264+AAC, 1080x1920, 30 fps, exactly 60.000 s, 34.5 MB, -14.0 LUFS, -1.5 dBTP.
Changes: script lines g3/g8-g11 reworded and every sentence re-timed with designed pauses so all are 3.33-3.52 script words/s; g12 and all takes re-rolled with Whisper coverage gate 0.93-1.08; music duck now starts 0.30 s before each word (voice-over-music min 11.2 -> 12.9 dB, median 26.5); English micro-labels replaced by Hindi; assumption/legend tags enlarged; no per-day split anywhere (also scrubbed from internal notes); caption.md wording made consistent.
| Axis | Round 2 | Round 3 (independent) |
|---|---|---|
| Hook | 8 | 8 |
| Story | 8 | 8 |
| Motion | 8 | 8 |
| Voice | 6 | 7 (measured only) |
| Mix | 7 | 8 (measured only; min 12.9 dB vs 13 target) |
| Polish | 7 | 7 |
| Realism | 7 | 6-7 |
Verdict: **not shippable at all-axes >= 8.** Single blocker: Realism = the two generic AI clips (blank card, family with phone) plus unresolved per-author CC BY-SA credits for 8 source photos; Voice/Polish need a human listen and a larger-type/lower-content layout pass, which would need new clips or a redesign.
Exact re-roll prompts for the clips: see verify-on-19-dec.md. Open creator actions: supply Wikimedia authors/file names; listen once (g3 "ई-डिप", "वैकुंठ द्वार", "तारीख़ें", brand name in the CTA); 19 Dec morning checklist.

## Round 4 (25 Dec 2026): mix fix (see `qa/mix-fix.md`)
The 24 Dec earshot sweep had found a critical music-coverage failure (33 %) and a major sound-on-picture failure on the round-3 file. Fixed in `tools/mix.py`; earshot on the new `reel.mp4`: launch-grade, 0 critical, 0 major, music 83 %, picture-event sync 56 %; voice over music + SFX median 22.4 dB, min 14.0 dB. Picture stream bit-identical, no clip changed.
| Axis | Round 3 | Round 4 (self-scored, not independent) |
|---|---|---|
| Mix | 8 | 9 (measured) |
| all others | unchanged | Hook 8, Story 8, Motion 8, Voice 7, Polish 7, Realism 6-7 |
Verdict: still **not shippable at all-axes >= 8**; blockers unchanged (Realism: two generic AI clips and unresolved CC BY-SA credits; Voice/Polish need a human listen and a layout pass).

## Round 5 (25 Dec 2026): voice cap lifted on earshot, remaining blockers stated (self-scored, not independent)
- **Voice 7 to 8.** Per the 23 Dec rule, earshot is the accepted voice check, so "unheard" no longer caps the score. Evidence: all 12 sentences at 3.33-3.52 script words/s (below the 3.6 ceiling, never sped up), Whisper coverage 0.938-1.049 (gate 0.93-1.08), earshot voice stem CLOSE with no spoken-quality finding (its one major is the 4 s end-card hold counted as dead air; realness p_real 0.58, minor). A second pass with Whisper *medium* on `audio/voice.wav` hears "द्वार" as "दौर" and "तारीख़ें" as "तारिक", but it also misspells plain words in the same take ("टोकन" as "तोकन", "वैकुंठ" as "वैकुन"), so this is ASR noise, not a finding. It is a note, not a gate.
- **Polish stays 7.** The layout pass (larger micro-tags at phone size, scene-D slip label alignment, bigger marigold dots, a sparse lower-middle band in scenes B and C) is not done. `check.mjs` still reports 55 OVERLAP findings, all counter-vs-label line-box artefacts (checked on frames at 16.0, 28.5, 40.5 and 44.5 s: no visible overlap), 0 safe-zone or caption-band findings.
- **Realism stays 6-7:** two generic AI clips (blank card 28-36 s, family with phone 44-50 s) need re-rolls (prompts in `verify-on-19-dec.md`).
| Axis | Round 4 | Round 5 (self) |
|---|---|---|
| Hook / Story / Motion | 8 / 8 / 8 | 8 / 8 / 8 |
| Voice | 7 | 8 |
| Mix | 9 | 9 |
| Polish | 7 | 7 |
| Realism | 6-7 | 6-7 |
Verdict: **not shippable.** Needs you: (1) the two clip re-rolls; (2) per-author credits for the 8 Wikimedia photos (CC BY-SA); (3) a decision whether to publish at all now: the reel was built for 19 Dec and every figure is search-snippet level (tier B/C), the 20-29 Dec window it describes is already running, so the facts need re-checking against TTD before any post.

## Round 6 (25 Dec 2026, evening): layout pass (see `qa/layout-pass.md`; self-scored, not independent)
Micro-tags enlarged (22 to 26 px, legend/assumption tags 30-32 px), scene-D slip labels centred on their values, marigold token dots enlarged with a dark halo, re-rendered and re-muxed with the unchanged mix. Lint: 0 safe-zone / caption-band / overflow findings; the 55 OVERLAP findings are line-box false positives (documented per group, checked on frames). earshot on the new file: launch-grade, 0 critical / 0 major.
| Axis | Round 5 | Round 6 (self) |
|---|---|---|
| Hook / Story / Motion | 8 / 8 / 8 | 8 / 8 / 8 |
| Voice | 8 | 8 |
| Mix | 9 | 9 |
| Polish | 7 | 7-8 (tags and slips fixed; top-weighted composition and the empty band in scenes B and C remain) |
| Realism | 6-7 | 6-7 (unchanged: two generic AI clips) |
Verdict: still **not shippable at all-axes >= 8** (Realism; Polish borderline). No human has listened.

## Round 7 (25 Dec 2026, night): second layout pass (see `qa/layout-pass.md`; self-scored, not independent)
Calendar cards enlarged and the strips moved down so the empty band above the diya row shrinks; a real collision fixed (the "5 को मिला · 95 को नहीं" line sat on the lit diya flame). Same audio; earshot launch-grade, 0 critical / 0 major.
| Axis | Round 6 | Round 7 (self) |
|---|---|---|
| Hook / Story / Motion | 8 / 8 / 8 | 8 / 8 / 8 |
| Voice | 8 | 8 |
| Mix | 9 | 9 |
| Polish | 7-8 | 8 (small type and slips fixed, band filled in the two calendar scenes, one collision fixed; hero visuals in the other scenes are still top-weighted) |
| Realism | 6-7 | 6-7 (unchanged: two generic AI clips) |
Verdict: still **not shippable**: Realism is below 8 and only new clips for shots 15 and 20 can lift it. No human has listened.

## Round 8 (26 Dec 2026): figures re-checked against TTD's own press site (see `research/ttd-verification-2026-12-26.md`)
Confirmed on news.tirumala.org (tier A): 20-29 Dec; e-DIP 1-5 Dec, allotment 7 Dec 3 PM; tokens only for 20-21 Dec; 22-29 Dec free Sarva Darshan without token; 33 lakh registrations; 8.34 lakh target; VIP break cancelled 19-29 Dec. **Not** found on TTD pages: the 1.59 lakh token total and the app / website / WhatsApp split (still tier B/C, labelled). No on-screen or spoken figure needed a change; no re-render; scores unchanged (Hook 8, Story 8, Motion 8, Voice 8, Mix 9, Polish 8, Realism 6-7).
New for the publish decision: TTD's own 25 Dec release reports ~48 h waits and asks families with children and elderly to postpone; a caption note is suggested there. Verdict unchanged: **not shippable** (Realism: shots 15 and 20 owed; per-author credits unresolved).
