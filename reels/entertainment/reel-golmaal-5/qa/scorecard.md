# Scorecard — Golmaal 5 trailer-fix cut, fix round (23 Dec 2026) — build only, NOT posted

Deliverable: `reel.mp4` (this folder) · `cover.png` · `caption.md` · `audio/narration_qc.json` · `qa/semantic-qc/` (clip gate) · `qa/earshot-final.txt` · `qa/reroll-prompts.md`. Branch `claude/reel-golmaal-5`. Publish target 7 Jan 2027; film release 8 Jan 2027. Main `3f29feac` is contained in the branch.

## VERDICT: NOT SHIPPABLE against the all-axes >= 8 bar. Single blocker: Realism 7 — the AI clips themselves (painterly faces, small mouth warps, wrong-cast stand-in faces). It needs new Grok clips (prompts in `qa/reroll-prompts.md`); the page cannot fix it. Everything else is at 8.

## Independent strict review (fresh reviewer on frames; round 4 of the fix pass, on the file before the last hook-speed tweak)
| Axis | Score | Basis |
|---|---|---|
| Hook | 8 | frame 0 composed, voice at 0.00 s, "ट्रेलर आउट!" stamp at 0.9 s; dented by a stretched mouth at ~2.2 s (fixed afterwards, see below) |
| Story | 8 | muted read is clear: gang -> release -> cast -> Sharman -> Akshay absent (empty mansion, cropped mystery figure) -> "अक्षय कहाँ हैं?" -> CTA; no villain role voiced, captioned or shown |
| Motion | 8 | no frozen frame (motion gate: 0 windows below 1.5, min 5.0), every slot alive; quietest are the empty-theatre/mansion slots |
| Voice | 8, earshot-gated | script text natural; coverage 0.963-1.0; delivered 2.73-3.64 words/s (g2 3.64 is 0.04 over the 3.6 cap, disclosed); earshot launch-grade is the voice gate (nobody has listened) |
| Mix | not assessable by the reviewer; measured | -14.2 LUFS, -1.8 dBTP, voice over music+SFX median 30.3 dB, p10 22.7, min 13.2 dB (target 13); earshot launch-grade 92% (20/23 in range, 0 critical, 0 major; minors: realness p_real 0.70 vs 0.77, near-mono, thin sub-bass) |
| Polish | 8 | no typos, no cut ghosts, end card holds ~2.9 s with the nerdlogic atom-bracket logo (no personal photo), AI label 42 px, chips no longer double |
| Realism (incl. physics) | 7 | physics now clean (no airborne/rolling vehicle); faces painterly; stand-in faces sit under cast cards (labelled AI) |

Earlier reviews of this branch: round 1 and 2 scored Hook 7, Script 7, Motion 7, Voice 7, Physics 6, Realism 6, Polish 7; round 3 Hook 8, Story 7, Motion 8, Voice 8, Polish 7, Realism 7.

## Changes this round
- **Semantic clip gate** (`scripts/semantic_clip_qc.py` from `claude/semantic-clip-qc` 3649ace6; objective checks by the script, vision review by Claude on native-size frames and zooms, bound to each file's sha256): **11 PASS, 1 RE-ROLL**. shot05 (car chase) fails: blue car on two wheels at 0-0.9 s, hovering rolled 45-70 degrees over the grey car at 4-4.8 s, model changes hatchback -> notchback. It is **removed from the cut** (slot 4 = jeep road-trip window, slot 12 = empty theatre). Windows with local faults were moved: shot01 only 0-2.5 s (slowed to 0.78x so its last 0.55 s, where mouths stretch, is not shown), shot09 only 0-5.0 s, shot17 0-5.0 s, shot22 only 3.4-5.9 s.
- **Likeness mitigation:** the mystery figure (shot09) is framed neck-down (head cropped out) in slots 1 and 11 only, tagged "प्रतीकात्मक AI दृश्य · असली लुक नहीं" on every appearance; the "अक्षय कुमार" card now sits over an empty mansion (slot 10), never on a figure.
- **Layout:** overlays moved off faces (face-detector check `tools/face_overlay_check.py`), bottom gradient lowered so the picture fills more of the frame (the lowest ~15% is Instagram's UI zone and fades on purpose), overlays end 0.02 s before each cut (no ghosts), end card fades in from 57.0 s and the top like/share/subscribe chips leave first.
- **Mix:** music duck deepened (0.74 -> 0.80): voice over music min 12.5 -> 13.2 dB, median 28.0 -> 30.3.
- Script/voice from the earlier trailer-fix pass unchanged (g1/g5/g7/g8 rewritten, g2/g3/g4/g6 kept).

## Owed / open
- **Realism blocker:** re-roll the hook bike clip (shot01), the mystery figure as a back view (shot09), the car chase (shot05, optional now) — prompts in `qa/reroll-prompts.md`. No Google Drive access here, so copy that file to the Golmaal Drive folder.
- **Tagline** on the end card ("फ़िल्म, विज्ञान और टेक की कहानियाँ") still needs the creator's OK; not finalised.
- g2 delivered rate 3.64 words/s (cap 3.6) — raw takes have no silent valley to place a pause; the voice is not re-rolled (earshot-gated).
- Not re-reviewed: the last change (hook clip slowed to 0.78x) was checked on frames only (hook frames at 1.2/1.9/2.2/2.45 s show no stretched mouths); the final scores above come from the review of the preceding file.
- Repetition: 12 clips over 24 slots; stand-in faces under the "शरमन जोशी वापस!", "लक्ष्मण 2006" and five-name cards are labelled AI but read as mislabelled.
- On 7 Jan: confirm the release is still 8 Jan and Akshay is still absent from official material.
