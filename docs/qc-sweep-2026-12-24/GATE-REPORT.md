# Consolidated gate report: semantic clip QC + earshot sweep (24 Dec 2026)

Build-only audit. Nothing was posted, published or scheduled, and no reel files were changed or merged into this branch (reel branches were read with `git archive` into scratch space).
Evidence per reel (slim JSON, clip verdicts with reasons, earshot results) is in `evidence/`. Exact regeneration prompts are in `reroll-prompts.md`.

## How far to trust this (read first)
- **Reviewer = the builder (Claude), not an independent reviewer.** The user ruled out a new subagent this round.
- **Review depth:** King, Cold Supermoon and Dune were reviewed on 6-frame contact sheets (start / mid / end + 3 fastest-motion frames, about 250 px per frame). The other nine reels were reviewed on MID / fastest / END frames at about 170 px per frame. **Nothing was inspected 1:1**, so a subtle hand or face defect could be missed; every "PASS" below means "no defect seen at this depth", not "cleared at 1:1".
- **Likeness calls are not identifications.** "Real-person likeness" means one of: the reel's own notes say the clip was animated from a photo of a real person (King `script.md`, Dune `caption.md` section 7), or the clip is a photoreal portrait that looks like a documentary photo of a person. I did not identify anyone from a face.
- **"Used in the cut" is code-verified only for King, Cold Supermoon and Dune** (their `tools/build_base.py` clip maps and `build/S.json` give each clip's exact used window). For the other nine reels a RE-ROLL clip is "in the reel's clip folder"; check the assembly before calling it used.
- **Earshot:** `earshot critique` (listening models) ran on the final audio of all 12 reels, plus a narration-stem check on 4 reels (Dune, Cold Supermoon, King, RBI; Raman's was done earlier, p_real 0.81). **No human has listened to anything.**

## Verdicts

| Reel | Clips | PASS | RE-ROLL | FAIL clips actually used in the cut | Earshot mix | Narration stem | Ship? |
|---|---|---|---|---|---|---|---|
| **King trailer** | 12 | 4 | **8** (01, 07, 09, 12, 14, 15, 17, 22) | **all 8 used** (code-verified) | CLOSE: salient hits 1.95/s (ceiling 1.86) | PASS (2 minors) | **No** |
| **Cold Supermoon** | 12 | 10 | 2 (09, 22) | **none used**: 09 replaced by a NASA SVS render, 22 has a zero-length window | CLOSE: salient hits 2.13/s | PASS (2 minors) | **No**: see rights flag |
| **Dune stillsuit** | 12 | 5 | **7** (03, 09, 12, 14, 15, 17, 20) | **all 7 used** (code-verified, windows from 1.0 s) | CLOSE: 2 majors (final moment 7.2 LU below body; hits 1.88/s) | CLOSE: 3.2 s dead air after the voice ends, p_real 0.76 | **No** |
| Vaikuntha Ekadashi | 12 | 12 | 0 | none | **FAIL** at the sweep (music in only 33 % of windows, 6 of 9 picture events without a sound onset). **Fixed 25 Dec on `claude/reel-vaikuntha-mix-fix` (`a2eba362`): launch-grade, 0 critical / 0 major, music 83 %, sync 56 %, voice over bed median 22.4 / min 14.0 dB, picture bit-identical** | stem CLOSE (4 s end-card hold counted as dead air; p_real 0.58) | No (Voice 7, Polish 7, Realism 6-7 in its own scorecard) |
| RBI repo hike | 12 | 10 | 2 (07, 15) | 07 and 15 in the folder; the reel's own brief already flagged both | PASS (launch-grade, 2 minors) | PASS (2 minors) | No (clips) |
| IPL 2027 auction | 12 | 10 | 2 (02, 17) | in folder (the build references all 11 clips it uses) | PASS | not run | No (likeness) |
| Gukesh / Shannon | 12 | 9 | 3 (02, 03, 17) | in folder | PASS | not run | No (likeness) |
| Hanuman Chalisa | 12 (7 + v2/v3 re-rolls) | 11 | 1 (02 observatory: dissolve inside clip) | in folder | PASS | not run | Check clip 02 |
| GTA 6 vs Avengers | 12 (6 + 6 raw) | 10 | 2 (02 and its raw twin: legible "GYRE" sign) | in folder; the reel's caption says the generator mark was removed | CLOSE: music in only 58 % of windows | not run | No |
| Dunesday | 12 | 9 | 3 (01, 02, 22: franchise-villain design) | in folder | PASS | not run | Creator IP decision |
| Makar Sankranti | 12 unique (24 files: mp4 + webm) | 10 | 2 (05, 07: photo-derived real children) | in folder | CLOSE: salient hits 1.87/s | not run | No (likeness) |
| Quadrantids | 12 | 9 | 3 (12, 14, 20) | in folder | PASS | not run | No (clips) |

Totals: 156 files across 12 reels (144 unique clips: Makar Sankranti ships every clip twice, as .mp4 and .webm). 119 PASS and 37 RE-ROLL files; 35 unique RE-ROLL clips (Makar's two bad clips count twice, as .mp4 and .webm).

## What each failing clip got wrong (one line each)
**King (8):** 01 and 22 realistic AI likeness of a cast member with graphic blood; 07 same, plus the trident changes shape between 0.08 s and 3.02 s; 09, 14, 15 photoreal real-person faces animated from photos; 17 two real cast members from an official trailer frame; 12 game-engine look, the same two soldiers duplicated, jeep tumbles with no matching contact shadow. The reel's own `script.md` already records "real people's likenesses are animated: rights/likeness risk". That is the open creator decision from the earlier King report; this sweep confirms it is 6 of 12 clips.
**Cold Supermoon (2, both unused):** 09 is a still photo with a zoom, source and rights unconfirmed (already replaced by a NASA render in the reel); 22 swells the Moon about 3x while the foreground grows about 1.3x (impossible optics, and it would contradict a "7.8 % bigger" story). Used windows of 01, 02, 03, 05, 07, 12, 14, 15, 17 and 20 all PASS (02 only from 1.0 s, because its first second is a dissolve).
**Dune (7):** 03, 15 (CC BY photos of real people), 12, 17 (NASA astronaut photos) are real-person likenesses that the reel's own `caption.md` flags as a pending creator decision; 09 is a static ISS photo with a push-in (no independent motion, the "no stills / Ken Burns" rule); 14 is a hard-edged clipped white oval sun; 20 shows a billboard with a portrait and half-legible Devanagari-like text for the whole used window.
**RBI (2):** 07 legible rupee-note text and serial digits; 15 a tractor brand badge on the grille.
**IPL (2):** 02 and 17 are photo-derived real people.
**Gukesh (3):** 02, 03 (also legible shirt sponsor text), 17 (a real minor).
**Hanuman (1):** 02 contains a dissolve between two scenes inside the clip.
**GTA6 (2):** legible neon sign "GYRE" / "OP..".
**Dunesday (3):** recognisable franchise-villain design (green hood, metal mask, medallions).
**Makar (2 clips x 2 formats):** 05 and 07 look like photos of real children animated.
**Quadrantids (3):** 12 airliner engines glow red like afterburners; 14 painterly look; 20 a grey ghost rectangle beside the Moon.

## Flags that are not clip defects but block shipping
1. **Cold Supermoon: CC BY attribution gap.** The brief says shots 01, 02, 07, 12, 14 and 17 are animations of Flickr CC BY photos; `caption.md` credits NASA and Grok but no Flickr authors. Add the author credits (or replace the clips) before posting.
2. **Dune:** `caption.md` already says the animated photos need a creator keep-or-swap decision; the verdict here is that clips 03, 12, 15, 17 are not cleared.
3. ~~Vaikuntha mix~~ fixed on `claude/reel-vaikuntha-mix-fix` (see `qa/mix-fix.md` there); the reel still fails the all-axes >= 8 rule on Voice, Polish and Realism.
4. **Narration is not a clean human check anywhere.** Earshot is trusted for voice (user, 23 Dec); this report states which earshot commands ran and does not claim a listen.

## Raman (this session's reel, separate branches)
25 Dec: mid-reel diagram scenes 5, 7, 9 re-laid out full-bleed on `claude/reel-raman-relayout` (`31dc492f`); earshot launch-grade 0 major; self-scored Hook 7 / Motion 8 / Mix 8 / Polish 8 / Realism 7, still not shippable (Hook and Realism need new clips).

Rescue variant "Prism Burst" shipped on `claude/reel-raman-hook-rescue`: earshot mix launch-grade (0 major), changed clip windows semantic-QC PASS, lint 0, self-scored (not independent) Hook 7 / Motion 7 / Mix 8 / Polish 7 / Realism 7: **not shippable by the all-8 rule.**

## Hardening done in this branch
See `docs/SEMANTIC-CLIP-QC.md` (new sections) and `tests/`. Failure modes found in the sweep:
| Failure | Found on | Fix |
|---|---|---|
| Crash (`FileNotFoundError`) on clips under about 1 s: ffmpeg writes no frame when seeking at/after the last frame | the two Raman hook windows (0.7 s and 1.2 s) | timestamps clamped into the clip, `-sseof` fallback, explicit error if no frame |
| One odd clip could abort a whole batch | defensive, from the sweep size (144 clips) | per-clip try/except becomes a RE-ROLL with the reason |
| `shot01.mp4` + `shot01.webm`, or `01.mp4` in two folders, shared one output folder and overwrote each other's frames and sheet | Makar Sankranti (24 files), GTA6 and Hanuman (raw / v2 / v3) | unique output folder per clip (extension, then short path hash) |
| A defect outside the part of the clip the cut uses made a good window fail, or a good-looking whole hid a bad window | Cold Supermoon / Dune (every clip is used from 1.0 s) | new `--window CLIP=START-END`: motion checks and frames are taken inside the window, recorded as `used_window_s` |
| Earshot needs a PYTHONPATH incantation, takes 75-100 s, prints a long text report, and fails quietly without torch or pyyaml | all four narration runs failed the first time on a missing `yaml` | new `scripts/earshot_gate.py`: runs it, parses VERDICT / counts / scorecard, **reports UNAVAILABLE (never a pass) when the listening models cannot run**, `--stem` ignores expected "no music / mono" findings, `--parse` reads a saved report |
Tests: `python3 -m unittest discover -s tests -v` (25 tests; verified that the short-clip and same-name tests fail on the previous commit `3649ace6`).
