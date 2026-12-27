#!/usr/bin/env python3
"""One command: fact pack + script -> narration -> avatar ingest -> captions -> scenes -> composite -> 1080x1920 mp4 -> verify.
usage: python3 tools/avatar-explainer/make.py <project_dir> [--stage check|voice|avatar|page|render|verify] [--stills 0,3,9]
env OMNI_PY=<python that has omnivoice + faster-whisper>   (default: /root/vv/bin/python if present, else this python)"""
import os, sys, re, json, glob, shutil, hashlib, subprocess, difflib, wave, argparse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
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
        if re.search(r'\d', g['text']) and not g['facts']: die(f"script {g['id']} has a number but no fact")
    print('check ok:', len(facts), 'facts,', len(sc['groups']), 'script groups, photo', h[:12])
    if 'search-summary' in fp.get('verification', ''): print('WARNING: fact pack is from search summaries, not verified first-hand (run the Qwen step before posting)')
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
      "s,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(x,language=sys.argv[2],word_timestamps=True,condition_on_previous_text=False)\n"
      "json.dump([[w.word.strip(),w.start,w.end] for g in s for w in g.words],open(sys.argv[3],'w'))")
    run(PY, '-c', words_py, n, sc['lang'], AUD + '/whisper.json', stderr=subprocess.DEVNULL)
    return n

def timing(sc, total):
    heard = json.load(open(AUD + '/whisper.json')); norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower().replace('mewz', 'muse'))
    words = []
    for g in sc['groups']:
        keys = {norm(k) for k in g.get('key', [])}
        words += [{'w': w, 'g': g['id'], 'k': norm(w) in keys, 't0': None, 't1': None} for w in g['text'].split()]
    sm = difflib.SequenceMatcher(None, [norm(w['w']) for w in words], [norm(h[0]) for h in heard], autojunk=False)
    matched = 0
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): words[a + i]['t0'], words[a + i]['t1'] = heard[b + i][1], heard[b + i][2]; matched += 1
    for i, w in enumerate(words):                                   # interpolate unmatched words between neighbours
        if w['t0'] is None:
            j = i
            while j < len(words) and words[j]['t0'] is None: j += 1
            lo = words[i - 1]['t1'] if i else 0.0; hi = words[j]['t0'] if j < len(words) else total - .9
            step = max(.05, (hi - lo) / (j - i))
            for k in range(i, j): words[k]['t0'] = lo + step * (k - i); words[k]['t1'] = lo + step * (k - i + 1)
    print(f'timing: {matched}/{len(words)} script words matched to audio')
    if matched < .8 * len(words): die('narration does not match the script (under 80% of words found)')
    shots = []
    for g in sc['groups']:
        ws = [w for w in words if w['g'] == g['id']]; chunks = []; cur = []
        for w in ws:
            cur.append(w)
            if len(cur) >= 4 or w['w'][-1] in '.?!:' or (len(cur) >= 2 and w['w'][-1] == ',') or sum(len(x['w']) for x in cur) > 22: chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        shots.append({'id': g['id'], 'layout': g['layout'], 'words': ws, 'chunks': [{'t0': c[0]['t0'], 'words': c} for c in chunks], 'start': max(0, ws[0]['t0'] - .12)})
    shots[0]['start'] = 0
    for i, s in enumerate(shots):
        s['end'] = shots[i + 1]['start'] if i + 1 < len(shots) else total
        if s['id'] in C.get('step_cards', {}): s['step'] = C['step_cards'][s['id']]
        if s['id'] in C.get('glow', {}): s['glow'] = C['glow'][s['id']]
    return shots

