# Scorecard — reel-dandi-namak (fix round, 23 Dec 2026)

**Verdict: NOT SHIPPABLE.** Independent strict review of the delivered `reel.mp4` (fresh reviewer, ~40 frames of the file): Hook 8, Story 8, Motion 7, Voice 8, Mix 8, Polish 7, Realism 6. Bar: every axis >= 8 and no blockers.

## Ruling applied (user, 23 Dec 2026)
Earshot is trusted for voice: an earshot launch-grade verdict = the voice gate passed. The earlier "unheard" cap on Voice and Mix and the human-listen blocker are therefore **removed**. Voice and Mix are scored from measured evidence only (nobody here can hear audio, and this report does not claim a listen):
- Earshot on the delivered file: **launch-grade, 21 of 23 metrics in range (weighted 95 %), 0 critical, 0 major** (`qa/earshot.txt`; minor: low stereo width; "realness" leans synthesised at 48-52 s, informational).
- Voice: OmniVoice clone at speed 1.0 from the liked opening take, never sped up; 11 takes, Whisper coverage 0.943-1.057 (gate 0.93-1.08), 3.0-3.5 words/s (gate <= 3.6); proper nouns and numbers checked with two Whisper models (`qa/voice-gates.md`).
- Mix: **-13.9 LUFS, -2.2 dBFS peak** on the delivered file (-14.0 LUFS / -2.08 dBTP in the mix report); voice over music + SFX median 22.6 dB, p10 19.4, min 13.0 dB (target >= 13).

## Scores (this round)
| Axis | Round 3 (612f8dd5) | **This round** | Evidence |
|---|---|---|---|
| Hook | 8 | **8** | Frame 0 composed, voice at 0 s, 60 / 24 / 1 chips by 3 s, AI tag visible and now says the opening is an AI animation of an archival-style photo. |
| Story | 8 | **8** | One cause chain, facts match `script.md`; honest framing (78 / 79 counts vary, 60,000 REPORTED, stand-in footage). |
| Motion | 6 | **7** | Every clip moves, 0 static windows by `motion_gate.py` (min diff 2.94 at 0.4 s), near-static salt macro removed, ghosted and jump-cut windows removed. Still: the boy-on-salt-flat footage carries ~15 s of the second half, end-card ground is slow, edit cadence is low (earshot 0.20 visual events/s). |
| Voice | 7 (cap) | **8** | Measured gates above; cap removed by the ruling. |
| Mix | 7 (cap) | **8** | Measured gates above; cap removed by the ruling. |
| Polish | 7 | **7** | Safe zones clean (text audit 0 breaches of 100 strings), end card with nerdlogic logo ring held ~7 s, cover and caption pack valid. Weak: dead dark lower third under the captions, small card sub-labels at phone size, the "4 DISTRICTS" tag clips a walker's head at ~14.9 s, the stamp touches the boy's head at ~36 s, the 5 April card is briefly empty. |
| Realism | 6 | **6** | Footage quality: a modern-looking child with a plain polo-style shirt stands in for the marcher on a featureless white flat; the woman with the basket is glamorous; the salt-pan worker wears a modern shirt; the opening animates a real person's archival-style photo of unknown provenance. |

## Single blocker
**Footage realism (and with it Motion): the shots that carry the second half are not period-correct.** Cropping, re-windowing and overlays cannot fix this. It needs re-rolled clips, prompts and exact swap steps in `qa/reroll-prompts.md` (also in the Drive folder). Highest-value re-rolls, in order: **11** (1930 figure in dhoti lifting salt from wet shore sand, replaces the boy at ~30-47 s), **10** and **05** (owed since 20 Dec), **07** (village woman), **01** or a licensed archival original for the opening.

## What this round fixed
- Semantic clip QC with `scripts/semantic_clip_qc.py` (3649ace6) on the exact windows used: **11 of 11 windows PASS** (`qa/semantic-qc.md`, `qa/semantic-qc/`). Only those windows are in the cut. Clips 03, 05, 10, 11 are not used.
- Page fixes: 60,000 card no longer on the market man's face; ghosted ~30 s window gone; opening tag discloses the AI animation of an archival-style photo; "24 DAYS · ABOUT 385 KM" label moved off the strip ticks; the Ashram shot is cropped so the men in modern clothes are outside the picture; the 5 April card and the quote card no longer cover faces; clip prep now repeats frames instead of blending them (blending ghosted moving edges); "78 VOLUNTEERS + GANDHI · COUNTS VARY (78 / 79)" footer.
- Gates on the delivered file: 1080x1920, 30 fps, **60.000 s**, 58 MB (< 100 MB), clean decode, motion 0 static windows, earshot launch-grade, text audit 0 breaches, frames at the three slice seams and every scene checked.

## Remaining flags (none can be cleared in this environment)
1. Re-rolls: **05 and 10 still owed** (not in the cut, slots wired); 11, 02, 04, 07, 08, 06, 03 and 01 recommended by the clip check (`qa/reroll-prompts.md`).
2. **Tier A not reached:** every primary host (pib.gov.in, mkgandhi.org, gandhiheritageportal.org, britannica.com, archive.org, ncert.nic.in, nps.gov, wikisource) is outside the environment's network; only Wikipedia (tier B) opens. 78 vs 79, 385-388 km, 24 days and "over 60,000" stay hedged on screen. Details and the host list to allow: `qa/sources-tierA.md`.
3. Opening still: source and credit unknown; labelled on screen and in the caption.
4. Cover: the salt pile reads weakly (non-blocking).

---
# Second fix round (23 Dec 2026, later the same day)
No re-rolled clips arrived (Drive folder and uploads checked: only the originals and the prompt files are there), so the footage could not change. This round fixed layout and polish only, re-rendered all four slices and re-gated.

**Fresh independent review of the delivered file: Hook 8, Story 8, Motion 7, Voice 8, Mix 8, Polish 7, Realism 6. NOT SHIPPABLE.** Same scores as the round above; the footage is still the limit.

Changes: route card and "4 DISTRICTS" tag moved so the walker's head shows; "SALT LAW BROKEN" stamp moved inside the card, off the boy's head; the 5 April card shows a ghost of the next row from the start (no empty box); small labels raised 2 px (17-20 px to 19-22 px) with the text audit still at 0 breaches of 100 strings; cover pile redrawn as fine crystals with glints.

Gates on the delivered file: 1080x1920, 30 fps, 60.000 s, 58.2 MB, clean decode, -13.9 LUFS / -2.2 dBFS, motion 0 static windows (min diff 2.95), earshot launch-grade (0 critical, 0 major), text audit 0 breaches, 3 slice seams and every scene checked on frames.

Blockers (unchanged, none fixable here): (1) period-correct footage for the second half, with re-rolls 05, 10 (owed), 11/13, 07 and a licensed or identified opening photo; prompts are in `qa/reroll-prompts.md` and in the Drive folder; (2) opening-photo source and credit unknown; (3) tier-A sources unreachable from this environment.
Reviewer's non-blocking notes not applied: dead lower third (it is Instagram's UI zone by design), large cards covering torsos for ~3 s in three scenes, slow cut rate (0.20 events/s).
