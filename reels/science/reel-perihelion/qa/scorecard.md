# Scorecard — Perihelion (final fix pass, 17 Dec 2026)

**Shippable: NO.** Build only; nothing has been posted, scheduled or uploaded.

Independent review of the delivered `reel.mp4` (fresh reviewer, frames of the delivered file: frame 0, every scene at three times, 16 frames inside cuts, end card at 54.5/56/57.5/59.9 s, phone-size sheet). Voice and Mix are scored from numbers only: nobody here can listen.

| Axis | Previous (0b3e0c43) | Now | Note |
|---|---|---|---|
| Hook | 7 | 7 | voice starts at 0.00 s and headline is full-frame, but the villager clip has no Sun link and the "कल" onset is short (40 ms fade-in added) |
| Story | 8 | 8 | one cause chain, numbers match voice and brief |
| Motion | 8 | 7 | end card (54.5-60 s) nearly static; cream gaps and double-exposed ghost text inside a few cuts |
| Voice | 7 | 7 | numbers pass (every breath group <= 3.48 w/s, coverage 0.93-1.08 on all 13 groups, speed 1.0, no tempo change); capped because unheard |
| Mix | 7 | 8 | -14.0 LUFS, -1.5 dBTP, voice over music+SFX median 23.8 dB, min 13.7 dB, earshot launch-grade 22/23 (only realness 0.66 < 0.77); numbers only |
| Polish | 7 | 7 | small tags (~20 px "~3.3% पास" tag), data cards leave the lower third empty |
| Realism | 7 | 7 | Bondi sunbathers blobby, campfire flames blown out, Earth clip lit side wrong for 08:03 IST (disclosed on screen), villager hem/hand fold, tea-stall hands |

Axes below 8: Hook, Motion, Voice (cap), Polish, Realism. **Single blocker for the bar: new clips (Realism and Hook) plus a human listening to the voice and mix.** Everything else is fixable in the page without new assets (end-card change cadence, cut overlaps, tag sizes).

## Exact re-roll prompts
- Hook / villager (shot 01): "Man walking toward camera on a tree-lined dirt road at golden sunrise, two metal bowls balanced on his head with one hand steadying them, other arm swinging naturally with a clearly visible relaxed hand, shirt hem hanging straight, cow walking beside him, long soft shadows, low sun flare, low sun visible in the upper frame, no text."
- Earth: "Slow rotation of Earth with India and the Indian Ocean in morning daylight, terminator on the west limb, static camera, no text, no UI."
- Bondi: "Locked-off, slightly high view of Bondi Beach on a sunny morning, rolling surf, crowd kept small and far in the frame, a few distinct people with correct anatomy lying or walking, natural shadows, subtle foam motion, no close-up people, no text."
- Campfire: "Night campfire, two people seated on chairs, warm orange flame with visible shape and detail, correct firelight on faces and grass, third person fully visible, no blown highlights."
- Tea stall (1985): "Locked-off 1985 black-and-white photo animation, tea seller pours chai from a kettle into one glass held by one customer, one hand per glass, fingers distinct, hands never overlap, boy stands still watching, subtle film grain."
- Frost: "Static camera, crisp frost crystals on grass at dawn, slow push-in, no smoke."

## Checks on the delivered file
1080x1920, 30 fps, 1800 frames, exactly 60.000 s, 96 MB, decodes clean; -14.0 LUFS, -1.5 dBTP; `change-cadence` 0 stretches over 2 s (the reviewer still reads the end card as static: add a typed keyword or stamp every ~2 s); end card = nerdlogic logo + @sandesh_explains + LIKE/SHARE/SUBSCRIBE (no personal photo); cover 4 words; caption.md exactly 5 hashtags, Facebook caption 199 characters, alt text 624 characters.

## Known gaps
- Whisper large-v3 still hears "सूरज" as "सूरत", "ठंड" as "थंड", "शेयर" as "शेर": a native listener must check "सूरज", "धरती", "साढ़े तेईस", "नर्डलॉजिक डॉट को".
- "कल" is correct only for a 2 Jan publish: re-take g1 as "आज" for 3 Jan.
- Spoken words 173 (budget ~165); shot s22 unused; the `reel-render-guardrails` skill named in HANDOFF.md does not exist here.
- Posting, first comment and alt text are manual creator steps.
