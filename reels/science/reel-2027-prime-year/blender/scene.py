"""2027 prime-year film: one Blender (Cycles, CPU) world, every moving thing is a pure function of t.

Run:  python scene.py <first_frame> <last_frame> [samples] [outdir]
Writes beauty PNGs (540x960) and labels-<first>.json (screen anchors of 3D points, for the page's crisp DOM labels).
2027 cubes are ONE mesh whose vertices are recomputed per frame (layout = f(t)); no keyframes, no simulation.
"""
import bpy, bmesh, math, json, sys, os
import numpy as np
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FPS = 30; DUR = 60.0; N = 2027; P = .2; CS = .17
W, H = 540, 960
F0 = int(sys.argv[1]) if len(sys.argv) > 1 else 0
F1 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
SAMP = int(sys.argv[3]) if len(sys.argv) > 3 else 8
OUT = sys.argv[4] if len(sys.argv) > 4 else '/tmp/p27r'
os.makedirs(OUT, exist_ok=True)

# ---------- timing (voice timeline; falls back to an estimate so the scene can be previewed)
def load_tl():
    p = os.path.join(ROOT, 'audio', 'timeline.json')
    if os.path.exists(p):
        return {s['group']: s for s in json.load(open(p))['sentences']}
    est = {}; t = 0.0
    for g, n in [('g1', 13), ('g2', 19), ('g3', 14), ('g4a', 14), ('g4b', 7), ('g5', 10), ('g6', 8), ('g7', 14), ('g8', 11), ('g9', 23), ('g10', 17), ('g11', 15), ('g12', 8)]:
        d = n / 3.3; est[g] = {'group': g, 'start': t, 'end': t + d, 'words': [[str(i), t + d * i / n, t + d * (i + 1) / n] for i in range(n)]}; t += d + .35
    return est
TL = load_tl()
def gs(g): return TL[g]['start']
def ge(g): return TL[g]['end']
def wt(g, k, end=False):
    w = TL[g]['words']; k = max(0, min(len(w) - 1, k)); return w[k][2] if end else w[k][1]

# ---------- stages: (layout descriptor, t_start). A stage ends when the next begins.
STAGES = [(('sq',), 0.0)]
# the 4 hand-trials sit on the spoken words of g4 ("2 rows" ... "3" ... "5" ... "7"); indices are checked against the take by tools/make_cues.py
CUE = json.load(open(os.path.join(ROOT, 'audio', 'cues.json'))) if os.path.exists(os.path.join(ROOT, 'audio', 'cues.json')) else None
def cue(name, default): return CUE[name] if CUE and name in CUE else default
t2, t3, t5, t7 = cue('n2', gs('g4a')), cue('n3', gs('g4a') + 2.0), cue('n5', gs('g4b')), cue('n7', gs('g4b') + 1.6)
STAGES += [(('strip', 2), t2), (('strip', 3), t3), (('strip', 5), t5), (('strip', 7), t7)]
SW = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
a, b = gs('g5'), gs('g6') + .3
SWT = cue('sw', [a + (b - a) * i / len(SW) for i in range(len(SW))])
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]; TREM = [N % p for p in PR]
TDX, TPITCH, TCUBE = .76, .25, .39
def tx(j): return (j - 6.5) * TDX
STAGES += [(('towers',), SWT[0] - .15), (('sq',), cue('sq2', gs('g7') + .6)), (('line',), cue('line', gs('g8') + .8)),
           (('yrs',), cue('yrs', gs('g9') - .2)), (('sq',), cue('sq3', gs('g11') + 1.2))]
STAGES.insert([d for d, _ in STAGES].index(('line',)), (('sq46',), cue('sq46', gs('g7') + 3.0)))
def trise(j): return SWT[0] - .1 + j * .05 if j < 4 else SWT[j - 4] + .05
TRN = {('strip', 2): 1.0, ('strip', 3): .75, ('strip', 5): .45, ('strip', 7): .45, ('towers',): .5}
def trans_len(i):
    d = STAGES[i][0]
    if d == ('yrs',): return .6
    if d == ('cal',): return 1.0
    return TRN.get(d, .8)

