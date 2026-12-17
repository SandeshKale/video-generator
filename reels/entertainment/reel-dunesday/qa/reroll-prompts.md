# Re-roll brief — the four clips blocking Dunesday (Grok Imagine, 9:16, 6 s)

Keep the same look as the existing clips (cinematic, warm desert / cold blue interiors). No text, no logos, no watermark.

1. **Sandworm (replaces shot 12 and the "eye" shot):** a colossal Dune-style sandworm rising out of a dune, seen from a distance; its mouth is a vast circular opening ringed by radial crystalline teeth, NO eyes, NO face, NO tongue, no lizard or dinosaur head; sand pours off its ringed body; slow low-angle camera push-in; hazy amber light.
2. **Midnight queue, India (replaces shot 07):** a late-night queue outside an Indian multiplex, mostly Indian young people in casual clothes, a Hindi-language film hoarding with no readable text, warm marquee lights, people looking at their phones (hands empty of food, nothing in or under popcorn tubs); gentle handheld push-in.
3. **Paul-like figure (replaces the Paul shot):** a young man with dark wavy hair in a dark stillsuit-style desert robe, standing calm on a dune at dusk, wind moving the cloth, clean fabric (no stains), face composed; slow orbit.
4. **Runners (replaces shot 09):** two figures in dark desert gear running across a dune away from camera, dust kicking up, faces not visible or turned away (no screaming expressions), a huge sandworm ridge behind them; low tracking shot.

## Owed re-rolls — shots 07 and 17 (swappable slots, flagged)
Install with `tools/swap_clip.sh 07 new07.mp4` / `tools/swap_clip.sh 17 new17.mp4` (writes `site/clips/swap/`, registers in `site/clips.js`), then re-render and re-run the gates. Until then the shipped clips stay as flagged placeholders (`window.OWED` in `site/clips.js`).
- **Shot 07 (midnight queue):** use prompt 2 above (Indian crowd, phones in hand, hands empty, gentle handheld push-in). Accept only if the faces are Indian-looking and nothing sits in a popcorn tub.
- **Shot 17 (throne, A/D question):** "Photorealistic cinematic video, a vast dark throne hall, a lone man in dark robes stands on a raised platform in one beam of cold light, a hooded figure walks slowly toward him across the stone floor, dust motes drifting in the light, slow push-in, cold and solemn. No text, no logos, no watermark." Generate at the highest resolution Grok offers (the current source is soft at ~500 px); accept only if hands/feet are grounded with a clear floor shadow.
