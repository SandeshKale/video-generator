"""Cut the presenter out of each talking clip and place them on one backdrop, so takes with different
(or junk) backgrounds look like one shoot. Audio is copied; pixels of the person are not altered.
usage: /root/vv/bin/python matte.py <project dir>   reads inputs/grok/*.mp4, writes inputs/grok_matted/*.mp4 (cached)"""
import glob, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove

import torch
from scipy.ndimage import binary_dilation, binary_erosion, label, median_filter, uniform_filter
from pymatting import estimate_foreground_ml
from transformers import VitMatteForImageMatting, VitMatteImageProcessor
VM = 'hustvl/vitmatte-small-composition-1k'              # Apache-2.0, trimap matting that resolves hair strands

GREEN = np.array([0, 177, 64], np.float32)              # chroma green asked for in the Grok prompts and start frame

def chroma(f):
    """green-screen key: (alpha 0..1, despilled rgb)"""
    f = f.astype(np.float32); excess = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    alpha = np.clip(1 - (excess - 18) / 62, 0, 1)
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 6)      # pull green spill out of hair and collar edges
    return alpha, f

def is_green(f):
    patch = np.concatenate([f[700:900, :60].reshape(-1, 3), f[700:900, -60:].reshape(-1, 3)]).astype(np.int16)
    return np.median(patch[:, 1] - np.maximum(patch[:, 0], patch[:, 2])) > 50

def strand_alpha(im, fb):
    """alpha at the photo's own resolution: coarse person mask, then ViTMatte over the head so single hairs survive"""
    coarse = np.asarray(remove(im, session=new_session('u2net_human_seg'), only_mask=True), np.float32) / 255
    a = np.clip((coarse - .2) / .65, 0, 1)
    px = np.asarray(im, np.float32); W, H = im.size
    ys, xs = np.where(a > .5); top = int(ys.min())
    box = np.s_[max(0, top - 80):min(H, int(fb[3] * H)), max(0, int(fb[0] * W) - 170):min(W, int(fb[2] * W) + 170)]
    m = a[box]; h, w = m.shape; h8, w8 = h // 32 * 32, w // 32 * 32; box = np.s_[box[0].start:box[0].start + h8, box[1].start:box[1].start + w8]; m = a[box]
    fg = binary_erosion(m > .9, iterations=18, border_value=1); unk = binary_dilation(m > .05, iterations=46) & ~fg
    tri = np.where(fg, 255, np.where(unk, 128, 0)).astype(np.uint8)
    net = VitMatteForImageMatting.from_pretrained(VM).eval(); proc = VitMatteImageProcessor.from_pretrained(VM)
    with torch.inference_mode():
        al = net(**proc(images=Image.fromarray(px[box].astype(np.uint8)), trimaps=Image.fromarray(tri), return_tensors='pt')).alphas[0, 0].numpy()[:h8, :w8]
    al = np.where(tri == 255, 1, np.where(tri == 0, 0, al))
    back = np.median(px[box][m < .02], axis=0)
    if back.mean() < 40:                                  # dark studio backdrop: a lit hair shows as brightness above it
        lift = px[box].mean(axis=2) - back.mean()
        upper = np.arange(h8)[:, None] + box[0].start < top + 260
        al = np.where((tri == 128) & upper, np.maximum(al, np.clip((lift - 7) / 48, 0, 1)), al)
        # gaps between tufts: smooth, backdrop-toned areas connected to the outside are backdrop, textured hair is not
        luma = px[box].mean(axis=2); out_ = (m < .02).astype(np.float32)
        local = uniform_filter(luma * out_, 181) / np.maximum(uniform_filter(out_, 181), 1e-4)
        mean = uniform_filter(luma, 7); std = np.sqrt(np.maximum(0, uniform_filter(luma * luma, 7) - mean * mean))
        smooth = (std < 4.8) & (mean - local < 9) & (luma - local < 5) & upper
        lab, _ = label(smooth | (out_ > 0))
        gap = smooth & np.isin(lab, np.unique(lab[out_ > 0]))
        al = al * (1 - uniform_filter(binary_dilation(gap, iterations=3).astype(np.float32), 5) * (np.clip((lift - 6) / 20, 0, 1) < .5))
    k = np.clip(np.minimum(np.arange(h8)[::-1][:, None], np.minimum(np.arange(w8)[None, :], np.arange(w8)[::-1][None, :])) / 32.0, 0, 1)
    a[box] = al * k + m * (1 - k)
    return a

