# Semantic clip QC — IPL ball swing

**Clips in assembly: 0.** There is no video footage in this build (no clip generator in this container and no licensed match footage; the user's rule forbids faking match footage). `scripts/semantic_clip_qc.py` therefore has nothing to gate. The assembly is a Canvas2D *illustrative simulation* and is marked on screen ("ILLUSTRATIVE SIMULATION · NOT MATCH FOOTAGE · प्रतीकात्मक") in every frame.

| Slot | Content | Status |
|---|---|---|
| g1…g7b, end | simulation scenes (pitch top view, ball, streamlines, speed gauge, dew, over bar, calendar) | PROXY — marked; **Realism capped** (no ultrarealistic video) |
| 6 clip prompts | `qa/reroll-prompts.md` | OWED — each must pass `scripts/semantic_clip_qc.py` (faces/hands, floating feet/contact, gravity, text/logo, realism) before it replaces its scene |

Physics gates applied to the simulation (checked on frames): the ball travels pitch-ward with speed only decreasing; lateral offset grows monotonically with distance (s^2.2); the push arrow points toward the seam (rough, late-separation) side as in conventional swing; reverse swing flips the sign; ball contact/ground: no player or ground contact is shown, so no floating-feet risk; no real person or team likeness anywhere.
