#!/usr/bin/env python3
"""Deterministic VO gate for nerdlogic.co Hindi reels (staging, 19 Dec 2026).

Two modes, same script.json:

  python3 -I tools/vo_gate.py                 # static gate, before any voice exists
  python3 -I tools/vo_gate.py --takes audio/qc3.json [--pron qa/pron_en.json]
                                              # take gate, after voice takes are made

Static gate (no audio needed, same answer every run):
  S1 words      total spoken words (B text) <= 165
  S2 speed      every sentence's TTS speed == 1.0 (pace is fixed by cutting words, never by slowing or speeding)
  S3 spelled    B text has no digits (ASCII or Devanagari) and no Latin letters: numbers are written as spoken
  S4 pace       per breath group: words / (window - 0.35 s) <= 3.6 words per second
  S5 windows    group windows are in order, do not overlap, and end by 57.0 s (end card 57-60 s)
  S6 lexicon    every lexicon term appears in B exactly as spelled; no forbidden variant appears
  S7 hedge      every sentence marked hedge=true carries "रिपोर्ट्स के मुताबिक"
  S8 screen     on-screen text (cap) is Devanagari: no Latin letters except the allowlist
  S9 cta        the last group names नर्डलॉजिक

Take gate (needs Whisper word timings, format {g: {"words": [[word, start, end], ...]}}):
  T1 coverage   Whisper character-skeleton coverage per group within 0.93-1.08
  T2 rate       measured words per second per group within 2.3-3.6
  T3 gaps       no internal silence over 0.55 s inside a take
  T4 pron       (with --pron) each lexicon term's Roman check string is heard in an English-forced transcript

Earshot (SFX licence) check: if audio/sfx/ exists, every .wav in it needs a row in audio/sfx/SOURCES.md
naming its source and licence (CC0 earshot or other). Missing rows fail E1.

Exit code 0 only when every check that could run passed. Writes qa/vo_gate.json.
"""
import json, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_WORDS, MAX_WPS, MIN_WPS, PAUSE = 165, 3.6, 2.3, 0.35
END = 57.0
HEDGE = 'रिपोर्ट्स के मुताबिक'
CAP_LATIN_OK = {'IST', 'km', 'AU', 'WPL', 'UT'}
PUNCT = r'[।,.?!:;"\'’‘()\[\]…]'


def words(t):
    return [w for w in re.split(r'\s+', re.sub(PUNCT, ' ', t)) if w]


MERGE = {'ट': 'त', 'ठ': 'थ', 'ड': 'द', 'ढ': 'ध', 'ष': 'स', 'श': 'स', 'ण': 'न', 'ञ': 'न', 'ङ': 'न', 'ज़': 'ज', 'फ़': 'फ',
         'क़': 'क', 'ख़': 'ख', 'ग़': 'ग', 'ड़': 'र', 'ढ़': 'र', 'ऑ': 'ओ', 'ऐ': 'ए', 'औ': 'ओ', 'ई': 'इ', 'ऊ': 'उ', 'आ': 'अ'}


def skel(t):
    t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!\'"’‘ \-]', '', t)
    return ''.join(MERGE.get(c, c) for c in t)


def static(S, lex):
    res = {}
    groups = {}
    for s in S:
        groups.setdefault(s['g'], []).append(s)
    allB = ' '.join(s['B'] for s in S)
    n = len(words(allB))
    res['S1_words'] = dict(ok=n <= MAX_WORDS, value=n, limit=MAX_WORDS)
    bad = [s['id'] for s in S if float(s.get('speed', 1.0)) != 1.0]
    res['S2_speed'] = dict(ok=not bad, bad=bad)
    bad = [s['id'] for s in S if re.search(r'[0-9०-९A-Za-z]', s['B'])]
    res['S3_spelled'] = dict(ok=not bad, bad=bad)
    pace, wins, prev_end = {}, [], 0.0
    order_ok = True
    for g, ss in groups.items():
        win = next((s['win'] for s in ss if 'win' in s), None)
        if not win:
            order_ok = False
            pace[g] = dict(ok=False, why='no window')
            continue
        a, b = win
        if a < prev_end - 1e-6 or b <= a or b > END + 1e-6:
            order_ok = False
        prev_end = b
        w = sum(len(words(s['B'])) for s in ss)
        rate = w / max(0.1, (b - a) - PAUSE)
        pace[g] = dict(ok=rate <= MAX_WPS, words=w, window=[a, b], wps=round(rate, 2))
    res['S4_pace'] = dict(ok=all(v['ok'] for v in pace.values()), groups=pace)
    res['S5_windows'] = dict(ok=order_ok, last_end=prev_end, end_limit=END)
    miss = [e['spoken'] for e in lex if e['spoken'] not in allB]
    forb = [f for e in lex for f in e.get('forbid', []) if f in allB]
    res['S6_lexicon'] = dict(ok=not miss and not forb, missing=miss, forbidden_found=forb, terms=len(lex))
    bad = [s['id'] for s in S if s.get('hedge') and HEDGE not in s['B']]
    res['S7_hedge'] = dict(ok=not bad, bad=bad, hedged=[s['id'] for s in S if s.get('hedge')])
    bad = []
    for s in S:
        for tok in re.findall(r'[A-Za-z]+', s.get('cap', '')):
            if tok not in CAP_LATIN_OK:
                bad.append(f"{s['id']}:{tok}")
    res['S8_screen'] = dict(ok=not bad, bad=bad)
    last = list(groups)[-1]
    res['S9_cta'] = dict(ok=any('नर्डलॉजिक' in s['B'] for s in groups[last]))
    return res


