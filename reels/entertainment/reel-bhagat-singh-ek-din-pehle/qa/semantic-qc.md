# Semantic clip QC — "एक दिन पहले" (25 Dec 2026). Gate: `semantic_clip_qc.py` (objective checks + 7-item vision checklist, verdict bound to each file's sha256). SELF-review by the build session: not independent, no subagents.

Only the 12 windows the page plays were fed to the gate (`qa/windows/`, built by `tools/make_windows.py` from the raw Drive clips with the same bottom crop the page uses; `qa/used-windows.json` has the source ranges and play rates). Result: **12/12 PASS** (`qa/semantic-qc/out/semantic_qc.json`, notes per item in `qa/semantic-qc/review.json`, contact sheets in `qa/semantic-qc/out/*/contact-sheet.png`).

## Per raw clip (12 Drive files, shots 01-12 minus 04 used)
| raw clip | verdict | how it is used |
|---|---|---|
| shot01 (reroll) blank gridded parchment, slow push | PASS | hook, 0-6.0 s at rate 0.84; very low motion, so the page animates date sheets on top |
| shot02 silhouette walking a barred corridor | PASS as a window | 1.0-5.8 s; the first second has a floating light blob |
| shot03 (reroll) man from behind at barred window, sunset | PASS | 0.6-4.7 s; clock beat |
| **shot04 sepia close-up of an elderly speaker** | **RE-ROLL, not used** | likeness risk with a freedom-movement figure, mouth warps at ~5.4 s, and it is not the "crowd from behind" the brief asked for; re-roll prompt in `qa/reroll-prompts.md` |
| shot05 (reroll) domed building, slow push | PASS | 1931/1929 beat |
| shot06 (reroll) man seated from behind with a thali | PASS | hunger-strike beat; near-static, symbolic |
| shot07 gilded book cover dissolving to blank pages, then pages turned | PASS as two windows | 1.6-3.0 s (after the cover dissolve, which is excluded as unphysical) and 2.9-6.04 s (page turn, slowed to ~0.6) |

Second pass: the page now adds an eased 5-14 % push-in or pull-out on eight windows (a page-level shot move, one per shot); the gate judged the raw windows and the final-MP4 frames at every cut were checked by eye.
| shot08 candle | PASS as a window | 2.3-6.0 s; the first ~2 s fade in over a US-flag plaza |
| shot09 modern tricolour at the Red Fort | PASS | only on "आज, छियानवे साल बाद" (it is 2027, not 1931) |
| shot10 (reroll) hands on a typewriter, blank keys | PASS | leaflet quote beat |
| shot11 woman in white kurta walking a station platform | PASS (risk noted) | age beat; symbolic "time passing", not a depiction of a named person; AI tag on screen |
| shot12 young man walking through a mustard field at sunset | PASS | stands in for the missing crowd shot on the arrest beat; generic, labelled symbolic |

Weak spots, stated plainly: shot01 barely moves, shot06/07 are near-static, and everything is soft at 480p. No real faces of the four men appear anywhere; every shot carries the on-screen tag "AI दृश्य · सांकेतिक".
