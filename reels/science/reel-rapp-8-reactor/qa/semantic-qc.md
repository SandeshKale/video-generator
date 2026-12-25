# Semantic clip QC — RAPP-8 footage (25 Dec 2026)

Gate: `scripts/semantic_clip_qc.py` (branch `claude/semantic-clip-qc`, copy used from the scratchpad). **Only PASS windows enter assembly.**
Source: the ten Grok Imagine clips `shot02`–`shot11` that the creator generated on 25 Dec from `GROK-PROMPTS.md` (416×736 px, 24 fps, 6.04 s, each with an AAC track that is dropped). The 480p source is soft, so every window is cropped by 48 px at the bottom (Grok mark), upscaled 2× (lanczos + light unsharp) and shown framed at 768 px, dimmed as a backdrop or full-bleed under a dark shade.

**Review type: the build session's own self-review, NOT independent** (no subagents were allowed this round). It viewed, for each raw clip, the gate's contact sheet (start / mid / end + the fastest second) and, for each window, a 5-frame strip. The independent-review requirement is therefore *not met*; see `scorecard.md`.

## Raw files (whole 6.04 s)
| clip | objective | whole-file verdict | reason |
|---|---|---|---|
| shot02 cooling towers, aerial | pass (diff 3.1, no static stretch) | PASS | steam, shade and light consistent |
| shot03 reactor building, man walks in | pass (diff 11.5) | PASS | feet in dust, shadow consistent; face never shown |
| shot04 control room | pass; "bottom dark band" is a chair, cropped anyway | PASS | faces/hands normal; pointing finger slightly long |
| shot05 turbine hall | pass | PASS | workers small; the rotor does **not** visibly spin |
| shot06 pylon at sunset, man walking | pass | PASS (note) | a faint floating light dot near the tower for ~1 s |
| shot07 houses light up at dusk | pass | PASS | |
| shot08 steaming water, hand on ledge | pass | **window only** (0.1–4.7 s) | hand smears after ~4.7 s |
| shot09 technicians at a microscope | pass | PASS | gloved hands normal |
| shot10 night skyline, traffic | pass ("top band" is night sky) | PASS | Gulf-style skyline: labelled "प्रतीकात्मक शहर" |
| shot11 plant at sunrise, man walks | pass | **window only** (0.0–3.4 s) | after ~3.8 s a second sun appears at the top plus a green flare: physics fail |

## Used windows (the files the gate verdicts are bound to, `qa/windows/*.mp4`, sha256 in `semantic-qc/semantic_qc.json`)
11 windows, **11 PASS / 0 RE-ROLL / 0 PENDING**. Window table: `used-windows.json` (clip, start, length, scene). Per-item notes: `semantic-qc/review.json`.

| window | scene | clip time |
|---|---|---|
| hook_homes | 1 hook | shot07 3.3–6.0 s |
| hook_reactor | 1 stopwatch | shot03 4.1–6.0 s |
| site_aerial | 2 name + place | shot02 0.4–3.8 s |
| chain_water | 2 chain reaction (dim backdrop) | shot08 0.1–4.7 s |
| turbine | 3 IPHWR-700 | shot05 0.9–3.5 s |
| plant_sunrise | 3 gross vs net | shot11 0.0–3.4 s |
| city_night | 4 the question | shot10 1.9–5.2 s |
| inspect_lab | 5 not full power (dim backdrop) | shot09 0.6–5.6 s |
| control_room | 5 80% (dim backdrop) | shot04 0.4–4.6 s |
| homes_year | 7 average home (dim backdrop) | shot07 0.0–4.2 s (a different window of the hook clip) |
| pylons | 9 grid losses (dim backdrop) | shot06 0.4–3.4 s |

## Not footage
Scene 8 (37 lakh homes) is a **NASA Black Marble still with a slow zoom and animated overlays**: it is real satellite data, not AI video, but it is the one remaining still-image scene (the same map is the 2A inset). Scenes 6A/6B (multiplication, odometer), 9B (recap) and the end card are data graphics. Tags: every footage window carries "AI वीडियो · चित्रण" and, where the picture could be mistaken for the real plant, "RAPP-8 नहीं".
