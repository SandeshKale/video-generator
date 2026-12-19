#!/usr/bin/env python3
"""Petrichor reel: stitched AI clips (src/part1 + src/part2, 30 s each) + cloned Hindi voice (audio/voice.wav, audio/timeline.json)
-> score (Openverse tanpura + real crow calls, earshot SFX), mix report, word-highlighted captions (ASS, burned in),
AI-video tag, branded end card -> reel.mp4.
usage: python3 tools/finish.py            (needs /tmp/art/kau/stitched.mp4 and /tmp/art/kau/fonts/inter-{600,800}.ttf)"""
import os, re, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; W = '/tmp/art/pet'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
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
import glob as _g
OV = A + '/ov/'
tp = load(OV + 'tanpura-drone-3-aif-8976a2.mp3'); rn = load(_g.glob(OV + 'raindrops-5edf55*')[0]); lv = load(_g.glob(OV + 'raindrops-falling-on-leaves*')[0])
tp = tp[int(6 * SR):int(40 * SR)]   # the file fades to nothing after ~44 s: loop its strong middle
music = fit(tp, N) / (np.abs(tp).max() + 1e-9) * .55
# the first drop lands in near silence: the bed drops through the drop / bubble beats (24-30 s)
hole = np.ones(N, 'float32'); hole[(t > 23.9) & (t < 30.0)] = .3; hole = uniform_filter1d(hole, int(.3 * SR)); music *= hole
music[:int(.4 * SR)] *= np.linspace(0, 1, int(.4 * SR)); music[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))
# real CC0 rain: none while the soil is dry, swells in from the first drop (24 s), holds, eases under the question at the end
rnn = fit(rn, N) / (np.abs(rn).max() + 1e-9); lvn = fit(lv, N) / (np.abs(lv).max() + 1e-9)
env = np.interp(t, [0, 22, 26, 34, 52, 56, 60], [0, 0, .5, .85, .85, .55, .5]).astype('float32')
amb = (rnn * .55 + lvn * .45) * env * .32
# SFX (earshot bank renders) placed on spoken words / picture moments
sfx = np.zeros(N, 'float32'); fx = {k: load(f'{A}/sfx/{k}.wav') for k in ('plop', 'pop', 'chime', 'bubbles')}
def n1(x): return x / (np.abs(x).max() + 1e-9)
EV = [('plop', wstart('s7', 'गिरती|किरती|गिर|किर') - .02, .55), ('bubbles', T('s7')['end'] + .1, .3), ('pop', wstart('s8', 'फूटता|पूटता|फूट|पूट') - .02, .5),
      ('chime', T('s10')['end'] + .05, .4)]
for k, tt_, g in EV: put(sfx, n1(fx[k]), tt_, g)
# voice-activity ducking with 120 ms look-ahead; carve 1.2-4.5 kHz from the bed under speech
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
duck = 1 - .62 * uniform_filter1d(act, int(.25 * SR)); carve = band(music, 1200, 4500); bed = (music - .6 * carve * uniform_filter1d(act, int(.25 * SR))) * duck
sfx_d = sfx * (1 - .85 * uniform_filter1d(act, int(.1 * SR)))
amb = amb * (1 - .88 * uniform_filter1d(act, int(.15 * SR)))      # rain sits lower under words, carries the gaps
# earshot critique fixes: an attack on every cut (airy whoosh peaking just before the cut, a low hit on the reveals), a gong that rings
# out through the end card, sub weight under reveals, real stereo for music and rain; transitions/hits step aside under words
CUTS = [4.0, 7.967, 11.967, 15.967, 19.967, 23.933, 27.2, 30.0, 34.0, 37.967, 41.967, 45.967, 48.467, 49.967, 53.933, 56.933]
fx2 = {k: load(f'{A}/sfx/{k}.wav') for k in ('whoosh_airy', 'kick_deep', 'timpani_hit', 'gong_hit', 'tap')}
def pk(x): e = uniform_filter1d(np.abs(x), int(.01 * SR)); return int(np.argmax(e)) / SR
def tail(x, keep=.25, tau=.12): e0 = int((pk(x) + keep) * SR); x = x.copy(); x[e0:] *= np.exp(-np.arange(len(x) - e0) / (tau * SR)); return x
trL = np.zeros(N, 'float32'); trR = np.zeros(N, 'float32'); low = np.zeros(N, 'float32')
wa0 = n1(fx2['whoosh_airy']); _p = int(pk(wa0) * SR); wa = tail(wa0[max(0, _p - int(.45 * SR)):], .03, .04); wa[:int(.15 * SR)] *= np.linspace(0, 1, int(.15 * SR))
for i, c in enumerate(CUTS):
    pan = .3 if i % 2 else -.3; g = .32
    sv = [x['start'] for x in TL if c - .3 < x['start'] < c + .3]; cp = min(c - .22, sv[0] - .3) if sv else c - .22   # finish before the next line's first word
    ev = [x['end'] for x in TL if cp - .5 < x['end'] < cp + .05]; cp = ev[0] + .5 if ev else cp   # and not over the tail of the previous line
    put(trL, wa, cp - pk(wa), g * (1 - pan)); put(trR, wa, cp - pk(wa), g * (1 + pan))
