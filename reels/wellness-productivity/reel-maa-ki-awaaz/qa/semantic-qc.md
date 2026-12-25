# Semantic clip QC — Maa ki awaaz (25 Dec 2026 clips, Drive folder 1QxSpYfn…)

**Important finding:** the 12 clips in the folder were generated from the folder's own `GROK-PROMPTS.md` ("Reel brief - 12 clips"), a generic *creator-reel* shot list (desk planning a reel, video-editing laptop, analytics graphs, podcast studio…), **not from this Reel's `SHOTS.md`** (MRI room, child's hands + speaker, water ripple, school corridor, phone to ear…). So only some of them can honestly illustrate a Mother's-Day voice-vs-text story, and none depicts a study scene.

Method: `tools/semantic_clip_qc.py` (objective checks + frame strips start / mid / end + the three fastest-motion frames, contact sheets read at full size) and the 7-item checklist (warped face/hands, floating feet, contact shadows, physics, likeness/logo/text, ultrarealism, temporal morphing). Every file carries a small "Grok" mark at the bottom right: it is **cropped away at assembly** (bottom 36 px). Source is 416×736 / 24 fps: upscaled 2.6× (soft; see Realism). Verdicts bound to file SHA-256 in `qa/semantic/review.json` → `qa/semantic/semantic_qc.json`.

| Clip | Defect verdict | Why | Used in the cut? |
|---|---|---|---|
| 01 | PASS | writing hand + phone stand, page flip, grip plausible | **g1** (written-message side of the hook) |
| 02 | PASS | village crowd round a phone, no visible warp | no (no matching scene) |
| 03 | **RE-ROLL** | uncanny wide-eyed close-up, eyes diverge at 2.97 s | no |
| 04 | **RE-ROLL** | Devanagari-like gibberish shop signs (0.08 s, 1.88 s) | no |
| 05 | PASS | hands on laptop, UI shapes only | no (off-story) |
| 06 | PASS | voice recording, hand on headphones, mic arm | **g8** ("something in the voice") |
| 07 | PASS | glowing wave over a real speaker held in hands (openly abstract overlay) | **g3** ("only voice, no meaning") |
| 08 | PASS | family at dinner with phones | **g7** ("messages are not useless") |
| 09 | **RE-ROLL** | charts floating in a void with ground-less cast shafts, ~1 s black start | no |
| 10 | PASS | glamour portrait, glossy skin but no structural defect | no (off-brand for this Reel) |
| 11 | PASS | hand with phone, generic blue orb (not a brand mark) | **g9** ("one call") |
| 12 | PASS | sunrise village, phone held out, walking | **g10** ("send it to someone") |

Summary: 9 PASS, 3 RE-ROLL. **6 clips are assembled (01, 06, 07, 08, 11, 12); the other 6 are not used** (3 failed, 3 passed but do not fit).
**Not covered by any clip:** g2 (24-child scan), g4 (two brains), g5 (68 girls), g6 (oxytocin). These four scenes stay drawn infographics; the five matching prompts (MRI room, child's hands by a speaker, water ripple macro, school corridor, hand with phone at the ear) are in `SHOTS.md` and `qa/reroll-prompts.md`.
