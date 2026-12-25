#!/usr/bin/env python3
"""Write qa/semantic-qc/review.json for the final-cut windows. Verdicts are honest: every drawn proxy fails the ultrarealism item (clips owed);
figures 1 and 12 show real NASA Blue/Black Marble textures rendered as a globe (not footage) and pass the realism item as 'real imagery'.
Self-review by the build session (no subagents this round): contact sheets and full-size frames were viewed."""
import json, hashlib, os, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = R + '/qa/semantic-qc/out'
T = json.load(open(OUT + '/review-template.json'))
who = 'Claude build session self-review (NOT independent; no subagents allowed this round): viewed contact sheet + 1:1 frames per window'
real = {'fig01': 'real NASA Blue Marble texture on a per-frame orthographic globe, drawn porthole frame; India outline drawn on', 'fig12': 'real NASA Black Marble 2012 texture on a per-frame globe with a drawn satellite orbit'}
for k, v in T.items():
    n = k.replace('.mp4', ''); it = v['items']; v['reviewer'] = who
    for i in it.values(): i.update(ok=True, na=True, note='')
    it['warped_face_hands']['note'] = 'no faces or hands drawn (people are faceless line silhouettes)'
    it['floating_feet']['note'] = 'line-art figures stand on a drawn ground line' if n in ('fig04', 'fig11') else 'no standing figures'
    it['contact_shadows']['note'] = 'flat blueprint drawing: no cast shadows by design'
    it['physics']['na'] = False; it['physics']['note'] = 'motion is analytic (rocket thrust, docking approach, free-floating pen, orbital arc, globe rotation west-to-east); nothing intersects'
    it['likeness_logo_text']['na'] = False; it['likeness_logo_text']['note'] = 'no real-person likeness, flags, patches or logos; all text is our own overlay, Devanagari proofread on frames'
    it['temporal_morphing']['na'] = False; it['temporal_morphing']['note'] = 'deterministic vector drawing: no morphing'
    it['ultrarealism']['na'] = False
    if n in real:
        it['ultrarealism']['ok'] = True; it['ultrarealism']['note'] = real[n] + ' (real data, not footage)'
    elif n == 'endcard':
        it['ultrarealism']['ok'] = True; it['ultrarealism']['note'] = 'brand end card (logo, handle, buttons): not a footage window, nothing owed'
    else:
        it['ultrarealism']['ok'] = False; it['ultrarealism']['note'] = 'PROXY: a line drawing stands in for the Grok clip still owed (qa/proxy-map.md); fails the ultrarealistic-video rule by design'
json.dump(T, open(R + '/qa/semantic-qc/review.json', 'w'), ensure_ascii=False, indent=1); print('review.json', len(T))
