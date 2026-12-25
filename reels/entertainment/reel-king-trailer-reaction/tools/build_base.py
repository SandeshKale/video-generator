#!/usr/bin/env python3
"""Base picture track: graded + upscaled Grok clips on CLIP shots, black on MG shots (the page paints its own ground).
Exactly 1800 frames, 1080x1920, 30 fps."""
import subprocess, json, os
R='reels/entertainment/reel-king-trailer-reaction/'
S=json.load(open(R+'build/S.json'))['S']; NS=len(S)-1
# shot number -> (clip file, in-point seconds)
CL={1:('01-nf',0.0),2:('02',2.0),3:('02',0.0),4:('05',2.4),5:('07-nf',0.0),6:('09a-nf',0.0),7:('09a-nf',0.0),8:('05',0.0),9:('15-nf',0.0),10:('14-nf',0.0),11:('17-nf',0.0),12:('09b-nf',3.0),13:('09b-nf',0.0),14:('12-nf',0.0),15:('15-nf',0.0)}
# shots 7 and 15 are mirrored so they do not repeat shots 6 and 9 exactly
FLIP={7,15}
os.makedirs(R+'build/seg',exist_ok=True)
# bottom crop removes the generator watermark from the 416x736 takes
GRADE="scale=-2:2040:flags=lanczos,crop=1080:1920:(iw-1080)/2:0,unsharp=5:5:0.45:3:3:0.0,eq=contrast=1.04:saturation=0.96:gamma=0.98,fps=30"
FR=lambda t:round(t*30)
segs=[]
for i in range(NS):
    n=i+1; a=FR(S[i]); b=FR(S[i+1]); N=b-a
    if N<=0: print(n,'skipped (zero length)'); continue
    out=R+f'build/seg/s{n:02d}.mp4'; segs.append(out)
    if n in CL:
        f,ss=CL[n]; vf=GRADE
        if n in FLIP: vf='hflip,'+vf
        cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',R+f'clips/src/king-shot{f}.mp4','-an','-vf',vf,'-frames:v',str(N),'-r','30','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out]
    else:
        cmd=['ffmpeg','-v','error','-y','-f','lavfi','-i','color=c=0x0d0a0b:s=1080x1920:r=30','-frames:v',str(N),'-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out]
    subprocess.run(cmd,check=True)
    r=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    print(n,N,r)
open(R+'build/seg/list.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'build/seg/list.txt','-c','copy',R+'build/base.mp4'],check=True)
print(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames,width,height,r_frame_rate','-of','csv=p=0',R+'build/base.mp4'],capture_output=True,text=True).stdout)
