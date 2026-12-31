#!/usr/bin/env python3
"""Merge Khand 700 Devanagari + Latin subsets (OFL, assets/fonts/khand) into one TTF so a single string can mix Devanagari and digits.
Output: /tmp/sunrise_fonts/khand-700-merged.ttf and hind-600-merged.ttf (rebuilt on demand; not committed)."""
import os, sys
from fontTools.merge import Merger
from fontTools.ttLib import TTFont
F = '/home/user/video-generator/assets/fonts'; O = '/tmp/sunrise_fonts'; os.makedirs(O, exist_ok=True)
def conv(p, o):
    t = TTFont(p); t.flavor = None; t.save(o); return o
for fam, w in (('khand', '700'), ('hind', '600')):
    parts = [conv(f'{F}/{fam}/{fam}-{s}-{w}-normal.woff2', f'{O}/{fam}-{s}-{w}.ttf') for s in ('latin', 'devanagari')]
    m = Merger(); f = m.merge(parts); f.save(f'{O}/{fam}-{w}-merged.ttf')
    c = f.getBestCmap(); print(fam, w, 'digits', all(ord(x) in c for x in '0123456789:.'), 'deva', 0x0915 in c, 'latin', 0x41 in c)
