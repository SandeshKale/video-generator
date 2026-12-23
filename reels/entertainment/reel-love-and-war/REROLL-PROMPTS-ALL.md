# Love & War: re-roll prompts for every clip that failed the strict semantic QC (23 Dec 2026)

Independent pass with `tools/semantic_clip_qc.py` (clips in `clips/`, review in `qa/semantic-qc/`): 5 PASS (s02, s05, s15, s17, s22), 7 RE-ROLL. Under the rule "only PASS clips enter assembly" the reel cannot ship until the clips below are re-generated and re-checked. Order of importance: **s14 (prompts in `SHOT14-SWAP.md` section 4; also in Drive), then s12, s07, s01, s03, s09, s20.** All prompts: Grok Imagine, 9:16 portrait, 6 s, generic AI imagery (no real person, no real film frame, no brand), live-action photoreal look. Keep every negative-constraint line.

**Common negative constraints (append to every prompt):** no text, letters, numbers, logos, signs, posters with lettering, no watermark or subtitles; no insignia, roundel, star, flag or national marking on any aircraft; no morphing, warping, flicker, melting, or objects appearing/vanishing; no cuts inside the clip; faces and hands stay normal and stable; feet and wheels stay in contact with the ground; no smoke or dust without a visible cause; no waxy or airbrushed skin (visible pores, fabric weave, film grain); real cinematic camera, no camera shake.

## s12 — dance rivalry (slots 5 and 22) — FAILS: dancer floats off stage 0.6–1.7 s, face jump, smoke puff over her head
> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds, 1970s Bombay cabaret. A woman in a red sequined dress dances on a small stage under warm spotlights while two men in 1970s air-force dress uniforms watch from a table in the foreground, seen from behind. She dances in place with both feet on the stage floor at all times, one steady medium shot, slow gentle push-in, the same dress, face and hairstyle from first to last frame. Soft haze from the lights only, no smoke puffs.

## s07 — jet take-off (slots 1 and 8) — FAILS: dust erupts behind an airborne jet from ~1.0 s, airframe changes by 2.2 s
> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds. A single-engine 1970s jet fighter rolls down a dusty airstrip at sunset, lifts off with landing gear still down, dust trailing the wheels only while it is on the ground, then climbs steadily away. The jet keeps the same single tail, shape, paint and size for the whole clip, correct speed and weight, golden light, long shadows, steady follow shot. No explosions, no fire, no twin-tail jets.

## s01 — hook, cabaret with two pilots (slots 0, 13, 23) — FAILS: waxy airbrushed face and dress close-up at 5.0–5.9 s
> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds. Two pilots in 1970s air-force service dress sit with their backs to the camera at a cabaret table in the foreground, watching a singer in a red feathered gown at a vintage microphone in a spotlight, warm smoke-free haze. Slow gentle push-in. Natural skin with visible pores and film grain, fabric with real weave, no airbrushed or waxy look at any moment; the singer stays at the same distance and in the same pose family throughout.

## s03 — two pilot friends (slots 2 and 12) — FAILS: US-style star-and-bar roundel on the background jet from ~3.4 s
> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds. Two young pilots in 1970s olive flight suits stand beside a parked single-engine jet fighter on an airfield at golden hour, talking and laughing, one shoulder-height medium shot, slow subtle push-in. The jet shows plain unpainted metal and olive paint only: no roundel, no star, no flag, no numbers, no letters anywhere. Same two men, same clothes, from first to last frame.

## s09 — pilot helmet close-up (slots 11 and 18) — FAILS: helmet rivets and a second cable pop in from ~2.2 s
> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds. Tight close-up of a pilot's weathered leather-and-canvas flight helmet and oxygen mask, the visor reflecting white clouds in a blue sky. He holds his gaze steady with a very small head movement. The helmet, rivets, buckle and single oxygen hose stay exactly the same from the first to the last frame (nothing new appears), shallow depth of field, natural skin texture.

## s20 — crowd outside the cinema (slots 6 and 20) — FAILS: door posters carry gibberish lettering from ~2.9 s
> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds, winter evening in 1970s Bombay. A crowd in woollen shawls and caps gathers outside a cinema with a glowing marquee of round bulbs; people chat and smile, slow steady push-in. The cinema marquee board and any posters are plain blank colour or dark painted shapes with no lettering at all, no numbers, no signs, no shop names.

## Acceptance for each re-rolled clip
Run `python3 tools/semantic_clip_qc.py clips --out qa/semantic-qc` on the new file, answer the seven checklist items on the contact sheet and the 1:1 frames, and only use the clip when the verdict is PASS. Then delete its `site/v/<name>.webm`, run `bash tools/prep_clips.sh`, restore the slot windows in `site/index.html` to the full 0–2.5 s (or original) windows, re-render and re-mix (HANDOFF steps 3–5).
