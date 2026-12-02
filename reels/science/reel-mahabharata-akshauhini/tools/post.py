#!/usr/bin/env python3
"""Cinematic post for each Blender frame (scene-linear EXR: Combined + Depth) -> graded 1080x1920 PNG.
Steps: depth haze (warm atmospheric perspective) -> sun rays (radial blur of the bright sky toward the sun's screen point) ->
bloom -> AgX-style tonemap -> split-tone grade -> vignette -> fine grain -> Lanczos upscale. Pure function of the frame index.
usage: python3 tools/post.py IN_DIR OUT_DIR [start end]   (sidecar f#####.json per frame: sun uv, haze, ray strength, tint)"""
import sys, os, json, glob, numpy as np, OpenEXR
from PIL import Image, ImageFilter
def read(p):
    f = OpenEXR.File(p); ch = {}
    for part in f.parts:
        for k, v in part.channels.items(): ch[k] = v.pixels
    comb = next(v for k, v in ch.items() if k.endswith('Combined')); rgb = comb[..., :3].astype(np.float32)
    zk = [k for k in ch if k.endswith('Depth.Z')]; z = ch[zk[0]].astype(np.float32) if zk else np.full(rgb.shape[:2], 1e4, np.float32)
    return rgb, z
def blur(a, r):
    if r <= 0: return a
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(a, (r, r, 0))
def agx(x):
    """AgX-like base curve (log2 encode + sigmoid polynomial), good enough for a filmic roll-off"""
    x = np.maximum(x, 1e-10); lo, hi = -12.47393, 4.026069
    m = np.array([[.842479062253094, .0423282422610123, .0423756549057051], [.0784335999999992, .878468636469772, .0784336], [.0792237451477643, .0791661274605434, .879142973793104]], np.float32)
    x = x @ m.T; x = np.clip((np.log2(np.maximum(x, 1e-10)) - lo) / (hi - lo), 0, 1)
    x2 = x * x; x4 = x2 * x2
    y = 15.5 * x4 * x2 - 40.14 * x4 * x + 31.96 * x4 - 6.868 * x2 * x + .4298 * x2 + .1191 * x - .00232
    mi = np.linalg.inv(np.array([[.842479062253094, .0423282422610123, .0423756549057051], [.0784335999999992, .878468636469772, .0784336], [.0792237451477643, .0791661274605434, .879142973793104]], np.float32))
    return np.clip(np.clip(y, 0, 1) @ mi.T, 0, 1) ** 2.2      # back to linear-ish for the grade
def process(src, dst, meta, idx):
    rgb, z = read(src); H, W = z.shape; m = dict(haze=.012, haze_start=6.0, haze_col=[1.0, .78, .55], rays=.55, sun=None, exposure=0.0, warm=.06, teal=.02, sat=1.05, vig=.35, grain=.018, bloom=.18)
    m.update(meta)
    rgb = rgb * (2 ** m['exposure'])
    sky = (z > 5e3)
    f = 1 - np.exp(-np.maximum(z - m['haze_start'], 0) * m['haze']); f[sky] = 0; f = f[..., None]
    lum = rgb.mean(2, keepdims=True); hc = np.array(m['haze_col'], np.float32) * (np.percentile(lum[sky] if sky.any() else lum, 50) * .8 + .03)
    rgb = rgb * (1 - f) + hc * f
    if m['sun'] is not None and m['rays'] > 0:
        su, sv = m['sun'][0] * W, m['sun'][1] * H
        br = np.clip(rgb - np.percentile(rgb.mean(2), 92), 0, None) * (sky[..., None] * .8 + .2)
        acc = np.zeros_like(br); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); N = 28
        for k in range(N):
            s = 1 - .022 * k; xi = np.clip((su + (xx - su) * s).astype(np.int32), 0, W - 1); yi = np.clip((sv + (yy - sv) * s).astype(np.int32), 0, H - 1)
            acc += br[yi, xi] * (1 - k / N)
        rgb = rgb + acc / N * m['rays'] * 2.2
    hi = np.clip(rgb - 1.0, 0, None); rgb = rgb + (blur(hi, W * .012) + blur(hi, W * .04)) * m['bloom']
    out = agx(rgb)
    out = np.clip(out, 0, 1); c = m.get('contrast', 1.18); out = np.clip(.5 + (out ** (1 / 2.2) - .5) * c, 0, 1) ** 2.2      # S-curve in display space
    l = out.mean(2, keepdims=True); out = l + (out - l) * m['sat']
    out = out + np.array([m['warm'], m['warm'] * .45, -m['warm'] * .35]) * np.clip(l * 1.6 - .3, 0, 1) + np.array([-m['teal'] * .4, m['teal'] * .15, m['teal']]) * np.clip(1 - l * 2.5, 0, 1)
    out = np.clip(out, 0, 1) ** (1 / 2.2)
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 * .8 + ((yy - H / 2) / (H / 2)) ** 2); out = out * (1 - m['vig'] * np.clip(r - .45, 0, 1) ** 1.6)[..., None]
    im = Image.fromarray((np.clip(out, 0, 1) * 255 + .5).astype(np.uint8)).resize((1080, 1920), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32); rng = np.random.default_rng(1000 + idx); g = rng.normal(0, 1, (1920 // 2, 1080 // 2)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((1080, 1920), Image.BILINEAR)); a = a + g[..., None] * m['grain'] * 255 * (.5 + .5 * (1 - a / 255))
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(dst, optimize=False, compress_level=3)
if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
    fs = sorted(glob.glob(src + '/f*.exr'))
    if len(sys.argv) > 4: a, b = int(sys.argv[3]), int(sys.argv[4]); fs = [f for f in fs if a <= int(os.path.basename(f)[1:6]) < b]
    for f in fs:
        i = int(os.path.basename(f)[1:6]); o = f'{dst}/f{i:05d}.png'
        if os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(f): continue
        jm = f[:-4] + '.json'
        if not os.path.exists(jm): continue                      # frame still being written
        try: meta = json.load(open(jm)); process(f, o, meta, i)
        except Exception as e: print('skip', f, e, flush=True)
