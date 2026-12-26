#!/usr/bin/env python3
"""Final render: supplied clips + royal overlay pages + physics petals, 1080x1920 @ 30 fps.
usage: python3 render_final.py <clips_dir> <timing.json> <outdir> [--frames a:b] [--stills t1,t2,..] [--workers 4]
Everything on top of the footage is a pure function of time; the footage itself is only resampled (single bicubic pass for the slow dolly),
mildly sharpened and colour-graded: no face/body regeneration, warping or morphing."""
import sys, os, json, math, subprocess, argparse, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
os.environ.setdefault('OMP_NUM_THREADS', '1')
HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'
W, H, FPS = 1080, 1920, 30
SCENES = [  # (scene id, clip, dolly direction, people-in-frame?)
    ('s01', 'shot01', +1, False), ('s02', 'shot02', -1, False), ('s03', 'shot05-reroll', +1, True), ('s04', 'shot03', -1, True),
    ('s05', 'shot04', +1, True), ('s06', 'shot06', -1, False),
    ('s11', 'shot11', +1, True), ('s08', 'shot07', -1, False), ('s07', 'shot08-reroll3', +1, True),   # pre-events (27th) before the wedding (28th)
    ('s09', 'shot10', +1, False), ('s10', 'shot09-reroll', -1, True)]
N = len(SCENES)
# which text pages (scene id of the asset, page numbers) each scene shows, when it differs from its own id
PAGE_SRC = {'s11': ('s08', [1]), 's08': ('s08', [2])}
# clips of which only a clean part is used, slowed to fill the scene: from 3.6 s on, shot11 grows a second, pin-like ring
CLIP_USE = {'shot11': 3.42}
# reading windows (local seconds) for each page; the last page holds to the end of the scene
PAGE_T = {'s01': [(.75, 99)], 's02': [(.45, 99)], 's03': [(.45, 2.75), (2.75, 99)], 's04': [(.45, 2.25), (2.25, 99)],
          's05': [(.45, 2.25), (2.25, 99)], 's06': [(.45, 99)], 's07': [(.45, 99)], 's08': [(.45, 99)], 's11': [(.4, 99)],
          's09': [(.45, 99)], 's10': [(.45, 99)]}
def page_windows(sid, si, L):
    # a scene's last page clears before the dissolve, so two scenes' text never overprint; the final scene holds to the end
    return [(a, b if b < 90 else (L - .28 if si < N - 1 else 99)) for a, b in PAGE_T[sid]]
ease = lambda x: 1 - (1 - np.clip(x, 0, 1)) ** 3
smooth = lambda x: (lambda c: c * c * (3 - 2 * c))(np.clip(x, 0, 1))
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32) / 255.0
yy_full, xx_full = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.30 * np.clip(((xx_full - W / 2) / (W * .62)) ** 2 + ((yy_full - H / 2) / (H * .62)) ** 2, 0, 1.4))[..., None].astype(np.float32)

class Assets:
    def __init__(s):
        s.meta = json.load(open(f'{HERE}/footage/pages.json'))
        s.page = {}
        for sid, m in s.meta.items():
            for p in m['pages']:
                s.page[(sid, p['page'])] = (load(f"{HERE}/footage/{p['files'][0]}"), load(f"{HERE}/footage/{p['files'][1]}"), p)
        s.toran = load(f'{HERE}/footage/toran.png')
        s.spr = {n: Image.open(f'{HERE}/sprites/{n}.png').convert('RGBA') for n in ['petal-marigold-a', 'petal-marigold-b', 'petal-rose', 'petal-soft', 'glow']}
        s.band = np.asarray(Image.open(f'{HERE}/sprites/shimmer-band.png').convert('RGBA').resize((170, 1920))).astype(np.float32)[..., 3] / 255.0

def over(dst, layer, x, y, alpha=1.0, mask=None):
    """straight-alpha composite of float RGBA `layer` onto float RGB `dst` at integer (x,y); clipped to the frame."""
    h, w = layer.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0 or alpha <= 0: return
    sub = layer[y0 - y:y1 - y, x0 - x:x1 - x]; a = sub[..., 3:4] * alpha
    if mask is not None: a = a * mask[y0 - y:y1 - y, x0 - x:x1 - x, None]
    dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - a) + sub[..., :3] * a
def vshift(a, dy):
    """sub-pixel vertical shift of an RGBA crop (transparent padding makes the roll safe)."""
    k = int(math.floor(dy)); f = dy - k
    r0 = np.roll(a, k, axis=0)
    return r0 if f < 1e-3 else r0 * (1 - f) + np.roll(a, k + 1, axis=0) * f

