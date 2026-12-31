> **Superseded by `qa/scorecard.md` (build of 31 Dec 2026).** The checklist below is the plan-era gate list; its status and any plan-era decision labels (D1–D6, U-numbers) are historical. Current state and human-only items are in `qa/scorecard.md` and `HANDOFF.md`.

# QC checklist and scorecard targets (PLAN: no scores yet; nothing built)

## Gates before the reel can be called shippable
1. **Story gate** (`docs/STORYTELLING-GUIDE.md` §5): beat sheet and loop ledger in `script.md` — done in the plan; **cold-read review owed** (fresh reader, not me).
2. **Fact gate:** every number on screen equals `research/sun_results.txt`; tier-C items are never voiced; re-check on 31 Dec: IMD forecast, A&N notice, timeanddate/Business Today pages (hosts blocked here).
3. **Devanagari proofread** exactly as it will appear on screen and in the caption (`tools/devanagari_lint.py`; house spellings from `docs/HINGLISH-PRONUNCIATION-LEXICON.md` Part 2; subtitles mirror the voice; numbers as digits).
4. **Voice gate:** OmniVoice speed ≤ 1.0, never sped up; Whisper coverage 0.93–1.08 on every take; ≤ 3.6 words/s; pronunciation gate (names, numbers, brand); pause report in band; clone from the one liked opening take.
5. **Earshot** (trusted for voice per the 23 Dec ruling): `python3 scripts/earshot_gate.py <final.mp4>` → 0 critical, 0 major; report which commands actually ran; say plainly that no person listened.
6. **Semantic clip QC** (only if clips are ever added; none are planned): `python3 scripts/semantic_clip_qc.py clips --out qa/semantic-qc`; PASS-only; review recorded per clip (warped lighthouse, floating foam, sun azimuth, gibberish text, contact shadows, physics).
7. **Layout/motion:** `bun scripts/overlay-lint.mjs site 0.25` → 0 findings (safe zone x 150–918, y 140–1536; captions plain 40 px in the 1330–1450 band, nothing under them); motion gate on the delivered MP4 (no stretch with zero object motion; no stills/Ken Burns).
8. **Delivered file:** 1080×1920, 30 fps, exactly 60.00 s, stereo, −14 LUFS, TP ≤ −1 dBTP, < 100 MB, clean decode (`ffmpeg -v error -xerror -i reel.mp4 -f null -`).
9. **Frame review of the final MP4:** frame 0 (hook + clock composed), inside every dissolve, every scene midpoint, the end card (nerdlogic atom logo, handle, LIKE·SHARE·SUBSCRIBE; held ≥ 2.5 s) at full size and ~360 px; the five numbers 5:26 / 5:53 / 27 / 10:24 / 11:45 each checked on a frame.
10. **Independent 7-axis review** (Hook, Story, Motion, Voice, Mix, Polish, Realism); if the reviewer subagent is denied again, say so and score as "self".

## Score targets (targets, not results)
| Axis | Target | What earns it | Main risk |
|---|---|---|---|
| Hook | ≥ 8 | frame 0 shows 5:26 vs 5:53 and the moving terminator; voice starts at 0.00 s | the claim contradicts lore; must read as intriguing, not wrong |
| Story | ≥ 8 | one chain: lore → computed times → two factors → day-length turn → the lighthouse → honest limit | g5 is number-dense (two durations): keep the arc diagram on screen for all of it |
| Motion | ≥ 8 | every scene has object motion; authored camera, locked between | S6 chart is the most static: slide the marker and draw the line |
| Voice | ≥ 8 | gates 4–5 | Hindi pronunciation of "तिरपन", "पाबंदियों", brand (earshot only, no human listen) |
| Mix | ≥ 8 | gate 5 numbers | bed too quiet under g5 |
| Polish | ≥ 8 | gates 3, 7, 9; small tags ≥ 28 px at 1080 | dense chips in S3/S5 |
| Realism | 7–8 (Blender-only default; 8 needs real GIBS imagery, U3, or PASS clips) | real NASA imagery; correct sun geometry; label every drawn object | procedural dawn reads CG; island may be schematic without GIBS (D4) |
Ship bar: every axis ≥ 8. If Realism lands at 7 on the Blender-only plan, that is a creator decision (as on Maa ki awaaz), not mine. Semantic clip QC applies only if clips are ever added: **PASS-only, no exceptions**; none are planned. Voice is never sped up (slower than 1.0 is allowed). The end card is the nerdlogic atom logo (`assets/brand/nerdlogic-profile.jpg`), never a personal photo, and is checked by eye on a frame of the delivered file.
