#!/usr/bin/env python3
"""Score + SFX + mix for the Raman 'Samudra neela kyon' reel. python3 tools/audio_mix.py -> audio/final_mix<_VARIANT>.wav (+ audio/mix-report<_VARIANT>.json); VARIANT env = '', 'A' or 'B' (opening sound design).
Voice = audio/voice_60s.wav (exactly 60 s, -14 LUFS). Music = code-made groove with sections that follow the story; SFX land on the
overlay page's own picture moments (times below mirror site/scenes.js). Voice-activity ducking with look-ahead + a 1.2-4.5 kHz carve,
SFX that would sit on a word are nudged into the nearest gap. Master: two-pass loudnorm to -14 LUFS / -1.5 dBTP, 48 kHz stereo."""
import json, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
from scipy.ndimage import uniform_filter1d, maximum_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
rng = np.random.default_rng(11); V = os.environ.get('VARIANT', ''); SUF = ('_' + V) if V else ''
v, sr0 = sf.read(A + '/voice_60s.wav'); assert sr0 == SR; voice = (v.mean(1) if v.ndim > 1 else v).astype('float32')[:N]
TL = json.load(open(A + '/timeline.json')); WORDS = [(w[1], w[2]) for g in TL['groups'] for w in g['words']]
sec = lambda t: int(t * SR)
def tone(f, dur, shape='sine', a=.004, dec=.15, f1=None):
    n = max(8, int(dur*SR)); t = np.arange(n)/SR; ff = f if f1 is None else np.linspace(f, f1, n); ph = 2*np.pi*np.cumsum(np.broadcast_to(ff, (n,)))/SR
    x = np.sin(ph) if shape == 'sine' else (2*((ph/(2*np.pi)) % 1) - 1 if shape == 'saw' else np.sign(np.sin(ph))*.6)
    e = np.exp(-t/max(dec, .01)); k = max(1, int(a*SR)); e[:k] *= np.linspace(0, 1, k); return (x*e).astype('float32')
def noise(dur, lo=None, hi=None):
    x = rng.standard_normal(int(dur*SR)).astype('float32')
    if lo and hi: x = sosfilt(butter(3, [lo/(SR/2), hi/(SR/2)], btype='band', output='sos'), x).astype('float32')
    elif hi: x = sosfilt(butter(3, hi/(SR/2), btype='low', output='sos'), x).astype('float32')
    elif lo: x = sosfilt(butter(3, lo/(SR/2), btype='high', output='sos'), x).astype('float32')
    return x
dn = lambda d, tau: np.exp(-np.arange(int(d*SR))/SR/tau).astype('float32')
def sm(*xs):
    n = max(len(x) for x in xs); y = np.zeros(n, 'float32')
    for x in xs: y[:len(x)] += x
    return y
def put(buf, x, t, g=1.0):
    i = sec(t)
    if i >= len(buf) or i < -len(x): return
    a = max(0, -i); j = min(len(buf), i+len(x)); buf[max(0, i):j] += x[a:a+j-max(0, i)]*g
def lp(x, f): return sosfilt(butter(2, f/(SR/2), btype='low', output='sos'), x).astype('float32')
def whoosh(dur=.35, up=True):
    n = int(dur*SR); x = noise(dur); sw = np.linspace(1500, 8000, n) if up else np.linspace(8000, 1500, n); y = np.zeros(n, 'float32')
    for k in range(0, n, 512):
        f = sw[k]; y[k:k+512] = sosfilt(butter(2, [max(900, f*.7)/(SR/2), min(.97, f*1.3/(SR/2))], btype='band', output='sos'), x[k:k+512])
    return (y*np.sin(np.linspace(0, np.pi, n))**1.4*2.2).astype('float32')