def sm(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def sm2(x): x = min(1.0, max(0.0, x)); return x * x * x * (x * (6 * x - 15) + 10)
IDX = np.arange(N)
RANK = ((IDX * 2654435761) % 4294967296) / 4294967296.0
TEAL = np.array([.055, .43, .42]); MINT = np.array([.42, .78, .68]); VERM = np.array([.90, .30, .14]); BRASS = np.array([.80, .56, .13]); INK = np.array([.10, .15, .20]); GREY = np.array([.55, .53, .48])

def strip_geom(n):
    k, r = N // n, N % n
    ps = min(P, 62.0 / max(k, 1)); return k, r, ps
LANE = .17; ROWG = .07
def grid_geom(n):
    q = N // n; cols = n * max(1, 46 // n); rows = -(-(n * q) // cols)
    w = cols * P + (cols // n - 1) * LANE; h = rows * P + (rows - 1) * ROWG
    return cols, rows, min(1.15, 9.0 / w), min(1.15, 9.0 / h)

CB = [(-3.0, 1.5), (0.0, 1.5), (3.0, 1.5), (-1.5, -1.5), (1.5, -1.5)]
def isp(k): return k > 1 and all(k % d for d in range(2, int(k ** .5) + 1))
def layout(desc):
    """-> centers (N,3), colors (N,3), size (N,)"""
    c = np.zeros((N, 3)); col = np.tile(TEAL, (N, 1)); sz = np.full(N, CS)
    if desc[0] == 'sq':
        i = IDX[:2025]; c[i, 0] = (i % 45 - 22) * P; c[i, 1] = (22 - i // 45) * P; c[i, 2] = CS / 2
        sz[2025:] = CS * 1.9; c[2025] = (-.23, -5.35, CS * .95); c[2026] = (.23, -5.35, CS * .95); col[2025:] = VERM
    elif desc[0] == 'strip':      # groups of n: n cubes side by side, a clear lane between groups, alternate tints; the r left-over cubes are drawn large in a tray in front
        n = desc[1]; q = N // n; nl = N - n * q; i = IDX; full = i < n * q
        cols, rows, sx, sy = grid_geom(n)
        ic = i % cols; ir = i // cols
        x = ic * P + (ic // n) * LANE; x -= (cols * P + (cols // n - 1) * LANE - P) / 2
        y = ir * (P + ROWG); y = ((rows - 1) * (P + ROWG)) / 2 - y
        c[:, 0] = x * sx; c[:, 1] = y * sy; sz[:] = CS * min(sx, sy) * 1.02; c[:, 2] = sz / 2
        col = np.where((((ic // n) + ir) % 2 == 0)[:, None], TEAL, MINT)
        lo = ~full; j = i[lo] - n * q; per = 15
        rw = j // per; inrow = np.minimum(per, nl - rw * per)
        c[lo, 0] = (j % per - (inrow - 1) / 2.0) * .46; c[lo, 1] = -5.3 - rw * .46; col[lo] = VERM; sz[lo] = CS * 1.9; c[lo, 2] = sz[lo] / 2
    elif desc[0] == 'towers':
        c[:, 0] = (IDX % 45 - 22) * P; c[:, 1] = (IDX // 45 - 22) * P + 8; c[:, 2] = -1.0; col[:] = GREY
        a_ = 0
        for j, r in enumerate(TREM):
            k = np.arange(r); ix = a_ + k; c[ix, 0] = tx(j); c[ix, 1] = 0; c[ix, 2] = TPITCH * (k + .5); col[ix] = VERM; sz[ix] = TCUBE * .6; a_ += r
    elif desc[0] == 'sq46':   # 2027 cubes packed 46 to a row: 44 full rows and 3 more, 89 places stay empty
        c[:, 0] = (IDX % 46 - 22) * P; c[:, 1] = (22 - IDX // 46) * P; c[:, 2] = CS / 2; col[:] = TEAL
    elif desc[0] == 'line':
        ps = P; c[:, 0] = IDX * ps - 4.0; c[:, 1] = 0; c[:, 2] = CS / 2; col[:] = BRASS
    elif desc[0] == 'cal':   # 5 blocks of 73: 7 rows of ten and a row of three
        i = IDX[:365]; bk = i // 73; m = i % 73; bxy = np.array(CB)
        c[i, 0] = bxy[bk, 0] + (m % 10 - 4.5) * .26; c[i, 1] = bxy[bk, 1] + (3.5 - m // 10) * .29; sz[:365] = .19; c[i, 2] = .095
        c[365:, 0] = ((IDX[365:] - 365) % 45 - 22) * P; c[365:, 1] = ((IDX[365:] - 365) // 45 - 22) * P - 6; c[365:, 2] = -1.0
        col[:365] = TEAL; col[:365][(bk % 2) == 1] = np.array([.13, .56, .50]); col[365:] = GREY
    elif desc[0] == 'yrs':   # parked below the paper, except one tick per year 2017..2039 in front of the pillars (same scale)
        c[:, 0] = (IDX % 45 - 22) * P; c[:, 1] = (IDX // 45 - 22) * P + 8; c[:, 2] = -1.0; col[:] = GREY
        k = IDX[:23]; c[k, 0] = -3.3 + .3 * k; c[k, 1] = -.75; c[k, 2] = .09; sz[:23] = .18
        col[:23] = np.where(np.array([isp(2017 + int(i)) for i in k])[:, None], BRASS, GREY)
    return c, col, sz

def grow(t, c, sz):
    if stage_desc(t) != ('towers',): return c, sz
    c = c.copy(); sz = sz.copy(); a_ = 0
    for j, r in enumerate(TREM):
        u = min(1.0, max(0.0, (t - trise(j)) / .45))
        k = np.arange(r); v = np.clip(u * (r + 2) - k, 0, 1); v = v * v * (3 - 2 * v); ix = a_ + k
        sz[ix] = sz[ix] * v; c[ix, 2] = c[ix, 2] * v; a_ += r
    return c, sz
def state(t):
    c, col, sz = state0(t); c, sz = grow(t, c, sz); return wave(t, c), col, sz
def state0(t):
    """cube centres/colours/sizes at time t."""
    i = 0
    for k, (d, ts) in enumerate(STAGES):
        if t >= ts: i = k
    d, ts = STAGES[i]
    tl = trans_len(i)
    cur = layout(d)
    u = (t - ts) / tl
    if i == 0 or u >= 1.0: return cur
    prev = layout(STAGES[i - 1][0])
    ui = np.clip(u * 1.6 - RANK * .6, 0, 1); ui = ui * ui * (3 - 2 * ui)
    c = (prev[0] + (cur[0] - prev[0]) * ui[:, None]).copy()
    c[:, 2] += np.sin(np.pi * ui) * (.5 + 1.2 * RANK) * (1.0 if STAGES[i][0][0] != 'strip' or STAGES[i][0][1] in (2, 3, 5, 7) else .25)
    col = prev[1] + (cur[1] - prev[1]) * ui[:, None]
    sz = prev[2] + (cur[2] - prev[2]) * ui
    ov = np.all(np.isclose(prev[1], VERM), axis=1) | np.all(np.isclose(cur[1], VERM), axis=1)
    hi = ui > .5
    c[ov] = np.where(hi[ov, None], cur[0][ov], prev[0][ov]); col[ov] = np.where(hi[ov, None], cur[1][ov], prev[1][ov])
    sz[ov] = np.where(hi[ov], cur[2][ov], prev[2][ov]) * np.abs(2 * ui[ov] - 1)
    return c, col, sz

def wave(t, c):
    """a lifting wave sweeps the reading order (= 'dealing' into groups of n) at the start of the hand-picked row trials"""
    i = 0
    for k, (d, ts) in enumerate(STAGES):
        if t >= ts: i = k
    d, ts = STAGES[i]
    if d[0] == 'strip' and d[1] in (2, 3, 5, 7):
        n = d[1]; lo = IDX >= n * (N // n); f = (t - ts - .1) * 1.6; x = (f - IDX / float(N)) / .16
        c = c.copy(); c[:, 2] += np.where(lo, 0.0, .30 * np.sin(np.pi * np.clip(x, 0, 1)) ** 2)
    return c

# ---------- year pillars (number line 2017..2039), one more mesh
YEARS = [2017, 2027, 2029, 2039]; YX = [-3.3, -.3, .3, 3.3]
def yrs_state(t):
    ty = [s for d, s in STAGES if d == ('yrs',)][0]; tc = [s for d, s in STAGES if d == ('sq',)][-1]
    cen = np.zeros((len(YEARS) + 1, 3)); sc = np.zeros((len(YEARS) + 1, 3))
    for j, y in enumerate(YEARS):
        x = YX[j]
        pr = isp(y); d = ty + .1 + j * .28
        g = sm((t - d) / .5) * (1 - sm((t - (tc - .3)) / .6))
        h = (7.0 if pr else .6) * g
        cen[j] = (x, 0, h / 2 - .02); sc[j] = (.40, .40, max(h, .001))
    # vermilion probe: hops year by year (every .28 s from 2017), the 'testing every year' marker; hidden before/after the scene
    k = (t - (ty + 1.6)) / .9; vis = 0.0   # the hopping probe cube read as a floating object, so it is off
    kk = min(max(k, 0.0), len(YEARS) - 1.0); j0 = int(kk); fr = kk - j0; j1 = min(j0 + 1, len(YEARS) - 1)
    top = lambda j: (7.0 if isp(YEARS[j]) else .6) * (1.0)
    x = YX[j0] + (YX[j1] - YX[j0]) * fr
    z = (top(j0) + (top(j1) - top(j0)) * fr) + .45 + 1.1 * 4 * fr * (1 - fr) + .0
    cen[-1] = (x, 0, z); sc[-1] = (.34 * vis, .34 * vis, .34 * vis + 1e-4)
    return cen, sc

# ---------- camera
def look(pos, tgt, roll=0.0):
    d = Vector(tgt) - Vector(pos); q = d.to_track_quat('-Z', 'Y'); return q
def _e(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def _field_w(t):
    """framing of the square/group field: 0 at frame 0 (low hero view of the two left-over cubes), 1 from 3 s on; 0 for the line, year and calendar shots"""
    i = 0
    for k, (d, ts) in enumerate(STAGES):
        if t >= ts: i = k
    if i == 0: return _e((t - .8) / 2.2)
    F = lambda k: 1.0 if STAGES[k][0][0] in ('sq', 'strip', 'sq46') else 0.0
    return F(i - 1) + (F(i) - F(i - 1)) * _e((t - STAGES[i][1]) / (1.5 if STAGES[i][0][0] == 'line' else .9))
def SCALE_L(t): return 1.0 - .36 * _field_w(t)

def _yrs_w(t):
    e = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1.0, max(0.0, x)))
    ty = [ts for d, ts in STAGES if d == ('yrs',)][0]; tc = [ts for d, ts in STAGES if d == ('sq',)][-1]
    tw = [ts for d, ts in STAGES if d == ('towers',)][0]; tq = [ts for d, ts in STAGES if d == ('sq',) and ts > tw][0]
    return e((t - ty) / .5) - e((t - tc) / .5) + e((t - tw) / .5) - e((t - tq) / .5)
def SHIFT_Y(t): return -.15 * _field_w(t) - .085 * _yrs_w(t)

def cam_pose(t):
    """authored shots; returns (pos, target, lens)."""
    i = 0
    for k, (d, ts) in enumerate(STAGES):
        if t >= ts: i = k
    d, ts = STAGES[i]; te = STAGES[i + 1][1] if i + 1 < len(STAGES) else DUR; w = te - ts
    OP, OT, OL = (0.0, -10.8, 14.0), (0.0, -.8, 0.0), 33       # overview of the field with the left-over tray in front
    def orbit(az, dist_y, z, tgt=OT):     # camera on a circle round the target: the square stays rigid, the view moves
        a_ = math.radians(az); r = dist_y
        return (tgt[0] + r * math.sin(a_), tgt[1] - r * math.cos(a_), z), tgt
    if d[0] == 'sq46':   # start on the whole field, then fly down to the empty places along the near edge
        u = sm2((t - ts - .5) / max(1.2, w - 1.0)); v = min(1.0, max(0.0, (t - ts) / max(1.0, w)))
        p0, t0 = (-3.0, -10.5, 13.0), OT; p1, t1 = (2.6, -10.2, 5.6), (.5, -3.6, 0.0)
        L = lambda p, q: tuple(x + (y - x) * u for x, y in zip(p, q))
        pos, tg = L(p0, p1), L(t0, t1); return (pos[0] + .9 * v, pos[1], pos[2]), tg, 33 + 11 * u
    if d[0] == 'sq':
        if i == 0:
            # key shots (t, position, target, lens): low on the two left-overs -> overview -> push in on the two -> back out -> a long orbit
            K = [(0.0, (-2.6, -9.6, 2.3), (0.0, -3.9, .2), 42), (1.9, OP, OT, 33), (2.9, OP, OT, 33),
                 (4.0, (1.0, -8.9, 2.7), (0.0, -5.0, .2), 44), (5.3, (-.9, -8.7, 2.4), (0.0, -5.1, .2), 46),
                 (6.8, (-4.2, -10.0, 13.6), OT, 33), (9.0, (3.4, -10.6, 12.2), OT, 33), (11.2, (5.6, -8.8, 9.4), OT, 33),
                 (13.0, (0.6, -9.6, 8.2), (0.0, -1.6, 0.0), 34), (max(14.0, t2), (-4.8, -9.0, 10.8), OT, 33)]
            j = 0
            while j < len(K) - 2 and t >= K[j + 1][0]: j += 1
            a0, a1 = K[j], K[j + 1]; u = min(1.0, max(0.0, (t - a0[0]) / (a1[0] - a0[0]))); u = .45 * u + .55 * sm2(u)   # eased, never fully stopped
            L = lambda p, q: tuple(x + (y - x) * u for x, y in zip(p, q))
            return L(a0[1], a1[1]), L(a0[2], a1[2]), a0[3] + (a1[3] - a0[3]) * u
        v = min(1.0, max(0.0, (t - ts) / max(1.0, w)))
        sgn = 1.0 if t < 45 else -1.0
        pos, tg = orbit(sgn * (-24 + 48 * v), 10.0 + 1.0 * math.cos(math.pi * v), 14.0 - 4.2 * v)
        return pos, tg, 33
    if d[0] == 'strip':
        n = d[1]
        if n in SW and n != 43: return (0.0, -10.8, 14.0), (0.0, -.8, 0.0), 33
        if n == 43:
            u = sm((t - ts) / max(1.0, w)); return (-1.0 + 2.0 * u, -10.8 + 1.0 * u, 14.0 - 2.6 * u), (0.0, -.8 - .5 * u, 0.0), 33 + 1 * u
        u = sm2((t - ts) / max(.6, w))
        if n == 2: return (-2.2 + 4.4 * u, -11.5, 12.5 - 1.0 * u), (0.0, -1.2, 0.0), 34
        if n == 3: return (0.0, -12.5 + 2.5 * u, 15.0 - 5.5 * u), (0.0, -1.8 - 1.0 * u, 0.0), 34
        if n == 5: return (1.6 - 3.2 * u, -11.5 + .6 * u, 12.8 - 1.4 * u), (0.0, -1.2, 0.0), 34
        return (2.2 - 4.4 * u, -11.5, 12.5 - 1.0 * u), (0.0, -1.2, 0.0), 34
    if d[0] == 'line':    # low camera looking along the one long row: big cubes near, the line running to the horizon
        u = sm((t - ts) / max(.8, w))
        lp, lt = (-6.0 + 2.6 * u, -1.5 - .2 * u, 1.25), (-1.4 + 2.6 * u, .25, .05)
        k = sm((t - ts) / 1.5)     # ease down from the overview instead of cutting into the tumbling cubes
        return tuple(a_ + (b_ - a_) * k for a_, b_ in zip(OP, lp)), tuple(a_ + (b_ - a_) * k for a_, b_ in zip(OT, lt)), 33 + k
    if d[0] == 'towers':     # orbit and rise around the 14 towers so parallax shows their depth; labels are re-projected every frame
        e = max(0.0, t - ts); v = min(1.0, e / max(1.0, w))
        a_ = math.radians(-32 * math.cos(e * math.pi / 4.2)); r = 23.6 - 4.6 * v + .9 * math.sin(e * 1.7)     # swings side to side every 4.2 s while closing in
        return (r * math.sin(a_), -r * math.cos(a_), 10.0 - 5.6 * v), (0.0, 0.0, 3.3), 28
    if d[0] == 'yrs':        # number line to scale: swing from the side to the front and drift in
        e = max(0.0, t - ts); v = min(1.0, e / max(1.0, w))
        a_ = math.radians(-30 * math.cos(e * math.pi / 3.9)); r = 21.0 - 4.4 * v + .9 * math.sin(e * 1.8)
        return (r * math.sin(a_), -r * math.cos(a_), 11.0 - 6.4 * v), (0.0, 0.0, 3.1), 27
    if d[0] == 'cal':
        u = sm((t - ts) / 2.2)
        v = (t - ts) / max(1.0, w); return (-1.2 + 2.4 * v, -4.6 + .6 * u, 16.6 - .8 * v), (0, -.2, 0), 24
    return (0, -8, 8), (0, 0, 0), 34

# ---------- build the scene
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100
sc.render.fps = FPS
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.cycles.use_adaptive_sampling = False; sc.render.use_persistent_data = True
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'
sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1; sc.cycles.transmission_bounces = 0
sc.cycles.use_fast_gi = False

def make_cube_mesh(name, count):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    for _ in range(count): bmesh.ops.create_cube(bm, size=1.0)
    bm.to_mesh(me); bm.free()
    me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); return me
T8 = np.array([[-.5, -.5, -.5], [-.5, -.5, .5], [-.5, .5, .5], [-.5, .5, -.5], [.5, -.5, -.5], [.5, -.5, .5], [.5, .5, .5], [.5, .5, -.5]])
# bmesh cube vertex order -> take the template from the first cube of a fresh mesh
_t = bpy.data.meshes.new('t'); _b = bmesh.new(); bmesh.ops.create_cube(_b, size=1.0); _b.to_mesh(_t); _b.free()
T8 = np.array([v.co[:] for v in _t.vertices])

def mat_vcol(name, rough=.82):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    cn = nt.nodes.new('ShaderNodeVertexColor'); cn.layer_name = 'Col'; nt.links.new(cn.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = .25
    return m
cubes_me = make_cube_mesh('cubes', N); cubes_me.materials.append(mat_vcol('clay'))
cubes = bpy.data.objects.new('cubes', cubes_me); sc.collection.objects.link(cubes)
yrs_me = make_cube_mesh('yrs', len(YEARS) + 1); yrs_me.materials.append(mat_vcol('yrs'))
yrs = bpy.data.objects.new('yrs', yrs_me); sc.collection.objects.link(yrs)

# paper ground
pm = bpy.data.materials.new('paper'); pm.use_nodes = True; pb = pm.node_tree.nodes['Principled BSDF']
pb.inputs['Base Color'].default_value = (.84, .78, .64, 1); pb.inputs['Roughness'].default_value = .95
bpy.ops.mesh.primitive_plane_add(size=6000); pl = bpy.context.object; pl.data.materials.append(pm)
# faint drafting grid on the paper: gives the eye a floor, so every camera move reads as depth
gm = bpy.data.materials.new('grid'); gm.use_nodes = True; gb = gm.node_tree.nodes['Principled BSDF']; gb.inputs['Base Color'].default_value = (.60, .49, .31, 1); gb.inputs['Roughness'].default_value = .9
grid_me = bpy.data.meshes.new('grid'); bmg = bmesh.new()
for k in range(-25, 26):
    for (cx, cy, sx, sy) in [(k * 1.2, 0, .028, 60.0), (0, k * 1.2, 60.0, .028)]:
        bmesh.ops.create_cube(bmg, size=1.0, matrix=Matrix.Translation((cx, cy, .001)) @ Matrix.Diagonal((sx, sy, .002, 1)))
bmg.to_mesh(grid_me); bmg.free(); grid_me.materials.append(gm)
grid = bpy.data.objects.new('grid', grid_me); sc.collection.objects.link(grid)
ghm = bpy.data.materials.new('ghost'); ghm.use_nodes = True; gh_ = ghm.node_tree.nodes['Principled BSDF']; gh_.inputs['Base Color'].default_value = (.90, .22, .07, 1); gh_.inputs['Roughness'].default_value = .7
gh_me = bpy.data.meshes.new('ghost'); bmh = bmesh.new()
for i in range(N, 46 * 46):
    cx, cy = (i % 46 - 22) * P, (22 - i // 46) * P
    for (dx, dy, sx, sy) in [(0, -.075, .18, .036), (0, .075, .18, .036), (-.075, 0, .036, .18), (.075, 0, .036, .18), (0, 0, .07, .07)]:
        bmesh.ops.create_cube(bmh, size=1.0, matrix=Matrix.Translation((cx + dx, cy + dy, .02)) @ Matrix.Diagonal((sx, sy, .04, 1)))
bmh.to_mesh(gh_me); bmh.free(); gh_me.materials.append(ghm)
ghost = bpy.data.objects.new('ghost', gh_me); sc.collection.objects.link(ghost)
def ghost_on(t):
    i46 = [k for k, (d, _) in enumerate(STAGES) if d == ('sq46',)][0]; a, b = STAGES[i46][1], STAGES[i46 + 1][1]
    return a + .55 <= t < b
# construction-grid frame around the 45x45 square (brass hairlines)
fm = bpy.data.materials.new('brass'); fm.use_nodes = True; fb = fm.node_tree.nodes['Principled BSDF']; fb.inputs['Base Color'].default_value = (.80, .56, .13, 1); fb.inputs['Roughness'].default_value = .5
frame_me = bpy.data.meshes.new('frame'); bmf = bmesh.new()
half = 22.5 * P
for (cx, cy, sx, sy) in [(0, -half, half * 2 + .06, .03), (0, half, half * 2 + .06, .03), (-half, 0, .03, half * 2 + .06), (half, 0, .03, half * 2 + .06)]:
    bmesh.ops.create_cube(bmf, size=1.0, matrix=Matrix.Translation((cx, cy, .006)) @ Matrix.Diagonal((sx, sy, .012, 1)))
bmf.to_mesh(frame_me); bmf.free(); frame_me.materials.append(fm)
frame = bpy.data.objects.new('frame', frame_me); sc.collection.objects.link(frame)

camd = bpy.data.cameras.new('cam'); camd.sensor_fit = 'VERTICAL'; camd.sensor_height = 36; camd.clip_end = 2000
cam = bpy.data.objects.new('cam', camd); sc.collection.objects.link(cam); sc.camera = cam
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 2.9; sun.angle = math.radians(2.5); sun.color = (1.0, .93, .82)
so = bpy.data.objects.new('sun', sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(48), math.radians(8), math.radians(-28))
wd = bpy.data.worlds.new('w'); wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']; bg.inputs[0].default_value = (.93, .88, .76, 1); bg.inputs[1].default_value = .40; sc.world = wd
# camera rays see a flat paper tone (so the horizon melts into the ground); lighting uses the soft warm sky above
bg2 = nt.nodes.new('ShaderNodeBackground'); bg2.inputs[0].default_value = (.815, .705, .485, 1); bg2.inputs[1].default_value = 1.0
lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader'); out = nt.nodes['World Output']
nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(bg2.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs['Surface'])

LAB = {}   # name -> function(t) -> world point (Vector)
def world_pts(t, c, i_stage_desc):
    pts = {}
    pts['sq'] = Vector((0, 0, CS * 2.2)); pts['extra'] = Vector((0, -5.35, .55))
    pts['sqcorner'] = Vector((22 * P, -22 * P, CS))
    d = i_stage_desc
    if d[0] == 'strip':
        pts['end'] = Vector((0, -5.3, 1.05))
    for j, y in enumerate(YEARS): pts['y%d' % y] = Vector((YX[j], 0, 7.4))
    if d == ('towers',):
        for j, r in enumerate(TREM): pts['tb%d' % j] = Vector((tx(j), 0, -.1)); pts['tt%d' % j] = Vector((tx(j), 0, r * TPITCH + .15))
    pts['gap1'] = Vector(((YX[0] + YX[1]) / 2, 0, 7.4)); pts['gap2'] = Vector(((YX[1] + YX[2]) / 2, 0, 7.4)); pts['gap3'] = Vector(((YX[2] + YX[3]) / 2, 0, 7.4))
    for j, (bx, by) in enumerate(CB): pts['cb%d' % j] = Vector((bx, by + 1.25, .2))
    pts['cal'] = Vector((0, 0, .5))
    pts['empty'] = Vector((6 * P, -23 * P, .1)); pts['sq46'] = Vector((0, 4 * P, CS * 2.2))
    for j, y in enumerate(YEARS): pts['f%d' % y] = Vector((YX[j], -.75, -.35))
    return pts

def stage_desc(t):
    i = 0
    for k, (d, ts) in enumerate(STAGES):
        if t >= ts: i = k
    return STAGES[i][0]

def set_frame(f):
    t = f / FPS
    c, col, sz = state(t)
    v = (c[:, None, :] + T8[None, :, :] * sz[:, None, None]).astype(np.float32)
    cubes_me.vertices.foreach_set('co', v.reshape(-1)); cubes_me.update()
    cc = np.repeat(col, 8, axis=0); cc = np.concatenate([cc, np.ones((cc.shape[0], 1))], axis=1).astype(np.float32)
    cubes_me.color_attributes['Col'].data.foreach_set('color', cc.reshape(-1))
    yc, ys = yrs_state(t)
    yv = (yc[:, None, :] + T8[None, :, :] * ys[:, None, :]).astype(np.float32)
    yrs_me.vertices.foreach_set('co', yv.reshape(-1)); yrs_me.update()
    yl = np.array([BRASS if isp(y) else GREY for y in YEARS] + [VERM]); yl = np.repeat(yl, 8, axis=0); yl = np.concatenate([yl, np.ones((yl.shape[0], 1))], axis=1).astype(np.float32)
    yrs_me.color_attributes['Col'].data.foreach_set('color', yl.reshape(-1))
    d = stage_desc(t)
    frame.hide_render = not (d in (('sq',), ('sq46',)) and t < cue('sq3', 1e9) + 6)
    ghost.hide_render = not ghost_on(t)
    pos, tgt, lens = cam_pose(t)
    cam.location = pos; cam.rotation_mode = 'QUATERNION'; cam.rotation_quaternion = look(pos, tgt); camd.lens = lens * SCALE_L(t); camd.shift_y = SHIFT_Y(t)
    bpy.context.view_layer.update()
    pts = world_pts(t, c, d); lab = {}
    for k, p in pts.items():
        s = world_to_camera_view(sc, cam, p); lab[k] = [round(s.x, 4), round(1 - s.y, 4), round(s.z, 2)]
    return lab

labels = {}
for f in range(F0, F1 + 1):
    labels[f] = set_frame(f)
    sc.render.filepath = os.path.join(OUT, 'f%05d.png' % f)
    bpy.ops.render.render(write_still=True)
json.dump(labels, open(os.path.join(OUT, 'labels-%05d.json' % F0), 'w'))
