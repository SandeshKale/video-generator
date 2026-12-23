# Scorecard: "24 साल" Kalpana Chawla tribute (reel.mp4), fix rounds of 23 Dec 2026 (latest: round 4)
Branch `claude/reel-kalpana-24-saal`. Build only: nothing posted, scheduled or sent; no PR. Independent reviews: round 1 (`qa/review-independent-round1.md`), round 2 (`qa/review-independent-round2.md`), round 3 on the delivered file (`qa/review-independent.md`, commit 6de25a3b).

## Ruling applied (user, 23 Dec 2026): earshot is trusted for voice
Voice and Mix are no longer capped at 6-7 because no human listened. Justification: earshot (`qa/earshot.txt`) calls the delivered file **launch-grade, 20 of 23 metrics in range (weighted 92%), 0 critical, 0 major** (music presence 83%, sync onset on visual events 87%, time to first sound 0.06 s). Whisper coverage is 0.941-1.018 on every take (gate 0.93-1.08), no take above 3.6 words/s (g5 is the highest at 3.5), nothing sped up, −14.1 LUFS, voice over music+SFX median 27.6 dB, min 13.4 dB (gate 19 / 13). Pronunciation and pace items that Whisper/earshot measured but did not flag as critical/major are therefore not blockers. This is still a measurement-based score: **no human has listened and I do not claim one did.**

## Verdict: NOT SHIPPABLE (only Realism is below the bar: 6; bar is every axis >= 8)
| Axis | Round 2 | Round 3 | Round 4 (delivered file, commit b46200bb) |
|---|---|---|---|
| Hook | 8 | 8 | 8 |
| Story/Script | 8 | 8 | 8 |
| Motion | 8 | 8 | 8 |
| Voice | 6 | 8 | 8 |
| Mix | 7 | 8 | 8 |
| Polish | 7 | 7 | **8** |
| Realism | 6 | 6 | 6 |

**Single blocker: Realism at 32.5-40 s.** The foam sentence shows a real airliner-wing clip (the same clip as 5-10 s, standing in for a shuttle wing) with a small animated foam piece (about 40 px, visible about 1 s) that lands on the word "टकराया". The "contact lost" beat (35.7-40 s) is the third visit to the same Earth-from-orbit clip. Only new footage fixes this: re-roll prompts below (also in the Drive folder `kalpana-reroll-prompts.md` and `qa/reroll-prompts.md`). Even then the 480p AI source caps Realism near 7-8. Round 4 (polish pass: arm headline on a dark plate, larger mission-day label and cells, `7 · क्रू` on a plate, study-route year spacing) lifted Polish to 8; the reviewer verified each fix on frames of the delivered file. Realism is unchanged because no new clips exist (Drive folder checked 23 Dec: only prompts and the old stills).

## Delivered file (measured)
`reel.mp4`: H.264 1080×1920, 30 fps, AAC stereo, **60.000 s**, 45,893,321 bytes (~46 MB), clean decode. **−14.1 LUFS** integrated, LRA 4.4 LU, true peak −1.5 dBFS (ebur128 on the file). Motion gate: min frame diff 1.87 (end card), median 9.07, 0 windows under 1.5. Overlay lint 0 findings (240 samples); change-cadence 0 stretches over 2 s. End card verified by eye on delivered frames: nerdlogic atom logo, "nerdlogic.co", no personal photo, held 3.0 s. Cover `cover.png` ("24 साल कल्पना चावला", 4 words). Caption: Hindi + English, exactly 5 hashtags, Facebook caption 202 chars, alt text within 1000 chars, sources, YouTube sheet (`caption.md`).