for k, c, g in (('kick_deep', 15.967, .5), ('kick_deep', 23.933, .6), ('timpani_hit', 37.967, .55), ('kick_deep', 53.933, .55)):
    x = tail(n1(fx2[k]), .06, .05); put(low, x, c - .05 - pk(x), g * .45)
low = sosfilt(butter(2, 160 / (SR / 2), output='sos'), low).astype('float32') * 1.6
gong = n1(fx2['gong_hit']); put(low, gong, T('s16')['end'] + .05 - pk(gong), .34)      # rings over the end card to the last frame
low *= (1 - .7 * uniform_filter1d(act, int(.06 * SR))); low[int(56.8 * SR):] = low[int(56.8 * SR):]   # (the gong may overlap the closing word on purpose)
td = 1 - .75 * uniform_filter1d(act, int(.06 * SR)); trL *= td; trR *= td
tp_ = n1(fx2['tap']); tapb = np.zeros(N, 'float32')
for c in CUTS: put(tapb, tp_, c - pk(tp_), .5)      # a soft tactile tick exactly on every cut (earshot: sound must attack on the picture event)
tapb *= (1 - .4 * uniform_filter1d(act, int(.04 * SR))); trL += tapb; trR += tapb
mix = voice + bed * .26 + amb * .5 + sfx_d * .55 + .5 * (trL + trR) + low
d = int(.012 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
pan = .55 * np.sin(2 * np.pi * t / 7.0).astype('float32'); aL = amb * (1 - pan); aR = amb * (1 + pan)
mixL = voice + .26 * (.6 * bed + .4 * bR) + .5 * aL + .55 * sfx_d + trL + low
mixR = voice + .26 * (.4 * bed + .6 * bR) + .5 * aR + .55 * sfx_d + trR + low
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
HI = '&HD0E37D&'; INK = '&HF8F3F1&'          # rain teal #7DE3D0, off-white #F1F3F8 (ASS is BGR)
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 2', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       f'Style: Cap,Inter ExtraBold,44,{INK},{INK},&H7A000000,&H00000000,0,0,0,0,100,100,0,0,1,3.2,0,2,156,156,0,1',
       'Style: Tag,Inter SemiBold,22,&H00F1F3F8,&H00F1F3F8,&H96000000,&H00000000,0,0,0,0,100,100,2.5,0,1,1.6,0,7,0,0,0,1', '',
       '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
ass.append(f'Dialogue: 0,{ts(0)},{ts(DUR)},Tag,,0,0,0,,{{\\pos(150,168)\\blur1}}AI VIDEO · GEOSMIN, THE SMELL OF RAIN')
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
d.rounded_rectangle([x0, y0, x1, y1], 36, fill=(8, 20, 18, 225), outline=(125, 227, 208, 255), width=3)
pf = Image.open(R + '/../../../assets/brand/nerdlogic-profile.jpg').convert('RGB').resize((210, 210), Image.LANCZOS); mk = Image.new('L', (210, 210), 0); ImageDraw.Draw(mk).ellipse([0, 0, 209, 209], fill=255)
cx = 540; d.ellipse([cx - 113, y0 + 32, cx + 113, y0 + 258], fill=(125, 227, 208)); card.paste(pf, (cx - 105, y0 + 40), mk)
d = ImageDraw.Draw(card); tw = d.textlength('nerdlogic.co', font=f800); d.text((cx - tw / 2, y0 + 278), 'nerdlogic.co', font=f800, fill=(241, 243, 248))
q = 'Pehli baarish mein kya karte ho? Comment mein likho'; tw = d.textlength(q, font=f600)
if tw > 620: f600 = ImageFont.truetype(W + '/fonts/inter-600.ttf', 26); tw = d.textlength(q, font=f600)
d.text((cx - tw / 2, y0 + 360), q, font=f600, fill=(125, 227, 208))
bx = ['LIKE', 'SHARE', 'SUBSCRIBE']; ws_ = [d.textlength(b, font=fch) + 40 for b in bx]; gx = cx - (sum(ws_) + 24 * 2) / 2
for b, wv in zip(bx, ws_):
    d.rounded_rectangle([gx, y0 + 410, gx + wv, y0 + 452], 10, fill=(125, 227, 208)); d.text((gx + 20, y0 + 418), b, font=fch, fill=(4, 22, 18)); gx += wv + 24
card.save(W + '/endcard.png')
CT = max(55.5, wstart('s16', 'करते|कर') - .3); print('end card at', round(CT, 2), flush=True)

# ---------------------------------------------------------------- burn + mux
fc = (f"[0:v]ass={W}/captions.ass:fontsdir={W}/fonts[c];"
      f"[1:v]format=rgba,fade=t=in:st={CT:.2f}:d=0.45:alpha=1[e];[c][e]overlay=0:0:enable='gte(t,{CT:.2f})'[v]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', W + '/stitched.mp4', '-loop', '1', '-t', str(DUR), '-framerate', '30', '-i', W + '/endcard.png', '-i', A + '/final.wav',
                '-filter_complex', fc, '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', R + '/reel.mp4'], check=True)
print('done', R + '/reel.mp4', flush=True)