def petal_field(sid, seed, people):
    rng = np.random.RandomState(seed); P = []
    for i in range(18):                                   # far tier: small, crisp, slow
        vy = rng.uniform(62, 104); P.append(dict(near=False, x0=rng.uniform(190, 880), A=rng.uniform(16, 40), w=rng.uniform(1.1, 2.1), ph=rng.uniform(0, 6.3), vy=vy,
            drift=rng.uniform(-6, 10), tb=-rng.uniform(0, 20), size=rng.uniform(.30, .42), spr=['petal-marigold-a', 'petal-marigold-b', 'petal-rose'][rng.randint(3) if rng.rand() < .3 else rng.randint(2)],
            r0=rng.uniform(0, 360), rs=rng.uniform(-40, 40), op=rng.uniform(.65, .9)))
    for i in range(6):                                    # near tier: large, soft (out of focus), quick - kept to the side margins when people are in frame
        vy = rng.uniform(190, 270); side = rng.rand() < .5
        x0 = rng.uniform(175, 285) if side else rng.uniform(770, 890)
        if not people: x0 = rng.uniform(175, 890)
        P.append(dict(near=True, x0=x0, A=rng.uniform(10, 26), w=rng.uniform(.9, 1.6), ph=rng.uniform(0, 6.3), vy=vy, drift=0, tb=-rng.uniform(0, 12),
            size=rng.uniform(.75, 1.15), spr='petal-soft', r0=rng.uniform(0, 360), rs=rng.uniform(-60, 60), op=.5))
    for p in P: p['period'] = (1480 - 150) / p['vy'] + .6
    return P
def draw_petals(frame, P, t, A, near):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for p in P:
        if p['near'] != near: continue
        u = (t - p['tb']) % p['period']; y = 150 + p['vy'] * u
        if y > 1480: continue
        x = p['x0'] + p['A'] * math.sin(p['w'] * u + p['ph']) + p['drift'] * u
        fade = min(1, u / .5) * min(1, (1480 - y) / 90)
        spr = A.spr[p['spr']]; sw = spr.width * p['size']
        flip = .25 + .75 * abs(math.cos(p['w'] * u * .8 + p['ph']))      # tumbling: apparent width follows the turn
        im = spr.resize((max(2, int(sw * flip)), max(2, int(sw))), Image.BILINEAR)
        ang = p['r0'] + p['rs'] * u + 24 * math.sin(p['w'] * u * 1.3 + p['ph'])
        im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
        if fade * p['op'] < 1: im = Image.eval(im.split()[3], lambda v: v).point(lambda v: int(v * fade * p['op'])) and Image.merge('RGBA', (*im.split()[:3], im.split()[3].point(lambda v: int(v * fade * p['op']))))
        layer.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    a = np.asarray(layer).astype(np.float32) / 255.0
    ys, xs = np.nonzero(a[..., 3] > 0)
    if len(ys) == 0: return
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    over(frame, a[y0:y1, x0:x1], x0, y0)

def grade_base(img_rgb, w_in, h_in, t_local, L, direction):
    """one bicubic resample into 1080x1920 with a slow, steady dolly (1.00 <-> 1.03), then mild unsharp + gentle colour grade."""
    prog = t_local / L; z = 1.0 + 0.03 * (prog if direction > 0 else 1 - prog)
    sc = (W / w_in) * z
    a = 1.0 / sc; cx_in, cy_in = w_in / 2, h_in / 2
    im = Image.fromarray(img_rgb, 'RGB').transform((W, H), Image.AFFINE, (a, 0, cx_in - a * W / 2, 0, a, cy_in - a * H / 2), resample=Image.BICUBIC)
    up = W / w_in
    im = im.filter(ImageFilter.UnsharpMask(radius=1.4 if up > 2 else 1.0, percent=70 if up > 2 else 45, threshold=2))
    im = ImageEnhance.Color(im).enhance(1.06); im = ImageEnhance.Contrast(im).enhance(1.05)
    x = np.asarray(im).astype(np.float32) / 255.0
    x = x * np.array([1.025, 1.0, .965], np.float32)          # warm lamp tint (colour only, identity untouched)
    return np.clip(x, 0, 1)

