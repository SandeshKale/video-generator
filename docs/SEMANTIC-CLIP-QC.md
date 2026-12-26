# Semantic clip QC (`scripts/semantic_clip_qc.py`) — mandatory pre-assembly gate

Every AI-generated or sourced video clip must get a **PASS** from this verifier before it goes into an assembly (the page, the Blender film, the ffmpeg
concat). A `RE-ROLL` clip is regenerated or replaced and checked again. A `PENDING_REVIEW` clip is not a pass.

## What it does
1. **Objective checks** (ffmpeg/ffprobe + numpy): clean decode, resolution/fps/duration/audio-track info, black bars, a frozen stretch longer than 1.5 s (fails; `--allow-static` for a deliberate hold), abrupt jumps inside the clip (warns: possible cut or morph).
2. **Frame strip + contact sheet**: START / MID / END and three frames from the **fastest-motion second** (found by sampled frame difference at 12 fps), saved at native size (`start.png`, `mid.png`, `end.png`, `fast_1..3.png`) and assembled into a labelled `contact-sheet.png`.
3. **Vision-review prompt** (`review-prompt.md`, also embedded in the workflow): warped face/hands, floating feet, contact shadows and light direction, physics (gravity/momentum/optics), likeness/logo/text errors, ultrarealism, temporal morphing — each with a "RE-ROLL if" rule.
4. **Verdict per clip** as JSON: `PASS`, `RE-ROLL` or `PENDING_REVIEW`.

