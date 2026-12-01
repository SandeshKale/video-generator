#!/usr/bin/env python3
"""Per-line timings of the approved narration master -> site/timing.js (+ audio/line_times.json).
Word times come from Whisper (hi, 16 kHz input) run on each breath-group take, shifted by the exact pause insertions and offsets of voice/master.py (audio/master_words.json);
`--verify` re-transcribes every group of the FINAL narration_master.wav (16 kHz mono) with Whisper and reports the largest start/end disagreement per group."""
import json, re, sys, os, difflib, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
def skel(t):
    t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!:;—\'"’‘ \-]', '', t); return ''.join(MERGE.get(c, c) for c in t)
S = json.load(open(R + '/script_verbatim.json'))['sentences']; mw = json.load(open(R + '/audio/master_words.json')); W = mw['words']
sents = []
for g in mw['groups']:
    gw = [w for w in W if w[3] == g['group']]; ids = [s for s in S if s['g'] == g['group']]
    toks = [(t, si) for si, s in enumerate(ids) for t in s['B'].split() if t != '—']
    # numbers: Whisper wrote digits, script has words; align by cumulative length instead of text for robustness
    cl = np.cumsum([max(1, len(skel(t[0]))) for t in toks]); tot = cl[-1]; wl = np.cumsum([max(1, len(skel(w[0]))) for w in gw]); wt = wl[-1]
    bounds = []
    for si in range(len(ids)):
        a = 0 if si == 0 else cl[[i for i, t in enumerate(toks) if t[1] == si - 1][-1]] / tot
        b = cl[[i for i, t in enumerate(toks) if t[1] == si][-1]] / tot; bounds.append((a, b))
    # sentence boundary inside a group = the real silence between two words (>= 0.35 s) nearest to the length-proportional split
    gaps = [(gw[i + 1][1] - gw[i][2], i) for i in range(len(gw) - 1)]
    cuts = []
    for si in range(len(ids) - 1):
        target = bounds[si][1]; cand = [(abs(wl[i] / wt - target), i) for gp, i in gaps if gp >= .35]
        cuts.append(min(cand)[1] if cand else int(np.searchsorted(wl / wt, target)))
    starts = [0] + [c + 1 for c in cuts]; ends = cuts + [len(gw) - 1]
    for si in range(len(ids)):
        sents.append(dict(id=ids[si]['id'], line=int(ids[si]['id'][1:]), group=g['group'], t0=gw[starts[si]][1], t1=gw[ends[si]][2], text=ids[si]['B']))
# refine: a sentence ends where the next sentence's pause begins (use the last word of its own range); first/last word fixed from the take
json.dump(dict(sentences=sents, groups=mw['groups'], words=W, dur=60.0), open(R + '/audio/line_times.json', 'w'), ensure_ascii=False, indent=1)
open(R + '/site/timing.js', 'w').write('window.TM=' + json.dumps(dict(sentences=sents, groups=mw['groups'], dur=60.0), ensure_ascii=False) + ';')
for s in sents: print(s['id'], round(s['t0'], 2), round(s['t1'], 2), s['text'][:34])
if '--verify' in sys.argv:
    import soundfile as sf, librosa
    from faster_whisper import WhisperModel
    y, sr = sf.read(R + '/voice/narration_master.wav'); m = y.mean(1).astype('float32'); wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4); worst = []
    for g in mw['groups']:
        lo = max(0, g['start'] - .3); a = librosa.resample(m[int(lo * sr):int((g['end'] + .3) * sr)], orig_sr=sr, target_sr=16000)
        segs, _ = wh.transcribe(a, language='hi', beam_size=5, condition_on_previous_text=False, word_timestamps=True); ww = [w for s in segs for w in s.words]
        gw = [w for w in W if w[3] == g['group']]
        print(g['group'], 'whisper first/last word', round(lo + ww[0].start, 2), round(lo + ww[-1].end, 2), '| master_words', gw[0][1], gw[-1][2], '| d_start', round(abs(lo + ww[0].start - gw[0][1]), 2), 'd_end', round(abs(lo + ww[-1].end - gw[-1][2]), 2), flush=True)
