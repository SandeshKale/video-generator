#!/usr/bin/env python3
"""manifest.json (ordered segment list for the local assemble.py) + duration/frame QA of the encoded segments."""
import json, os, subprocess, glob, hashlib
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS = 30
shots = json.load(open(R + '/audio/shots.json')); L = {s['line']: s for s in json.load(open(R + '/audio/line_times.json'))['sentences']}
segs = []; tot_frames = 0
for s in shots:
    f = f"segments/{s['i']:02d}-{s['name']}.mp4"; p = R + '/' + f
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames,width,height,r_frame_rate,codec_name,pix_fmt:format=duration', '-of', 'json', p], capture_output=True, text=True).stdout)
    st = pr['streams'][0]; nb = int(st['nb_read_frames']); tot_frames += nb; assert nb == s['frames'], (f, nb, s['frames'])
    assert (st['width'], st['height'], st['r_frame_rate'], st['codec_name'], st['pix_fmt']) == (1080, 1920, '30/1', 'h264', 'yuv420p')
    has_audio = bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip())
    segs.append(dict(index=s['i'], file=f, name=s['name'], start=s['start'], end=s['end'], frames=nb, duration=round(nb / FPS, 4), narration_lines=s['lines'], line_start_s={str(k): round(L[k]['t0'], 2) for k in s['lines']}, audio=has_audio, bytes=os.path.getsize(p), sha256=hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]))
total = round(tot_frames / FPS, 4); assert tot_frames == 1800 and abs(sum(x['duration'] for x in segs) - 60.0) < 1e-6 and not any(x['audio'] for x in segs)
man = dict(reel='ramayana-vs-dangal', width=1080, height=1920, fps=FPS, codec='h264 yuv420p crf18 faststart', audio='none (video-only segments)', total_frames=tot_frames, total_duration_s=total,
           narration=dict(file='voice/narration_master.wav', duration_s=60.0, note='mux locally; segment boundaries are on the 30 fps grid and start 0.20 s before each narration line (shots 1/2 split at 3.00 s inside line 1)'),
           cover='cover.jpg', segments=segs, concat_order=[x['file'] for x in segs],
           credits=['Posters/backdrops: TMDB (themoviedb.org) official key art of Ramayana (Part 1) and Dangal, used as commentary, credited in the caption', 'Map image: NASA Blue Marble (acknowledge NASA; no endorsement implied)', 'China flag and outline: drawn in code (schematic)'])
json.dump(man, open(R + '/manifest.json', 'w'), ensure_ascii=False, indent=1); print('segments', len(segs), 'frames', tot_frames, 'duration', total, 's  audio streams: none')
for x in segs: print(x['index'], x['name'], x['frames'], x['duration'], x['bytes'] // 1024, 'KB')