The script cannot see pictures. PASS needs (a) no failed objective check and (b) a completed review of **that exact file** (the review is bound to the file's sha256, so a re-rolled clip always needs a new review). The reviewer is Claude (viewing the contact sheet and the 1:1 frames with the image viewer) or a person.

## Run it
```bash
# 1. prepare: frames, contact sheets, prompts, review-template.json (verdict = PENDING_REVIEW)
python3 scripts/semantic_clip_qc.py reels/<cat>/<reel>/clips --out reels/<cat>/<reel>/qa/semantic-qc
# 2. look at qa/semantic-qc/<clip>/contact-sheet.png (+ the full-size frames), copy review-template.json to review.json and answer each item
#    ok true/false, "na": true when it cannot apply, a note naming the timestamp and the defect when ok is false
# 3. verdict
python3 scripts/semantic_clip_qc.py reels/<cat>/<reel>/clips --out reels/<cat>/<reel>/qa/semantic-qc --review reels/<cat>/<reel>/qa/semantic-qc/review.json
```
Single clip: pass the file. Batch: pass a directory (`--recursive` to descend). `--json` prints the report. `python3 scripts/semantic_clip_qc.py --help` shows the schema.
Exit codes: `0` all PASS · `1` at least one RE-ROLL · `2` none RE-ROLL but some PENDING_REVIEW · `3` usage error or missing tool (ffmpeg/ffprobe, numpy, Pillow are checked up front).

## JSON schema `semantic_clip_qc/1` (`<out>/semantic_qc.json`)
```json
{ "schema": "semantic_clip_qc/1", "generated_utc": "…", "out_dir": "…",
  "summary": {"clips": 1, "PASS": 1, "RE-ROLL": 0, "PENDING_REVIEW": 0},
  "results": [{
    "clip": "name.mp4", "path": "…", "sha256": "…", "duration_s": 6.04, "fps": 24.0, "width": 480, "height": 854, "has_audio": true,
    "frames": {"start": "…", "mid": "…", "end": "…", "fast": ["…","…","…"], "fast_window_s": [0.0, 1.0]},
    "contact_sheet": "…", "review_prompt": "…",
    "motion": {"sample_fps": 12, "mean_diff": 1.67, "fastest_second": {"start_s": 0.0, "end_s": 1.0, "mean_diff": 1.95}, "longest_static_s": 0.0, "hard_jumps": []},
    "checks": [{"id": "decode", "level": "fail|warn|info|pass", "ok": true, "detail": "…"}],
    "vision_review": {"status": "missing|incomplete|stale|complete", "reviewer": "…", "items": {"<id>": {"ok": true, "na": false, "note": ""}}},
    "verdict": "PASS | RE-ROLL | PENDING_REVIEW", "reasons": ["…"] }] }
```
Only `level: "fail"` checks and `ok: false` review items produce RE-ROLL; `warn` entries are recorded for the reviewer. Checklist ids: `warped_face_hands, floating_feet, contact_shadows, physics, likeness_logo_text, ultrarealism, temporal_morphing`.
Review file: `{"<clip name | stem | path>": {"reviewer": "…", "sha256": "…(optional, must match)", "items": {"<id>": {"ok": true, "na": false, "note": ""}}}}`.

## Tested example (23 Dec 2026)
`docs/semantic-clip-qc-example/` holds the output for `raman-shot05.mp4` (the prism clip of the Raman reel): `contact-sheet.png`, `review-prompt.md`, `review.json`, `semantic_qc.json` (verdict `PASS`). The review in that example was made by Claude from the contact sheet; it is a demonstration of the format, the clip is not shipped from here.
Negative paths checked: a synthetic frozen clip → `RE-ROLL` (motion), an item with `ok:false` → `RE-ROLL` with the note as the reason, a review with a different sha256 → `PENDING_REVIEW`, an unanswered item → `PENDING_REVIEW`, a corrupt file → `RE-ROLL` (probe), missing file / empty directory / missing ffmpeg → exit 3 with a clear message.

## Used windows, batches and failure handling (added 24 Dec 2026 after sweeping 144 clips)
- **`--window CLIP=START-END`** (repeatable): judge only the part the cut uses, e.g. `--window shot05.mp4=1.0-3.4`. Motion checks and the START / MID / END / fast frames come from inside the window, times in the report stay in the clip's own timeline, and `used_window_s` is recorded. Use it whenever an assembly trims a clip (every clip in Cold Supermoon and Dune is used from 1.0 s). A defect outside the window is not counted, so read the build's own clip map for the real window; do not guess.
- **Batches:** each clip gets its own output folder (`shot01-mp4`, `shot01-webm`, or a short path hash when stems repeat in different folders), so same-named files no longer overwrite each other. A clip that crashes the analysis becomes a RE-ROLL with the reason instead of aborting the batch.
- **Short clips (under about 1 s)** are supported: frame times are clamped into the clip and the last frame is used as a fallback.
- **Review depth is part of the evidence.** `reviewer` in the review JSON should say how the pictures were looked at (contact sheet vs 1:1). A contact-sheet-only review is a gross-defect check, not a 1:1 clearance.
- Tests: `python3 -m unittest discover -s tests -v`.

## Earshot gate: `scripts/earshot_gate.py`
```bash
python3 scripts/earshot_gate.py reel.mp4 --out qa/earshot-mix.json                # final mix of a video (audio extracted, sync checked against the picture)
python3 scripts/earshot_gate.py audio/voice_60s.wav --stem --out qa/earshot-voice.json   # narration only: "no music" / "mono" findings are expected
python3 scripts/earshot_gate.py --parse qa/earshot-final-mix.txt                  # parse a saved `earshot critique` report, run nothing
```
Status `PASS` (exit 0: launch-grade, 0 critical, 0 major), `CLOSE` (2), `FAIL` (1), `UNAVAILABLE` (3). **UNAVAILABLE is never a pass:** it means earshot, its Python packages (torch, transformers, librosa, pyyaml) or the models could not run, so nothing was heard. In that case report "earshot not run", not a result. If a package is missing, install it into a side folder and pass `--pythonpath DIR` (or set `EARSHOT_PYTHONPATH`). A run takes about 75-100 s. Voice QC by earshot is the user's accepted gate (23 Dec); it is a measurement, not a human listen, and the report should say so.
