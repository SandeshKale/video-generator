# Semantic clip QC — Maa ki awaaz

**No clips exist yet**, so there is nothing to pass or fail: the semantic gate (`tools/semantic_clip_qc.py`, from branch `claude/semantic-clip-qc` 3649ace6) is wired in and waits for `clips/maa-shotNN.mp4`. Every slot is therefore **PENDING (no clip)**; none is assembled. The drawn proxy objects were checked on frames instead (see `qa/scorecard.md`): no cartoon people (the 24-child grid uses neutral silhouettes), no faces, nothing presented as footage, honesty labels on every symbolic element ("चित्र प्रतीकात्मक", "बँटवारा प्रतीकात्मक", "ऊँचाई प्रतीकात्मक").

| Slot | Shot | Verdict |
|---|---|---|
| 1-12 | s01-s12 | PENDING: clip not generated |