# ---------- 3. avatar: Grok packet + ingest ----------
def start_frame(out):
    """exact photo, pixels untouched apart from uniform scaling, on a 9:16 canvas of its own backdrop colour with the eyes at 58 %"""
    from PIL import Image
    im = Image.open(rel(C['avatar']['photo'])).convert('RGB'); fb = C['avatar']['face_box']
    k = 420 / ((fb[2] - fb[0]) * im.width); im2 = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    eye = (fb[1] + (fb[3] - fb[1]) * .42) * im2.height; cx = (fb[0] + fb[2]) / 2 * im2.width
    cv = Image.new('RGB', (1080, 1920), im.getpixel((8, 8))); from PIL import ImageDraw, ImageFilter
    m = Image.new('L', im2.size, 0); ImageDraw.Draw(m).rectangle([70, 70, im2.width - 70, im2.height + 200], fill=255)   # feather only the outer backdrop edge
    cv.paste(im2, (round(540 - cx), round(.58 * 1920 - eye)), m.filter(ImageFilter.GaussianBlur(30))); cv.save(out)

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
    a = C['avatar']; vf = a.get('clip_fps', 25); stitch([(c, CLIP_LEN[os.path.basename(c)]) for c in clips], AUD + '/tmp_stitch', vf, CLIP_SEG or None); os.rmdir(AUD + '/tmp_stitch')
    shutil.copy(rel(a['photo']), SITE + '/photo.jpg'); print('avatar: stitched', len(clips), 'clips (their own voice)' + (f", pauses over {a['max_pause']}s cut, {len(CUTS)} punch points" if CLIP_SEG else ''))
    return ({'photo': 'photo.jpg', 'video': 'host.webm', 'video_fps': vf, 'face_box': a['face_box'], 'backdrop': 'rgb(0,0,0)',
             'eye_y': a.get('clip_eye_y', a['eye_y']), 's_zoom': a.get('s_zoom', 1), 's_eye_y': a.get('s_eye_y'), 'f_zoom': a['f_zoom'], 'f_eye_y': a['f_eye_y'],
             'punch': CUTS if CLIP_SEG else []}, clips)

def warp_avatar(shots, total):
    """narration stays ours; the clips' picture is retimed so each word's mouth shapes land on our word"""
    a = C['avatar']; mf = json.load(open(P + '/inputs/grok_audio/manifest.json'))
    clips = sorted(glob.glob(P + '/' + a['grok_dir'] + '/grok_avatar_*.mp4'))
    want = [c['clip'] for c in mf]; have = [os.path.basename(c) for c in clips]
    if have != want: die(f'Grok clips incomplete: need {want}, found {have}')
    lens = [round(dur(c) * 25) / 25 for c in clips]; stitch(list(zip(clips, lens)), AUD + '/tmp_stitch'); os.rmdir(AUD + '/tmp_stitch')
    code = ("import sys,json,numpy as np,subprocess\nfrom faster_whisper import WhisperModel\nm=WhisperModel('small',device='cpu',compute_type='int8')\nout=[]\nfor f in sys.argv[2:]:\n"
            "    x=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-']),'float32').copy()\n"
            "    s,_=m.transcribe(x,language='en',word_timestamps=True,condition_on_previous_text=False)\n    out.append([[w.word.strip(),w.start,w.end] for g in s for w in g.words])\njson.dump(out,open(sys.argv[1],'w'))")
    run(PY, '-c', code, AUD + '/clip_words.json', *clips, stderr=subprocess.DEVNULL)
    heard = []; off = 0
    for words, L in zip(json.load(open(AUD + '/clip_words.json')), lens): heard += [[w, x + off, y + off] for w, x, y in words]; off += L
    norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower()).replace('20', 'twenty')
    ours = [w for s in shots for w in s['words']]
    sm = difflib.SequenceMatcher(None, [norm(w['w']) for w in ours], [norm(h[0]) for h in heard], autojunk=False)
    pts = [(0.0, 0.0)]; matched = 0
    for i, j, n in sm.get_matching_blocks():
        for k in range(n):
            matched += 1
            for t, v in ((ours[i + k]['t0'], heard[j + k][1]), (ours[i + k]['t1'], heard[j + k][2])):
                dt, dv = t - pts[-1][0], v - pts[-1][1]
                if dt >= .4 and .7 * dt <= dv <= 1.4 * dt: pts.append((t, v))      # keep the picture's speed believable
    pts.append((total, min(off - .04, pts[-1][1] + total - pts[-1][0])))
    rates = [(b[1] - a_[1]) / (b[0] - a_[0]) for a_, b in zip(pts, pts[1:]) if b[0] > a_[0]]
    sync = {'words_matched': f'{matched}/{len(ours)}', 'anchors': len(pts), 'video_speed_min': round(min(rates), 2), 'video_speed_max': round(max(rates), 2)}
    print('lip-sync retime:', sync)
    shutil.copy(rel(a['photo']), SITE + '/photo.jpg')
    return ({'photo': 'photo.jpg', 'video': 'host.webm', 'video_fps': 25, 'map': [[round(t, 3), round(v, 3)] for t, v in pts], 'sync': sync, 'face_box': a['face_box'], 'backdrop': 'rgb(5,5,7)',
             'eye_y': a.get('clip_eye_y', a['eye_y']), 's_zoom': a.get('s_zoom', 1), 's_eye_y': a.get('s_eye_y'), 'f_zoom': a['f_zoom'], 'f_eye_y': a['f_eye_y']}, clips)

