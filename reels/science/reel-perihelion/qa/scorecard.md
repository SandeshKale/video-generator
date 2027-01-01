# Scorecard: Perihelion (fix pass, 1 Jan 2027)

Build only; nothing posted, scheduled or uploaded. **Self-scored by the session that made the fixes, not an independent review** (the 17 Dec card was independent).

| Axis | 17 Dec | Now | Evidence |
|---|---|---|---|
| Hook | 7 | 8 | opens on the low winter Sun over a frosty path with "सूरज सबसे पास! फिर भी ठंड?" full size at frame 0; voice from 0 s |
| Story | 8 | 8 | unchanged script; numbers match voice, screen and sources |
| Motion | 7 | 8 | clean punch-in cuts (no paper gaps or double exposure); end card has an orbiting dot, typed comment prompt and buttons; no still stretch over 1.5 s |
| Voice | 7 | 8 | same takes, not sped up; Whisper medium recognises the content words, with "सूरज" correct; earshot launch-grade on the delivered mix (the owner's 23 Dec rule). Voice stem alone: earshot "uncertain", p_real 0.60. Not heard by a person |
| Mix | 8 | 8 | -14.0 LUFS, -1.4 dBTP; voice over music+SFX median 24.1 dB, min 14.3; earshot launch-grade 22/23 (realness 0.65, minor) |
| Polish | 7 | 8 | matra collision fixed on cover and headlines; face cleared on the villager shot; old @sandesh_explains handle removed; larger tags |
| Realism | 7 | 8 | dropped the wrongly lit Earth and the tea-stall hands, cropped the blobby beach crowd. Weakest axis: campfire highlights and one Sun limb flare still look generated |

## Gates
- Semantic clip QC on the 10 windows used: 10 PASS (`qa/semantic_qc.json`; reviewer not independent).
- overlay-lint: 18 findings, all mid-entrance overshoot or deliberate overlays (the minus sign, the "एक ही दूरी" stamp across two cards).
- Delivered file: 1080x1920, 30 fps, 1800 frames, 60.00 s, stereo, faststart, decodes clean.
- End card and cover: nerdlogic logo and nerdlogic.co; no personal photo.

## Open
- The hook says "कल": correct only for a 2 Jan post.
- A native listener should still check "धरती", "ठंड", "साढ़े तेईस" and "नर्डलॉजिक डॉट को".
- Latest main not merged into this branch (the 19 Dec notice).
- s05 fog (winter look) sits under the July distance.