def takes(S, lex, q, pron):
    res = {}
    groups = {}
    for s in S:
        groups.setdefault(s['g'], []).append(s['B'])
    cov, rate, gaps = {}, {}, {}
    for g, bs in groups.items():
        if g not in q:
            cov[g] = dict(ok=False, why='no take')
            continue
        ws = q[g]['words']
        heard = ' '.join(w[0] for w in ws)
        c = len(skel(heard)) / max(1, len(skel(' '.join(bs))))
        cov[g] = dict(ok=0.93 <= c <= 1.08, cov=round(c, 3), heard=heard.strip())
        dur = ws[-1][2] - ws[0][1] if ws else 0
        r = len(words(' '.join(bs))) / max(0.1, dur)
        rate[g] = dict(ok=MIN_WPS <= r <= MAX_WPS, wps=round(r, 2), dur=round(dur, 2))
        gmax = max([ws[i + 1][1] - ws[i][2] for i in range(len(ws) - 1)] or [0])
        gaps[g] = dict(ok=gmax <= 0.55, max_gap=round(gmax, 2))
    res['T1_coverage'] = dict(ok=all(v['ok'] for v in cov.values()), groups=cov)
    res['T2_rate'] = dict(ok=all(v['ok'] for v in rate.values()), groups=rate)
    res['T3_gaps'] = dict(ok=all(v['ok'] for v in gaps.values()), groups=gaps)
    if pron is not None:
        text = ' '.join(pron.values()).lower()
        miss = [e['roman'] for e in lex if e.get('roman') and e['roman'].lower() not in text]
        res['T4_pron'] = dict(ok=not miss, not_heard=miss)
    return res


def earshot():
    d = os.path.join(R, 'audio', 'sfx')
    if not os.path.isdir(d):
        return None
    wavs = sorted(f for f in os.listdir(d) if f.endswith('.wav'))
    src = os.path.join(d, 'SOURCES.md')
    rows = open(src, encoding='utf-8').read() if os.path.exists(src) else ''
    miss = [w for w in wavs if w not in rows]
    return dict(ok=not miss, files=len(wavs), missing_rows=miss)


def main():
    a = sys.argv[1:]
    sj = json.load(open(os.path.join(R, 'script.json'), encoding='utf-8'))
    S = sj['sentences']
    lex = json.load(open(os.path.join(R, 'lexicon.json'), encoding='utf-8'))['terms']
    out = dict(static=static(S, lex))
    if '--takes' in a:
        q = json.load(open(os.path.join(R, a[a.index('--takes') + 1])))
        pron = json.load(open(os.path.join(R, a[a.index('--pron') + 1]))) if '--pron' in a else None
        out['takes'] = takes(S, lex, q, pron)
    e = earshot()
    if e is not None:
        out['E1_earshot'] = e
    ok = True
    for section, checks in out.items():
        items = checks.items() if section != 'E1_earshot' else [('E1_earshot', checks)]
        for k, v in items:
            ok &= v['ok']
            extra = {kk: vv for kk, vv in v.items() if kk not in ('ok', 'groups')}
            print(f"{'PASS' if v['ok'] else 'FAIL'}  {k}  {json.dumps(extra, ensure_ascii=False)}")
            if 'groups' in v and not v['ok']:
                for g, gv in v['groups'].items():
                    if not gv['ok']:
                        print(f"      {g}: {json.dumps(gv, ensure_ascii=False)}")
    os.makedirs(os.path.join(R, 'qa'), exist_ok=True)
    json.dump(out, open(os.path.join(R, 'qa', 'vo_gate.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('VO GATE:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
