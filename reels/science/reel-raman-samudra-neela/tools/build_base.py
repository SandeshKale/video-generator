#!/usr/bin/env python3
"""Base picture track: light-table background; on footage scenes the clip (cropped to 4:5) sits in the slide window (140,300) 800x1000.
Exactly 1800 frames, 1080x1920, 30 fps."""
import subprocess, json, os
R='reels/science/reel-raman-samudra-neela/'
S=json.load(open(R+'build/S.json'))['S']; NS=len(S)-1
# scene -> (clip file, in-point s, crop y in the 480x854 source for the 4:5 window, speed)
CL=json.load(open(R+'tools/clipmap.json'))
os.makedirs(R+'build/seg',exist_ok=True)
GRADE="setpts=PTS-STARTPTS,crop=480:625:0:{cy},scale=768:1000:flags=lanczos,unsharp=5:5:0.4:3:3:0.0,eq=contrast=1.03:saturation=0.98,fps=30"
FR=lambda t:round(t*30)
segs=[]
for i in range(NS):
    n=i+1; a=FR(S[i]); b=FR(S[i+1]); N=b-a
    if N<=0: print(n,'skipped'); continue
    out=R+f'build/seg/s{n:02d}.mp4'; segs.append(out)
    if str(n) in CL:
        c=CL[str(n)]; f=c['clip']; ss=c['in']; cy=c.get('cy',127); pp=c.get('pingpong',False)
        vf=GRADE.format(cy=cy)
        if c.get('blue'): vf+=',colorchannelmixer=.84:.06:.0:0:.0:.94:.06:0:.0:.08:1.12:0,eq=saturation=1.25:contrast=1.08:brightness=-0.03'
        if c.get('tone'): vf+=",curves=all='0/0 0.55/0.5 0.8/0.7 1/0.86'"
        if c.get('sepia'): vf+=',colorchannelmixer=.50:.52:.14:0:.40:.50:.12:0:.28:.40:.10,eq=contrast=1.06:brightness=0.02'
        src=R+f'clips/src/raman-shot{f}.mp4'
        if pp:  # play forward then backward (water/sky only) to cover a long scene without a freeze
            tmp=R+f'build/seg/pp{n:02d}.mp4'
            subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(c['len']),'-i',src,'-an','-filter_complex',f"[0:v]{vf},split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0[o]",'-map','[o]','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',tmp],check=True)
            src=tmp; ss=0
        ZP=f",zoompan=z='min(1+0.00055*on,1.14)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=768x1000:fps=30"
        if c.get('full'):  # full-bleed hook: the clip fills the top 1290 px of the canvas and pushes in
            vf2=f"setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,crop=1080:1290:0:{c.get('cy',60)},unsharp=5:5:0.4:3:3:0.0,eq=contrast=1.03:saturation=0.98,fps=30"
            if c.get('blue'): vf2+=',colorchannelmixer=.84:.06:.0:0:.0:.94:.06:0:.0:.08:1.12:0,eq=saturation=1.25:contrast=1.08:brightness=-0.03'
            vf2+=",zoompan=z='min(1+0.0011*on,1.1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1290:fps=30"
            fc=f"[1:v]{vf2}[v];[0:v][v]overlay=0:0:shortest=1,format=yuv420p"
        else:
            fc=f"[1:v]{vf if not pp else 'setpts=PTS-STARTPTS'}{ZP}[v];[0:v][v]overlay=150:314:shortest=1,format=yuv420p"
        cmd=['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',R+'build/table.png','-ss',str(ss),'-i',src,'-an','-filter_complex',fc,'-frames:v',str(N),'-r','30','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out]
    else:
        cmd=['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',R+'build/table.png','-frames:v',str(N),'-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out]
    subprocess.run(cmd,check=True)
    r=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    print(n,N,r)
open(R+'build/seg/list.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'build/seg/list.txt','-c','copy',R+'build/base.mp4'],check=True)
print(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames,width,height,r_frame_rate','-of','csv=p=0',R+'build/base.mp4'],capture_output=True,text=True).stdout)
