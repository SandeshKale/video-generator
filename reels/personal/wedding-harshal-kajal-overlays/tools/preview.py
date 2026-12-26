#!/usr/bin/env python3
"""Composite every overlay over a dark and a light stand-in background and write contact sheets.
usage: python3 tools/preview.py            (run from this folder)"""
import glob, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'
W, H = 1080, 1920
def bg(kind):
    im = Image.new('RGB', (W, H))
    px = im.load()
    for y in range(H):
        for x in range(0, W):
            t = y / H
            if kind == 'dark':   # night temple stand-in: near-black warm vignette
                v = 1 - 0.35 * abs(x / W - .5) * 2
                c = (int((26 + 22 * (1 - t)) * v), int((14 + 10 * (1 - t)) * v), int((16 + 8 * (1 - t)) * v))
            else:                # bright daylight stand-in: pale sky to cream (hardest case for light text)
                c = (int(232 + 18 * t), int(238 + 8 * t), int(236 - 14 * t))
            px[x, y] = c
    return im
files = sorted(glob.glob(HERE + '/overlays/*.png'))
os.makedirs(HERE + '/preview', exist_ok=True)
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
except Exception: font = ImageFont.load_default()
for kind in ('dark', 'light'):
    base = bg(kind)
    tw, th = 360, 640
    sheet = Image.new('RGB', (tw * 5 + 6 * 12, (th + 34) * 2 + 3 * 12), (60, 60, 64))
    for i, f in enumerate(files):
        comp = base.copy(); ov = Image.open(f).convert('RGBA'); comp.paste(ov, (0, 0), ov)
        comp.save(f'{HERE}/preview/scene-{os.path.basename(f)[:2]}-{kind}.png')
        t = comp.resize((tw, th), Image.LANCZOS)
        x = 12 + (i % 5) * (tw + 12); y = 12 + (i // 5) * (th + 34 + 12)
        sheet.paste(t, (x, y + 30)); ImageDraw.Draw(sheet).text((x, y + 2), os.path.basename(f)[:-4], fill=(235, 235, 235), font=font)
    sheet.save(f'{HERE}/preview/contact-{kind}.png')
print('done', len(files))