def avatar(shots, narration, total):
    mx = C['avatar']['chunk_max_s']; od = P + '/inputs/grok_audio'
    if C['avatar']['audio'] == 'narration' and glob.glob(P + '/' + C['avatar']['grok_dir'] + '/grok_avatar_*.mp4'): return warp_avatar(shots, total)
    if CLIP_LEN: return clip_avatar(sorted(glob.glob(P + '/' + C['avatar']['grok_dir'] + '/' + C['avatar'].get('clip_glob', 'grok_avatar_*.mp4'))))
    shutil.rmtree(od, ignore_errors=True); os.makedirs(od)
    chunks = []
    for s in shots:                                                 # cut only at shot (sentence) boundaries
        if chunks and s['end'] - chunks[-1]['start'] <= mx: chunks[-1]['end'] = s['end']; chunks[-1]['text'] += ' ' + ' '.join(w['w'] for w in s['words'])
        else: chunks.append({'start': s['start'], 'end': s['end'], 'text': ' '.join(w['w'] for w in s['words'])})
    x = pcm(narration)
    for i, c in enumerate(chunks, 1):
        c['file'] = f'chunk_{i:02d}.wav'; c['clip'] = f'grok_avatar_{i:02d}.mp4'; wav(f"{od}/{c['file']}", x[int(c['start'] * 48000):int(c['end'] * 48000)])
    json.dump(chunks, open(od + '/manifest.json', 'w'), indent=1)
    tpl = open(ROOT + '/prompts/grok_avatar.md').read().split('```')
    for i, c in enumerate(chunks, 1):
        open(f'{od}/chunk_{i:02d}.prompt.txt', 'w').write(tpl[1].strip().replace('[n/N]', f'{i}/{len(chunks)}').replace('[exact line]', c['text']) + '\n\nNegative: ' + tpl[3].strip() + '\n')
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
    bed *= .0055 / (np.sqrt(np.mean(bed ** 2)) + 1e-9); bed *= np.minimum(1, (total - t) / .6)
    y = v + bed * duck + fx * .03 * (1 - .7 * np.clip(env / .03, 0, 1))
    wav(AUD + '/premix.wav', y / max(1, np.abs(y).max() / .97))
    run('ffmpeg', '-v', 'error', '-y', '-i', AUD + '/premix.wav', '-af', f"loudnorm=I={C['lufs']}:TP=-1.5:LRA=7", '-ar', '48000', AUD + '/final.wav')
    vv = []; 
    for s in shots:
        for w in s['words']:
            a, b = int(w['t0'] * sr), int(w['t1'] * sr)
            if b - a > 2400: vv.append(20 * np.log10((np.sqrt(np.mean(v[a:b] ** 2)) + 1e-9) / (np.sqrt(np.mean((bed * duck + fx * .03 * (1 - .7 * np.clip(env / .03, 0, 1)))[a:b] ** 2)) + 1e-9)))
    return {'voice_over_music_db_median': round(float(np.median(vv)), 1), 'min': round(float(np.min(vv)), 1)}

# ---------- 5. page, render, verify ----------
def page(sc, shots, info, total):
    data = {'duration': round(total, 3), 'layout': C['layout'], 'avatar': info, 'shots': shots, 'logo': 'logo.jpg', 'captions_in_graphic': C.get('captions_in_graphic', False)}
    open(SITE + '/data.js', 'w').write('window.DATA=' + json.dumps(data) + ';')
    for f in ('index.html', 'fx.js', 'engine.js'): shutil.copy(HERE + '/site/' + f, SITE)
    shutil.copy(P + '/scenes.js', SITE); shutil.copy(rel(C['avatar']['logo']), SITE + '/logo.jpg')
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