def scene_frame(si, j, A, src, cache):
    sid, clip, direction, people = SCENES[si]; tm = cache['timing']; L = tm['scene_len'][si]; t = j / FPS
    h_in, w_in = src.shape[:2]
    f = grade_base(src, w_in, h_in, t, L, direction)
    rng = np.random.RandomState(1000 * si + j)
    f = f * VIG
    # warm halo behind the text block while a page is up
    src_id, page_nos = PAGE_SRC.get(sid, (sid, None))
    meta = A.meta[src_id]
    if page_nos is None: page_nos = [p['page'] for p in meta['pages']]
    mpages = [meta['pages'][n - 1] for n in page_nos]
    pages = page_windows(sid, si, L); cur = None
    for k, (a0, b0) in enumerate(pages):
        if a0 <= t < min(b0, L + 1): cur = k
    if cur is not None:
        p = mpages[cur]; a0 = pages[cur][0]; g = ease((t - a0) / .9) * (.55 + .06 * math.sin(t * 2.1))
        x0, y0, x1, y1 = p['plate']; gh = A.spr['glow'].resize((int((x1 - x0) * 1.5), int((y1 - y0) * 1.9)), Image.BILINEAR)
        ga = np.asarray(gh).astype(np.float32) / 255.0; ga[..., 3] *= .38 * g
        over(f, ga, int((x0 + x1) / 2 - gh.width / 2), int((y0 + y1) / 2 - gh.height / 2))
    # toran drops in and settles as a damped pendulum
    if meta['toran'] and sid != 's11':
        tt = t - .25
        if tt > 0:
            e = ease(tt / 1.0); drop = -46 * (1 - e); th = 1.7 * math.exp(-tt / 1.7) * math.sin(2 * math.pi * tt / 2.6)
            tor = Image.fromarray((A.toran * 255).astype(np.uint8), 'RGBA').rotate(th, center=(440, 52), resample=Image.BICUBIC)
            over(f, np.asarray(tor).astype(np.float32) / 255.0, 100, int(100 + drop), alpha=smooth(tt / .6))
    draw_petals(f, cache['petals'][si], t, A, False)
    for k, (a0, b0) in enumerate(pages):
        if t < a0 - .01 or t > min(b0, 1e9) + .01: continue
        plate, text, p = A.page[(src_id, page_nos[k])]; cx, cy, cw, ch = p['clip']
        e = ease((t - a0) / .42); out_t = (t - (b0 - .22)) / .22 if b0 < 90 else 0
        out = smooth(out_t); alpha = e * (1 - out); dy = 34 * (1 - e) - 12 * out
        if alpha <= 0: continue
        over(f, vshift(plate, dy), cx, cy, alpha)
        tx = vshift(text, dy); ext = p['text_extent']; ya, yb = ext[1] - cy + 0, ext[3] - cy
        prog = (t - a0 - .08) / .55; front = ya - 40 + prog * (yb - ya + 80)
        rows = np.arange(ch, dtype=np.float32)[:, None]
        wipe = np.clip((front - rows) / 46.0, 0, 1)[:, :, None] if True else None
        m = np.repeat(wipe, cw, axis=1)[..., 0]
        over(f, tx, cx, cy, alpha, mask=m)
        # one shimmer sweep, clipped to the letters
        ts = t - (a0 + .85)
        if 0 <= ts <= 1.0 and out < .9:
            sx = ext[0] - 170 + smooth(ts / 1.0) * (ext[2] - ext[0] + 340)
            bx0 = int(sx) - cx; reg = np.zeros((ch, cw), np.float32)
            lo, hi = max(0, bx0), min(cw, bx0 + 170)
            if hi > lo:
                reg[:, lo:hi] = A.band[:ch, lo - bx0:hi - bx0] if ch <= 1920 else 0
                ta = tx[..., 3] * reg * m
                y0c, y1c = cy, min(H, cy + ch)
                f[y0c:y1c, cx:cx + cw] = np.clip(f[y0c:y1c, cx:cx + cw] + np.array([1, .96, .82], np.float32) * (ta[:y1c - y0c, :cw, None] * .8 * alpha), 0, 1)
    draw_petals(f, cache['petals'][si], t, A, True)
    return f

def decoder(path, j0, n, w_in, h_in, use=None, scene_len=None):
    head, vf = ['-ss', f'{j0 / FPS:.4f}'], f'framerate=fps={FPS}'
    if use:                                               # clean window only, slowed to the scene length (frame blend, no motion synthesis)
        speed = min(1.0, use / scene_len); ss = j0 / FPS * speed
        head, vf = ['-ss', f'{ss:.4f}', '-t', f'{use - ss:.4f}'], f'setpts=(PTS-STARTPTS)/{speed:.5f},framerate=fps={FPS}'
    cmd = ['ffmpeg', '-v', 'error', *head, '-i', path, '-an', '-vf', vf, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE); size = w_in * h_in * 3; last = None
    def gen():
        nonlocal last
        while True:
            b = pr.stdout.read(size)
            if len(b) < size:
                while True: yield last          # clip tail: hold the last decoded frame (only if the scene outlasts the clip)
            last = np.frombuffer(b, np.uint8).reshape(h_in, w_in, 3); yield last
    return gen(), pr
