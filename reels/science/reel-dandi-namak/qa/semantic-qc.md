# Semantic clip QC — reel-dandi-namak (23 Dec 2026)

Gate: `scripts/semantic_clip_qc.py` (branch `claude/semantic-clip-qc`, 3649ace6). It cannot see pictures, so each window was cut to a file, a contact sheet (start / mid / end + three frames of the fastest second) was made and every checklist item (warped face/hands, floating feet, contact shadows, physics, likeness/logo/text, ultrarealism, temporal morphing) was answered by looking at the sheet. The review is bound to each file's sha256.

**Result: 11 of 11 windows PASS** (`qa/semantic-qc/semantic_qc.json`, `review.json`, contact sheets). Only these windows are in the cut.

| Source clip | Window used | Whole-file verdict | Why the window passes / the rest does not |
|---|---|---|---|
| 01 hook walk | 0–4.9 s | PASS, flagged | Archival-style photo animated by a push-in; faces stable. Provenance unknown; disclosed on screen. |
| 02 ashram | 0.2–3.7 s, 1.9x left crop | RE-ROLL | Men in modern shirts and trousers walk in on the right; the crop excludes them. Soft at 1.9x. |
| 03 salt macro | not used | RE-ROLL | Near-static (mean diff 1.8). |
| 04 road walker | 2.5–6.0 s | RE-ROLL | Hard jump cut at 2.5 s; over-bright. Window starts after it. |
| 05 feet | not used (owed) | RE-ROLL | European bluebell forest, warped ankle. |
| 06 salt-pan worker | 0.6–4.8 s | PASS | Ghosted head and arms after ~5 s are outside the window. |
| 07 woman with basket | 0.6–4.2 s | RE-ROLL recommended | Dissolve from a forest at 0–0.5 s is outside; glamorous styling remains. |
| 08 charkha | 0–3.1 s | RE-ROLL | Hands merge after ~3 s; cotton slightly clay-like inside the window. |
| 09 salt market | 0–5.6 s; hand crop 0–5.8 s | PASS | Plastic skin, golden specks in the first 1.5 s; face excluded in the crop. |
| 10 beach crowd | not used (owed) | RE-ROLL | Tightrope rig, modern buildings, floating crowd. |
| 11 sea wall | not used | RE-ROLL | Modern tower, mast and sea wall. |
| 12 salt-flat boy | 0.2–2.9 s; 1.5–5.9 s | PASS | Good gait and grounded shadow; modern-looking plain shirt (acceptable). |

Re-rolls still owed or recommended and the exact swap steps: `qa/reroll-prompts.md`.
