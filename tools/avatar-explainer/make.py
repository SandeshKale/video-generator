#!/usr/bin/env python3
"""One command: fact pack + script -> narration -> avatar ingest -> captions -> scenes -> composite -> 1080x1920 mp4 -> verify.
usage: python3 tools/avatar-explainer/make.py <project_dir> [--stage check|voice|avatar|page|render|verify] [--stills 0,3,9]
env OMNI_PY=<python that has omnivoice + faster-whisper>   (default: /root/vv/bin/python if present, else this python)"""
import os, sys, re, json, glob, shutil, hashlib, subprocess, difflib, wave, argparse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); import textnorm
ap = argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('--stage', default='all'); ap.add_argument('--stills'); A = ap.parse_args()
P = os.path.abspath(A.project); C = json.load(open(P + '/reel.config.json')); SITE = P + '/site'; AUD = P + '/audio'
rel = lambda x: os.path.normpath(os.path.join(P, x))
PY = os.environ.get('OMNI_PY') or ('/root/vv/bin/python' if os.path.exists('/root/vv/bin/python') else sys.executable)
os.makedirs(SITE + '/fonts', exist_ok=True); os.makedirs(AUD, exist_ok=True)
def die(m): sys.exit('FAIL: ' + m)
def run(*a, **k): subprocess.run([str(x) for x in a], check=True, **k)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def pcm(f, sr=48000):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-']); return np.frombuffer(raw, 'float32').copy()
def wav(f, x, sr=48000):
    w = wave.open(f, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1) * 32767).astype('int16').tobytes()); w.close()

# ---------- 1. check ----------
def check():
    photo = rel(C['avatar']['photo'])
    if not os.path.exists(photo): die(f'avatar photo missing: {photo}\n  Put the creator\'s own photo there (never a generated face) and set avatar.sha256.')
    h = hashlib.sha256(open(photo, 'rb').read()).hexdigest()
    if h != C['avatar']['sha256']: die(f'avatar photo changed: sha256 {h} != config. Identity lock: update avatar.sha256 only if this is really your photo.')
    fp = json.load(open(rel(C['factpack']))); sc = json.load(open(rel(C['script'])))
    ids = {s['id'] for s in fp['sources']}; facts = {f['id'] for f in fp['facts']}
    for f in fp['facts']:
        if not f['sources'] or set(f['sources']) - ids: die(f"fact {f['id']} has no valid source")
    for g in sc['groups']:
        if set(g['facts']) - facts: die(f"script {g['id']} cites unknown fact")
        if re.search(r'\d', g['text'] + ' ' + str((g.get('visual') or {}).get('value', ''))) and not g['facts']: die(f"script {g['id']} has a number but no fact")
    print('check ok:', len(facts), 'facts,', len(sc['groups']), 'script groups, photo', h[:12])
    if fp.get('verification', '').startswith(('search', 'brief')): print('WARNING: fact pack is from search summaries, not verified first-hand (run the Qwen step before posting)')
    return sc

# ---------- 2. narration + word times ----------
CLIP_LEN = {}
CLIP_SEG = {}                      # avatar.max_pause: frames kept per clip
CUTS = []                          # output times where a long pause or a clip join was cut (the page punches in/out there)
def keep_segments(x, vf, gap, tail=.14):
    """frame ranges [a, b) that skip silences longer than `gap`; sound and picture are cut on the same frames"""
    h = 480; r = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)]); runs = []
    for i in np.nonzero(r > max(.006, r.max() * .03))[0]:
        if runs and (i - runs[-1][1]) * .01 <= gap: runs[-1][1] = i + 1
        else: runs.append([i, i + 1])
    seg = []; runs = [u for u in runs if u[1] - u[0] >= 6]; n = int(len(x) / 48000 * vf)
    for k, (i, j) in enumerate(runs):
        a = max(0, int((i * .01 - .08) * vf)); b = min(n, int(np.ceil((j * .01 + (tail if k == len(runs) - 1 else .14)) * vf)))
        if seg and a <= seg[-1][1]: seg[-1][1] = max(seg[-1][1], b)
        else: seg.append([a, b])
    return seg