def probe(path):
    o = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path]).decode().strip().split(',')
    return int(o[0]), int(o[1])

def render_range(args, f0, f1, outpath, still_times=None):
    tm = json.load(open(args.timing)); A = Assets()
    S = [round(s * FPS) for s in tm['starts']]; E = [round(e * FPS) for e in tm['ends']]; total = round(tm['total_sec'] * FPS)
    cache = {'timing': tm, 'petals': [petal_field(sc[0], 77 + i * 13, sc[3]) for i, sc in enumerate(SCENES)]}
    dims = {si: probe(f'{args.clips}/{SCENES[si][1]}.mp4') for si in range(N)}
    dec = {}
    enc = None
    if outpath:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                                '-pix_fmt', 'yuv420p', '-x264-params', 'keyint=30:min-keyint=30:scenecut=0', '-movflags', '+faststart', outpath], stdin=subprocess.PIPE)
    X = round(tm['overlap'] * FPS)
    for f in (range(f0, f1) if still_times is None else [round(t * FPS) for t in still_times]):
        act = [si for si in range(N) if S[si] <= f < E[si]]
        imgs = []
        for si in act:
            j = f - S[si]
            if si not in dec or dec[si][2] != j:
                w_in, h_in = dims[si]; g, pr = decoder(f'{args.clips}/{SCENES[si][1]}.mp4', j, E[si] - S[si] - j + 2, w_in, h_in, CLIP_USE.get(SCENES[si][1]), tm['scene_len'][si]); dec[si] = [g, pr, j]
            src = next(dec[si][0]); dec[si][2] += 1
            imgs.append(scene_frame(si, j, A, src, cache))
        if len(imgs) == 2:
            w = smooth((f - S[act[1]]) / X); img = imgs[0] * (1 - w) + imgs[1] * w
            img = np.clip(img + np.array([.05, .04, .02], np.float32) * math.sin(math.pi * w), 0, 1)     # a breath of warm light on the dissolve
        else: img = imgs[0]
        t = f / FPS
        fade = min(1, t / .9) * min(1, (total / FPS - t) / 1.2)
        img = img * smooth(fade)
        grain = np.random.RandomState(f).normal(0, .011, (H // 2, W // 2)).astype(np.float32)
        img = np.clip(img + np.repeat(np.repeat(grain, 2, 0), 2, 1)[..., None], 0, 1)
        u8 = (img * 255 + .5).astype(np.uint8)
        if enc: enc.stdin.write(u8.tobytes())
        else:
            Image.fromarray(u8).save(f'{args.stills_dir}/f{f:05d}.png')
    for k, v in dec.items():
        try: v[1].kill()
        except Exception: pass
    if enc: enc.stdin.close(); enc.wait()

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('clips'); ap.add_argument('timing'); ap.add_argument('out')
    ap.add_argument('--stills'); ap.add_argument('--workers', type=int, default=4); ap.add_argument('--range'); ap.add_argument('--seg')
    args = ap.parse_args(); os.makedirs(args.out, exist_ok=True)
    tm = json.load(open(args.timing)); total = round(tm['total_sec'] * FPS)
    if args.stills:
        args.stills_dir = args.out; render_range(args, 0, 0, None, [float(x) for x in args.stills.split(',')])
    elif args.range:
        a, b = map(int, args.range.split(':')); render_range(args, a, b, f'{args.out}/{args.seg}.mp4')
    else:
        n = args.workers; cuts = [round(total * k / n / FPS) * FPS for k in range(n)] + [total]
        procs = [subprocess.Popen([sys.executable, __file__, args.clips, args.timing, args.out, '--range', f'{cuts[k]}:{cuts[k + 1]}', '--seg', f'seg{k}']) for k in range(n)]
        for p in procs: p.wait()
        with open(f'{args.out}/list.txt', 'w') as fh:
            for k in range(n): fh.write(f"file 'seg{k}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{args.out}/list.txt', '-c', 'copy', f'{args.out}/video-noaudio.mp4'], check=True)
        print('video', total, 'frames')
