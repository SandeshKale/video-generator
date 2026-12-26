#!/usr/bin/env python3
"""Gate for the wedding overlays. Run from this folder:  python3 tools/verify.py
1. every line of the family's wording (brief-text.json) is present, character for character, in scenes.html
   (and qa/verify.json from build.mjs says the rendered text of each scene equals it);
2. the forbidden word does not appear anywhere in the folder (source, docs, json) - checked in Devanagari and Latin;
3. every overlay PNG is 1080x1920 RGBA, has real transparency, and its visible pixels stay inside x150-918 / y140-1536."""
import json, os, re, sys, glob
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/..'
bad = []
brief = json.load(open(H + '/brief-text.json', encoding='utf8'))
brief = {k: v for k, v in brief.items() if not k.startswith('_')}
html = open(H + '/scenes.html', encoding='utf8').read()
flat = re.sub(r'<[^>]+>', ' ', html); flat = re.sub(r'\s+', ' ', flat)
# the page splits long lines across <div>s and <br>; compare per scene on the rendered text from build.mjs instead
ver = json.load(open(H + '/qa/verify.json', encoding='utf8'))
for sc in ver['scenes']:
    if not sc['wording_exact']: bad.append(f"{sc['id']}: rendered text != brief")
    if sc['expected'] != re.sub(r'\s+', ' ', ' '.join(brief[sc['id']])).strip(): bad.append(f"{sc['id']}: brief-text.json changed since build")
for k, lines in brief.items():
    for ln in lines:
        words = ln.split()
        miss = [w for w in words if w not in flat and w.strip('—;,') not in flat]
        if miss: bad.append(f'{k}: words missing in scenes.html: {miss}')
if ver['issues']: bad += ['build issue: ' + i for i in ver['issues']]
# forbidden word
forbid = [re.compile('अंत' + 'रपाट'), re.compile('अन्त' + 'रपाट'), re.compile('antar' + r'\s*pa+t', re.I)]   # built from fragments so this file does not contain the word
for root, _, files in os.walk(H):
    for f in files:
        if f.endswith(('.png', '.woff2')): continue
        p = os.path.join(root, f)
        try: t = open(p, encoding='utf8').read()
        except Exception: continue
        for rx in forbid:
            if rx.search(t): bad.append(f'forbidden word in {os.path.relpath(p, H)}')
# png geometry
n = 0
for kind in ['overlays'] + sorted('layers/' + d for d in os.listdir(H + '/layers')):
    for f in sorted(glob.glob(f'{H}/{kind}/*.png')):
        im = Image.open(f); n += 1
        if im.size != (1080, 1920) or im.mode != 'RGBA': bad.append(f'{kind}/{os.path.basename(f)}: {im.size} {im.mode}'); continue
        a = im.split()[3]; bb = a.point(lambda v: 255 if v > 8 else 0).getbbox()
        if a.getextrema()[0] != 0: bad.append(f'{f}: no transparency')
        if bb is None: continue            # an intentionally empty layer
        x0, y0, x1, y1 = bb
        if x0 < 150 or x1 > 918 or y0 < 140 or y1 > 1536: bad.append(f'{kind}/{os.path.basename(f)}: visible pixels {bb} outside safe zone')
print(f'{n} PNGs checked, {len(brief)} scenes, issues: {len(bad)}')
for b in bad: print(' -', b)
sys.exit(1 if bad else 0)