def chime(f, d=.6, g=.3): return sm(tone(f, d, dec=d/3)*g, tone(f*2.01, d*.7, dec=d/5)*g*.4, tone(f*3.02, d*.5, dec=d/8)*g*.2)
def thud(g=1.0): return sm(tone(120, .5, f1=48, dec=.16)*.9, noise(.12, 200, 2500)*dn(.12, .03)*.45)*g
def tick(g=.1): return sm(chime(1760, .18, g), noise(.015, 3500, 9000)*dn(.015, .005)*g*1.2)
UIS = os.path.abspath(os.path.join(R, '../../../assets/sfx/uisfx/sounds/dreamy'))
def sample(name, g=1.0, maxd=2.5):   # real CC0 UI recording (assets/sfx/uisfx), decoded to 48 kHz mono
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{UIS}/{name}.mp3', '-t', str(maxd), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return (np.frombuffer(raw, dtype='float32')*g).astype('float32')
def click(g=.15): return sm(noise(.02, 1800, 8000)*dn(.02, .004)*g*3, tone(900, .03, dec=.008)*g)
# word-gap aware placement for SFX that are not meant to sit on speech
def off_word(t):
    for _ in range(8):
        hit = [w for w in WORDS if w[0]-.02 < t < w[1]]
        if not hit: return t
        t = hit[0][1]+.03
    return t
# ---------------- SFX ----------------
sfx = np.zeros(N, 'float32')
S = json.load(open(R + '/build/S.json'))['S']; NSH = len(S) - 1   # shot starts (from the page); shot n (1-based) = S[n-1]..S[n]
for i, tb in enumerate(S[1:-1], 1): put(sfx, whoosh(.3, True)*.10, tb-.15)          # slab wipe at each cut
EV = []
TLJ = open(R + '/site/timing.js', encoding='utf8').read(); TLJ = json.loads(TLJ[TLJ.index('{'):TLJ.rindex('}')+1]); SEN = {x['id']: x for x in TLJ['sentences']}
if V == 'A': EV += [(.0, 'boom'), (.0, 'splash'), (.48, 'ping')]                      # wave slam: sub boom + splash, ping on "नीला"
elif V == 'B': EV += [(.0, 'glass'), (.46, 'whoosh'), (.48, 'boom'), (.52, 'ping')]    # prism burst: glass shimmer, cut whoosh + boom on "नीला"
else: EV.append((.05, 'hit'))                                                          # hook: blue note opens the film
for j in range(2): EV.append((.35+j*.3, 'tick'))                                       # spectrum rail lighting up
for n in range(2, NSH, 2): EV += [(S[n-1]+.35, 'pop')]                                   # headline block pops on each slide
EV.append((SEN['g3b']['toks'][2][1]-.05, 'stamp'))                                    # the doubt stamp "शक?"
EV.append((SEN['g1b']['toks'][6][1], 'hit')); EV.append((SEN['g1b']['toks'][6][1]+.05, 'real_nobel'))                                        # Nobel
EV += [(SEN['g5a']['a']+.08+.25*i, 'tick') for i in range(3)]                          # eight molecules appear
EV.append((SEN['g7a']['a']+1.0, 'pop'))                                               # flask enters
EV.append((SEN['g7b']['a']-.05, 'stamp')); EV.append((SEN['g7b']['a']+.1, 'chime'))   # THIS IS CALLED: Raman effect
EV += [(S[9]+.4+j*1.2, 'tick') for j in range(2)]                                     # counter climbs to ten lakh
EV.append((SEN['g9a']['a']+.05, 'chime'))                                             # 1930
EV.append((SEN['g10b']['toks'][4][1], 'whoosh'))                                      # paper plane
EV += [(S[NSH-1]+.25, 'hit'), (S[NSH-1]+.45, 'real_end')]
EV = [(off_word(t) if (k not in ('hit','stamp') and t > 1) else t, k) for t, k in EV]
for t, k in EV:
    if k == 'hit': put(sfx, sm(thud(.5), chime(392, 1.0, .12)), t)
    elif k == 'stamp': put(sfx, sm(thud(.8), noise(.25, 150, 4000)*dn(.25, .07)*.25), t)
    elif k == 'click': put(sfx, click(.18), t)
    elif k == 'pop': put(sfx, sm(tone(660, .12, f1=990, dec=.05)*.08, click(.04)), t)
    elif k == 'tick': put(sfx, tick(.06), t)
    elif k == 'ping': put(sfx, sm(chime(1318.5, .9, .16), chime(1975.5, .6, .06)), t)
    elif k == 'real_end': put(sfx, sample('achievement', .9, 3.0), t)
    elif k == 'real_nobel': put(sfx, sample('reward', .7, 2.0), t)
    elif k == 'whoosh': put(sfx, whoosh(.5, True)*.12, t)
    elif k == 'chime': put(sfx, chime(1046.5, .9, .14), t)
    elif k == 'boom': put(sfx, sm(tone(90, .9, f1=34, dec=.3)*1.0, noise(.5, 60, 900)*dn(.5, .12)*.5), t)
    elif k == 'splash': put(sfx, noise(.6, 1800, 9000)*dn(.6, .16)*.55, t)
    elif k == 'glass': put(sfx, sm(chime(2637, .5, .12), chime(3136, .4, .08), noise(.3, 5000, 11000)*dn(.3, .09)*.12), t)
