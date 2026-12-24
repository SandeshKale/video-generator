#!/usr/bin/env python3
"""Whisper coverage gate (0.93-1.08) per take, with fair normalisation: Whisper writes some numbers as digits and the brand 'Eiffel Tower' in Latin;
both are mapped back (Love & War: Whisper may write 1971/350/425/21 as digits) to the script's spoken Devanagari before the character-skeleton ratio is taken. Writes qa/coverage.json."""
import json, re, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/voice')
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
def skel(t): t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!\'"’‘ \-]', '', t); return ''.join(MERGE.get(c, c) for c in t)
NUM = {'1971': 'उन्नीस सौ इकहत्तर', '350': 'तीन सौ पचास', '425': 'चार सौ पच्चीस', '21': 'इक्कीस', '2': 'दो', '7': 'सात', '2027': 'दो हज़ार सत्ताईस', '15': 'पंद्रह', '5': 'पाँच', '12': 'बारह'}
def norm(tx):
    tx = re.sub(r'(\d)\s*,\s*(\d{3})', r'\1\2', tx); tx = re.sub(r'(?i)eiffel', 'एफ़िल', tx); tx = re.sub(r'(?i)tower', 'टावर', tx)
    tx = re.sub(r'(?i)nerd ?logic', 'नर्डलॉजिक', tx); tx = re.sub(r'(?i)\bdot\b', 'डॉट', tx); tx = re.sub(r'(?i)\bco\b', 'सी ओ', tx)
    tx = re.sub(r'\d+', lambda m: NUM.get(m.group(0), m.group(0)), tx); return tx
S = json.load(open(R + '/script.json'))['sentences']; q = json.load(open(R + '/audio/' + (sys.argv[1] if len(sys.argv) > 1 else 'qc3.json')))
G = {}
for s in S: G.setdefault(s['g'], []).append(s['B'])
out = {}
for g, bs in G.items():
    if g not in q: continue
    tx = norm(' '.join(w[0] for w in q[g]['words'])); ref = ' '.join(bs); c = len(skel(tx)) / max(1, len(skel(ref)))
    out[g] = dict(cov=round(c, 3), ok=0.93 <= c <= 1.08, heard=tx); print(g, round(c, 3), 'OK' if out[g]['ok'] else 'FAIL', '|', tx)
os.makedirs(R + '/qa', exist_ok=True); json.dump(out, open(R + '/qa/coverage.json', 'w'), ensure_ascii=False, indent=1)
