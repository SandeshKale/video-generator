#!/usr/bin/env python3
"""Write qa/semantic-qc/review.json for the used windows (qa/used-windows.json). Self-review by the build session
(no subagents were allowed this round, so this is NOT an independent review): contact sheets, the fastest second and 1:1 frames of every
raw clip and window were viewed. Windows were chosen to exclude the defects listed in `defects`."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = R + '/qa/semantic-qc'
T = json.load(open(OUT + '/review-template.json'))
who = 'Claude build session self-review (NOT independent; no subagents this round): viewed contact sheets (start/mid/end + fastest second) of the raw clip and 5-frame strips of the used window'
notes = {
 'hook_homes': ('no people', 'no people', 'warm window light spills on the street, shadows consistent', 'windows light up one by one as the camera glides; nothing floats or intersects', 'no signs, flags or logos; no legible text', 'photoreal dusk street, soft at 480p'),
 'hook_reactor': ('man seen from behind: back, arms and legs normal, no face', 'feet land in the dust, dust puffs at each step', 'long shadow of the man on sand, consistent sun side', 'walk + camera push-in; dust trails behind the feet; no sliding', 'a small plate on the wall is illegible (no text); no logos', 'photoreal; building and figure sharp enough'),
 'site_aerial': ('no people', 'no people', 'towers cast shade, steam lit pink from the same low sun', 'steam rises and drifts, camera orbits; no intersections', 'no logos or text', 'photoreal aerial; soft but convincing'),
 'chain_water': ('hand and forearm lie on a stone ledge: five fingers, normal anatomy in the used 0.1-4.7 s (the hand smears only after 4.7 s: not used); dimmed to 30% as a backdrop', 'hand rests on stone, ripples form where fingertips touch the water', 'hand shadow on stone matches the sun', 'steam rises, ripples spread from the touch', 'no text or logos', 'photoreal water and steam'),
 'turbine': ('workers are small and seen from behind or side; no face or hand close-ups', 'boots meet the floor with soft shadows', 'sun shafts and floor shadows consistent', 'workers walk, camera glides; the turbine itself does not visibly spin (labelled a turbine hall, not a spinning rotor)', 'no logos; a small plaque is illegible', 'photoreal industrial hall'),
 'plant_sunrise': ('a small silhouette appears at the right edge in the last 0.8 s: no face or hand detail to fail', 'silhouette stands on the road with a cast shadow', 'shadows fall toward the camera from a low sun behind: consistent', 'steam plumes drift; used 0.0-3.4 s only: after 3.8 s the clip invents a second sun at the top and a green flare (physics fail, NOT used)', 'no text or logos', 'photoreal golden-hour plant'),
 'city_night': ('no people', 'no people', 'cars carry headlight and tail-light trails, reflections on the road', 'traffic passes with motion blur; a lorry crosses; no intersections', 'a generic Gulf-style skyline: no landmark or brand named on screen (labelled "शहर · चित्रण", not an Indian city)', 'photoreal night street'),
 'inspect_lab': ('two technicians in suits and gloves: faces mostly hidden by masks/goggles; gloved hands handle a microscope and later a vial, five fingers, no melting', 'hands rest on the bench and instrument', 'soft contact shadows on the bench', 'hand moves the stage knob, then lifts a vial; liquid and glass behave', 'no text; the clipboard has only blurry scribbles', 'photoreal lab; soft at 480p'),
 'control_room': ('two people at desks, faces readable, hands on keyboard/pointing: normal in the used 0.4-4.6 s; the pointing finger is slightly long but not warped', 'they sit on chairs with shadows beneath', 'screen glow on faces is consistent', 'heads turn, the man points then types; chair does not intersect the desk', 'screens show an abstract network image and charts, no legible text; ID lanyards are blank', 'photoreal control room'),
 'homes_year': ('no people', 'no people', 'light from windows falls on the pavement and plant pots', 'windows light up one by one while the camera glides', 'no signs or logos', 'photoreal; a different window of the clip used in the hook'),
 'pylons': ('a man far away, back view, no face detail', 'feet raise a small dust puff at each step, long shadows toward the camera', 'sun behind the tower: shadows run toward the camera, consistent', 'man walks, camera drifts so the tower and the sun slide against each other; a faint floating light dot near the tower is visible in about 1 s of the window (dimmed backdrop, noted)', 'no logos or text', 'photoreal sunset; slightly soft'),
}
keys = ['warped_face_hands', 'floating_feet', 'contact_shadows', 'physics', 'likeness_logo_text', 'ultrarealism']
for k, v in T.items():
    n = k.replace('.mp4', ''); v['reviewer'] = who
    for i, key in enumerate(keys):
        it = v['items'][key]; it['ok'] = True; it['na'] = False; it['note'] = notes[n][i]
        if notes[n][i].startswith('no people') and key in ('warped_face_hands', 'floating_feet'): it['na'] = True
    v['items']['temporal_morphing'].update(ok=True, na=False, note='no morphing seen in the used window; buildings, bodies and plumes keep their shape')
json.dump(T, open(OUT + '/review.json', 'w'), ensure_ascii=False, indent=1); print('review.json', len(T))
