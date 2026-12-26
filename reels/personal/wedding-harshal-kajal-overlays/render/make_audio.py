#!/usr/bin/env python3
"""Beat-grids the supplied sitar track to the picture and writes timing.json + audio/final-audio.wav.
usage: python3 make_audio.py <music.wav> <outdir>
Scene boundaries (the dissolve mid-points) land on every 13th detected beat; the segment starts on a beat near 54 s where the
track begins to build, fades in 1.2 s, fades out 3.2 s, and is loudness-normalised to -14 LUFS (two-pass loudnorm) at 48 kHz stereo."""
import sys, json, os, subprocess, numpy as np, librosa
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
FPS, X, NB, START_AT = 30, 0.5, 13, 54.0
y, sr = librosa.load(src, sr=22050, mono=True)
oenv = librosa.onset.onset_strength(y=y, sr=sr)
_, beats = librosa.beat.beat_track(onset_envelope=oenv, sr=sr)
bt = librosa.frames_to_time(beats, sr=sr)
i0 = int(np.argmax(bt >= START_AT)); a0 = float(bt[i0])
ibi = float(np.median(np.diff(bt[i0:i0 + 130])))                 # steady grid from the median beat interval (the live take wobbles +-30 ms)
B = [NB * k * ibi for k in range(10)]                             # B[0]=0 ; B[k] = boundary between scene k-1 and k
starts = [0.0] + [B[k] - X / 2 for k in range(1, 10)]
ends = [starts[k + 1] + X for k in range(9)]
ends.append(starts[9] + 6.0)
q = lambda t: round(t * FPS) / FPS                               # snap to the 30 fps frame grid
starts = [q(t) for t in starts]; ends = [q(t) for t in ends]
T = ends[-1]
lens = [round(e - s, 3) for s, e in zip(starts, ends)]
assert max(lens) <= 6.05, lens
json.dump({'fps': FPS, 'overlap': X, 'audio_start': a0, 'beat_idx': i0, 'ibi': ibi, 'beats_per_scene': NB, 'starts': starts, 'ends': ends, 'scene_len': lens,
           'total_sec': T, 'total_frames': round(T * FPS), 'beats_in_segment': [round(float(b - a0), 3) for b in bt[i0:i0 + NB * 9 + 1]]}, open(f'{out}/timing.json', 'w'), indent=1)
dur = T + 0.4
flt = f"atrim=start={a0}:duration={dur},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=1.2:curve=qsin,afade=t=out:st={T - 3.2:.3f}:d=3.2:curve=qsin"
raw = f'{out}/_seg.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', flt, '-ar', '48000', '-ac', '2', raw], check=True)
p = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(p[p.rindex('{'):p.rindex('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', ln + f',atrim=duration={T:.3f},afade=t=out:st={T - 3.2:.3f}:d=3.2:curve=qsin', '-ar', '48000', '-ac', '2', f'{out}/final-audio.wav'], check=True)
os.remove(raw)
print('audio start', a0, 'T', T, 'scene starts', starts, 'lens', lens)
