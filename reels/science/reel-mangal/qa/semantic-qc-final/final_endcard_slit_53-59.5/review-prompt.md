# Vision review: final_endcard_slit_53-59.5.mp4

Open the contact sheet `contact-sheet.png` and the full-size frames next to it (`start`, `mid`, `end`, `fast_1..3`). Top row = START / MID / END; bottom row = three frames from the FASTEST-MOTION second (5.33-6.33 s), where AI artefacts are worst. Look at 1:1 for faces, hands and any text.

For EACH item answer ok=true (clean) or ok=false (RE-ROLL) with a one-line note naming the timestamp and the defect; "na": true when the item cannot apply (e.g. no people in shot).

1. **Warped face / hands** (`warped_face_hands`)
   - Check: Faces: eyes, teeth, ears, glasses, hairline symmetric and stable; no melting or doubled features. Hands: five fingers, natural joints, nothing fused to objects. Look at the fastest-second frames, where artefacts are worst.
   - RE-ROLL if: a face or hand is distorted in ANY of the six frames, or fingers/limbs are wrong in number or fuse with props

2. **Floating feet / grounding** (`floating_feet`)
   - Check: Every person, animal, vehicle and prop touches what it should: feet on the floor, wheels on the road, cups on the table. No sliding or hovering.
   - RE-ROLL if: anything hovers, sinks into the ground, slides while its feet are planted, or is not supported by anything

3. **Contact shadows and light direction** (`contact_shadows`)
   - Check: Objects cast a shadow or occlusion where they touch a surface, and shadows/highlights agree with one light direction across the frame (the light in the first and last frame must agree with the mid frame).
   - RE-ROLL if: missing contact shadow, shadow pointing against the light, or a lit object with no matching light source

4. **Physics: gravity, momentum, optics** (`physics`)
   - Check: Falling things accelerate down, liquids pour and splash plausibly, cloth and hair follow motion, collisions transfer momentum, reflections / refraction / smoke behave. Compare the fastest-second frames in order.
   - RE-ROLL if: anything falls up, stops dead without cause, passes through a solid, changes size, or a mirror/lens/shadow disagrees with the scene

5. **Likeness, logo and text errors** (`likeness_logo_text`)
   - Check: Any real person recognisable (not allowed unless labelled and cleared)? Any logo, trademark, brand badge, watermark (e.g. generator mark), legible sign, label, number or gibberish lettering? Currency, number plates, screens, book pages?
   - RE-ROLL if: a legible or half-legible word / digit / logo / watermark, an unlabelled real-person likeness, or gibberish text that reads as text

6. **Ultrarealism** (`ultrarealism`)
   - Check: Would this pass as filmed footage at phone size AND at 1:1? Skin pores and fabric weave present, materials not waxy or plastic, lens behaviour believable (focus, grain, motion blur), no cartoon / CG-render look unless that is the brief.
   - RE-ROLL if: waxy / airbrushed skin, plastic materials, CG or illustration look, over-smooth textures, or an obviously synthetic scene

7. **Temporal consistency / morphing** (`temporal_morphing`)
   - Check: Compare START vs MID vs END: same people, same clothes, same number of objects, same layout. Nothing appears, vanishes, changes colour or shape between frames without a cause. (Hard cuts inside a clip count as a failure.)
   - RE-ROLL if: identity, clothing, object count, colour or geometry changes between start / mid / end, or the clip contains a cut

Record the answers in the review JSON:
```json
{
 "final_endcard_slit_53-59.5.mp4": {
  "reviewer": "<name or model>",
  "items": {
   "warped_face_hands": {
    "ok": true,
    "na": false,
    "note": ""
   },
   "floating_feet": {
    "ok": true,
    "na": false,
    "note": ""
   },
   "contact_shadows": {
    "ok": true,
    "na": false,
    "note": ""
   },
   "physics": {
    "ok": true,
    "na": false,
    "note": ""
   },
   "likeness_logo_text": {
    "ok": true,
    "na": false,
    "note": ""
   },
   "ultrarealism": {
    "ok": true,
    "na": false,
    "note": ""
   },
   "temporal_morphing": {
    "ok": true,
    "na": false,
    "note": ""
   }
  }
 }
}
```
Any ok=false item makes the clip RE-ROLL: regenerate or replace it, then run the verifier again (the new file needs a new review).
