#!/usr/bin/env python3
"""reel.mp4 -> qa/frames/*.png (full size) + sheets (full-ish and 360 px phone size). usage: contact.py reel.mp4"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); mp4 = sys.argv[1]; out = R + '/qa/frames'; os.makedirs(out, exist_ok=True)
C = json.load(open(R + '/audio/cues.json')); T = json.load(open(R + '/audio/timeline.json'))['sentences']
ts = [0.0, 1.0, 2.9]
for s in T: ts += [s['start'] + .7, (s['start'] + s['end']) / 2, s['end'] - .4]
for k in ('n2', 'n3', 'n5', 'n7', 'hold43', 'sq2', 'line', 'yrs', 'cal', 'sq3', 'endcard'): ts += [C[k] - .3, C[k] + .3]
ts += [53.5, 55.0, 57.0, 59.5]
ts = sorted(set(round(min(59.9, max(0, t)), 2) for t in ts))
paths = []
for t in ts:
    p = '%s/t%06.2f.png' % (out, t)
    if not os.path.exists(p): subprocess.check_call(['ffmpeg', '-y', '-v', 'error', '-ss', str(t), '-i', mp4, '-frames:v', '1', p])
    paths.append((t, p))
def sheet(name, W, per):
    H = int(W * 16 / 9); rows = (len(paths) + per - 1) // per; S = Image.new('RGB', (W * per, (H + 22) * rows), 'white'); d = ImageDraw.Draw(S)
    for i, (t, p) in enumerate(paths):
        x, y = (i % per) * W, (i // per) * (H + 22); S.paste(Image.open(p).convert('RGB').resize((W, H)), (x, y + 22)); d.text((x + 4, y + 4), '%.2fs' % t, fill='black')
    S.save(name)
sheet(R + '/qa/sheet-A.png', 270, 8); sheet(R + '/qa/sheet-phone360.png', 360, 5)
print(len(paths), 'frames')
