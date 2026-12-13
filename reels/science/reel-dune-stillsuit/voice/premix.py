#!/usr/bin/env python3
"""Premix every breath-group take (after scripts/pause_inject.py) into ONE deterministic 60.000 s voice WAV on a continuous floor-matched room-tone bed,
then loudnorm once (two-pass, linear) to -14 LUFS and deliver 48 kHz stereo.  No tempo change, no cutting words.  Writes audio/voice_60s.wav + audio/timeline.json + audio/premix_report.json.
usage: python3 voice/premix.py [lead=0.12]"""
import os, sys, json, subprocess, numpy as np, soundfile as sf, librosa, re
from scipy.signal import butter, sosfilt
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); A = R + '/audio'; TK = A + '/takes'; SR = 24000; TOTAL = 60.0
sys.path.insert(0, '/home/user/video-generator/scripts'); import pause_rules as PR
SL = json.load(open(R + '/script.json')); S = {s['id']: s for s in SL['sentences']}; G = []
for s in SL['sentences']:
    if not G or G[-1][0] != s['g']: G.append((s['g'], []))
    G[-1][1].append(s['id'])
qc = json.load(open(A + '/qc3.json')); LEAD = float(sys.argv[1]) if len(sys.argv) > 1 else 0.12
def vrms(a):
    fr = librosa.util.frame(a, frame_length=480, hop_length=240); r = np.sqrt((fr**2).mean(0)); v = r[r > r.max()*.1]; return float(np.sqrt((v**2).mean())) if len(v) else 1e-4
def floor_of(a):
    fr = librosa.util.frame(a, frame_length=240, hop_length=120); r = np.sqrt((fr**2).mean(0)); return float(np.percentile(r[r > 0], 5))
TARGET = .085; parts = []; floors = []; t = LEAD; cur = int(LEAD * SR); tl_groups = []; tl_sent = []
for gi, (gid, ids) in enumerate(G):
    a, _ = sf.read(f'{TK}/{gid}.wav'); a = a.astype('float32'); fl = floor_of(a); g = TARGET / vrms(a); a = a * g; floors.append(fl * g)
    nz = np.where(np.abs(a) > .012)[0]; a0 = max(0, nz[0] - int(.05*SR)); a1 = min(len(a), nz[-1] + int(.12*SR)); a = a[a0:a1]; n = len(a); f = int(.02*SR)
    a[:f] *= np.sin(np.linspace(0, np.pi/2, f)); a[-f:] *= np.cos(np.linspace(0, np.pi/2, f))
    words = [(w[0], w[1] - a0/SR, w[2] - a0/SR) for w in qc[gid]['words']]
    parts.append((cur, a)); tl_groups.append(dict(group=gid, start=round(cur/SR, 3), end=round((cur+n)/SR, 3), words=[(w[0], round(max(0.0, cur/SR + w[1]), 3), round(max(0.0, cur/SR + w[2]), 3)) for w in words]))
    last = S[ids[-1]]['B']; gap = PR.jitter(7 + gi, PR.gap_for([last], SL.get('pause_after', {}).get(ids[-1]))) if gi < len(G) - 1 else 0.0
    cur += n + int(gap * SR)
speech_end = cur / SR
if speech_end > TOTAL - 0.05: print(f'!! voice ends at {speech_end:.2f}s, no room inside {TOTAL}s (no speed-up will be applied)', flush=True)
N = int(TOTAL * SR); wave = np.zeros(N, dtype='float32')
for s0, a in parts:
    e = min(N, s0 + len(a)); wave[s0:e] += a[:e - s0]
# continuous band-limited room tone matched to the takes' own noise floor (never digital silence), 120-3500 Hz
rng = np.random.default_rng(11); x = rng.standard_normal(N).astype('float32'); sos = butter(2, [120/(SR/2), 3500/(SR/2)], btype='band', output='sos'); x = sosfilt(sos, x).astype('float32')
bed = x / (np.sqrt((x**2).mean()) + 1e-9) * float(np.median(floors)); wave = wave + bed; wave *= .89 / np.max(np.abs(wave))
sf.write(A + '/voice_60s_raw.wav', wave, SR)
# 48 kHz stereo + loudnorm ONCE (measure, then apply linear) to -14 LUFS / -1.5 dBTP, exactly 60.000 s
src = A + '/voice_60s_raw.wav'; out = A + '/voice_60s.wav'
p = subprocess.run(['ffmpeg', '-v', 'info', '-i', src, '-af', 'aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(p[p.rfind('{'):]); 
flt = (f"aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000,"
       f"apad=whole_dur={TOTAL},atrim=end_sample={int(TOTAL*48000)}")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', flt, '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', out], check=True)
y, sr = sf.read(out); print('delivered', out, sr, y.shape, round(len(y)/sr, 4), 's', flush=True)
json.dump(dict(groups=tl_groups, speech_end=round(speech_end, 3), total=TOTAL), open(A + '/timeline.json', 'w'), ensure_ascii=False, indent=1)
q = subprocess.run(['ffmpeg', '-v', 'info', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
tail = q[q.rfind('Summary'):]; print(tail)
json.dump(dict(speech_end=round(speech_end, 3), samples=len(y), sr=sr, loudnorm_measure=js), open(A + '/premix_report.json', 'w'), indent=1)