# ---------------- score ----------------
BPM = 84; beat = 60/BPM; step = beat/4; music = np.zeros(N, 'float32')
def mallet(f, d=.35): return sm(tone(f, d, dec=d/3)*.6, tone(f*4, d*.3, dec=d/10)*.14)
def pad(f, d): n = int(d*SR); t = np.arange(n)/SR; x = (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t)+.35*np.sin(2*np.pi*f*2.0*t)); e = np.minimum(1, t/.6)*np.minimum(1, (d-t)/.8); return (x*e*.08).astype('float32')
ROOTS = [98.0, 82.41, 110.0, 87.31]   # A, F, C, G (low)
E1, E2, E3 = S[4], S[9], S[NSH-1]  # hook+voyage / the science / the prize+ask / end   # tense: hook+recycle intro / main: the sum / calm: the heat question / end
def section(t):
    if t < E1: return 'tense'
    if t < E2: return 'main'
    if t < E3: return 'calm'
    return 'end'
i = 0; t = 0.0
while t < DUR:
    s16 = i % 16; bar = i//16; sec_ = section(t); root = ROOTS[bar % 4]
    kick = sec_ in ('tense','main') or False
    if kick and s16 in ((0,8) if sec_ in ('tense','build') else (0,)): put(music, sm(tone(60, .28, f1=42, dec=.09)*1.25, noise(.02, 200, 1200)*dn(.02, .008)*.25), t)
    if sec_ in ('tense','main') and s16 in (4,12): put(music, noise(.08, 1500, 7000)*dn(.08, .022)*.12, t)
    if sec_ != 'calm' and s16 % 2 == 0: put(music, noise(.02, 6000, 12000)*dn(.02, .006)*.045, t)
    if s16 % 2 == 0 and sec_ != 'end': put(music, lp(tone(root, step*1.8, 'saw', dec=.14), 700)*.16, t)
    if sec_ in ('main','calm','build') and s16 in (6,14): put(music, mallet(root*4*2**([0,4,7,12][(s16//4) % 4]/12), .3)*.08, t)
    if sec_ == 'calm' and s16 in (0,8): put(music, mallet(root*2, .6)*.1, t)
    if s16 == 0 and sec_ in ('main','calm','build','tense'): put(music, pad(root*2, 4*beat*1.0), t)
    i += 1; t = i*step
# end card: bright resolve chord
# (the synthetic end chord was removed: earshot scored the code-made tail p_real 0.05; the end now carries a real CC0 recording)
# riser into the end card
n = sec(1.0); rise = noise(1.0, 800, 9000)*np.linspace(0, 1, n)**2*.18; put(music, rise, S[NSH-1]-1.0)
# hole before the big number reveals (music dips for a beat)
hm = np.ones(N, 'float32')
for tt in (SEN['g7b']['a'], S[NSH-1]):
    a0, a1 = sec(tt-.2), sec(tt+.25); hm[a0:a1] = np.linspace(1, .2, a1-a0)
music *= hm
# ---------------- mix ----------------
vad = np.abs(voice); env = np.sqrt(np.maximum(0, uniform_filter1d(voice.astype('float64')**2, sec(.06)))).astype('float32')
speaking = (env > .006).astype('float32'); speaking = maximum_filter1d(speaking, sec(.2)); duck = uniform_filter1d(np.roll(speaking, -sec(.06)), sec(.08))
carve = sosfiltfilt(butter(2, [1200/(SR/2), 4500/(SR/2)], btype='band', output='sos'), music).astype('float32')
mus = music - carve*.5*duck
MUS_GAIN = .74; DUCK = .62   # raised bed (was .6 / .88: voice over bed median 29.5 dB, too quiet); a limiter below keeps it >= BED_MIN dB under the voice
mus = mus*MUS_GAIN*(1-DUCK*duck)
sfx_g = .42*(1-.8*duck)   # earshot: salient-hit density was 1.93/s (ceiling 1.86): soften the SFX layer
BED_MIN = 17.5
def rms_env(x, w=.25): return np.sqrt(np.maximum(0, uniform_filter1d(x.astype('float64')**2, sec(w)))).astype('float32')
rv_ = rms_env(voice); rb_ = rms_env(mus + sfx*sfx_g)
ratio_db = 20*np.log10((rv_+1e-9)/(rb_+1e-9))
lim = np.clip(10**((ratio_db - BED_MIN)/20), 0, 1)
lim = np.where(rv_ > .006, lim, 1.0).astype('float32'); lim = uniform_filter1d(np.minimum(lim, np.roll(lim, sec(.05))), sec(.12)).astype('float32')
mus = mus*lim; sfx_g = sfx_g*lim
mix_pre = voice + mus + sfx*sfx_g
# stereo: voice + SFX stay centred; the music bed keeps its bass (<120 Hz) centred and spreads the rest (14 ms Haas offset, +-2.5 dB) for width
_lo = sosfiltfilt(butter(2, 120/(SR/2), btype='low', output='sos'), mus).astype('float32'); _hi = mus - _lo   # a delay on the bass would cancel it in a mono sum
_d = sec(.014); _hiR = np.concatenate([np.zeros(_d, 'float32'), _hi[:-_d]])
mix_L = voice + sfx*sfx_g + _lo + _hi*1.34; mix_R = voice + sfx*sfx_g + _lo + _hiR*.75
# report: voice over (music+sfx) on VOICED samples only (voice envelope > .006), 250 ms windows inside words, voiced share >= 60 %
rep = []; bad = []; bed = mus + sfx*sfx_g; vm = env > .006
for a, b in WORDS:
    for s0 in np.arange(a, b-.2, .25):
        x = slice(sec(s0), sec(s0+.25)); m = vm[x]
        if m.mean() < .6: continue
        rv = np.sqrt(np.mean(voice[x][m]**2)+1e-12); rb = np.sqrt(np.mean(bed[x][m]**2)+1e-12); r = 20*np.log10(rv/rb); rep.append(r)
        if r < 13: bad.append((round(float(s0),2), round(float(r),1)))
print('LOW', bad); rep = np.array(rep)
sf.write(A + '/mix_pre.wav', np.stack([mix_L, mix_R], 1).astype('float32'), SR, subtype='FLOAT')
def ln(inp, outp, args=''):
    p = subprocess.run(['ffmpeg','-hide_banner','-y','-i',inp,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'], capture_output=True, text=True).stderr
    j = json.loads(p[p.rfind('{'):p.rfind('}')+1])
    af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true:print_format=summary,aresample=48000"
    subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-i',inp,'-af',af,'-ar','48000','-ac','2','-c:a','pcm_s16le',outp], check=True)
ln(A + '/mix_pre.wav', A + '/final_mix'+SUF+'.wav')
os.remove(A + '/mix_pre.wav')
m = subprocess.run(['ffmpeg','-hide_banner','-i',A + '/final_mix'+SUF+'.wav','-af','ebur128=peak=true','-f','null','-'], capture_output=True, text=True).stderr
tail = m[m.rfind('Summary'):]
json.dump({'voice_over_bed_db':{'median':round(float(np.median(rep)),1),'p10':round(float(np.percentile(rep,10)),1),'min':round(float(rep.min()),1),'n':int(len(rep))},'ebur128':tail.strip()}, open(A + '/mix-report'+SUF+'.json','w'), indent=1, ensure_ascii=False)
print(json.dumps(json.load(open(A + '/mix-report'+SUF+'.json')), indent=1, ensure_ascii=False)[:900])
