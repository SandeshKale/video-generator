# Clip gates — Grok clips integrated 25 Dec 2026

Source: Drive folder `1vyRVm9saSzCsSE6OUzD-d5DECc_fyl2m` (8 clips `shot01-08.mp4`, 416x736, 24 fps, 6.04 s, AI-generated; prompts in the folder's `GROK-PROMPTS.md`). Note: the folder is titled "Govardhan - Meerut clips"; seven clips are Govardhan scenes and shot01 is a **modern** Meerut street, so these clips belong to this reel, **not** to the 1857 Meerut reel.

Semantic QC (`scripts/semantic_clip_qc.py`, frame strips start/mid/end + fastest second, 7-item vision checklist): **8/8 PASS** (`qa/semantic-qc/semantic_qc.json`, `review.json`, contact sheets). Notes that matter:
| Clip | Used as | Gate notes |
|---|---|---|
| shot01 | not used | clean, but a modern Meerut street (off-script here; wrong period for 1857) |
| shot02 | 17.1-23.5 s hero; 23.3-27.6 s dimmed ambient (mirrored) | pilgrims on a hill path: feet on path, shadows consistent, backs to camera |
| shot03 | 8.0-11.2 s; 27.4-32.5 s ambient | wind-bent tree, mud huts, two villagers walk in; cloth moves with wind |
| shot04 | 10.95-14.5 s (source 1.4-4.95 s only) | barefoot run through rain, splashes match contact; tile roofs look East-Asian rather than Braj, so only a short generic village-rain window |
| shot05 | 0-8.3 s hero (slowed to 0.78x) and 52.3-60.4 s echo | silhouette holding a hill on one hand: the mythic act, shown as an AI-animated story picture and labelled; the figure reads as an adult silhouette, so "7 साल" is carried by the voice and chip |
| shot06 | 14.25-17.35 s; 32.3-38.4 s ambient (mirrored) | cattle and villagers under a rock overhang with a rain curtain, hooves on wet ground |
| shot07 | 38.35-44.75 s behind the Eiffel photo (mirrored); 44.6-48.7 s | storm clouds part to a sun starburst; no people |
| shot08 | 48.4-52.5 s | offering of food at a stone temple; hands and faces hold up; generic temple (not Braj-specific) |

Page-level handling: every clip carries a small generator watermark bottom-right; the page crops the bottom ~7% (scale 1.07 anchored top) and a dark scrim covers the lower frame (checked at full size on frames of the delivered file). Mirrored/zoomed reuse is only for dimmed background windows. Every clip scene shows "वीडियो: AI से बना, सांकेतिक दृश्य (असली फ़ुटेज नहीं)" at y 1282. Speed changes: shot05 at 0.78x/0.75x (slow motion), shot02/03 at 0.92-0.94x; nothing is sped up, narration untouched.

Not satisfied: hero lock "blue skin, yellow dhoti, peacock feather, flute, 7-year-old" (the clip is a silhouette); real hill footage does not exist, so the pilgrim hill is AI-made and labelled.
