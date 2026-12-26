# Semantic clip QC, fourth fix pass (26 Dec 2026)

Gate: `scripts/semantic_clip_qc.py` (branch claude/semantic-clip-qc) on all 12 rendered Blender chunks, before assembly.

- First run: c05, c08, c09 RE-ROLL (near-static 1.6 to 3.9 s). Camera moves rebuilt and a floor grid added; all re-rendered.
- Contact-sheet review found a cube floating above the year pillars in c08; probe removed, c08 and c09 re-rendered.
- Final: **12 PASS, 0 RE-ROLL, 0 pending** (`semantic_qc.json`, `semantic-review.json`). The visual review was done by the build session from contact sheets, not by an independent person.
- "Ultrarealism" is answered against this reel's brief: a labelled 3D data animation. It is not footage.

After the independent review, frames 720-1049 were re-rendered (tower framing) and spliced into scene.webm; those 3 segments PASS (semantic_qc_respliced.json).
