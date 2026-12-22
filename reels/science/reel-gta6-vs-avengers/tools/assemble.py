#!/usr/bin/env python3
"""Background clips + overlay PNG sequence + final audio -> reel.mp4 (1080x1920, 30 fps, H.264 CRF 18, +faststart).
Cut list in tools/cuts.json: [{clip, src_in, src_out, dst_in, dst_out, grade}] (dst times on the 60 s timeline).
Each segment is retimed to its slot (minterpolate when slowed below 0.95x), Grok watermark removed with delogo
(the clips are disclosed on screen as AI video), scaled 704x1280 -> 1080x1964 (lanczos) and cropped to 1080x1920.
Segments meet with a 0.30 s dissolve. usage: python3 tools/assemble.py bg|final"""
import os, sys, json, subprocess
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = '/tmp/gta/asm'; os.makedirs(W, exist_ok=True)
CUTS = json.load(open(H + '/tools/cuts.json'))
FPS = 30; XF = .30; DUR = 60.0
def run(cmd): print(' '.join(cmd)[:300], flush=True); subprocess.run(cmd, check=True)
mode = sys.argv[1] if len(sys.argv) > 1 else 'bg'
if mode == 'bg':
    segs = []
    for k, c in enumerate(CUTS):
        last = k == len(CUTS) - 1
        xn = 0 if last else CUTS[k + 1].get('xf', XF); slot = (c['dst_out'] - c['dst_in']) + xn          # extend into the next segment for the dissolve
        src = c['src_out'] - c['src_in']; f = src / slot                    # playback speed (<1 = slowed)
        vf = ['delogo=x=626:y=1238:w=70:h=32'] + ([c['pre']] if c.get('pre') else [])
        if f < .95: vf += [f'setpts=PTS/{f:.5f}', f'minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1']
        else: vf += [f'setpts=PTS/{f:.5f}', f'fps={FPS}']
        z = c.get('zoom', 0.0)                                                # slow camera push (+) or pull (-) across the slot, pure function of t
        zexp = f'(1+{z:.3f}*t/{slot:.4f})' if z >= 0 else f'(1+{-z:.3f}*(1-t/{slot:.4f}))'
        vf += [f"scale=w='trunc(1080*{zexp}/2)*2':h=-2:eval=frame:flags=lanczos", 'crop=1080:1920', c.get('grade', 'eq=contrast=1.04:saturation=1.04'), 'unsharp=5:5:0.35']
        o = f'{W}/seg{k}.mp4'
        if not (os.environ.get('SKIPSEG') and os.path.exists(o)): run(['ffmpeg', '-v', 'error', '-y', '-ss', str(c['src_in']), '-t', f'{src + .1:.3f}', '-i', H + '/clips/' + c['clip'], '-vf', ','.join(vf),
             '-frames:v', str(round(slot * FPS)), '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', o])
        nfr = int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', o]).decode().strip())
        segs.append((o, nfr / FPS))                                         # real length (whole frames), so a 1-frame hard-cut crossfade always lands inside the segment
    # dissolve chain
    inp = []; [inp.extend(['-i', s]) for s, _ in segs]
    fc = []; prev = '[0:v]'; acc = segs[0][1]
    for k in range(1, len(segs)):
        xf = CUTS[k].get('xf', XF); off = max(0, acc - xf - 1 / FPS / 2); lab = f'[x{k}]'
        fc.append(f'{prev}[{k}:v]xfade=transition=fade:duration={xf}:offset={off:.4f}{lab}'); prev = lab; acc = acc - xf + segs[k][1]
    run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex', ';'.join(fc), '-map', prev, '-frames:v', str(round(DUR * FPS)),
         '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', W + '/bg.mp4'])
if mode == 'final':
    run(['ffmpeg', '-v', 'error', '-y', '-i', W + '/bg.mp4', '-framerate', str(FPS), '-i', '/tmp/gta/ov/%05d.png', '-i', H + '/audio/final.wav',
         '-filter_complex', '[0:v]tpad=stop_mode=clone:stop_duration=0.2[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a',
         '-frames:v', str(round(DUR * FPS)), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
         '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', '-t', f'{DUR:.3f}', '-movflags', '+faststart', H + '/reel.mp4'])