def voice(sc):
    n = AUD + '/narration.wav'; drop = rel(P + '/' + C['voice']['drop_in']); gk = C['avatar']['grok_dir']
    clips = sorted(glob.glob(P + '/' + gk + '/' + C['avatar'].get('clip_glob', 'grok_avatar_*.mp4')))
    if C['avatar']['audio'] == 'clip' and clips:
        # the clips speak in their own voice: narration = their audio, each cut shortly after its last word
        mf = P + '/inputs/grok_audio/manifest.json'
        if os.path.exists(mf) and 'clip_glob' not in C['avatar']:
            want = [c['clip'] for c in json.load(open(mf))]; have = [os.path.basename(c) for c in clips]
            if have != want: die(f'Grok clips incomplete: need {want}, found {have}')
        parts = []; gap = C['avatar'].get('max_pause'); CUTS.clear(); at = 0.0
        for c in clips:
            if gap:
                vf = C['avatar'].get('clip_fps', 25); spf = 48000 // vf; x = pcm(c); seg = keep_segments(x, vf, gap, tail=.7 if c == clips[-1] else .14)
                ys = []; end = None
                for a, b in seg:
                    y = x[a * spf:b * spf].copy(); f = min(384, len(y) // 2); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); ys.append(y)
                    if (end is None and at > 0) or (end is not None and (a - end) / vf > .35): CUTS.append(round(at, 3))
                    end = b; at += (b - a) / vf
                y = np.concatenate(ys); y = y * (.09 / (np.sqrt(np.mean(y ** 2)) + 1e-9))
                CLIP_SEG[os.path.basename(c)] = seg; CLIP_LEN[os.path.basename(c)] = len(y) / 48000; parts.append(y); continue
            x = pcm(c); h = 480; r = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)])
            last = (np.nonzero(r > max(.008, r.max() * .04))[0][-1] + 1) * h / 48000
            vf = C['avatar'].get('clip_fps', 25); L = round(min(len(x) / 48000, last + .25) * vf) / vf; y = x[:int(L * 48000)]
            y = y * (.09 / (np.sqrt(np.mean(y ** 2)) + 1e-9)); y[-480:] *= np.linspace(1, 0, 480)
            CLIP_LEN[os.path.basename(c)] = L; parts.append(np.pad(y, (0, int(L * 48000) - len(y))))
        x = np.concatenate(parts); wav(n, x / max(1, np.abs(x).max() / .97)); print('narration taken from the Grok clips:', CLIP_LEN)
    elif os.path.exists(drop): wav(n, pcm(drop)); print('narration from drop-in', drop)
    else:
        takes = all(os.path.exists(f"{AUD}/takes/{'-'.join(u)}.wav") for u in sc.get('breaths', [[g['id']] for g in sc['groups']]))
        if not takes or not os.path.exists(n) or os.environ.get('RETRY'): run(PY, HERE + '/voice.py', P)
    words_py = ("import sys,json,numpy as np,subprocess\nfrom faster_whisper import WhisperModel\n"
      "x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-']),'float32').copy()\n"
      "s,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(x,language=sys.argv[2],word_timestamps=True,condition_on_previous_text=False,vad_filter=sys.argv[2]=='hi')\n"
      "json.dump([[w.word.strip(),w.start,w.end] for g in s for w in g.words],open(sys.argv[3],'w'))")
    run(PY, '-c', words_py, n, sc['lang'], AUD + '/whisper.json', stderr=subprocess.DEVNULL)
    return n

