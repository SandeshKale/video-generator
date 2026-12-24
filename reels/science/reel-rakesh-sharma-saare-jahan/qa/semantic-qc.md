# Semantic clip QC — April 01 final cut (`reel.mp4`)

Gate: `scripts/semantic_clip_qc.py` (branch `claude/semantic-clip-qc`, 3649ace6). No Grok clip exists yet, so the gate was run on the **12 figure windows and the end card cut from the final MP4** (`qa/semantic-qc/out/semantic_qc.json`, `review.json`, contact sheets per window).

| window | content | objective checks | verdict | why |
|---|---|---|---|---|
| fig01 | real NASA Blue Marble globe in a drawn porthole, India outlined | pass | **PASS** | real imagery (a rendered globe, not footage) |
| fig02–fig11 | line-drawing proxies (rocket, docking, TV, visor, capsule, calendar, station, sunrise, pad, rooftop) | pass | **RE-ROLL (proxy by design)** | fail the ultrarealism item: a drawing stands in for the Grok clip still owed; exact prompts in `qa/proxy-map.md` |
| fig12 | real NASA Black Marble globe + drawn orbit | pass | **PASS** | real imagery |
| end card | nerdlogic roundel, handle, buttons | pass | **PASS** | brand card, not a footage window |

Result: **3 PASS, 10 RE-ROLL** (all ten are the drawn proxies). **This cut is a rehearsal and must not ship** until fig02–fig11 are replaced by real clips and the gate shows PASS on every window.

Fixes made because of the gate: fig03, fig11 and fig12 first failed the objective motion check (static stretches of 1.67 s, 1.58 s, 2.17 s); the docking approach now eases over 3.7 s with station sway, the rooftop got expanding sonar rings and larger movement, and the globe turns faster with an orbiting satellite dot. Re-run: no objective failures.

Reviewer: Claude build session, **self-review, not independent** (no subagents this round): contact sheets and 1:1 frames were viewed for every window.
