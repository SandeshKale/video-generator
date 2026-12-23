# Clip gate · reel-love-and-war (13 Dec 2026, staging)

Source: Drive folder "Love and War" (under "grok clips"). All 12 clips downloaded; byte sizes match Drive exactly.

## Spec (ffprobe)
All 12: H.264, 480×854, 24 fps, 6.042 s, with an AAC track (muted in the page). PASS.

## Hard cuts (frame-to-frame mean luma difference, max ÷ median)
No hard cuts in any clip (ratios 1.1–3.8). Highest: s09 3.8 at 4.21 s and s14 3.1 at 3.58 s, both gradual changes, not cuts.

## Eyes-on (9 frames per clip at 1.5 fps, plus zooms)

| Clip | Verdict | Finding | Window used |
|---|---|---|---|
| s01 | PASS | Two pilots + performer; later frames become a performer close-up (pilots leave frame). Drinks/cigarettes (known flag). | 0.0–2.64, 3.2–5.84 |
| s02 | PASS | Clean full length. | 0.3–2.94, 3.2–5.84 |
| s03 | PASS | Faces stable 0–6 s. Tiny illegible marking on fuselage (known flag). | 0.2–2.84, 3.2–5.84 |
| s05 | PASS | Clean; reads slightly Kolkata (known flag). | 0.2–2.84, 3.3–5.94 |
| s07 | **FLAG (new)** | From ~3.2 s the single-tail jet morphs into a twin-tail F/A-18-like jet with white US-style star roundels on the wings. Clean at 2.8 s. The earlier verification missed this (it checked only 3.0 s). | 0.0–2.64, 0.15–2.79 only |
| s09 | **FLAG (new)** | A helmet buckle pops in on the left at ~2.8 s; visor turns clear around 4.4 s. | 0.0–2.64 only |
| s12 | **FLAG (new)** | A smoke puff appears above the performer's head at ~2.8 s with no source. | 0.0–2.64 only |
| s14 | **RE-ROLL (known)** | Propeller planes (P-51-like) with smoke loops; roundels readable once the planes grow (~2.0 s on). Wrong aircraft for a 1971 IAF story. | 0.0–1.7 via rate .6, one slot only |
| s15 | PASS | Clean full length; number plate blank. | 0.2–2.84, 3.2–5.84 |
| s17 | PASS | Clean full length. | 0.2–2.84, 3.3–5.94 |
| s20 | PASS | Blank marquee; illegible poster shapes at the edge (known flag). | 0.3–2.94, 3.2–5.84 |
| s22 | PASS | Loop echo of s01; drinks/cigarettes (known flag). | 0.0–2.64, 3.2–5.84 |

Recommended re-rolls: **s14** (required), **s07** worth re-rolling too so the full 6 s is usable. s09 and s12 are fine with the short windows.

## Superseded (23 Dec 2026)
The 13 Dec hand gate above is superseded by the strict tool pass in `qa/semantic-qc/` (`tools/semantic_clip_qc.py`, summary in `qa/semantic-qc/SUMMARY.md`): **5 PASS (s02, s05, s15, s17, s22), 7 RE-ROLL (s01, s03, s07, s09, s12, s14, s20)**. The delivered page uses clean windows where possible (see the SHOTS table in `site/index.html`) but six RE-ROLL clips still fill 12 of 24 slots; re-roll prompts for all seven are in `REROLL-PROMPTS-ALL.md` and in Drive "Love and War".
