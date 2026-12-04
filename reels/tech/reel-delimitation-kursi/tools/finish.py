#!/usr/bin/env python3
"""Delimitation reel: Blender film (15 fps segments joined by tools/assemble_film.sh) + cloned Hindi voice (audio/voice.wav, audio/timeline.json)
-> score (synth marimba, earshot foley), mix report, word-highlighted captions (ASS, burned in),
AI-video tag, branded end card -> reel.mp4.
usage: python3 tools/finish.py            (needs /tmp/art/del/film15.mp4 and /tmp/art/kau/fonts/inter-{600,800}.ttf)"""
import os, re, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; W = '/tmp/art/del'; SR = 48000; DUR = json.load(open(R + '/audio/events.json'))['dur']; N = int(DUR * SR)
TL = json.load(open(A + '/timeline.json'))['sentences']
def T(sid): return next(s for s in TL if s['id'] == sid)
def wend(sid, frag, last=False):
    """end time of the first (or last) Whisper word in sentence sid whose text contains frag (any of a|b)"""
    ws = [w for w in T(sid)['words'] if any(f in w[0] for f in frag.split('|'))]
    return (ws[-1] if last else ws[0])[2] if ws else T(sid)['end']
def wstart(sid, frag):
    ws = [w for w in T(sid)['words'] if any(f in w[0] for f in frag.split('|'))]
    return ws[0][1] if ws else T(sid)['start']

# ---------------------------------------------------------------- audio
def load(p, sr_out=SR):
    x, sr = sf.read(p) if not p.endswith('.mp3') else (None, None)
    if x is None:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr_out), '-f', 'f32le', '-'], capture_output=True).stdout
        return np.frombuffer(raw, np.float32).copy()
    x = x if x.ndim == 1 else x.mean(1); return resample_poly(x, sr_out, sr).astype('float32') if sr != sr_out else x.astype('float32')
def put(buf, x, t, g=1.0):
    i = max(0, int(t * SR)); j = min(len(buf), i + len(x));
    if i < len(buf): buf[i:j] += x[:j - i] * g
def band(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo / (SR / 2), hi / (SR / 2)], btype='band', output='sos'), x).astype('float32')
def db(x): return 20 * np.log10(max(1e-9, x))
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
# music bed: CC0 tanpura drone (warm village morning) for the whole film; real CC0 crow calls where the crows scold (24-38 s) and lightly at the top
t = np.arange(N) / SR
def fit(x, n):
    out = np.zeros(n, 'float32'); k = 0; xf = int(.5 * SR)
    while k < n:
        seg = x.copy(); seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf); put(out, seg, k / SR); k += len(x) - xf
    return out
