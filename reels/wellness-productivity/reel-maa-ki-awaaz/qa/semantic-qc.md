# Semantic clip QC — Maa ki awaaz

Two batches, same gate (`tools/semantic_clip_qc.py`; objective checks + frame strips start / mid / end + the three fastest-motion frames, contact sheets and full-size frames viewed; 7-item checklist: warped face/hands, floating feet, contact shadows, physics, likeness/logo/text, ultrarealism, temporal morphing). Verdicts are bound to each file's SHA-256 (`qa/semantic-review-mday.json` → `qa/semantic-qc-mday.json`; contact sheets in `qa/semantic-mday/`). **Only PASS clips are assembled.** Source is 416×736 / 24 fps with a small "Grok" mark, cropped at assembly (bottom 36 px); audio dropped.

## Batch 2 — Drive folder "Mothers Day - 19710 baar khana" (25 Dec, 12/12): 9 PASS / 3 RE-ROLL
These are mother-and-child scenes (the folder belongs to the Mother's Day slot; its own prompt list is the "19710 baar khana" concept, but the footage fits this Reel's story too).

| Clip | Verdict | Reason | Used for |
|---|---|---|---|
| 01 | PASS | mother spoon-feeds her child, steam, warm window light, stable faces/hands | **g2** (the children of the study) |
| 02 | PASS | hands rolling dough, flour in sun shafts | unused (no matching scene) |
| 03 | PASS | mother wakes her child, child sits up and stands, same clothes throughout | **g1** (hook: mother's voice vs. a text) |
| 04 | PASS | mother applies balm to a child's forehead, calm faces | **g4** (the mother's voice lights up more of the brain) |
| 05 | PASS | aged hands turning album pages, no readable text | unused |
| 06 | PASS | mother waiting at a doorway at dusk, looks down a village road; she steps out of frame to the left at ~5.3 s (dress sliver stays under the wash) | **g8** (something in the voice that letters lack) |
| 07 | PASS | son hugs his elderly mother, golden hour | **g6** (oxytocin rose after the in-person contact) |
| 08 | **RE-ROLL** | the held steel vessel has two long black rod handles at 2.5–3.3 s and is a bail-handle tiffin by 5.9 s (geometry changes) | no |
| 09 | **RE-ROLL** | adult and child hands in extreme close-up: finger count/overlap ambiguous at 2.05 s, child's fingers fuse into the adult's | no |
| 10 | PASS | mother lights a diya and prays, flame flicker | unused |
| 11 | **RE-ROLL** | the woman resembles a real, recognisable actress; Christmas-decorated table (not an Indian setting) | no |
| 12 | PASS | woman sweeping a courtyard at sunrise, long contact shadows, birds | **g9** (Mother's Day morning, the call card) |

## Batch 1 — creator-reel list (25 Dec morning): 9 PASS / 3 RE-ROLL (`qa/semantic/`)
Kept in the cut where it fits: **g3** (07: a glow wave over a speaker, the "sound without meaning" scene), **g7** (08: a family at dinner with phones), **g10** (12: a woman walks out into the sunrise with her phone). RE-ROLL: 03 (uncanny wide-eyed face), 04 (gibberish Devanagari-like shop signs), 09 (charts floating in a void).

## Coverage
9 of 10 content scenes carry assembled footage (g1, g2, g3, g4, g6, g7, g8, g9, g10), always behind the drawn objects under a paper wash and labelled "AI VIDEO · जेनेरिक दृश्य". **g5 (68 girls, stress test) has no footage and stays a drawn grid of 68 dots.** Nothing in the footage is the study's participants; the caption and the on-screen label say so.
