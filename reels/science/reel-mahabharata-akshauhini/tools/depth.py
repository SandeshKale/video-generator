#!/usr/bin/env python3
"""Depth maps (Depth-Anything-V2-Small, Apache-2.0) for every plate, plus RGBA cut-outs for the unit tokens.
-> gen/<id>_depth.png (8-bit, near = white, dilated + blurred so edges don't smear) and gen/<id>_cut.png for tok_*"""
import os, sys, glob, numpy as np, torch
from PIL import Image, ImageFilter
from transformers import pipeline
from scipy import ndimage
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); torch.set_num_threads(4)
pipe = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf', device='cpu')
for f in sorted(glob.glob(f'{R}/gen/*.png')):
    if f.endswith('_depth.png') or f.endswith('_cut.png'): continue
    base = f[:-4]; im = Image.open(f).convert('RGB')
    if not os.path.exists(base + '_depth.png'):
        r = pipe(im); d = r['predicted_depth'].squeeze().float().numpy().astype(np.float32)
        d = np.array(Image.fromarray(d).resize(im.size, Image.BICUBIC)); d = (d - d.min()) / (d.max() - d.min() + 1e-9)
        D = Image.fromarray((d * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2.5)); D.save(base + '_depth.png'); print('depth', os.path.basename(f), flush=True)
    if os.path.basename(f).startswith('tok_') and not os.path.exists(base + '_cut.png'):
        a = np.asarray(im).astype(np.float32); d = np.asarray(Image.open(base + '_depth.png'), np.float32) / 255
        bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[:, :20].reshape(-1, 3), a[:, -20:].reshape(-1, 3)]), 0)
        diff = np.sqrt(((a - bg) ** 2).sum(-1)); m = (diff > 28) & (d > np.percentile(d, 30))
        m = ndimage.binary_opening(m, iterations=2); lab, n = ndimage.label(m)
        if n: k = 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1))); m = ndimage.binary_fill_holes(lab == k)
        A = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)); out = im.convert('RGBA'); out.putalpha(A)
        bb = A.getbbox(); out.crop(bb).save(base + '_cut.png'); print('cut', os.path.basename(f), bb, flush=True)
