# Clip gates (12 Grok clips, reviewed by eye on contact sheets of each clip, 17–22 Dec 2026)
All clips are 480×854, 24 fps, 6.04 s, upscaled to 1080×1920/30 fps (VP9, `-an`: the AAC track is dropped at assembly). The upscale is soft; the page adds a grain pass and keeps hero clips full-bleed with a dark grade so the softness reads as film texture.
Gates: motion (the clip moves for its whole window) · ultrarealism (photographic, no painterly look) · physics (gravity, momentum, light/shadow, scale) · contact (feet/hands/objects grounded, nothing floating or intersecting) · text (no readable signage) · sensitivity (nothing that reads as disaster footage).

| Shot | Used | Motion | Realism | Physics/contact | Text | Verdict |
|---|---|---|---|---|---|---|
| 01 sky lantern over rooftops | hook, 3 windows | lantern drifts, embers flicker | PASS | lantern buoyant, light falls on roofs consistently | none | PASS |
| 02 schoolgirls from behind | 3.0–5.5 s, flipped later | people walk | PASS | feet/ground contact OK, no faces | none | PASS |
| 03 aircraft wing over farmland | 5–10 s | slow pan, clouds move | PASS | wing/horizon consistent | none | PASS |
| 05 propeller plane on grass | 10–15 s | propeller spins | PASS (slightly soft) | plane sits on the grass, shadow grounded | none | PASS |
| 07 launch plume, spectators | 15–20 s | plume rises | PASS | momentum plausible, no breakup | none | PASS, borderline: spectators' hands to heads could read as distress; used only for the launch beat |
| 09 Earth from orbit | 20–25 s | slow drift | PASS | curvature/light consistent | none | PASS |
| 12 glove and visor, station | 25–30 s | camera moves through station | PASS | scale plausible; station not shuttle | none | PASS |
| 14 foam mass on grey | 32–35 s | slow extrusion/rotation | WEAK: reads as a symbolic prop | does not tumble physically; scale is large and soft | none | ACCEPTED as symbol, labelled "चित्र प्रतीकात्मक" (diagram on top says symbolic); re-roll prompt below |
| 15 sunset contrails | 35–40 s | clouds drift, contrails shear | PASS | light consistent | none | PASS |
| 17 brass lamp, bokeh | 40–45 s | flames flicker | PASS (low-res source, soft) | flames/reflections plausible; the dark finial shape is odd | none | PASS with note |
| 20 man with green laser, telescope | 45–50 s | laser sweeps, man moves | PASS | stool/ground contact OK, beam physics plausible | none | PASS |
| 22 lantern push-in | 50–60 s | push-in | PASS | internal dissolve to a smaller lantern at ~3.9–4.3 s | none | PASS; only 0.2–2.7 s and ≥4.4 s windows used |

Realism ceiling: AI imagery at 480p; no real people are shown as Kalpana Chawla (all clips are generic). Not a defect per brief, but it caps Realism.


## Update 23 Dec 2026 (after independent review)
- s14 (foam) and s15 (sunset contrails) are no longer used. s14 read as whipped cream; s15's jagged diagonal trail echoed breakup imagery at the "contact lost" line. Slot 13 now reuses s03 (wing, mirrored, zoomed) under the symbolic foam diagram; slots 14-15 reuse s09 (Earth from orbit, mirrored, zoomed, darker). Re-roll prompts for both are in qa/reroll-prompts.md and qa/review-independent.md and would replace the reuse.
- s09 is now used in 5 slots (8-9, 12, 14-15) and s03 in 3: repetition is a known Polish cost.
