#!/usr/bin/env python3
"""Motion proof of the placement spec: composites the exported layers of ONE scene over a dark stand-in, 540x960 @ 24 fps.
usage: python3 tools/motion_preview.py [scene-slug=04-groom] [seconds=7]      (needs numpy, Pillow, ffmpeg)
It is a *proof of the spec*, not a deliverable: the PNG layers + placement-spec.json are what an editor uses."""
import sys, os, json, subprocess, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'
slug = sys.argv[1] if len(sys.argv) > 1 else '04-groom'
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 7.0
FPS, W, H, S = 24, 540, 960, 0.5
ver = json.load(open(HERE + '/qa/verify.json', encoding='utf8'))
ext = next(s for s in ver['scenes'] if s['slug'] == slug)['text_extent']          # x0,y0,x1,y1 of the text block
def load(name):
    im = Image.open(f'{HERE}/layers/{name}/{slug}.png').convert('RGBA').resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0
L = {n: load(n) for n in ['glow', 'back', 'frame', 'toran', 'petals-back', 'lights', 'petals-front', 'text']}
band = np.asarray(Image.open(HERE + '/sprites/shimmer-band.png').convert('RGBA').resize((160, H))).astype(np.float32) / 255.0
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
bg = np.zeros((H, W, 3), np.float32); v = 1 - 0.35 * np.abs(xx / W - .5) * 2; t0 = (1 - yy / H)
bg[..., 0] = (26 + 22 * t0) * v / 255; bg[..., 1] = (14 + 10 * t0) * v / 255; bg[..., 2] = (16 + 8 * t0) * v / 255
ease = lambda x: 1 - (1 - np.clip(x, 0, 1)) ** 3                    # ease-out cubic
smooth = lambda x: (lambda c: c * c * (3 - 2 * c))(np.clip(x, 0, 1))
def xform(img, scale, dx, dy):
    """scale about the frame centre, then translate (px at 540x960). Cheap affine via PIL."""
    pil = Image.fromarray((img * 255).astype(np.uint8), 'RGBA')
    a = 1.0 / scale; cx, cy = W / 2, H / 2
    pil = pil.transform((W, H), Image.AFFINE, (a, 0, cx - a * (cx + dx), 0, a, cy - a * (cy + dy)), resample=Image.BICUBIC)
    return np.asarray(pil).astype(np.float32) / 255.0
def over(dst, layer, opacity=1.0):
    a = layer[..., 3:4] * opacity
    return dst * (1 - a) + layer[..., :3] * a
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{HERE}/preview/motion-proof-{slug}.mp4']
pipe = subprocess.Popen(cmd, stdin=subprocess.PIPE)
n = int(DUR * FPS); keep = {}
for i in range(n):
    t = i / FPS
    push = 1 + 0.018 * (t / DUR)                                     # one slow dolly-in shared by everything...
    par = {'back': 0.4, 'frame': 0.8, 'text': 1.0, 'toran': 1.3, 'lights': 1.0, 'petals-back': 0.6, 'petals-front': 2.2}   # ...weighted by depth (parallax)
    sc = lambda k: 1 + (push - 1) * par[k]
    img = bg.copy()
    img = over(img, L['glow'], .55 * smooth(t / 1.4) * (0.92 + 0.08 * np.sin(t * 2 * np.pi / 3.2)))
    # ivory sheet: unfurls from the centre line outward (clip), then settles
    p = smooth((t - .15) / 1.3); lay = L['back'].copy(); half = W / 2 * p * 1.25 + 1
    m = np.clip((half - np.abs(xx - W / 2)) / 70.0, 0, 1)[..., None]; lay = lay * m          # feathered centre-out unfurl
    img = over(img, xform(lay, sc('back'), 0, 0), p)
    # maroon sheet: fade + 3% settle
    p = ease((t - .55) / 1.3); img = over(img, xform(L['frame'], sc('frame') * (1 + .03 * (1 - p)), 0, 0), p)
    # toran: drops 46 px with a slow sway that damps out
    p = ease((t - 1.0) / 1.2); sway = 5 * np.sin(t * 1.3) * (0.3 + 0.7 * (1 - min(1, t / DUR)))
    img = over(img, xform(L['toran'], sc('toran'), sway, -46 * (1 - p)), p)
    # lights: fade in, flicker
    p = ease((t - 1.5) / 1.0); fl = 0.93 + 0.07 * np.sin(t * 9.1) * np.sin(t * 3.7 + 1)
    img = over(img, xform(L['lights'], sc('lights'), 0, 0), p * fl)
    # petals: far tier drifts 14 px/s, near tier 46 px/s (blurred, bigger) - wrapped
    env = np.clip(np.minimum(yy - 80, 750 - yy) / 40.0, 0, 1)[..., None]          # petals live in the safe band (y 160-1500 at full size) and fade at its edges
    pb = np.roll(L['petals-back'], int(14 * t) % H, axis=0) * env; img = over(img, xform(pb, sc('petals-back'), 4 * np.sin(t), 0), ease((t - 1.2) / 1.0) * .8)
    pf = np.roll(L['petals-front'], int(46 * t) % H, axis=0) * env; img = over(img, xform(pf, sc('petals-front'), 9 * np.sin(t * .8 + 1), 0), ease((t - 2.2) / 1.0))
    # text: feathered top-to-bottom wipe + rise (0.9 s per line band), then a shimmer sweep clipped to the letter shapes
    tx = L['text'].copy(); y0, y1 = ext[1] * S, ext[3] * S; prog = (t - 2.2) / 2.6
    front = y0 - 40 + prog * (y1 - y0 + 80); feather = 46.0
    wipe = np.clip((front - yy) / feather, 0, 1)[..., None]
    rise = 18 * (1 - ease((front - yy) / (feather * 3)))
    tx = xform(tx, sc('text'), 0, 0) * wipe
    img = over(img, tx, 1.0)
    sx = -160 + (t - 5.0) / 1.3 * (W + 320)
    if 5.0 <= t <= 6.3:
        x0 = int(sx); bx0, bx1 = max(0, x0), min(W, x0 + 160)
        if bx1 > bx0:
            bl = np.zeros((H, W), np.float32); bl[:, bx0:bx1] = band[:, bx0 - x0:bx1 - x0, 3]
            img = np.clip(img + np.array([1, .97, .86], np.float32) * (bl * tx[..., 3] * .75)[..., None], 0, 1)
    fade = 1.0 if t < DUR - .5 else (DUR - t) / .5
    pipe.stdin.write((np.clip(img * fade, 0, 1) * 255).astype(np.uint8).tobytes())
    if i in (int(.8 * FPS), int(2.0 * FPS), int(3.4 * FPS), int(5.6 * FPS), int(6.4 * FPS)): keep[i] = (np.clip(img, 0, 1) * 255).astype(np.uint8)
pipe.stdin.close(); pipe.wait()
if keep:
    ims = [Image.fromarray(v) for _, v in sorted(keep.items())]
    sheet = Image.new('RGB', (W * len(ims) // 2, H // 2)); 
    for k, im in enumerate(ims): sheet.paste(im.resize((W // 2, H // 2)), (k * W // 2, 0))
    sheet.save(f'{HERE}/preview/motion-proof-{slug}-frames.png')
print('wrote', f'preview/motion-proof-{slug}.mp4', n, 'frames')
