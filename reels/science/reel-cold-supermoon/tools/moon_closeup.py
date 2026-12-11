#!/usr/bin/env python3
"""Rights-clear replacement for the shot-9 close-up: an orthographic render of the NASA SVS 4720 'CGI Moon Kit' LROC colour map
(public domain; credit NASA/GSFC/Scientific Visualization Studio). 1080x1920, 30 fps, 3.0 s, slow libration drift + push-in.
Usage (from repo root): python3 reels/science/reel-cold-supermoon/tools/moon_closeup.py -> clips/work/moon9.mp4"""
import numpy as np, subprocess, os
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
R = 'reels/science/reel-cold-supermoon/'
tex = np.asarray(Image.open('reels/science/reel-supermoon-illusion/tex/moon_color_2k.jpg').convert('RGB')).astype('float32') / 255.
TH, TW = tex.shape[:2]
W, H, FPS, N = 1080, 1920, 30, 90
yy, xx = np.mgrid[0:H, 0:W].astype('float32')
bg = np.zeros((H, W, 3), 'float32'); bg[:] = (0.035, 0.045, 0.11)
rng = np.random.default_rng(5)
for _ in range(140):  # a few fixed stars behind the disc
    x, y = rng.integers(0, W), rng.integers(0, H); bg[max(0, y-1):y+1, max(0, x-1):x+1] += rng.uniform(.25, .7)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264',
                      '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p', R + 'clips/work/moon9.mp4'], stdin=subprocess.PIPE)
for f in range(N):
    u = f / (N - 1); rad = 690 + 50 * u; cx, cy = 540, 980
    lon0 = np.deg2rad(-4 + 6 * u); lat0 = np.deg2rad(2.5 - 2 * u)  # slow libration drift
    x = (xx - cx) / rad; y = -(yy - cy) / rad; r2 = x * x + y * y; inside = r2 < 1
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    # rotate view by lat0 about the x axis, then lon0
    y1 = y * np.cos(lat0) + z * np.sin(lat0); z1 = z * np.cos(lat0) - y * np.sin(lat0)
    lat = np.arcsin(np.clip(y1, -1, 1)); lon = np.arctan2(x, z1) + lon0
    u_ = ((lon / (2 * np.pi) + .5) % 1) * TW; v_ = (.5 - lat / np.pi) * TH
    col = np.stack([map_coordinates(tex[..., c], [v_, u_], order=1, mode='wrap') for c in range(3)], -1)
    limb = (0.62 + 0.38 * z) ** 0.9  # full Moon: nearly flat light, gentle limb darkening
    col = (col * limb[..., None] * 1.0) ** 1.18
    col = np.clip(col * np.array([1.0, .97, .90]), 0, 1)
    edge = np.clip((1 - np.sqrt(r2)) * rad / 1.6, 0, 1)[..., None]  # 1.6 px anti-aliased rim
    halo = np.exp(-np.clip(np.sqrt(r2) - 1, 0, 3) * 7)[..., None] * (np.sqrt(r2) >= 1)[..., None] * np.array([.10, .10, .13])
    img = bg + halo; img = img * (1 - edge) + col * edge
    p.stdin.write((np.clip(img, 0, 1) * 255).astype('uint8').tobytes())
p.stdin.close(); p.wait(); print('done', f + 1, 'frames')
