# qa/scorecard.md — Raman reel "समुद्र नीला क्यों है?" (build-only, not posted)

Branch `claude/reel-raman`. Final file `reel.mp4`: 1080×1920, 30 fps, exactly 60.000 s, 31 MB, decodes clean, −14.0 LUFS, −1.4 dBFS peak, faststart.

## Independent review rounds (fresh read-only reviewer each time; frames viewed, audio NOT heard by anyone)
| Axis | R1 | R2 | R3 | R4 (23 Dec, after semantic QC + earshot) |
|---|---|---|---|---|
| Hook | 7 | 7 | 7 | 6 |
| Script / Story | 8 | 8 | 8 | 8 |
| Motion | 7 | 7 | 7 | 7 |
| Voice | 8 | 8 | 8 | 8 (earshot realness p_real 0.81 on the voice stem, 0/15 windows synthesized) |
| Mix | 8 | 8 | 8 | 7 (earshot "close": 0 critical, 1 major, 2 minor) |
| Polish | 7 | 7 | 7 | 7 |
| Physics | 7 | 8 | 8 | 7 |
| Realism | 8 | 7 | 7 | 7 |

**Verdict at R4: NOT SHIPPABLE.** The R4 fixes below were made after that review and are NOT yet re-scored (see "Round 5" if present).

## Round 5 (fresh reviewer, same day, on the cut after the R4 fixes) — latest scored
| Axis | R5 |
|---|---|
| Hook | 6 |
| Script / Story | 8 |
| Motion | 6 |
| Voice (metrics + earshot; nobody has listened) | 8 |
| Mix | 7 |
| Polish | 7 |
| Physics | 7 |
| Realism | 7 |

**SHIPPABLE: NO.** **Single blocker: Hook + Motion (6/6).** The film is 15 slides in one framed window with a slide counter; frame 0 is a calm sea and nothing moves in the first 3 s except the opening wipe; scenes 5 and 9 are near-static diagrams. Fixing that needs a re-designed opening (a different layout, not a regrade) and a motion pass over the diagram scenes, or fresh footage — not a patch.
Fixed after R5 (re-rendered, motion audit PASS, 60.000 s, −14.0 LUFS, decode clean; NOT re-scored): incident beam now ends exactly at the scatter point where the pink shifted ray and the unchanged rays start (R5 found a ~70 px gap); gold sparks no longer cover the portrait's face (they fountain from the lower edge); portrait highlights pulled down (turban was blown out, scenes 2 and 11); "इंग्लैंड" / "बंबई" labels moved below the route so the ship glyph no longer collides; the slide counter is dropped from slide 1.

## Round 6 (fresh reviewer, 23 Dec, on the full-bleed-hook cut) — latest scored
| Axis | R6 |
|---|---|
| Hook | 6 |
| Script / Story | 8 |
| Motion | 6 |
| Voice (metrics + earshot; nobody has listened) | 8 |
| Mix | 7 |
| Polish | 6 |
| Physics | 7 |
| Realism | 7 |