## Semantic clip gate (mandatory pre-assembly; `scripts/semantic_clip_qc.py` from branch claude/semantic-clip-qc, 3649ace6)
Run on the 10 clips in the cut with a recorded 7-item vision review per clip (`qa/semantic-review.json`, sheets `qa/semantic-qc/`, summary `qa/semantic-qc.md`/`.json`): **9 PASS** (shot 01, 02, 03, 05, 07, 09, 12, 17, 20; notes: 05 prop blade count flickers behind blur; 07 plume's thin trail curls into a hairpin, optional re-roll; 17 soft and an odd finial; 12 fisheye POV) and **1 RE-ROLL, shot 22 (internal dissolve at ~4 s), removed from the cut**; the hook lantern (shot 01) now returns for the call-to-action instead. Shots 14 (foam reads as whipped cream) and 15 (jagged contrail) were RE-ROLL and had already been taken out; they are replaced by reused footage (the blocker above).

## Fixes made this round (no new clips)
Foam beat rebuilt as an animated tumbling piece that falls with gravity onto the wing and lands on the word (slot lengths now variable); contact-lost beat moved onto calm Earth footage; crew roll set in Devanagari on dark plates; "मिशन के 16 दिन", "7 · क्रू" and the end-card line enlarged; "आज भी ऊपर देखने वाले" scrimmed; the lantern pop at 55.0 s removed (continuous clip); counters land on the spoken words; seven lights persist through the lamp slot; sound effects re-rendered with earshot 1.0.0 (MIT, code-made) so every cue has provenance (`audio/CREDITS.md`), replacing files copied from another reel; arm wording re-voiced earlier ("सोलह दिन के उस मिशन में रोबोटिक आर्म चलाना उन्हीं की ज़िम्मेदारी थी", g4 coverage 0.982).
Voice-speed normalisation was NOT done on purpose: groups g1, g4, g5, g6, g9 carry a generation speed of 0.85-0.93 (slower, never faster) because at 1.0 they exceed the 3.6 words/s cap (g1 measured 4.27 w/s at 1.0). The rules conflict; the cap wins. Earshot flags no voice-pace issue. Disclosure kept.

## Still open (round 3 reviewer)
1. Realism blocker above.
2. (fixed in round 4) Arm headline, `7 · क्रू` and the study-route year spacing. Remaining minor: the small mono kickers (STS / CAIB labels) are ~5-6 px tall at 360 px width.
3. Launch plume 16-19 s loops into an arch and is the slowest second (optional re-roll).
4. Footage repeats: Earth three times, wing twice, lantern three times.
5. `qa/onscreen-text.txt` regenerated after this review.
6. Wording to confirm by Sandesh: the end-card tagline "विज्ञान और टेक की कहानियाँ" and "एक फ़रवरी को कल्पना चावला को याद करें" are mine.
7. Posting-day: re-check "24 years" on 31 Jan 2027; the NASA bio and CAIB report were not read first-hand (tier A NASA photo captions, tier B Wikipedia). Repo history still holds three ~95 MB intermediate renders from earlier commits (untracked now, history not rewritten).

## Exact re-roll prompts (also `kalpana-reroll-prompts.md` in the Drive folder and `qa/reroll-prompts.md`)
Required: shot 14 (foam; plus an optional delta-wing companion), shot 15 (calm straight-contrail dusk sky), and the launch plume (shot 07, optional, "rises in one straight line, never curls"). After replacing a clip: put it in `clips/`, run `tools/prep_clips.sh`, run the semantic gate, point slots 13 / 14-15 of `site/index.html` back at it, re-render (~25 min), `python3 tools/finish.py out/page.mp4 reel.mp4`, re-run the gates.


## Round 4 facts
Delivered `reel.mp4`: 60.000 s, 1080×1920, 30 fps, stereo, 45,876,141 bytes, −14.1 LUFS, LRA 4.4, true peak −1.5 dBFS, clean decode; earshot launch-grade (20/23, 0 critical, 0 major; music presence 83%, sync 87%); motion gate min 1.86 / median 9.13, 0 windows below 1.5; overlay lint 0; change-cadence 0 stretches; Devanagari proofread by the reviewer: no matra errors ("आर्लिंगटन" is a non-standard but acceptable spelling). Earshot minor flags: nearly mono, thin low end, no sound at the dips at 4.90 s and 35.73 s.
