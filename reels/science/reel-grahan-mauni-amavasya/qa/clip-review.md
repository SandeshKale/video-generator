# Clip QA (12 clips, 6.04 s, 480x854, 24 fps)
Method: mean abs frame diff (96px gray) per frame and per 0.25 s step (clip-motion.json); frames at 0/1.5/3/4.5/6 s reviewed in contact strips (240 px wide, i.e. below phone size). Audio/ear not relevant. Not frame-by-frame inspected between samples, so brief artifacts are unverified.

| clip | verdict | step0.25 min/median | notes | usable window |
|---|---|---|---|---|
| shot01 annular ring in clouds | PASS | 8.9 / 10.9 | Thin bright ring, clouds drift, ring grows/shifts. Geometry fine; ring slightly thickens at the end, still annular. | 0.0-6.0 |
| shot02 sangam, boats | PASS (minor WARN) | 5.6 / 9.5 | Rowing boat moves, camera pans. Crowd at bottom is tiny and blurred, no clear faces at this size; a pole/wire with bird appears. Boat contact with water plausible. Faces: re-check at full res. | 0.0-6.0 |
| shot03 diya + flowers | PASS | 8.2 / 9.7 | Diya floats and touches water, ripples radiate, flowers rotate. No text. | 0.0-6.0 |
| shot05 brass orrery | WARN | 21.7 / 34 | Strong motion. Engraved scale marks on hoops resemble tiny glyphs, not legible; also glass reflections and a shaky, fast camera (median step 34, high). Hoops hold shape. | 0.3-5.5, use slowed/cropped; or re-roll |
| shot07 Moon close-up | PASS | 13.8 / 14.7 | Continuous push-in over crater detail. This is camera zoom on a still-like subject; reads as motion but is effectively a push-in (not Ken-Burns pan of a flat still? it has parallax-free scaling): WARN-ish. Geometry sensible. | 0.0-6.0 |
| shot09 total corona | WARN | 2.5 / 3.5 | Lowest-motion clip: slow zoom of a diamond-ring/corona still, with little internal change. Label generic (not a specific eclipse). Counts as near-still/zoom. | 0.0-6.0 only if short (<=2.5 s) or re-roll |
| shot12 Patagonia + water | PASS | 10.6 / 15.5 | Water texture moves, camera rises/tilts, clouds drift. Mountains plausible (Torres-like peaks; generic). | 0.0-6.0 |
| shot14 palms at sunset | PASS (minor WARN) | 6.5 / 11.9 | Palms sway, camera tilts, sun rises into frame. Sun is pale white (not rich sunset gold). | 0.0-6.0 |
| shot15 filtered Sun with Moon bite | WARN | 0.5 / 0.9 | Very low frame diff (dark frame, 12.8 mean luma), but crescent shape visibly changes size/shape and drifts; motion is mostly a bite+zoom. Orange disc filtered look is fine; bite geometry plausible. Visibly moving but subtle. | 0.0-6.0 |
| shot17 Milky Way | PASS | 8.4 / 8.8 | Steady camera pan/tilt, stars shimmer; mountains stable. Milky Way is pinkish, acceptable. Motion is pan only (sky is static). | 0.0-6.0 |
| shot20 hand with cutting chai | WARN | 6.0 / 17.4 | Hand grips glass, scooter passes, thumb moves. Glass wobbles/tilts and hand shape changes noticeably between 0 and 1.5 s (possible finger morphing); no visible steam rising; background sign has blurred pseudo-text (not legible); hand is not a face. | 1.5-5.8 after checking fingers |
| shot22 annular ring in clouds | PASS | 11.2 / 16.5 | Ring expands then recedes, clouds move. Thin bright ring. | 0.0-6.0 |

Science: shot01/22 thin ring = correct annular. shot09 is a total eclipse corona (diamond ring bead), label as generic/illustrative; do not pair with annular narration. shot15 is a partial phase, not annular.
No readable text/brands/faces found. Nothing is a pure still, but shot09 and shot15 are the weakest.

Re-roll tweaks: shot09 "total eclipse, corona streamers shimmering and slowly rotating, stars twinkling, handheld micro-drift". shot20 "steam rising from the tea, fingers steady and wrapped around the glass, no morphing, background fully blurred". shot05 "slow smooth dolly around orrery, hoops rotating slowly, no engraved text, no camera shake".
