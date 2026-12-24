# Hero b-roll prompts (not yet generated; this cut is a data animation, labelled on screen "डेटा एनिमेशन · असली फ़ुटेज नहीं")

House rules for every prompt: vertical 9:16, 6 s, 24 fps, ultra-realistic live action, natural motion and physics, **no legible text, no logos, no currency denominations or portraits, no readable signage, no people's faces in close-up**, subtle handheld or slow dolly. Reject any clip with morphing buildings, warped hands, floating objects or garbled script.

| Scene | Replaces | Prompt |
|---|---|---|
| A (hook, 0-5 s) | pipe + counter backdrop | "Dawn over a grand stone colonial-era bank building in a coastal Indian city, empty street, warm side light, light mist, a few pigeons crossing the frame, slow push-in on the facade, no signage, no text, 9:16, ultra realistic" |
| B (income) | ledger paper | "Macro shot of a hand-ruled accounting ledger on a wooden desk, a brass pen nib moving down a column without writing legible words, warm lamp light, dust motes, shallow depth of field, no readable text" |
| C (forex) | orbiting currency glyphs | "Interior of a quiet trading floor at night, rows of dark monitors showing abstract green and amber lines with no numbers or text, slow tracking shot, soft reflections on glass, no people" |
| E (split) | split bar | "Steel vault door slowly opening in a dim room, light spilling across a polished floor, heavy mechanical motion with correct weight and shadows, no markings or text" |
| F (history) | bar chart | "Time-lapse of a calendar wall of paper pages turning in a bright office window, sunlight moving across the floor, no readable dates or text" |
| H (pockets) | wallets | "Close-up of two leather wallets on a table, a hand slides a few brass coins from one to the other, coins land with correct contact shadows and bounce, no logos, no text" |
Delivery: VP9 WebM, 540x960, into `site/clips/`, then run `scripts/semantic_clip_qc.py` (only PASS clips enter the cut).
