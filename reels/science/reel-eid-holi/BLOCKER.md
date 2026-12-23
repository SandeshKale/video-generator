# reel-eid-holi — clip fetch status (updated 23 Dec 2026)
Retry 23 Dec: all 12 `drive.usercontent.google.com/download?id=…&confirm=t` fetches returned the Google sign-in HTML (sizes 918,840–972,176 B, `file` = HTML). Drive connector `get_file_permissions` on shot01 shows a single permission: owner only (not link-shared). The connector's base64 download cannot be written to disk. Hosts drive.google.com and drive.usercontent.google.com are allowed in the environment.
Unblock: share the 12 mp4 "Anyone with the link: Viewer" (or push them to clips/) then `bash build.sh`.
Prepared clip-independent: script.md, style.md, assembly.json, overlays.md, caption.md, voice-plan.md, qa/reroll-prompts.md, tools/check_clips.sh, build.sh. Not done: voice, page, render, any QC verdicts, scorecard.