def green_frame(photo, face_box, out):
    """the creator's own photo pixels, cut out and set on chroma green at 9:16 with the eyes at 58 %"""
    im = Image.open(photo).convert('RGB'); fb = face_box
    a = strand_alpha(im, fb)
    px = np.asarray(im, np.float64) / 255
    fgc = estimate_foreground_ml(px, a.astype(np.float64))                      # edge pixels without the old backdrop
    keep = np.clip((a - .97) / .03, 0, 1)[..., None]                            # solid pixels stay exactly as photographed
    im = Image.fromarray((np.clip(px * keep + fgc * (1 - keep), 0, 1) * 255 + .5).astype(np.uint8))
    a = Image.fromarray((a * 255 + .5).astype(np.uint8))
    k = 420 / ((fb[2] - fb[0]) * im.width); size = (round(im.width * k), round(im.height * k))
    eye = (fb[1] + (fb[3] - fb[1]) * .42) * size[1]; cx = (fb[0] + fb[2]) / 2 * size[0]
    cv = Image.new('RGB', (1080, 1920), tuple(int(v) for v in GREEN))
    cv.paste(im.resize(size, Image.LANCZOS), (round(540 - cx), round(.58 * 1920 - eye)), a.resize(size, Image.LANCZOS)); cv.save(out)

if sys.argv[1] == '--green-frame':                       # matte.py --green-frame photo x0,y0,x1,y1 out.png
    green_frame(sys.argv[2], [float(v) for v in sys.argv[3].split(',')], sys.argv[4]); sys.exit()

P = sys.argv[1]; W, H, TOP = 1080, 1920, 640            # nothing above TOP belongs to the presenter
ONLY = sys.argv[2:]                                      # optional clip names, so two processes can share the work
VERSION = 'vitmatte3'
FIX = json.load(open(P + '/inputs/grok/fix.json')) if os.path.exists(P + '/inputs/grok/fix.json') else {}
os.makedirs(P + '/inputs/grok_matted', exist_ok=True)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
glow = np.exp(-(((x - W / 2) / 560) ** 2 + ((y - 1120) / 520) ** 2))[..., None]
base = np.array([4, 30, 35], np.float32) + glow * np.array([14, 70, 72], np.float32)
base += np.random.default_rng(3).normal(0, 1.1, base.shape[:2])[..., None]      # dither against banding
BG = np.clip(base, 0, 255)

torch.set_num_threads(int(os.environ.get('MATTE_THREADS', '4')))
proc = VitMatteImageProcessor.from_pretrained(VM); net = VitMatteForImageMatting.from_pretrained(VM).eval()
sess = new_session('u2net_human_seg')

def hair(c, a):
    """re-solve the alpha around the head from a trimap built on the coarse mask; returns the refined alpha"""
    ys, xs = np.where(a > .5)
    if not len(ys): return a
    y0 = int(max(0, ys.min() - 48)) // 8 * 8; x0 = int(np.clip(xs[ys < ys.min() + 220].mean() - 288, 0, W - 576)) // 8 * 8
    box = np.s_[y0:y0 + 480, x0:x0 + 576]; m = a[box]
    fg = binary_erosion(m > .9, iterations=16, border_value=1); unk = binary_dilation(m > .05, iterations=22) & ~fg
    tri = np.where(fg, 255, np.where(unk, 128, 0)).astype(np.uint8)
    with torch.inference_mode():
        al = net(**proc(images=Image.fromarray(c[box]), trimaps=Image.fromarray(tri), return_tensors='pt')).alphas[0, 0].numpy()[:480, :576]
    al = np.where(tri == 255, 1, np.where(tri == 0, 0, al))
    # notches between hair tufts get filled in: above the hairline, near the edge, drop what is coloured like the local backdrop
    w = (m < .02).astype(np.float32)
    if w.sum() > 500:
        px = c[box].astype(np.float32)
        local = uniform_filter(px * w[..., None], (121, 121, 1)) / np.maximum(uniform_filter(w, 121)[..., None], 1e-4)
        dist = np.linalg.norm(px - local, axis=2); top = int(ys.min()) - y0
        zone = ~binary_erosion(m > .9, iterations=56, border_value=1)
        zone[max(0, top + 230):] = False
        bright = np.clip((local.mean(axis=2) - 110) / 40, 0, 1)      # pale backdrops only: on a dark one, hair matches it by colour
        cut = bright * (1 - median_filter(np.clip((dist - 26) / 34, 0, 1), 3))      # median: no pin-holes in grey strands
        al = np.where(zone, al * (1 - cut), al)
    edge = np.minimum(np.minimum(np.arange(480)[::-1][:, None], np.arange(576)[None, :]), np.arange(576)[::-1][None, :])
    k = np.clip(edge / 32.0, 0, 1)                       # blend into the coarse mask at the crop's sides and bottom
    out = a.copy(); out[box] = al * k + m * (1 - k)
    return out

