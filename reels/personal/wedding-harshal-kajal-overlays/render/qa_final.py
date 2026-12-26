#!/usr/bin/env python3
"""QA of the delivered file: probe + sha256, a contact sheet of every scene/page, motion continuity, loudness/peak/silence.
usage: python3 qa_final.py <final.mp4> <timing.json> <outdir>"""
import sys, os, json, subprocess, hashlib, io, re, numpy as np
from PIL import Image, ImageDraw
mp4, tmj, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); tm = json.load(open(tmj)); R = {}
p = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_format', '-show_streams', mp4]))
R['probe'] = {'duration': float(p['format']['duration']), 'size_bytes': int(p['format']['size']), 'bitrate': int(p['format']['bit_rate']),
              'streams': [{k: s.get(k) for k in ('codec_type', 'codec_name', 'profile', 'width', 'height', 'r_frame_rate', 'nb_frames', 'pix_fmt', 'sample_rate', 'channels', 'duration', 'bit_rate')} for s in p['streams']]}
R['sha256'] = hashlib.sha256(open(mp4, 'rb').read()).hexdigest()
R['decode_errors'] = subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', mp4, '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
def frame(t, w=360, h=640):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-vf', f'scale={w}:{h}', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
# contact sheet: three moments per scene
rows = []
for i, (s, e) in enumerate(zip(tm['starts'], tm['ends'])):
    for f in (.34, .62, .88):
        t = s + (e - s) * f; im = frame(t); d = ImageDraw.Draw(im); d.rectangle([0, 0, 130, 16], fill=(0, 0, 0)); d.text((3, 2), f's{i + 1:02d}  t={t:.2f}', fill=(255, 255, 255)); rows.append(im)
for k in range((len(rows) + 14) // 15):
    part = rows[k * 15:(k + 1) * 15]; S = Image.new('RGB', (360 * 6, 640 * 3), (0, 0, 0))
    for i, im in enumerate(part): S.paste(im, ((i % 6) * 360, (i // 6) * 640))
    S.save(f'{out}/contact-{k + 1}.jpg', quality=88)
# motion: mean absolute luma difference between consecutive frames (downscaled)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', 'scale=135:240,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, 240, 135).astype(np.int16); d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
body = d[30:-40]; still = d < .25; run = mx = 0
for v in still[30:-40]:
    run = run + 1 if v else 0; mx = max(mx, run)
R['motion'] = {'frames': int(len(a)), 'mean_diff': float(body.mean()), 'min_diff': float(body.min()), 'p5_diff': float(np.percentile(body, 5)), 'longest_near_static_frames': int(mx),
               'max_frame_jump': float(body.max()), 'max_jump_at_s': float((int(np.argmax(body)) + 31) / 30)}
lo = subprocess.run(['ffmpeg', '-hide_banner', '-i', mp4, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
summ = lo[lo.rindex('Summary:'):]
R['audio'] = {'integrated_LUFS': float(re.search(r'I:\s+(-?[\d.]+) LUFS', summ).group(1)), 'LRA': float(re.search(r'LRA:\s+([\d.]+) LU', summ).group(1)), 'true_peak_dBFS': float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', summ).group(1))}
sil = subprocess.run(['ffmpeg', '-hide_banner', '-i', mp4, '-map', '0:a', '-af', 'silencedetect=noise=-50dB:d=0.6', '-f', 'null', '-'], capture_output=True, text=True).stderr
R['audio']['silences'] = re.findall(r'silence_(?:start|end): [\d.]+', sil)
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-map', '0:a', '-f', 'f32le', '-ac', '2', '-ar', '48000', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
R['audio']['clipped_samples'] = int((np.abs(pcm) >= .999).sum())
def db(x): return float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9))
R['audio']['rms_dB'] = {'first_0.3s': db(pcm[:14400]), 'at_3s': db(pcm[3 * 48000:4 * 48000]), 'middle': db(pcm[len(pcm) // 2:len(pcm) // 2 + 48000]), 'last_0.3s': db(pcm[-14400:])}
R['audio']['duration_s'] = len(pcm) / 48000
json.dump(R, open(f'{out}/qa-final.json', 'w'), indent=1); print(json.dumps(R, indent=1))
