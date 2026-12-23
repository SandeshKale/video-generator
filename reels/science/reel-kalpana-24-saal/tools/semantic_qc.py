#!/usr/bin/env python3
"""Per-clip semantic QC helper: for every clip in site/v, writes a 12-frame strip (start..end, fastest second marked)
and motion statistics to qa/semantic/. The verdicts (warped hands/faces, floating feet, shadows, physics, text/logo,
ultrarealism) are made by eye on these strips and recorded in qa/semantic-qc.json."""
import subprocess, json, glob, os, numpy as np
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = R + '/qa/semantic'; os.makedirs(OUT, exist_ok=True)
def frames(f, fps, w=108, h=192):
    p = subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps={fps},scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'], capture_output=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, h, w).astype(np.float32)
stats = {}
for f in sorted(glob.glob(R + '/site/v/s*.webm')):
    n = os.path.basename(f)[:-5]
    g = frames(f, 12); d = np.abs(np.diff(g, axis=0)).mean(axis=(1, 2)); sec = [d[i:i+12].mean() for i in range(0, len(d) - 11, 6)]
    fast = int(np.argmax(sec)) * .5 if sec else 0
    stats[n] = {'frames@12': len(g), 'mean_diff': round(float(d.mean()), 2), 'min_diff': round(float(d.min()), 2), 'max_diff': round(float(d.max()), 2), 'fastest_second_at': fast}
    ts = [0, .5, 1, 2, 3, 4, 5, 5.9]; ts += [fast + .1, fast + .6]
    ims = []
    for t in ts:
        p = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=216:384','-f','image2pipe','-vcodec','png','-'], capture_output=True).stdout
        import io; im = Image.open(io.BytesIO(p)).convert('RGB'); ImageDraw.Draw(im).text((4, 4), f'{t:.1f}s', fill=(255, 255, 0)); ims.append(im)
    W = Image.new('RGB', (216 * 5, 384 * 2))
    for i, im in enumerate(ims): W.paste(im, ((i % 5) * 216, (i // 5) * 384))
    W.save(f'{OUT}/{n}.png')
json.dump(stats, open(OUT + '/motion.json', 'w'), indent=1); print(json.dumps(stats))
