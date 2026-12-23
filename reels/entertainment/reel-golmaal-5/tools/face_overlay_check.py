#!/usr/bin/env python3
"""Overlay-vs-face check (OpenCV Haar frontal + profile on the clean footage frames from face_overlay_probe.mjs): prints, per slot, overlay boxes that cover a detected face
(intersection / face area), and saves faces.json. usage: python3 tools/face_overlay_check.py /root/gm/fc"""
import sys, json, cv2
d = sys.argv[1]; probe = json.load(open(d + '/probe.json'))
casc = [cv2.CascadeClassifier(cv2.data.haarcascades + n) for n in ('haarcascade_frontalface_default.xml', 'haarcascade_frontalface_alt2.xml', 'haarcascade_profileface.xml')]
out = []; bad = {}
for p in probe:
    im = cv2.imread(p['file']); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); g = cv2.equalizeHist(g); faces = []
    for c in casc:
        for (x, y, w, h) in c.detectMultiScale(g, 1.1, 5, minSize=(120, 120)): faces.append((int(x), int(y), int(w), int(h)))
    # merge near-duplicates
    uniq = []
    for f in faces:
        if not any(abs(f[0] - u[0]) < f[2] * .5 and abs(f[1] - u[1]) < f[3] * .5 for u in uniq): uniq.append(f)
    hits = []
    for b in p['boxes']:
        for f in uniq:
            ix = max(0, min(b['x'] + b['w'], f[0] + f[2]) - max(b['x'], f[0])); iy = max(0, min(b['y'] + b['h'], f[1] + f[3]) - max(b['y'], f[1]))
            cov = ix * iy / (f[2] * f[3])
            if cov > .12: hits.append((b['txt'], b['x'], b['y'], b['w'], b['h'], f, round(cov, 2)))
    out.append(dict(slot=p['slot'], t=p['t'], faces=uniq, hits=hits))
    if hits: bad.setdefault(p['slot'], []).append((p['t'], hits))
json.dump(out, open(d + '/faces.json', 'w'))
for s, v in sorted(bad.items()):
    print('slot', s, 'overlay on a face at', [x[0] for x in v], '->', [(h[0], 'box', h[1:5], 'face', h[5], 'cov', h[6]) for h in v[0][1]][:3])
print('slots with overlay-on-face:', sorted(bad), ' | faces found per slot:', {o['slot']: len(o['faces']) for o in out if o['t'] == o['slot'] * 2.5 + 1.5})