def timing(sc, total):
    heard = json.load(open(AUD + '/whisper.json')); words = []
    for g in sc['groups']:
        keys = {textnorm.skel(k) for k in g.get('key', [])}
        words += [{'w': w, 'g': g['id'], 'k': textnorm.skel(w) in keys, 't0': None, 't1': None} for w in g['text'].split()]
    spoken = sc['lang'] == 'hi'
    said = [(w, g['id']) for g in sc['groups'] for w in (g.get('say', g['text']) if spoken else g['text']).split()]
    times, share = textnorm.align([w for w, _ in said], [tuple(h) for h in heard])
    for g in sc['groups']:
        ws = [w for w in words if w['g'] == g['id']]; st = [times[i] for i, (_, gid) in enumerate(said) if gid == g['id']]
        n, m = len(st), len(ws)
        for k, w in enumerate(ws):
            span = [x for x in st[k * n // m: max(k * n // m + 1, -(-(k + 1) * n // m))] if x]
            if span: w['t0'], w['t1'] = span[0][0], span[-1][1]
    for i in range(1, len(words)):                                    # keep word starts in order
        if words[i]['t0'] is not None:
            prev = next((words[j]['t0'] for j in range(i - 1, -1, -1) if words[j]['t0'] is not None), 0)
            if words[i]['t0'] < prev: words[i]['t0'] = words[i]['t1'] = None
    for w in words: w['est'] = w['t0'] is None                  # not heard: time is interpolated, so leave it out of level checks
    matched = sum(w['t0'] is not None for w in words)
    for i, w in enumerate(words):                                   # interpolate unmatched words between neighbours
        if w['t0'] is None:
            j = i
            while j < len(words) and words[j]['t0'] is None: j += 1
            lo = words[i - 1]['t1'] if i else 0.0; hi = words[j]['t0'] if j < len(words) else total - .9
            step = max(.05, (hi - lo) / (j - i))
            for k in range(i, j): words[k]['t0'] = lo + step * (k - i); words[k]['t1'] = lo + step * (k - i + 1)
    print(f'timing: {matched}/{len(words)} script words timed from audio (char match {share:.0%})')
    if share < (.55 if spoken else .8): die('narration does not match the script')
    shots = []
    for g in sc['groups']:
        ws = [w for w in words if w['g'] == g['id']]; chunks = []; cur = []
        for w in ws:
            cur.append(w)
            if len(cur) >= 4 or w['w'][-1] in '.?!:।' or (len(cur) >= 2 and w['w'][-1] == ',') or sum(len(x['w']) for x in cur) > 22: chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        shots.append({'id': g['id'], 'visual': g.get('visual'), 'layout': g['layout'], 'words': ws, 'chunks': [{'t0': c[0]['t0'], 'words': c} for c in chunks], 'start': max(0, ws[0]['t0'] - .12)})
    shots[0]['start'] = 0
    for i, s in enumerate(shots):
        s['end'] = shots[i + 1]['start'] if i + 1 < len(shots) else total
        if s['id'] in C.get('step_cards', {}): s['step'] = C['step_cards'][s['id']]
        if s['id'] in C.get('glow', {}): s['glow'] = C['glow'][s['id']]
    return shots

# ---------- 3. avatar: Grok packet + ingest ----------
def start_frame(out):
    """the creator's exact photo pixels on chroma green (9:16), so later clips key cleanly around the hair"""
    run(C['avatar'].get('matte_python', PY), os.path.join(HERE, 'matte.py'), '--green-frame', rel(C['avatar']['photo']), ','.join(map(str, C['avatar']['face_box'])), out)

def stitch(items, od, fps=25, segs=None):
    """items = [(clip path, seconds)] -> site/host.webm; segs = {clip name: [[first, end) frames to keep]}"""
    os.makedirs(od, exist_ok=True); parts = []
    for i, (src, L) in enumerate(items):
        out = f'{od}/{i:02d}.part.webm'
        cut = ''
        if segs:
            cut = "select='" + '+'.join(f'between(n\\,{a}\\,{b - 1})' for a, b in segs[os.path.basename(src)]) + f"',setpts=N/{fps}/TB,"
        run('ffmpeg', '-v', 'error', '-y', '-i', src, '-an', '-vf', f'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={fps},{cut}tpad=stop_mode=clone:stop_duration=20', '-r', fps, '-t', f'{L:.3f}', '-c:v', 'libvpx-vp9', '-crf', '24', '-b:v', '0', '-g', '12', out); parts.append(out)
    open(od + '/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', od + '/list.txt', '-c', 'copy', SITE + '/host.webm')
    for p in parts + [od + '/list.txt']: os.remove(p)

def clip_avatar(clips):
    a = C['avatar']; vf = a.get('clip_fps', 25)
    if a.get('matte'):                                              # same cut-out as narration mode
        if subprocess.run([a.get('matte_python', PY), os.path.join(HERE, 'matte.py'), P]).returncode: die('matting failed')
        clips = [P + '/inputs/grok_matted/' + os.path.basename(c) for c in clips]
    stitch([(c, CLIP_LEN[os.path.basename(c)]) for c in clips], AUD + '/tmp_stitch', vf, CLIP_SEG or None); os.rmdir(AUD + '/tmp_stitch')
    shutil.copy(rel(a['photo']), SITE + '/photo.jpg'); print('avatar: stitched', len(clips), 'clips (their own voice)' + (f", pauses over {a['max_pause']}s cut, {len(CUTS)} punch points" if CLIP_SEG else ''))
    return ({'photo': 'photo.jpg', 'video': 'host.webm', 'video_fps': vf, 'face_box': a['face_box'], 'backdrop': a.get('backdrop', 'rgb(0,0,0)') if a.get('matte') else 'rgb(0,0,0)',
             'eye_y': a.get('clip_eye_y', a['eye_y']), 's_zoom': a.get('s_zoom', 1), 's_eye_y': a.get('s_eye_y'), 'f_zoom': a['f_zoom'], 'f_eye_y': a['f_eye_y'],
             'punch': CUTS if CLIP_SEG else []}, clips)

def warp_avatar(shots, total):
    """narration stays ours; the clips' picture is retimed so each word's mouth shapes land on our word"""
    a = C['avatar']; mf = json.load(open(P + '/inputs/grok_audio/manifest.json'))
    clips = sorted(glob.glob(P + '/' + a['grok_dir'] + '/grok_avatar_*.mp4'))
    want = [c['clip'] for c in mf]; have = [os.path.basename(c) for c in clips]
    if have != want: die(f'Grok clips incomplete: need {want}, found {have}')
    if a.get('matte'):                                              # cut-out versions on one backdrop (matte.py, cached)
        if subprocess.run([a.get('matte_python', PY), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'matte.py'), P]).returncode: die('matting failed')
        clips = [P + '/inputs/grok_matted/' + os.path.basename(c) for c in clips]
    lens = [round(dur(c) * 25) / 25 for c in clips]; stitch(list(zip(clips, lens)), AUD + '/tmp_stitch'); os.rmdir(AUD + '/tmp_stitch')
    code = ("import sys,json,numpy as np,subprocess\nfrom faster_whisper import WhisperModel\nm=WhisperModel('small',device='cpu',compute_type='int8')\nout=[]\nfor f in sys.argv[2:]:\n"
            "    x=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-']),'float32').copy()\n"
            "    s,_=m.transcribe(x,language=sys.argv[1].split('.lang-')[-1],word_timestamps=True,condition_on_previous_text=False)\n    out.append([[w.word.strip(),w.start,w.end] for g in s for w in g.words])\njson.dump(out,open(sys.argv[1].split('.lang-')[0],'w'))")
    run(PY, '-c', code, AUD + '/clip_words.json.lang-' + json.load(open(rel(C['script'])))['lang'], *clips, stderr=subprocess.DEVNULL)
    # one clip per narration chunk: each is retimed inside its own span, so drift never carries over
    ours = [w for s in shots for w in s['words']]
    pts = []; rates = []; matched = 0; per = []; off = 0.0
    for i, (words, L, c) in enumerate(zip(json.load(open(AUD + '/clip_words.json')), lens, mf)):
        t0, t1 = c['start'], (total if i == len(mf) - 1 else c['end'])
        mine = [w for w in ours if t0 - .02 <= w['t0'] < t1 - .02]
        if not mine or not words: die(f"{c['clip']}: no words to align")
        times, _ = textnorm.align([w['w'] for w in mine], [tuple(h) for h in words])
        a0, a1 = mine[0]['t0'], mine[-1]['t1']; v0, v1 = words[0][1], min(words[-1][2], L - .08)
        r = (v1 - v0) / max(.1, a1 - a0)                              # how much slower the clip speaks than the narration
        p = [(a0, v0)]; n = 0
        for w, h in zip(mine, times):
            if not h: continue
            n += 1
            for t, v in ((w['t0'], h[0]), (w['t1'], h[1])):
                dt, dv = t - p[-1][0], v - p[-1][1]
                if dt >= .35 and a1 - t >= .25 and .6 * r * dt <= dv <= 1.6 * r * dt and v <= v1: p.append((t, v))
        matched += n
        if a1 > p[-1][0] and v1 > p[-1][1]: p.append((a1, v1))
        n_anchor = len(p)
        p = [(t0, max(0.0, v0 - (a0 - t0) * r))] + [q for q in p if q[0] > t0 + 1e-3]
        p.append((t1 - .001, min(L - .05, p[-1][1] + (t1 - .001 - p[-1][0]))))
        # word anchors alone make the picture lurch: average the map over 0.9 s (stays monotonic)
        g = np.arange(t0, t1, .04); h_ = 11
        ext = np.concatenate([g[0] - .04 * np.arange(h_, 0, -1), g, g[-1] + .04 * np.arange(1, h_ + 1)])
        tx, vx = np.array([q[0] for q in p]), np.array([q[1] for q in p])
        val = np.interp(ext, tx, vx) + np.minimum(0, ext - tx[0]) * r + np.maximum(0, ext - tx[-1]) * r
        sm = np.clip(np.convolve(val, np.ones(2 * h_ + 1) / (2 * h_ + 1), 'valid'), 0, L - .05)
        p = [(float(a_), float(b_)) for a_, b_ in zip(g[::4], sm[::4])] + [(t1 - .001, float(sm[-1]))]
        cr = [(y[1] - x[1]) / (y[0] - x[0]) for x, y in zip(p, p[1:]) if y[0] - x[0] > .1 and y[1] < L - .06 and x[1] > 0]
        rates += cr; per.append({'clip': c['clip'], 'anchors': n_anchor, 'pace': round(r, 2), 'words': f'{n}/{len(mine)}'})
        pts += [(t, v + off) for t, v in p]; off += L
    sync = {'words_matched': f'{matched}/{len(ours)}', 'anchors': sum(q['anchors'] for q in per), 'video_speed_min': round(min(rates), 2), 'video_speed_max': round(max(rates), 2), 'per_clip': per}
    bad = [q['clip'] for q in per if q['anchors'] < 3]
    if bad: die(f'lip-sync retime failed, too few word anchors in {bad}')
    print('lip-sync retime:', sync)
    shutil.copy(rel(a['photo']), SITE + '/photo.jpg')
    return ({'photo': 'photo.jpg', 'video': 'host.webm', 'video_fps': 25, 'map': [[round(t, 3), round(v, 3)] for t, v in pts], 'sync': sync, 'face_box': a['face_box'], 'backdrop': a.get('backdrop', 'rgb(5,5,7)'),
             'eye_y': a.get('clip_eye_y', a['eye_y']), 's_zoom': a.get('s_zoom', 1), 's_eye_y': a.get('s_eye_y'), 'f_zoom': a['f_zoom'], 'f_eye_y': a['f_eye_y']}, clips)

def avatar(shots, narration, total):
    mx = C['avatar']['chunk_max_s']; od = P + '/inputs/grok_audio'
    if C['avatar']['audio'] == 'narration' and glob.glob(P + '/' + C['avatar']['grok_dir'] + '/grok_avatar_*.mp4'): return warp_avatar(shots, total)
    if CLIP_LEN: return clip_avatar(sorted(glob.glob(P + '/' + C['avatar']['grok_dir'] + '/' + C['avatar'].get('clip_glob', 'grok_avatar_*.mp4'))))
    shutil.rmtree(od, ignore_errors=True); os.makedirs(od)
    chunks = []
    groups = json.load(open(rel(C['script']))).get('chunks')                  # one avatar clip per listed chunk
    for s in shots:                                                 # cut only at shot (sentence) boundaries
        same = groups and chunks and any(chunks[-1]['last'] in u and s['id'] in u for u in groups)
        if same: chunks[-1].update(end=s['end'], last=s['id']); chunks[-1]['text'] += ' ' + ' '.join(w['w'] for w in s['words'])
        elif groups: chunks.append({'start': s['start'], 'end': s['end'], 'last': s['id'], 'text': ' '.join(w['w'] for w in s['words'])})
        elif chunks and s['end'] - chunks[-1]['start'] <= mx: chunks[-1]['end'] = s['end']; chunks[-1]['text'] += ' ' + ' '.join(w['w'] for w in s['words'])
        else: chunks.append({'start': s['start'], 'end': s['end'], 'text': ' '.join(w['w'] for w in s['words'])})
    x = pcm(narration)
    for i, c in enumerate(chunks, 1):
        c['file'] = f'chunk_{i:02d}.wav'; c['clip'] = f'grok_avatar_{i:02d}.mp4'; wav(f"{od}/{c['file']}", x[int(c['start'] * 48000):int(c['end'] * 48000)])
    json.dump(chunks, open(od + '/manifest.json', 'w'), indent=1)
    tpl = open(ROOT + '/prompts/grok_avatar.md').read().split('```')
    for i, c in enumerate(chunks, 1):
        open(f'{od}/chunk_{i:02d}.prompt.txt', 'w').write(tpl[1].strip().replace('[n/N]', f'{i}/{len(chunks)}').replace('[exact line]', c['text']) + ''.join(f'\nMood for this clip: {m}\n' for m in json.load(open(rel(C['script']))).get('direction', [])[i - 1:i]) + '\nNegative: ' + tpl[3].strip() + '\n')
    start_frame(od + '/start_frame_9x16.png')
    gd = P + '/' + C['avatar']['grok_dir']; os.makedirs(gd, exist_ok=True); clips = sorted(glob.glob(gd + '/grok_avatar_*.mp4'))
    info = {'photo': 'photo.jpg', 'face_box': C['avatar']['face_box'], 'backdrop': 'rgb(5,5,7)', 'eye_y': C['avatar']['eye_y'], 'f_zoom': C['avatar']['f_zoom'], 'f_eye_y': C['avatar']['f_eye_y']}
    shutil.copy(rel(C['avatar']['photo']), SITE + '/photo.jpg')
    if os.path.exists(SITE + '/host.webm'): os.remove(SITE + '/host.webm')
    if clips:
        want = [c['clip'] for c in chunks]; have = [os.path.basename(c) for c in clips]
        if have != want: die(f'Grok clips incomplete: need {want}, found {have}')
        parts = []
        for c in chunks:
            out = f"{od}/{c['clip']}.part.webm"; L = round((c['end'] - c['start']) * 25) / 25
            run('ffmpeg', '-v', 'error', '-y', '-i', f"{gd}/{c['clip']}", '-an', '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=25,tpad=stop_mode=clone:stop_duration=20', '-t', f'{L:.3f}', '-c:v', 'libvpx-vp9', '-crf', '30', '-b:v', '0', '-g', '12', out); parts.append(out)
        open(od + '/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
        run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', od + '/list.txt', '-c', 'copy', SITE + '/host.webm')
        for p in parts: os.remove(p)
        info.update(video='host.webm', video_fps=25)
        print('avatar: stitched', len(clips), 'Grok clips')
    else: print(f'avatar: PLACEHOLDER (exact photo, slow push-in). {len(chunks)} audio chunks written to {od} for Grok')
    return info, chunks

# ---------- 4. mix (own synth bed + SFX, ducked under the voice) ----------
def mix(shots, narration, total):
    sc_lang = json.load(open(rel(C['script'])))['lang']
    sr = 48000; v = pcm(narration)[:int(total * sr)]; v = np.pad(v, (0, int(total * sr) - len(v))); N = len(v); t = np.arange(N) / sr; rng = np.random.default_rng(7)
    bed = np.zeros(N); beat = 60 / 100
    for i, f in enumerate([110, 87.3, 130.8, 98]):                  # soft four-chord pad, one chord per 4 beats
        for k in range(int(total / (beat * 16)) + 1):
            a = int((k * 16 + i * 4) * beat * sr); b = min(N, a + int(4 * beat * sr))
            if a >= N: break
            u = t[a:b] - t[a]; env = np.minimum(1, u / .5) * np.minimum(1, (u[-1] - u) / .5)
            bed[a:b] += env * sum(np.sin(2 * np.pi * f * m * u) / (m * m) for m in (1, 1.5, 2, 2.52))
    for k in range(int(total / beat)):
        a = int(k * beat * sr); u = np.arange(min(int(.12 * sr), N - a)) / sr; bed[a:a + len(u)] += .9 * np.sin(2 * np.pi * 55 * u) * np.exp(-u * 30)
    fx = np.zeros(N)
    def put(at, y):
        a = max(0, int(at * sr)); y = y[:max(0, N - a)]; fx[a:a + len(y)] += y
    u = np.arange(int(.22 * sr)) / sr; n = rng.standard_normal(len(u)); n = np.convolve(n, np.ones(12) / 12, 'same')
    whoosh = n * np.sin(np.pi * u / u[-1]) ** 2 * .5
    u2 = np.arange(int(.09 * sr)) / sr; popf = np.sin(2 * np.pi * (520 + 2400 * u2) * u2) * np.exp(-u2 * 45) * .35
    for s in shots[1:]: put(s['start'] - .11, whoosh)
    for s in shots: put(s['start'] + .02, popf)
    env = np.sqrt(np.maximum(0, np.convolve(v ** 2, np.ones(int(.12 * sr)) / int(.12 * sr), 'same'))); duck = 1 - .7 * np.clip(env / .03, 0, 1)
    bed *= (.004 if sc_lang == 'hi' else .0055) / (np.sqrt(np.mean(bed ** 2)) + 1e-9); bed *= np.minimum(1, (total - t) / .6)
    y = v + bed * duck + fx * (.02 if sc_lang == 'hi' else .03) * (1 - .7 * np.clip(env / .03, 0, 1))
    wav(AUD + '/premix.wav', y / max(1, np.abs(y).max() / .97))
    run('ffmpeg', '-v', 'error', '-y', '-i', AUD + '/premix.wav', '-af', f"loudnorm=I={C['lufs']}:TP=-1.5:LRA=7", '-ar', '48000', AUD + '/final.wav')
    I = lambda f: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    for _ in range(3):                                              # single-pass loudnorm lands low: trim to the target, limiter keeps the peaks
        off = C['lufs'] - I(AUD + '/final.wav')
        if abs(off) < .4: break
        os.replace(AUD + '/final.wav', AUD + '/premix.wav')
        run('ffmpeg', '-v', 'error', '-y', '-i', AUD + '/premix.wav', '-af', f'volume={off:.2f}dB,alimiter=limit=0.79:level=false', '-ar', '48000', AUD + '/final.wav')
    vv = []; silent = []
    for s in shots:
        for w in s['words']:
            a, b = int(w['t0'] * sr), int(w['t1'] * sr)
            if b - a > 2400 and not w.get('est') and np.sqrt(np.mean(v[a:b] ** 2)) < 10 ** (-35 / 20): silent.append(w['w']); continue     # span holds no speech: a timing miss, reported
            if b - a > 2400 and not w.get('est'): vv.append(20 * np.log10((np.sqrt(np.mean(v[a:b] ** 2)) + 1e-9) / (np.sqrt(np.mean((bed * duck + fx * (.02 if sc_lang == 'hi' else .03) * (1 - .7 * np.clip(env / .03, 0, 1)))[a:b] ** 2)) + 1e-9)))
    return {'voice_over_music_db_median': round(float(np.median(vv)), 1), 'min': round(float(np.min(vv)), 1), 'words_timed_on_silence': len(silent)}

# ---------- 5. page, render, verify ----------
def demo_slots(sc):
    """real screen recordings the creator drops in inputs/demo/<id>.mp4 (or .png/.jpg); nothing is mocked when absent"""
    out = {}
    for g in sc['groups']:
        v = g.get('visual') or {}
        if v.get('type') != 'demo': continue
        d = f"{SITE}/demo/{v['id']}"; src = next((f for f in glob.glob(f"{P}/inputs/demo/{v['id']}.*") if f.rsplit('.', 1)[1] in ('mp4', 'mov', 'png', 'jpg')), None)
        if not src: out[v['id']] = {'frames': 0}; continue
        os.makedirs(d, exist_ok=True)
        run('ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'fps=15,scale=720:-2', '-frames:v', '150', '-q:v', '4', d + '/%04d.jpg')
        out[v['id']] = {'frames': len(glob.glob(d + '/*.jpg')), 'fps': 15}
    return out

ICONS = set('lightning fire warning fan thermometer currency-inr gear-six battery-warning battery-charging sun device-mobile receipt percent bank calculator check-circle heart share-fat bell-ringing plug prohibit shield-warning t-shirt coins hand-pointing chat-circle-text'.split())

def page(sc, shots, info, total):
    data = {'duration': round(total, 3), 'layout': C['layout'], 'avatar': info, 'shots': shots, 'logo': 'logo.jpg', 'captions_in_graphic': C.get('captions_in_graphic', False)}
    os.makedirs(SITE + '/logos', exist_ok=True); os.makedirs(SITE + '/img', exist_ok=True); vis = [g.get('visual') or {} for g in sc['groups']]
    for n in {v[k] for v in vis for k in ('logo', 'logo2') if v.get(k)}: shutil.copy(f'{ROOT}/assets/logos/gilbarbara/{n}.svg', f'{SITE}/logos/{n}.svg')
    data['icons'] = {os.path.basename(f)[:-len('-duotone.svg')]: open(f).read() for f in glob.glob(ROOT + '/assets/icons/phosphor/duotone/*-duotone.svg') if os.path.basename(f)[:-len('-duotone.svg')] in ICONS}
    cred = json.load(open(ROOT + '/assets/photos/commons/credits.json')) if os.path.exists(ROOT + '/assets/photos/commons/credits.json') else {}
    data['photos'] = {}
    for k in {v['photo'] for v in vis if v.get('photo') in cred}:
        shutil.copy(f"{ROOT}/assets/photos/commons/{k}.jpg", f'{SITE}/img/{k}.jpg'); data['photos'][k] = {'file': f'img/{k}.jpg', 'credit': cred[k]['short']}
    open(SITE + '/data.js', 'w').write('window.DATA=' + json.dumps(data) + ';')
    for f in ('index.html', 'fx.js', 'engine.js'): shutil.copy(HERE + '/site/' + f, SITE)
    shutil.copy(P + '/scenes.js' if os.path.exists(P + '/scenes.js') else HERE + '/site/kit.js', SITE + '/scenes.js'); shutil.rmtree(SITE + '/demo', ignore_errors=True); data['demo'] = demo_slots(sc)
    open(SITE + '/data.js', 'w').write('window.DATA=' + json.dumps(data) + ';'); shutil.copy(rel(C['avatar']['logo']), SITE + '/logo.jpg')
    for f in ('devanagari', 'latin'):
        for w in (700, 800): shutil.copy(f'{ROOT}/assets/fonts/mukta/mukta-{f}-{w}-normal.woff2', SITE + '/fonts/')
    for fam, ws in (('sora', (700, 800)), ('inter', (500, 700))):
        for w in ws: shutil.copy(f'{ROOT}/assets/fonts/{fam}/{fam}-latin-{w}-normal.woff2', SITE + '/fonts/')

def render():
    env = dict(os.environ, REEL_FPS=str(C['fps']))
    run('bun', ROOT + '/scripts/render.mjs', SITE, AUD + '/silent.mp4', env=env)
    run('ffmpeg', '-v', 'error', '-y', '-i', AUD + '/silent.mp4', '-i', AUD + '/final.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', P + '/' + C['output'])
    os.remove(AUD + '/silent.mp4')

def verify(total, shots, info, mixrep, chunks):
    out = P + '/' + C['output']
    j = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', out]))
    vs = [s for s in j['streams'] if s['codec_type'] == 'video'][0]; au = [s for s in j['streams'] if s['codec_type'] == 'audio']
    e = subprocess.run(['ffmpeg', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    dec = subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', out, '-f', 'null', '-'], capture_output=True, text=True)
    rep = {'file': os.path.relpath(out, ROOT), 'duration_s': round(float(j['format']['duration']), 2), 'resolution': f"{vs['width']}x{vs['height']}", 'fps': vs['r_frame_rate'],
           'video_codec': vs['codec_name'], 'audio': f"{au[0]['codec_name']} {au[0]['sample_rate']} Hz" if au else None,
           'lufs': float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]), 'true_peak_db': float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]), 'clean_decode': dec.returncode == 0 and not dec.stderr,
           'captions': {'burned_in': True, 'chunks': sum(len(s['chunks']) for s in shots), 'words': sum(len(s['words']) for s in shots), 'hidden_on_full_graphic_shots': not C.get('captions_in_graphic', False)},
           'avatar': ('clips, own voice' if CLIP_LEN else 'grok clips') if 'video' in info else 'PLACEHOLDER: exact photo, slow push-in', 'grok_chunks': len(chunks), 'lip_sync': info.get('sync'), 'mix': mixrep, 'shots': [[s['id'], s['layout'], round(s['start'], 2)] for s in shots]}
    bad = []
    if rep['resolution'] != '1080x1920': bad.append('resolution')
    if not au: bad.append('no audio')
    if abs(rep['duration_s'] - total) > .15: bad.append('duration')
    if not rep['clean_decode']: bad.append('decode')
    rep['failed'] = bad; json.dump(rep, open(P + '/verify.json', 'w'), indent=1); print(json.dumps({k: v for k, v in rep.items() if k != 'shots'}, indent=1))
    if bad: die('verification: ' + ', '.join(bad))

sc = check()
if A.stage == 'check': sys.exit()
n = voice(sc)
if A.stage == 'voice': sys.exit()
total = round(dur(n) * C['fps']) / C['fps']; shots = timing(sc, total)
info, chunks = avatar(shots, n, total)
if A.stage == 'avatar': sys.exit()
rep = mix(shots, n, total); page(sc, shots, info, total)
if A.stills:
    run('bun', HERE + '/stills.mjs', SITE, A.stills); sys.exit()
if A.stage == 'page': sys.exit()
if A.stage != 'verify': render()
verify(total, shots, info, rep, chunks)
