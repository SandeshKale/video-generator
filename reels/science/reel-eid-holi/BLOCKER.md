# reel-eid-holi — clip fetch status (updated 23 Dec 2026)
Retry 23 Dec: all 12 `drive.usercontent.google.com/download?id=…&confirm=t` fetches returned the Google sign-in HTML (sizes 918,840–972,176 B, `file` = HTML). Drive connector `get_file_permissions` on shot01 shows a single permission: owner only (not link-shared). The connector's base64 download cannot be written to disk. Hosts drive.google.com and drive.usercontent.google.com are allowed in the environment.
Unblock: share the 12 mp4 "Anyone with the link: Viewer" (or push them to clips/) then `bash build.sh`.
Prepared clip-independent: script.md, style.md, assembly.json, overlays.md, caption.md, voice-plan.md, qa/reroll-prompts.md, tools/check_clips.sh, build.sh. Not done: voice, page, render, any QC verdicts, scorecard.

Retry 23 Dec (afternoon): shot01 and shot12 again returned sign-in HTML (920,005 / 919,909 B). Dates re-checked by search (tier B): Eid ~10 Mar 2027, Holi 22 or 23 Mar 2027; script updated to say so. docs/SEMANTIC-CLIP-QC.md exists on claude/semantic-clip-qc; not applied (no clips).

Retry 23 Dec (evening): all 12 fetches again returned sign-in HTML (919,153–920,392 B); no mp4 on the remote branch. Nothing new buildable.

Unblocked 25 Dec 2026: all 12 clips are now in `clips/` (eid-holi-calendar-shot01..12.mp4, 480x854, 24 fps, 6.06 s each, 1.7-8.6 MB), copied byte for byte from the Drive folder "Eid Holi calendar - 11 din" (checksums in clips/SHA256SUMS). Drive sharing was not changed. Next: `bash build.sh` (check_clips, semantic QC, then voice/render per HANDOFF).
