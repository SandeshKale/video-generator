#!/usr/bin/env python3
"""Ravan reel: stitched AI clips (src/part1 + src/part2, 30 s each) + cloned Hindi voice (audio/voice.wav, audio/timeline.json)
-> score (Openverse tanpura + sitar + heartbeat, earshot drum beats per named head), mix report, word-highlighted captions (ASS, burned in),
AI-video tag, branded end card -> reel.mp4.
usage: python3 tools/finish.py            (needs /tmp/art/rav/stitched.mp4 and /tmp/art/rav/fonts/inter-{600,800}.ttf)"""
import os, re, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; W = '/tmp/art/rav'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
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
# music bed: CC0 tanpura drone for the whole film; a sitar texture under the scholar shots (4-16 s); a slow heartbeat under the fall (30-42 s)
t = np.arange(N) / SR
def fit(x, n):
    out = np.zeros(n, 'float32'); k = 0; xf = int(.5 * SR)
    while k < n:
        seg = x.copy(); seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf); put(out, seg, k / SR); k += len(x) - xf
    return out
OV = A + '/ov/'
tp = load(OV + 'tanpura-10-0075f0.mp3'); si = load(OV + 'sitar1-stacked-aif-edc1a4.mp3'); hb = load(OV + 'heartbeat-slow-tempo-984109.mp3')
music = fit(tp, N) / (np.abs(tp).max() + 1e-9) * .5
e1 = np.zeros(N, 'float32'); e1[(t >= 4) & (t < 16)] = 1; e1 = uniform_filter1d(e1, int(1.2 * SR)); music += fit(si, N) / (np.abs(si).max() + 1e-9) * .14 * e1
e2 = np.zeros(N, 'float32'); e2[(t >= 30) & (t < 42)] = 1; e2 = uniform_filter1d(e2, int(1.0 * SR)); music += fit(hb, N) / (np.abs(hb).max() + 1e-9) * .35 * e2
# the verdict lands in silence: the bed drops out from the end of line 11 to "Ravan Ram ke teer se nahi haara"
h0 = T('s11')['end'] + .05; h1 = T('s12')['start']; hole = np.ones(N, 'float32'); hole[(t > h0) & (t < h1 + .2)] = .1; hole = uniform_filter1d(hole, int(.2 * SR)); music *= hole
music[:int(.4 * SR)] *= np.linspace(0, 1, int(.4 * SR)); music[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
amb = np.zeros(N, 'float32')
# SFX (earshot bank renders): one drum beat per named bhaav and per part of the mind, as the script asks
sfx = np.zeros(N, 'float32'); fx = {k: load(f'{A}/sfx/{k}.wav') for k in ('deep', 'short', 'shimmer', 'kick', 'drop', 'swell')}
def after(sid, anchor, want):
    ws = T(sid)['words']; k = next((i for i, w in enumerate(ws) if any(a in w[0] for a in anchor.split('|'))), -1); ws = ws[k + 1:]
    out = [w[1] for w in ws]
    while len(out) < want and ws:                       # Whisper fused two names into one word (e.g. "moh mad"): beat its middle too
        j = max(range(len(ws)), key=lambda i: ws[i][2] - ws[i][1]); out.append((ws[j][1] + ws[j][2]) / 2); ws = ws[:j] + ws[j+1:]
    return sorted(out)[:want]
beats = [b - .02 for b in after('s5', 'भाव|बाव|भा', 6) + after('s6', 'चार', 4)]
EV = [('swell', 0.0, .25)] + [('kick', b, .45) for b in beats] + [('deep', T('s7')['start'] - .05, .5), ('drop', T('s12')['start'] - .05, .5), ('deep', T('s13')['start'] - .05, .45), ('short', 53.9, .3)]
for k, tt_, g in EV: put(sfx, fx[k] / (np.abs(fx[k]).max() + 1e-9), tt_, g)
# voice-activity ducking with 120 ms look-ahead; carve 1.2-4.5 kHz from the bed under speech
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
duck = 1 - .68 * uniform_filter1d(act, int(.25 * SR)); carve = band(music, 1200, 4500); bed = (music - .6 * carve * uniform_filter1d(act, int(.25 * SR))) * duck
sfx_d = sfx * (1 - .85 * uniform_filter1d(act, int(.1 * SR)))   # effects step aside under every word
mix = voice * 1.0 + bed * .26 + amb * .5 + sfx_d * .55
# report: voice vs (music + amb + sfx) on 250 ms windows inside spoken words
oth = bed * .26 + amb * .5 + sfx_d * .55; rat = []; worst = []
for s in TL:
    for w in s['words']:
        a, b = int(w[1] * SR), int(w[2] * SR)
        for i in range(a, max(a + 1, b - int(.25 * SR)) + 1, int(.125 * SR)):
            j = min(b, i + int(.25 * SR)); vv = voice[i:j]; oo = oth[i:j]
            if len(vv) < SR // 20: continue
            rat.append(db(np.sqrt((vv ** 2).mean())) - db(np.sqrt((oo ** 2).mean()))); worst.append((round(float(rat[-1]), 1), round(i / SR, 2), w[0]))
sf.write(W + '/mix-pre.wav', mix / (np.abs(mix).max() + 1e-9) * .9, SR)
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
HI = '&H42C5F5&'; INK = '&HF8F3F1&'          # royal gold #F5C542, off-white #F1F3F8 (ASS is BGR)
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 2', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       f'Style: Cap,Inter ExtraBold,44,{INK},{INK},&H7A000000,&H00000000,0,0,0,0,100,100,0,0,1,3.2,0,2,156,156,0,1',
       'Style: Tag,Inter SemiBold,22,&H00F1F3F8,&H00F1F3F8,&H96000000,&H00000000,0,0,0,0,100,100,2.5,0,1,1.6,0,7,0,0,0,1', '',
       '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
ass.append(f'Dialogue: 0,{ts(0)},{ts(DUR)},Tag,,0,0,0,,{{\\pos(150,168)\\blur1}}AI VIDEO · RAMAYANA')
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
d.rounded_rectangle([x0, y0, x1, y1], 36, fill=(16, 11, 8, 225), outline=(245, 197, 66, 255), width=3)
pf = Image.open(R + '/../../../assets/brand/nerdlogic-profile.jpg').convert('RGB').resize((210, 210), Image.LANCZOS); mk = Image.new('L', (210, 210), 0); ImageDraw.Draw(mk).ellipse([0, 0, 209, 209], fill=255)
cx = 540; d.ellipse([cx - 113, y0 + 32, cx + 113, y0 + 258], fill=(245, 197, 66)); card.paste(pf, (cx - 105, y0 + 40), mk)
d = ImageDraw.Draw(card); tw = d.textlength('nerdlogic.co', font=f800); d.text((cx - tw / 2, y0 + 278), 'nerdlogic.co', font=f800, fill=(241, 243, 248))
q = 'Aapka kaun sa sir jaaga hai? Comment mein likho'; tw = d.textlength(q, font=f600)
if tw > 620: f600 = ImageFont.truetype(W + '/fonts/inter-600.ttf', 26); tw = d.textlength(q, font=f600)
d.text((cx - tw / 2, y0 + 360), q, font=f600, fill=(245, 197, 66))
bx = ['LIKE', 'SHARE', 'SUBSCRIBE']; ws_ = [d.textlength(b, font=fch) + 40 for b in bx]; gx = cx - (sum(ws_) + 24 * 2) / 2
for b, wv in zip(bx, ws_):
    d.rounded_rectangle([gx, y0 + 410, gx + wv, y0 + 452], 10, fill=(245, 197, 66)); d.text((gx + 20, y0 + 418), b, font=fch, fill=(24, 8, 4)); gx += wv + 24
card.save(W + '/endcard.png')
CT = max(55.0, wstart('s15', 'कमें|कमेंट|कॉमें') - .3); print('end card at', round(CT, 2), flush=True)

# ---------------------------------------------------------------- burn + mux
fc = (f"[0:v]ass={W}/captions.ass:fontsdir={W}/fonts[c];"
      f"[1:v]format=rgba,fade=t=in:st={CT:.2f}:d=0.45:alpha=1[e];[c][e]overlay=0:0:enable='gte(t,{CT:.2f})'[v]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', W + '/stitched.mp4', '-loop', '1', '-t', str(DUR), '-framerate', '30', '-i', W + '/endcard.png', '-i', A + '/final.wav',
                '-filter_complex', fc, '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', R + '/reel.mp4'], check=True)
print('done', R + '/reel.mp4', flush=True)
