# Re-roll prompts (Grok Imagine, 9:16, 6 s, no audio) — Raman reel "Samudra neela kyon?"
Semantic clip QC (scripts/semantic_clip_qc.py, 23 Dec 2026): 8 PASS (01, 03, 05, 09, 12, 14, 20, 22), 4 RE-ROLL (02, 07, 15, 17). None of the four RE-ROLL clips is in the final cut (15 and 17 were replaced by windows of PASS clips 09 and 03). These prompts only matter if you want the original ideas back. No paid generation was started.

## Shot 15 — Nobel medal (RE-ROLL: blank, airbrushed CG disc; replaced in scene 2 by the PASS portrait clip 09)
Close-up of a heavy antique gold Nobel-style medallion hanging from a dark ribbon, resting against dark wood, warm side light, micro scratches and fingerprints, subtle engraved concentric rings and a plain embossed profile relief with NO readable letters or digits, slow gentle camera push-in, tiny dust motes catching the light, photorealistic macro, vertical 9:16, no text, no logo, no audio.

## Shot 17 — students with prism (RE-ROLL: melted hands 4.3-5.2 s; jagged polygonal notch cuts the spectrum 1.3-5.2 s; replaced in scene 12 by a later window of PASS clip 03)
Two Indian school students in a bright science lab, a glass prism on white paper splits sunlight into a clean continuous rainbow band with smooth edges, no shadows or objects cutting the beam; they lean in and one points at the prism from the side, well away from the light path; natural well-formed hands with five fingers, calm gestures only, no hand waving; steady camera, natural window light, photorealistic, vertical 9:16, no text, no logos, no audio.

## Shot 02 — 1921 steamship (RE-ROLL: listing hull, leaning mast, overlapping decks, ship morphs between start and end; not in the cut)
Photorealistic archival-style footage of a single-funnel passenger steamship on open sea, level horizon, upright mast, smoke drifting from the funnel, gentle swell, sepia tone, steady slow tracking shot, the same ship layout from first to last frame, vertical 9:16, no text, no watermark, no audio.

## Shot 07 — 1920s lab bench (RE-ROLL: legible letter "F" on a bottle label, computer printout, fluorescent tube, 1960s American lab; not in the cut)
Black-and-white vintage 1920s Indian university science laboratory bench, wooden bench with glass flasks, beakers, a brass Bunsen burner, a wooden test-tube rack and a glass retort on a stand, soft window light, film grain. EVERY label, bottle, notebook and paper is completely blank, plain, with no letters, no digits, no writing, no printed sheets, no computer paper, no fluorescent tubes, no electrical sockets. Slow gentle dolly-in along the bench, steady camera, everything stationary except a faint dust haze. Photorealistic archival footage, vertical 9:16, no text, no watermark.

## Shot 09 — Raman portrait (PASS, but a real person's likeness)
Used in scenes 2 and 11 with the on-screen label "AI-ANIMATED PORTRAIT · ILLUSTRATIVE". Replace with a rights-cleared real archive clip if one is available.

## Hook clip (owed by the user if they want Hook >= 8) — a livelier first second
The current opening (shot 01, a calm blue sea, scene 1, 0-1.28 s) gives the viewer no visual event before the cut. Replace it with a clip that already moves like a payoff:
"Photorealistic cinematic shot, vertical 9:16, 6 s, no audio: low camera skimming just above a deep blue ocean at golden hour, a clean glass prism held in the foreground catches the sun and throws a bright rainbow band across the water surface; the camera pushes in quickly toward the horizon and the water ripples and sparkles; shallow depth of field, crisp reflections, real physics, no text, no logos, no people, no watermark."
Run it through scripts/semantic_clip_qc.py before it enters the cut (only a PASS may be assembled), then set tools/clipmap.json scene 1 to the new file.
