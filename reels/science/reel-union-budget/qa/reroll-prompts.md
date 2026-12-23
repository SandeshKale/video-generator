# Re-roll prompts for the Union Budget reel (Grok Imagine, vertical 9:16, 6 s, no audio needed)

Status 23 Dec: the reel now uses only clips that PASS `tools/semantic_clip_qc.py` (7 of 12; see `qa/semantic-qc.json`). The RE-ROLL clips are NOT in the reel any more: both State Emblem clips (shot01, shot22: Emblem Act and morphing lion heads), the kirana woman (shot09: identifiable real person plus legible shelf packaging), the near-static tower (shot12) and the cow-and-children steps (shot17). Prompts 1, 2, 4 and 5 below are optional replacements to add variety (the 7 usable clips fill 24 slots by re-windowing, mirroring and cropping, so repetition is reduced but not gone). A re-rolled clip must pass the semantic gate again before it goes into the page.

Do NOT re-roll the State Emblem of India (Lion Capital) as an AI image: use a neutral object instead (prompt 1 is changed accordingly). Every other fix was possible without new clips. Name any new file `shotNN` and replace the matching `f:` entry in the `SHOTS` table in `site/index.html`.

1. Neutral "national budget" object instead of the emblem (optional, hook or strip scene)
"Locked-off camera, slow 3-second dolly-in on a closed red cloth-bound account ledger tied with a cream cloth tape on a dark wooden desk, brass desk lamp casting warm light from the left, gold coins and a brass weighing scale in the soft-focus background, a gentle steam curl from a glass of chai beside it, realistic fabric and wood grain, no text, no logos, no emblem, no people, steady camera, only the light and steam move."

2. Kirana shop (replaces s09)
"Handheld vertical 9:16 video, soft daylight: an Indian grocery shop counter with glass jars of snacks; the shopkeeper in a blue sari and pink blouse is framed from the chest down so only her hands rest on the counter; she slowly unclasps her hands, picks a steel scoop, fills a paper packet from a jar, and slides it forward while the camera pushes in slightly. Correct hands with five fingers each, no face visible, no text, no logos."

3. Ledger with real motion (optional, replaces s02 used only as the blurred end-card backdrop)
"Locked-off overhead video of a worn red cloth-bound ledger open on a weathered wooden table at golden hour; an elderly hand enters, turns one blank ruled page and a brass pen rolls slightly. Pages stay blank, no writing, no text."

4. Tower or station establishing shot with movement (optional, if a second RBI-style shot is wanted)
"Vertical 9:16 video of a busy Indian city street at dusk, traffic and pedestrians moving in front of a tall plain glass office building, steady camera with a gentle slow pan, realistic reflections, no readable signs or logos."

5. Children on steps (the old shot17, replaced because it showed a cow whose head could not be cropped)
"Handheld vertical 9:16 video, soft daylight: about a dozen Indian schoolchildren in yellow shirts and brown pinafores sit barefoot on the sandstone steps of a red-stone building, glancing around, fidgeting and whispering naturally while the camera slowly pushes in. No animals, no text, no logos, anatomically correct hands, faces and feet."