**SHIPPABLE: NO. Single blocker: the layout.** One framed window on a slide template, an empty lower third in every scene, and no visual event in the first ~1.3 s keep Hook, Motion and Polish at 6 whatever is patched. The next step is a real re-layout (larger window or full-bleed footage in every scene, no template frame, a designed lower third) and a re-render — about a day of work, no new clip needed for the layout itself. Beyond that: 480p AI footage caps Realism at 7, and Mix stays at 7 until the code-made end chime and hit density are reworked.
Done in this round (re-rendered after R6's review began, not re-scored): full-bleed blue-sea hook with a white headline and a slow push-in (frame 0 was a framed grey sea); a slow push-in on every footage window; ambient motion in scenes 5 (ripples) and 9 (bubbles, pulse ring, photons on the scattered rays); slide counter removed; hook chip now enters at 0.2 s.

## Round 7 (fresh reviewer, 23 Dec, after the full-bleed re-layout) — latest scored
| Axis | R7 |
|---|---|
| Hook | 6 |
| Script / Story | 8 |
| Motion | 7 |
| Voice (metrics + earshot; nobody has listened) | 8 |
| Mix | 7 |
| Polish | 7 |
| Physics | 8 |
| Realism | 7 |

**SHIPPABLE: NO. Single blocker: Hook.** The first 1.3 s is a calm sea with a headline (the opening rainbow wipe and a slow push-in are the only events), and the 1.3-8 s sequence (portrait, then a brown 1921 sea) is the weakest stretch. Scene timings are locked to the recorded voice, so this needs a livelier opening clip: the exact prompt is in `qa/reroll-prompts.md` ("Hook clip"), and it must pass `scripts/semantic_clip_qc.py` before it enters the cut. That is owed by the user (I do not generate paid clips).
Other axes below 8: Mix 7 (earshot "close": hit density 1.93/s vs 1.86 ceiling, code-made end chime scores p_real 0.05, music bed only mildly stereo); Realism 7 (480p AI footage, labelled AI portrait of a real person with an unverified licence); Motion 7 (portrait scene still, shot 03 reused in scenes 4 and 12); Polish 7 (no designed lower third below the caption; small source lines).
Applied after R7 (re-rendered, motion audit PASS, 60.000 s, −14.0 LUFS, decode clean; not re-scored): paper plane moved off the friends' faces, source lines enlarged (26 → 29 px), caption.md Facebook-caption length corrected to 185 characters.
Layout now: 8 footage scenes full-bleed, 2 archive-portrait scenes framed, 4 paper-sheet diagrams, end card; the "slide n/14" counter is gone.

## Semantic clip QC (23 Dec 2026, `scripts/semantic_clip_qc.py`, reviewer = Claude from contact sheets + 1:1 frames)
8 PASS (01, 03, 05, 09, 12, 14, 20, 22), 4 RE-ROLL (02 listing/morphing steamer, 07 legible "F" + 1960s lab, 15 blank airbrushed medal, 17 melted hands + jagged spectrum notch). Only PASS clips are in the cut (shot 15 and 17 were replaced by windows of 09 and 03; 02 and 07 were already out). Per-clip detail: `qa/semantic-qc.json`, `qa/semantic-qc/`. Re-roll prompts: `qa/reroll-prompts.md`.

## Earshot (23 Dec; run with the system torch/transformers via PYTHONPATH, models fetched from Hugging Face)
- `earshot measure` on the mix: −14.0 LUFS, true peak −1.5 dBTP.
- `earshot critique` on the **voice stem** (`qa/earshot-voice-critique.txt`): realness p_real **0.81** (≥ 0.77 bar), 0 of 15 windows lean synthesized. Its "no music" critical flag is expected for a voice-only file and is not a defect.
- `earshot critique` on the **final mix with video** (`qa/earshot-mix-critique.txt`): "close", 20/23 metrics in range, 0 critical. Open items: salient-hit density 1.93/s vs ceiling 1.86 (driven by narration onsets, not changed by softening SFX/music hits), realness p_real 0.68 uncertain (the last 4 s, the code-made end chime, scores 0.05), stereo side −25 dB (was dual-mono; the music bed is now widened, the voice stays centred). Music presence 83 %, sync with visual events 83 %.
- Voice gate: per the user's 23 Dec decision (earshot is trusted for voice QC) the voice is **not** left "unheard-capped"; what ran is stated above. No human listen has happened. The CTA brand "नर्ड लॉजिक डॉट सी ओ" is still only Whisper-checked.

## Fixes applied after R4 (re-rendered; motion audit PASS, decode clean, 60.000 s, −14.0 LUFS)
Frame 0 / hook: opening sea clip regraded blue (it was a grey-violet sea); scene 9: the shifted Raman ray now starts at the scatter point in its own pink hue (was a free-floating amber segment); scene 8: blue penetrates deepest, violet slightly less; gauge label moved off the fish; "लगभग दस लाख में एक" (hedge added); scene 3 ship glyph on the route; scene 2 and 11 use the PASS portrait clip with an AI-ANIMATED PORTRAIT label; caption wording about the Nobel made precise; portrait licence flagged in `caption.md`.

## Known remaining weaknesses (not fixable without new clips or a re-voice)
- Every scene uses one framed-window layout with a "स्लाइड n/14" counter (reads as slides), the lower ~25 % of the frame is empty in all scenes, scene 9's panel is sparse for ~8 s.
- All footage is 480p AI video; the portrait is an AI animation of a real person (labelled).
- The voice-over line "एक भारतीय ने जवाब ढूँढा, और नोबेल जीता" can be read as "the Nobel was for the sea-colour answer"; it is the recorded take and was not changed.
- The mix's hit density and the synthetic end chime flagged by earshot.

## Gates
overlay lint 0 findings (0.25 s steps) · motion audit PASS (every scene ≥1.0/255 over 0.4 s) · Devanagari proofread by the reviewers vs script.json: no typos · end card: nerdlogic atom-bracket logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, held ≥3 s, no personal photo · cover 4 Hindi words, 3:4 crop checked · caption exactly 5 hashtags (Hindi and English), Facebook 169 chars.
Voice: OmniVoice clone of the accepted opening take, speed 1.0, no tempo change; Whisper coverage 0.968–1.017 (g11 0.974 after brand mapping; g3/g5 re-rolled), rate 2.52–3.57 w/s. Mix: voice over bed median 18.9 dB, min 13.8 dB. **Not auditioned by ear** — one human listen needed for "नर्ड लॉजिक डॉट सी ओ" and "शेयर".

## Known limits / disclosures
Facts are tier B (Wikipedia only) and must be re-checked against nobelprize.org and PIB before 28 Feb 2027. No Blender (brief fixed the Grok-clips route). Brief/script were absent from the Drive folder; shot 07 failed its clip gate and is unused. Scene 11 is an AI animation of an archive photo of a real person (labelled). Re-check `reel-king-trailer` etc. are separate branches.