EV_ = json.load(open(A + '/events.json')); SCN = EV_['scenes']
rng = np.random.default_rng(1947)
def n1(x): return x / (np.abs(x).max() + 1e-9)
def pk(x): e = uniform_filter1d(np.abs(x), int(.01 * SR)); return int(np.argmax(e)) / SR
def tail(x, keep=.25, tau=.12): e0 = int((pk(x) + keep) * SR); x = x.copy(); x[e0:] *= np.exp(-np.arange(max(0, len(x) - e0)) / (tau * SR)); return x
def mar(f, d=.9, g=1.0):                       # marimba/vibraphone-ish mallet note: a few inharmonic partials, fast attack, exponential decay
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .28) + .35 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt / .09) + .12 * np.sin(2 * np.pi * 9.2 * f * tt) * np.exp(-tt / .04)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
SCALE = [0, 2, 4, 7, 9]                         # major pentatonic
def pent(k, root=261.63): return root * 2 ** (((k // 5) * 12 + SCALE[k % 5]) / 12)
# ---- score: marimba ostinato, restarts its bar at every scene start so scene moves land on downbeats; layers accrue with the story
music = np.zeros(N, 'float32'); BPM = 100; beat = 60 / BPM
starts = sorted(SCN.values()) + [DUR]
for si, s0 in enumerate(starts[:-1]):
    s1 = starts[si + 1]; tt = s0; step = 0; root = [261.63, 261.63, 293.66, 293.66, 329.63, 261.63, 261.63, 293.66, 261.63, 220.0, 261.63, 261.63][min(si, 11)]
    pat = [0, 2, 4, 2, 7, 4, 2, 4]
    while tt < s1 - .05:
        k = pat[step % 8] + (5 if step % 16 >= 8 else 0); put(music, mar(pent(k, root / 2), 1.0, .5 if step % 4 == 0 else .32), tt); tt += beat / 2; step += 1
    if si >= 6: put(music, mar(root / 4, 1.6, .7), s0)   # a low pedal note under the second half
hole = np.ones(N, 'float32'); hole[(t > SCN['law'] - .5) & (t < SCN['law'] + .3)] = .15; hole = uniform_filter1d(hole, int(.12 * SR)); music *= hole   # the silence before NOT LAW YET
music[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR)); music[-int(1.0 * SR):] *= np.linspace(1, 0, int(1.0 * SR))
# ---- foley (earshot bank) on picture events
fx = {k: load(f'{A}/sfx/{k}.wav') for k in ('tick_metal', 'tick_glass', 'tick_wood', 'gavel', 'crack', 'land', 'slice', 'coins', 'whoosh_airy', 'kick_deep', 'timpani_hit', 'gong_hit', 'tap')}
sfx = np.zeros(N, 'float32')
f0 = EV_['feed0'] - .3; durf = max(6.0, (wstart('s9', '824|आठ') - f0) + 1.0)
TILES = "JK 5/8 LA 1/2 CH 1/2 PB 13/20 HP 4/6 HR 10/15 UK 5/8 RJ 25/38 DL 7/11 UP 80/120 BR 40/60 SK 1/2 ML 2/3 AR 2/3 GJ 26/39 MH 48/72 MP 29/44 CG 11/17 JH 14/21 WB 42/63 AS 14/21 NL 1/2 DD 2/3 GA 2/3 TS 17/26 OD 21/32 TR 2/3 MN 2/3 KA 28/42 AP 25/38 MZ 1/2 LD 1/2 KL 20/30 TN 39/59 PY 1/2 AN 1/2".split()
TLs = [(TILES[i], *map(int, TILES[i + 1].split('/'))) for i in range(0, len(TILES), 2)]; ORD = {c[0]: n for n, c in enumerate(sorted(TLs, key=lambda x: -x[2]))}
land = []
for code, old, new in TLs:
    for i in range(old, new): land.append(f0 + (ORD[code] * .06 + (i - old) / max(1, new - old) * .5) * durf / 1.6 + .45 * .55)
land.sort(); print('new chairs landing', len(land), round(land[0], 1), round(land[-1], 1), flush=True)
for n, tl_ in enumerate(land):
    if n % 4 == 0: put(sfx, n1(fx['tick_glass']) * (.5 if n % 20 else .8), tl_, .09)
    if (n + 1) % 10 == 0: put(sfx, mar(pent(8 + (n + 1) // 10, 261.63), 1.2, .9), tl_, .22)   # every tenth new chair rings a note climbing the scale
put(sfx, n1(fx['land']) * 1.0, wstart('s4', 'रोक|राक') - .2 + 1.2, .6); put(sfx, n1(fx['crack']), wstart('s4', 'रोक|राक') - .2 + 1.4, .45)
put(sfx, n1(fx['coins']), wstart('s5', 'इक्कीस') - .1, .3); put(sfx, n1(fx['slice']), EV_['proj'] - .2, .4)
put(sfx, n1(fx['gavel']) , EV_['stamp'], .8); put(sfx, n1(fx['timpani_hit']), EV_['stamp'], .5)
for n in range(3): put(sfx, n1(fx['slice']), EV_['lines'] + .2 + n * .7 + .5, .3)
put(sfx, n1(mar(pent(9, 261.63), 1.4, 1.0)), EV_['women'], .3); put(sfx, n1(mar(pent(12, 261.63), 1.4, 1.0)), EV_['women'] + .3, .3)
# ---- ducking under the voice
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
duck = 1 - .6 * uniform_filter1d(act, int(.25 * SR)); carve = band(music, 1200, 4500); bed = (music - .6 * carve * uniform_filter1d(act, int(.25 * SR))) * duck
sfx_d = sfx * (1 - .7 * uniform_filter1d(act, int(.08 * SR)))
# ---- scene moves: tap exactly on each scene start (sync), soft whoosh finishing before the next line's first word, low hit on the big turns
tapb = np.zeros(N, 'float32'); trL = np.zeros(N, 'float32'); trR = np.zeros(N, 'float32'); low = np.zeros(N, 'float32')
wa0 = n1(fx['whoosh_airy']); _p = int(pk(wa0) * SR); wa = tail(wa0[max(0, _p - int(.45 * SR)):], .03, .04); wa[:int(.15 * SR)] *= np.linspace(0, 1, int(.15 * SR)); tp_ = n1(fx['tap'])
for i, c in enumerate(sorted(SCN.values())[1:]):
    pan = .3 if i % 2 else -.3; sv = [x['start'] for x in TL if c - .3 < x['start'] < c + .3]; cp = min(c - .22, sv[0] - .3) if sv else c - .22
    ev = [x['end'] for x in TL if cp - .5 < x['end'] < cp + .05]; cp = ev[0] + .5 if ev else cp
    put(trL, wa, cp - pk(wa), .3 * (1 - pan)); put(trR, wa, cp - pk(wa), .3 * (1 + pan)); put(tapb, tp_, c - pk(tp_), .5)
for k, c, g in (('kick_deep', SCN['freeze'], .4), ('kick_deep', SCN['plus'], .45), ('timpani_hit', SCN['votes'], .4), ('kick_deep', SCN['law'] + .4, .5)):
    x = tail(n1(fx[k]), .06, .05); put(low, x, c - .05 - pk(x), g * .45)
low = sosfilt(butter(2, 160 / (SR / 2), output='sos'), low).astype('float32') * 1.6
gong = n1(fx['gong_hit']); put(low, gong, wend('s17', 'डॉट|सी|ओ', True) + .05 - pk(gong), .34)      # rings over the end card to the last frame
low *= (1 - .7 * uniform_filter1d(act, int(.06 * SR))); td = 1 - .75 * uniform_filter1d(act, int(.06 * SR)); trL *= td; trR *= td
tapb *= (1 - .4 * uniform_filter1d(act, int(.04 * SR))); trL += tapb; trR += tapb
mix = voice + bed * .3 + sfx_d * .8 + .5 * (trL + trR) + low
d = int(.012 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
mixL = voice + .3 * (.6 * bed + .4 * bR) + .8 * sfx_d + trL + low
mixR = voice + .3 * (.4 * bed + .6 * bR) + .8 * sfx_d + trR + low
# report: voice vs (music + amb + sfx) on 250 ms windows inside spoken words
oth = mix - voice; rat = []; worst = []
for s in TL:
    for w in s['words']:
        a, b = int(w[1] * SR), int(w[2] * SR)
        for i in range(a, max(a + 1, b - int(.25 * SR)) + 1, int(.125 * SR)):
            j = min(b, i + int(.25 * SR)); vv = voice[i:j]; oo = oth[i:j]
            if len(vv) < SR // 20: continue
            rat.append(db(np.sqrt((vv ** 2).mean())) - db(np.sqrt((oo ** 2).mean()))); worst.append((round(float(rat[-1]), 1), round(i / SR, 2), w[0]))
            if os.environ.get('DBG') and rat[-1] < 8:
                cm = dict(bed=bed * .26, amb=amb * .5, sfx=sfx_d * .55, tr=.5 * (trL + trR), low=low); print('LOW', round(float(rat[-1]), 1), round(i / SR, 2), w[0], {k: round(float(db(np.sqrt((v[i:j] ** 2).mean()))), 1) for k, v in cm.items()}, 'voice', round(float(db(np.sqrt((vv ** 2).mean()))), 1))
st = np.stack([mixL, mixR], 1); sf.write(W + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
# two-pass loudnorm to -14 LUFS / -1.2 dBTP
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', W + '/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', W + '/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), events=[(k, round(x, 2)) for k, x, _ in EV], auditioned=False)
rep['worst_windows'] = sorted(worst)[:6]; json.dump(rep, open(A + '/mix-report.json', 'w'), ensure_ascii=False, indent=1); print('mix', rep, flush=True)

# ---------------------------------------------------------------- captions (Roman Hinglish, plain, word highlight)
def roman_times(s):
    toks = s['cap'].replace('—', ' — ').split(); toks = [x for x in toks if x != '—']
    ws = s['words'];
    if not ws: return [(x, s['start'], s['end']) for x in toks]
    if len(ws) == len(toks): return [(x, w[1], w[2]) for x, w in zip(toks, ws)]
    L = np.cumsum([0] + [max(1, len(re.sub(r'\W', '', w[0]))) for w in ws]); L = L / L[-1]
    def at(f):                                  # fraction of the sentence -> time, piecewise along Whisper's words
        k = min(len(ws) - 1, int(np.searchsorted(L, f, side='right') - 1)); a, b = L[k], L[k + 1]; u = 0 if b == a else (f - a) / (b - a); return ws[k][1] + u * (ws[k][2] - ws[k][1])
    C = np.cumsum([0] + [max(1, len(re.sub(r'\W', '', x))) for x in toks]); C = C / C[-1]
    return [(x, at(C[i]), at(C[i + 1])) for i, x in enumerate(toks)]
def chunks(words, maxc=40):
    out, cur = [], []
    for w in words:
        if cur and (len(' '.join(x[0] for x in cur + [w])) > maxc): out.append(cur); cur = []
        cur.append(w)
        if re.search(r'[.?…]["”]?$', w[0]) and len(' '.join(x[0] for x in cur)) > 14: out.append(cur); cur = []
    if cur: out.append(cur)
    return out
def split2(text_words):
    s = ' '.join(text_words);
    if len(s) <= 22: return [text_words]
    best = min(range(1, len(text_words)), key=lambda k: abs(len(' '.join(text_words[:k])) - len(' '.join(text_words[k:])))); return [text_words[:best], text_words[best:]]
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h}:{m:02d}:{s:05.2f}'
HI = '&H1C52D4&'; INK = '&HF8F3F1&'          # rain teal #7DE3D0, off-white #F1F3F8 (ASS is BGR)
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 2', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       f'Style: Cap,Inter ExtraBold,44,{INK},{INK},&H7A000000,&H00000000,0,0,0,0,100,100,0,0,1,3.2,0,2,156,156,0,1',
       'Style: Tag,Inter SemiBold,22,&H00F1F3F8,&H00F1F3F8,&H96000000,&H00000000,0,0,0,0,100,100,2.5,0,1,1.6,0,7,0,0,0,1', '',
       '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
# (no corner tag: the headline sits there; sources are printed on the film itself)
allc = []
for s in TL: allc += chunks(roman_times(s))
for ci, c in enumerate(allc):
    c0 = c[0][1] - .08; nxt = allc[ci + 1][0][1] - .08 if ci + 1 < len(allc) else DUR; c1 = min(nxt, c[-1][2] + .7)
    lines = split2([w[0] for w in c]); flat = [w for w in c]
    for wi, w in enumerate(flat):
        a = max(c0, w[1] - .04) if wi else c0; b = flat[wi + 1][1] - .04 if wi + 1 < len(flat) else c1
        if b <= a: continue
        k = 0; parts = []
        for li, ln in enumerate(lines):
            seg = []
            for x in ln:
                seg.append(f'{{\\c{HI}\\fscx104\\fscy104}}{x}{{\\c{INK}\\fscx100\\fscy100}}' if k == wi else x); k += 1
            parts.append(' '.join(seg))
        ass.append(f'Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\pos(540,1452)\\blur3.5}}' + '\\N'.join(parts))
open(W + '/captions.ass', 'w').write('\n'.join(ass) + '\n')

# ---------------------------------------------------------------- end card (brand + CTA), fades in on "Comment mein batao"
f800 = ImageFont.truetype(W + '/fonts/inter-800.ttf', 60); f600 = ImageFont.truetype(W + '/fonts/inter-600.ttf', 30); fch = ImageFont.truetype(W + '/fonts/inter-800.ttf', 24)
card = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(card); x0, y0, x1, y1 = 200, 250, 880, 720
sh = Image.new('RGBA', card.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x0 + 6, y0 + 14, x1 + 6, y1 + 14], 36, fill=(0, 0, 0, 150)); card = Image.alpha_composite(card, sh.filter(ImageFilter.GaussianBlur(18))); d = ImageDraw.Draw(card)
d.rounded_rectangle([x0, y0, x1, y1], 36, fill=(28, 29, 32, 235), outline=(212, 82, 28, 255), width=3)
pf = Image.open(R + '/../../../assets/brand/nerdlogic-profile.jpg').convert('RGB').resize((210, 210), Image.LANCZOS); mk = Image.new('L', (210, 210), 0); ImageDraw.Draw(mk).ellipse([0, 0, 209, 209], fill=255)
cx = 540; d.ellipse([cx - 113, y0 + 32, cx + 113, y0 + 258], fill=(212, 82, 28)); card.paste(pf, (cx - 105, y0 + 40), mk)
d = ImageDraw.Draw(card); tw = d.textlength('nerdlogic.co', font=f800); d.text((cx - tw / 2, y0 + 278), 'nerdlogic.co', font=f800, fill=(241, 243, 248))
q = 'Comment mein A ya B likho'; tw = d.textlength(q, font=f600)
if tw > 620: f600 = ImageFont.truetype(W + '/fonts/inter-600.ttf', 26); tw = d.textlength(q, font=f600)
d.text((cx - tw / 2, y0 + 360), q, font=f600, fill=(212, 82, 28))
bx = ['LIKE', 'SHARE', 'SUBSCRIBE']; ws_ = [d.textlength(b, font=fch) + 40 for b in bx]; gx = cx - (sum(ws_) + 24 * 2) / 2
for b, wv in zip(bx, ws_):
    d.rounded_rectangle([gx, y0 + 410, gx + wv, y0 + 452], 10, fill=(212, 82, 28)); d.text((gx + 20, y0 + 418), b, font=fch, fill=(4, 22, 18)); gx += wv + 24
card.save(W + '/endcard.png')
CT = max(DUR - 4.2, wstart('s17', 'लाइक') - .3); print('end card at', round(CT, 2), flush=True)

# ---------------------------------------------------------------- burn + mux
fc = (f"[0:v]fps=30,ass={W}/captions.ass:fontsdir={W}/fonts[c];"
      f"[1:v]format=rgba,fade=t=in:st={CT:.2f}:d=0.45:alpha=1[e];[c][e]overlay=0:0:enable='gte(t,{CT:.2f})'[v]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', W + '/film15.mp4', '-loop', '1', '-t', str(DUR), '-framerate', '30', '-i', W + '/endcard.png', '-i', A + '/final.wav',
                '-filter_complex', fc, '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', R + '/reel.mp4'], check=True)
print('done', R + '/reel.mp4', flush=True)
