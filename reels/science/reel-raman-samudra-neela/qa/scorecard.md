# qa/scorecard.md — Raman reel "समुद्र नीला क्यों है?" (build-only, not posted)

Branch `claude/reel-raman`. Final file `reel.mp4`: 1080×1920, 30 fps, exactly 60.000 s, 31 MB, decodes clean, −14.0 LUFS, −1.4 dBFS peak, faststart.

## Independent review rounds (fresh read-only reviewer each time; frames viewed, audio NOT heard)
| Axis | R1 | R2 | R3 (latest scored) |
|---|---|---|---|
| Hook | 7 | 7 | 7 |
| Script / Story | 8 | 8 | 8 |
| Motion | 7 | 7 | 7 |
| Voice (qc3.json only) | 8 | 8 | 8 |
| Mix (mix-report.json only) | 8 | 8 | 8 |
| Polish | 7 | 7 | 7 |
| Physics | 7 | 8 | 8 |
| Realism | 8 | 7 | 7 |

**Verdict: NOT SHIPPABLE** (Hook, Motion, Polish, Realism = 7; bar is 8 on every axis).
**Single blocker: Realism/Hook, both limited by the supplied AI clips** — the Nobel medal (1.3–3.9 s) is a blank, airbrushed CG disc and the opening seconds are two generic sea/medal shots; 480p AI footage cannot be made more photoreal in the edit. Exact re-roll prompts: `qa/reroll-prompts.md` (also uploaded to the Drive folder).

## Applied after R3 (NOT re-reviewed)
Opening wipe delayed so frame 0 shows the full headline; scene 7 molecules and scene 9 calendar/flask/beam populated as the cut lands; chip/card entrance scales from x150 (calendar badge no longer crosses the safe margin); scene 8 axis label enlarged. Re-verified: lint 0 findings, motion audit PASS, 60.000 s, −14.0 LUFS.

## Gates
overlay lint 0 findings (0.25 s steps) · motion audit PASS (every scene ≥1.0/255 over 0.4 s) · Devanagari proofread by the reviewers vs script.json: no typos · end card: nerdlogic atom-bracket logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, held ≥3 s, no personal photo · cover 4 Hindi words, 3:4 crop checked · caption exactly 5 hashtags (Hindi and English), Facebook 169 chars.
Voice: OmniVoice clone of the accepted opening take, speed 1.0, no tempo change; Whisper coverage 0.968–1.017 (g11 0.974 after brand mapping; g3/g5 re-rolled), rate 2.52–3.57 w/s. Mix: voice over bed median 18.9 dB, min 13.8 dB. **Not auditioned by ear** — one human listen needed for "नर्ड लॉजिक डॉट सी ओ" and "शेयर".

## Known limits / disclosures
Facts are tier B (Wikipedia only) and must be re-checked against nobelprize.org and PIB before 28 Feb 2027. No Blender (brief fixed the Grok-clips route). Brief/script were absent from the Drive folder; shot 07 failed its clip gate and is unused. Scene 11 is an AI animation of an archive photo of a real person (labelled). Re-check `reel-king-trailer` etc. are separate branches.
