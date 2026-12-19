#!/usr/bin/env python3
"""Re-take groups with large-v3 as the independent judge. usage: retake.py g4:3,g5:3 ...  (group:max_candidates)
Candidates are cloned from the same reference as build_voice.py; a candidate passes only if large-v3's heard text carries the required
tokens (numbers/brand) and the flow checks hold. Winner is written to audio/takes/<g>.wav (old take kept as takes_raw/<g>.prev.wav)."""
import os, sys, re, json
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_voice.py')).read().split("ONLY = [x for x")[0]
sys.argv = [sys.argv[0]] + ['1.0'] + sys.argv[1:]
exec(compile(src, 'build_voice_head', 'exec'))
import shutil
from faster_whisper import WhisperModel
lv = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=4)
def hear(a):
    a16 = librosa.resample(np.asarray(a, dtype='float32'), orig_sr=SR, target_sr=16000)
    segs, _ = lv.transcribe(a16, language='hi', beam_size=5, condition_on_previous_text=False)
    return ' '.join(s.text.strip() for s in segs)
REQ = {  # tokens (any alternative per tuple) that must appear in large-v3's text
 'g3': [('20.12', '20.1 2', 'बीस दशमलव एक दो', 'बीस दशमलव एक 2', '20 दशमलव 12', 'बारह सेंटीमीटर', '12 सेंटीमीटर', 'बारह सेंटिमीटर')],
 'g4': [('140', 'एक सौ चालीस'), ('38.9', 'अड़तीस दशमलव नौ')],
 'g5': [('20', 'बीस'), ('38.9', 'अड़तीस दशमलव नौ'), ('0.52', 'शून्य दशमलव पाँच दो', 'शून्य दशमलव 5 2')],
 'g13': [('nerdlogic', 'नर्डलॉजिक', 'नर्ड लॉजिक'), ('सब्सक्राइब', 'सबस्क्राइब'), ('आधा सेकंड',)],
}
VAR = json.load(open(os.path.join(R, 'voice', 'variants.json'))) if os.path.exists(os.path.join(R, 'voice', 'variants.json')) else {}
os.makedirs(TK + '/../takes_raw', exist_ok=True)
log = {}
for spec in sys.argv[2:]:
    gid, n = spec.split(':'); n = int(n); gi = [g for g, _ in GROUPS].index(gid); ids = dict(GROUPS)[gid]
    base = ' '.join(S[i]['B'] for i in ids); texts = [base] + VAR.get(gid, []); best = None
    for tr in range(n):
        text = texts[tr % len(texts)]; seed = int(os.environ.get('SEEDBASE', 7000)) + 53 * gi + tr; t0 = time.time()
        a = gen(text, seed, S[ids[0]].get('speed', 1.0)); heard = hear(a); words = transcribe(a)
        ok_req = all(any(alt in heard for alt in alts) for alts in REQ.get(gid, []))
        f0 = f0med(a); td = sim(timbre(a), REF_T); mg = longest_silence(a); rate = len(words) / max(.1, words[-1][2] - words[0][1]) if words else 0
        ok_flow = mg <= .75 and 2.3 <= rate <= 6.2 and td >= .93 and abs(f0 - REF_F0) <= 25
        from rapidfuzz import fuzz as _fz
        mt = _fz.ratio(skel(nn(text)), skel(nn(heard))); sc = .15 * mt + (50 if ok_req else 0) + (20 if ok_flow else 0) + 20 * td - .1 * abs(f0 - (REF_F0 + 8)) + 10 * min(1, f0var(a) / 3)
        print(gid, tr, 'req', ok_req, 'flow', ok_flow, f'sim {td:.3f} f0 {f0:.0f} sil {mg:.2f} rate {rate:.1f} dur {len(a)/SR:.2f} score {sc:.1f} ({time.time()-t0:.0f}s)\n    text: {text}\n    HEARD: {heard}', flush=True)
        if best is None or sc > best[0]: best = (sc, a, words, heard, text, ok_req, ok_flow, seed)
        if ok_req and ok_flow and tr >= 1: break      # at least two candidates compared
    sc, a, words, heard, text, okr, okf, seed = best
    if okr and okf:
        p = f'{TK}/{gid}.wav'; shutil.copy(p, f'{TK}/../takes_raw/{gid}.prev.wav'); sf.write(p, a, SR)
        qcp = OUT + '/qc3.json'; q = json.load(open(qcp)); q[gid] = dict(score=round(sc, 1), ratio=0, terms=0, f0=round(f0med(a)), sim=round(sim(timbre(a), REF_T), 3), longest_silence=round(longest_silence(a), 2), dur=round(len(a)/SR, 2), words=[(w[0], round(w[1], 3), round(w[2], 3)) for w in words], lv3=heard, text=text, seed=seed)
        json.dump(q, open(qcp, 'w'), ensure_ascii=False, indent=1); print('ACCEPTED', gid, seed, heard, flush=True)
    else: print('NOT ACCEPTED', gid, 'best heard:', heard, flush=True)
