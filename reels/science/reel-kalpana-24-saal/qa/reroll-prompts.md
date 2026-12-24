# Re-roll prompts (only if the reviewer or creator wants the weakest shots improved; none is required for the current cut)
Format: 9:16, 6 s, 24 fps minimum, ultrarealistic live-action look, natural motion in every frame, no readable text/logos, no recognisable real person, no captions, no audio needed.

## Shot 14 (foam mass; weakest realism, used 32.5–35 s on "foam struck the left wing")
"Ultrarealistic macro video, locked-off camera, a single lump of pale grey insulating foam, about the size of a suitcase, tumbling slowly end over end through a clear sky at high speed and shedding small crumbs that fall away with gravity, harsh morning sun with a hard shadow on the foam, shallow depth of field, slight motion blur, film grain, documentary look. No text, no people, no spacecraft, no flames."
Fallback if the model keeps rendering a soft sphere: "Ultrarealistic video, a white aircraft wing leading edge in sharp sunlight against a blue sky, a small piece of pale foam bounces off the wing's front edge and spins away behind it, the wing flexes very slightly, camera mounted on the fuselage looking along the wing, handheld micro-vibration. No text, no people."

## Shot 07 (launch plume; borderline spectator gestures)
"Ultrarealistic video, a rocket launch seen from a public viewing area about three kilometres away, a tall white smoke trail rising steadily into a blue sky, a few spectators in the foreground seen from behind photographing it with phones, calm and ordinary mood, handheld camera with gentle drift, golden morning light. No text, no logos, no faces."

## Shot 17 (brass lamp, odd dark finial; low-res source)
"Ultrarealistic video, close-up of a traditional brass diya lamp with two steady flames on a dark stone ledge, warm bokeh lights behind, the flames flicker gently and light moves on the polished brass, slow push-in, shallow depth of field, 4K sharpness, no hands, no text."

## Shot 22 (lantern push-in; internal dissolve to a smaller lantern at ~3.9–4.3 s)
"Ultrarealistic video, one glowing paper sky lantern rising slowly into a dark starry sky, steady slow push-in from below, it stays the only lantern in frame for the whole 6 s, embers drift upward, warm light on the paper seams, film grain. No cut, no dissolve, no text."

Drive upload: see the note in `scorecard.md` (the folder may not allow this connector to add files; this file is the in-repo copy).

## Added 23 Dec 2026 (from the independent review): replacements for the two shots now covered by reused footage
Style header as above. Drop each new clip into `clips/`, run `tools/prep_clips.sh`, then point slot 13 / slots 14-15 in `site/index.html` back at the new files, re-render and re-mix.

1. **Shot 14 (foam, replaces the mirrored wing reuse at 32.5-35 s).** "Ultrarealistic documentary video, bright blue sky, a rigid chunk of pale orange-tan closed-cell insulating foam, hard-edged and dry like cork or polystyrene, about the size of a suitcase, falling and tumbling end over end away from the camera, shedding small crumbs that fall with gravity, strong sun with a hard moving shadow on the foam, slight motion blur, 24 mm lens, handheld micro-vibration, film grain. No cream, no liquid, no food, no glossy surfaces, no text, no people, no spacecraft, no flames."
2. **Shot 15 (contact-lost sky, replaces the mirrored Earth reuse at 35-40 s).** "Ultrarealistic video, calm golden-hour sky seen from the ground, two or three perfectly straight, parallel white jet contrails slowly spreading and fading, soft warm clouds drifting, no smoke, no jagged or branching trails, no fire, no glow, gentle slow tilt up, film grain. No text, no people."
3. **Shot 07 (launch, optional).** Keep the prompt above and add: "the smoke trail rises in one straight, slightly wind-bent line; it never loops or curls".
4. **Shot 12 (station, optional).** "Ultrarealistic video, a gloved hand in a white pressurised suit resting on a handrail outside a space station module, Earth curving slowly below, steady camera with gentle drift, no wide-angle distortion, sharp 4K detail, sunlit side with hard shadows. No text, no logos, no face visible."

## Status after the 24 Dec "honest redesign" (branch `claude/kalpana-realism-rescue`)
The 32.5-40 s window no longer uses footage at all: the foam beat and the contact-lost beat are labelled reconstruction diagrams (see `qa/scorecard-rescue.md`). The foam and dusk-sky re-roll prompts above are therefore **optional upgrades**, not blockers: if the clips arrive, swap them in at slots 13 and 14-15 (`f:` in `site/index.html`) and re-run the semantic gate.