def speech_end(src):
    """frames after the clip's last word are never shown, so they keep the quick mask"""
    try:
        clips = sorted(glob.glob(P + '/inputs/grok/grok_avatar_*.mp4')); wf = P + '/audio/clip_words.json'
        if os.path.getmtime(wf) < os.path.getmtime(src): return 1e9          # transcript of an older take
        w = json.load(open(wf))
        return w[clips.index(src)][-1][2] + 1.2
    except (OSError, ValueError, IndexError): return 1e9

for src in sorted(glob.glob(P + '/inputs/grok/grok_avatar_*.mp4')):
    out = P + '/inputs/grok_matted/' + os.path.basename(src); mark = out + '.' + VERSION
    if ONLY and os.path.basename(src) not in ONLY: continue
    if os.path.exists(out) and os.path.exists(mark) and os.path.getmtime(out) > os.path.getmtime(src): continue
    fps = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src], text=True).strip()
    num, den = map(float, fps.split('/')); last_shown = speech_end(src) * num / den
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', fps, '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a?',
                           '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out + '.part.mp4'], stdin=subprocess.PIPE)
    frames, masks = [], []; green = None
    ramp = None; side = FIX.get(os.path.basename(src), {}).get('side_fade')
    if side:                                             # [x_gone, x_full]: this take's shoulders fade into a pale backdrop
        dx = np.minimum(x, W - 1 - x); low = np.clip((y - 1420) / 140, 0, 1)
        ramp = (1 - low * (1 - np.clip((dx - side[0]) / (side[1] - side[0]), 0, 1)))[..., None]
    def flush(i):                                        # median of neighbouring coarse masks stops edge flicker
        c = frames[i][TOP:]; a = np.median(np.stack(masks[max(0, i - 1):i + 2]), axis=0) / 255.0
        if green:                                        # green screen: key the colour, the model only fences off stray objects
            key, rgb = chroma(c); fence = Image.fromarray(np.where(a > .1, 255, 0).astype(np.uint8)).filter(ImageFilter.MaxFilter(31))
            a = np.minimum(key, np.asarray(fence, np.float32) / 255); fgc = rgb / 255
        else:
            coarse = np.clip((a - .12) / .76, 0, 1)
            a = hair(c, coarse) if i <= last_shown else coarse
            fgc = estimate_foreground_ml(c / 255.0, a.astype(np.float64)) if i <= last_shown else c / 255.0   # removes the old backdrop from strand colours
        a = a[..., None]; comp = BG.copy(); comp[TOP:] = fgc * 255 * a + BG[TOP:] * (1 - a)
        fade = np.clip((np.arange(H - TOP) / 40.0), 0, 1)[:, None, None]
        comp[TOP:] = comp[TOP:] * fade + BG[TOP:] * (1 - fade)
        if ramp is not None: comp = comp * ramp + BG * (1 - ramp)
        wr.stdin.write(np.clip(comp, 0, 255).astype(np.uint8).tobytes())
    while True:
        raw = rd.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        f = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        if green is None: green = bool(is_green(f))
        frames.append(f); masks.append(np.asarray(remove(Image.fromarray(f[TOP:]), session=sess, only_mask=True), np.uint8))
        if len(frames) > 1: flush(len(frames) - 2)
        if len(frames) > 2: frames[-3] = None
    n = len(frames); flush(n - 1); wr.stdin.close(); wr.wait(); rd.wait()
    if wr.returncode: sys.exit('encode failed: ' + out)
    os.replace(out + '.part.mp4', out); open(mark, 'w').close(); print(os.path.basename(out), n, 'frames', flush=True)
