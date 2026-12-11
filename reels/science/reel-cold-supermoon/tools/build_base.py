#!/usr/bin/env python3
"""Base picture track: graded + upscaled Grok clips on CLIP shots, black on MG shots (the page paints its own ground).
Exactly 1800 frames, 1080x1920, 30 fps."""
import subprocess, json, os
R='reels/science/reel-cold-supermoon/'
S=json.load(open(R+'build/S.json'))['S']; NS=len(S)-1
# shot number -> (clip file, in-point seconds)
CL={1:('01',0.0),2:('02',1.0),3:('03',1.0),5:('05',0.8),7:('07',1.0),9:('MOON',0.0),11:('12',1.0),13:('14',1.0),15:('17',1.0),17:('15',1.0),19:('20',1.0),20:('22',0.0)}
os.makedirs(R+'build/seg',exist_ok=True)
GRADE="scale=1080:1922:flags=lanczos,crop=1080:1920,unsharp=5:5:0.45:3:3:0.0,eq=contrast=1.05:saturation=0.93:gamma=0.98,fps=30"
FR=lambda t:round(t*30)
segs=[]
for i in range(NS):
    n=i+1; a=FR(S[i]); b=FR(S[i+1]); N=b-a
    if N<=0: print(n,'skipped (zero length)'); continue
    out=R+f'build/seg/s{n:02d}.mp4'; segs.append(out)
    if n in CL:
        f,ss=CL[n]; vf=GRADE if f!='MOON' else 'fps=30'
        cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',R+(f'clips/src/shot{f}.mp4' if f!='MOON' else 'clips/work/moon9.mp4'),'-an','-vf',vf,'-frames:v',str(N),'-r','30','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out]
    else:
        cmd=['ffmpeg','-v','error','-y','-f','lavfi','-i','color=c=0x0d1230:s=1080x1920:r=30','-frames:v',str(N),'-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out]
    subprocess.run(cmd,check=True)
    r=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    print(n,N,r)
open(R+'build/seg/list.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'build/seg/list.txt','-c','copy',R+'build/base.mp4'],check=True)
print(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames,width,height,r_frame_rate','-of','csv=p=0',R+'build/base.mp4'],capture_output=True,text=True).stdout)
