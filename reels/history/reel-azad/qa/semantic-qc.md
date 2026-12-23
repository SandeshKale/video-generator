# Semantic clip QC (frame strips start/mid/end + fastest second; qa/sem/sheet1-4.jpg)

- **shot01** PASS: Empty colonial courtroom, dolly to judge bench. Ceiling/bench stable, no warping. Royal-arms crest is a generic AI crest with no readable text. Contact: furniture grounded, shadows consistent.
- **shot02** PASS: Empty jail cell, iron cot, light shaft moves slowly; cot legs grounded with cast shadows. Lowest motion of all (diff 2.7/frame-s) but alive (light + parallax).
- **shot03** PASS: Wood-panelled courtroom, window blind light, quill and candles on table steady. No warped hands/faces (none present). Parallax and camera move throughout.
- **shot05** PASS: Village field at sunrise, long lens flare, power line and tree. Gravity/light plausible, strong parallax. Sun glare is the only artefact risk, acceptable.
- **shot07** PASS: Macro pen on lined paper, pen rolls/pans with consistent specular and soft contact shadow on the page. No text.
- **shot09** PASS: Empty tree-lined path and red cast-iron bench; camera push, leaves and mist move; bench sits on a stone pad with ground contact. No people.
- **shot12** PASS: Marigold garland close-up, petals sway; dense natural texture, no faces/text. Low information but continuous motion.
- **shot14** PASS: Tricolour on tall pole, cloth physics natural (folds, wind), correct stripe order and Ashoka chakra drawn with 24 spokes, no text. Fastest clip (21/frame-s at 5 s).
- **shot15** PASS: Stone college-style building, tilt/crane reveal; architecture stable, no melting. Generic (not a specific landmark), used with neutral voice lines.
- **shot17** PASS: Lit clay diya, flame flickers with correct buoyancy (rises, sways), glow on rim and jewels; no hands. Realistic.
- **shot20** RE-ROLL: Students walk away from camera: 8+ people visible from behind, a person with a hand to the face at the left edge in the first 1.7 s, dense small figures (face/hand warping risk at 480p). Conflicts with the no-people brief. REPLACED in the cut by shot 09 reversed+mirrored (empty path). Re-roll prompt in qa/reroll-prompts.md.
- **shot22** PASS (window 1.7-6.0 s): Courtroom aisle dolly toward the bench. Morph/ghosting only in 0.5-1.6 s, so the cut starts at 1.7 s. After that stable: benches, crest and ceiling consistent.

Result: 11 PASS, 1 RE-ROLL (shot 20, replaced in the cut). All checked on 480p source frames; softness is a resolution limit, not a defect.
