#!/usr/bin/env python3
"""Motion QC for a rendered reel (creator rule, 2 Dec 2026: "video QC should make sure animated and motion components exist and work").
Reads the final MP4 at 8 fps / 270x480 grey, computes dense optical flow (Farneback) between consecutive samples, splits it into
  camera motion  = the global similarity transform fitted with RANSAC (pan, tilt, push, roll), and
  object motion  = what is left after removing it (things that move on their own: walking animals, rolling wheels, rising pillars, flags, embers),
masks the caption band and Instagram's bottom UI, and reports per shot: camera px/s, object px/s, the share of samples with object motion,
and the longest stretch where neither the camera nor anything else moves. Writes <out>.json and a strip image <out>.png.
usage: python3 scripts/motion_qc.py reel.mp4 shots.json out_prefix      shots.json = [[name, t0, t1], ...]
PASS rules: every shot has object motion in >= 50 % of its samples (or is a named camera-only shot), and no stretch longer than 1.5 s is static."""
import sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw
mp4, shots_p, out = sys.argv[1], sys.argv[2], sys.argv[3]; SHOTS = json.load(open(shots_p)); FPS = 8; W, H = 270, 480
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', f'fps={FPS},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W); N = len(F)
mask = np.ones((H, W), bool); mask[int(1310 / 4):, :] = False; mask[:int(140 / 4), :] = False      # caption band + IG bottom UI, status bar
ys, xs = np.mgrid[8:H - 8:12, 8:W - 8:12]; pts = np.stack([xs.ravel(), ys.ravel()], 1).astype(np.float32); keep = mask[pts[:, 1].astype(int), pts[:, 0].astype(int)]; pts = pts[keep]
cam, obj, low, dif = np.zeros(N), np.zeros(N), np.zeros(N, bool), np.zeros(N)
for i in range(1, N):
    fl = cv2.calcOpticalFlowFarneback(F[i - 1], F[i], None, .5, 3, 15, 3, 5, 1.2, 0)
    v = fl[pts[:, 1].astype(int), pts[:, 0].astype(int)]; g = cv2.Sobel(F[i - 1], cv2.CV_32F, 1, 0) ** 2 + cv2.Sobel(F[i - 1], cv2.CV_32F, 0, 1) ** 2
    tex = g[pts[:, 1].astype(int), pts[:, 0].astype(int)] > 400; dif[i] = np.abs(F[i].astype(np.float32) - F[i - 1])[mask].mean()
    if tex.sum() < 30: low[i] = True; continue                 # too little texture for flow (sky, smooth walls): judged by frame difference instead
    A, inl = cv2.estimateAffinePartial2D(pts[tex], pts[tex] + v[tex], method=cv2.RANSAC, ransacReprojThreshold=.6)
    if A is None: continue
    pred = pts[tex] @ A[:, :2].T + A[:, 2] - pts[tex]
    P = pts[tex] / [W, H]; X = np.stack([np.ones(len(P)), P[:, 0], P[:, 1], P[:, 0] ** 2, P[:, 1] ** 2, P[:, 0] * P[:, 1]], 1)   # smooth (quadratic) field = camera + parallax
    rr = v[tex] - pred; coef, *_ = np.linalg.lstsq(X, rr, rcond=None); loc = np.linalg.norm(rr - X @ coef, axis=1)
    cam[i] = np.median(np.linalg.norm(pred, axis=1)) * FPS * 4; obj[i] = np.percentile(loc, 97) * FPS * 4      # px/s at 1080 width, localised motion only
CAM_T, OBJ_T, DIF_T = 6.0, 14.0, 4.0
rep = []
for name, t0, t1 in SHOTS:
    a, b = int(t0 * FPS) + 1, int(t1 * FPS)
    if b <= a: continue
    c, o = cam[a:b], obj[a:b]; dm = low[a:b] & (dif[a:b] > DIF_T); om = (o > OBJ_T) | dm; moving = (c > CAM_T) | om; run = best = 0
    for m in moving: run = 0 if m else run + 1; best = max(best, run)
    r = dict(shot=name, t0=t0, t1=t1, camera_px_s=round(float(np.median(c)), 1), object_px_s=round(float(np.median(o)), 1), object_share=round(float(om.mean()), 2), longest_static_s=round(best / FPS, 2), low_texture_samples=int(low[a:b].sum()))
    r['verdict'] = 'PASS' if r['object_share'] >= .5 and r['longest_static_s'] <= 1.5 else 'CHECK'; rep.append(r)
json.dump(dict(rules=f'object motion > {OBJ_T} px/s (1080 scale) in >= 50% of samples; no static stretch > 1.5 s (camera < {CAM_T} and objects < {OBJ_T}); samples too smooth for optical flow count as moving when the mean frame difference > {DIF_T}', shots=rep), open(out + '.json', 'w'), indent=1)
im = Image.new('RGB', (N * 3, 220), (16, 16, 16)); d = ImageDraw.Draw(im); m1 = max(1, np.percentile(cam, 98)); m2 = max(1, np.percentile(obj, 98))
for i in range(N):
    d.rectangle([i * 3, 100 - int(90 * min(1, cam[i] / m1)), i * 3 + 2, 100], fill=(80, 160, 255)); d.rectangle([i * 3, 210 - int(90 * min(1, obj[i] / m2)), i * 3 + 2, 210], fill=(255, 150, 60))
for name, t0, t1 in SHOTS: d.line([(int(t0 * FPS) * 3, 0), (int(t0 * FPS) * 3, 220)], fill=(220, 220, 220)); d.text((int(t0 * FPS) * 3 + 3, 2), name, fill=(240, 240, 240))
d.text((3, 104), 'camera (blue) / objects (orange)', fill=(200, 200, 200)); im.save(out + '.png')
for r in rep: print(f"{r['verdict']:5s} {r['shot']:9s} cam {r['camera_px_s']:7.1f}  obj {r['object_px_s']:7.1f}  obj-share {r['object_share']:.2f}  static {r['longest_static_s']:.2f}s")
