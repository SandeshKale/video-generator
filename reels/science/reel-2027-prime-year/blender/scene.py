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
for i, n in enumerate(SW): STAGES.append((('strip', n), SWT[i]))
STAGES += [(('strip', 43), cue('hold43', gs('g6'))), (('sq',), cue('sq2', gs('g7') + .6)), (('line',), cue('line', gs('g8') + .8)),
           (('yrs',), cue('yrs', gs('g9') - .2)), (('cal',), cue('cal', gs('g10') + .1)), (('sq',), cue('sq3', gs('g11') + 1.2))]
TRN = {('strip', 2): 1.0, ('strip', 3): .75, ('strip', 5): .65, ('strip', 7): .65}
def trans_len(i):
    d = STAGES[i][0]
    if d[0] == 'strip' and d[1] in SW: return .22
    if d == ('yrs',) or d == ('cal',): return 1.0
    return TRN.get(d, .8)

def sm(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def sm2(x): x = min(1.0, max(0.0, x)); return x * x * x * (x * (6 * x - 15) + 10)
IDX = np.arange(N)
RANK = ((IDX * 2654435761) % 4294967296) / 4294967296.0
TEAL = np.array([.055, .43, .42]); MINT = np.array([.42, .78, .68]); VERM = np.array([.90, .30, .14]); BRASS = np.array([.80, .56, .13]); INK = np.array([.10, .15, .20]); GREY = np.array([.55, .53, .48])

def strip_geom(n):
    k, r = N // n, N % n
    ps = min(P, 62.0 / max(k, 1)); return k, r, ps
def layout(desc):
    """-> centers (N,3), colors (N,3), size (N,)"""
    c = np.zeros((N, 3)); col = np.tile(TEAL, (N, 1)); sz = np.full(N, CS)
    if desc[0] == 'sq':
        i = IDX[:2025]; c[i, 0] = (i % 45 - 22) * P; c[i, 1] = (22 - i // 45) * P; c[i, 2] = CS / 2
        c[2025] = (-P / 2, 0, CS * 1.5); c[2026] = (P / 2, 0, CS * 1.5); col[2025:] = VERM
    elif desc[0] == 'strip':      # deal the reading order into groups of n: alternate group tint; the r cubes that are left over slide to a tray in front
        n = desc[1]; q = N // n; nl = N - n * q; i = IDX
        c[:, 0] = (i % 45 - 22) * P; c[:, 1] = (22 - i // 45) * P; c[:, 2] = CS / 2
        col = np.where(((i // n) % 2 == 0)[:, None], TEAL, MINT)
        lo = i >= n * q; j = i[lo] - n * q
        c[lo, 0] = (j - (nl - 1) / 2.0) * P * 2.3; c[lo, 1] = -5.2; col[lo] = VERM; sz[lo] = CS * 1.9; c[lo, 2] = sz[lo] / 2     # tray cubes are drawn 1.9x so the count can be read; labelled on screen
    elif desc[0] == 'line':
        ps = P; c[:, 0] = IDX * ps - 4.0; c[:, 1] = 0; c[:, 2] = CS / 2; col[:] = BRASS
    elif desc[0] == 'cal':   # 73 columns x 5 rows = 365 cubes; the rest sink into the paper
        i = IDX[:365]; c[i, 0] = (i // 5 - 36) * P * .62; c[i, 1] = (i % 5 - 2) * P * 1.55; sz[:365] = CS * .78; c[i, 2] = CS * .39
        c[365:, 0] = ((IDX[365:] - 365) % 45 - 22) * P; c[365:, 1] = ((IDX[365:] - 365) // 45 - 22) * P - 6; c[365:, 2] = -1.0
        col[:365] = TEAL; col[365:] = GREY
    elif desc[0] == 'yrs':   # parked below the paper
        c[:, 0] = (IDX % 45 - 22) * P; c[:, 1] = (IDX // 45 - 22) * P + 8; c[:, 2] = -1.0; col[:] = GREY
    return c, col, sz

def state(t):
    c, col, sz = state0(t); return wave(t, c), col, sz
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
YEARS = list(range(2017, 2040))
def isp(k): return k > 1 and all(k % d for d in range(2, int(k ** .5) + 1))
def yrs_state(t):
    ty = [s for d, s in STAGES if d == ('yrs',)][0]; tc = [s for d, s in STAGES if d == ('cal',)][0]
    cen = np.zeros((len(YEARS) + 1, 3)); sc = np.zeros((len(YEARS) + 1, 3))
    for j, y in enumerate(YEARS):
        x = (y - 2028) * .5
        pr = isp(y); d = ty + .5 + (y - 2017) * .045
        g = sm((t - d) / .5) * (1 - sm((t - (tc - .3)) / .6))
        h = (7.0 if pr else .6) * g
        cen[j] = (x, 0, h / 2 - .02); sc[j] = (.40 * (1.0 if pr else .85), .40 * (1.0 if pr else .85), max(h, .001))
    # vermilion probe: hops year by year (every .28 s from 2017), the 'testing every year' marker; hidden before/after the scene
    k = (t - (ty + .6)) / .28; vis = 1.0 if 0 <= k <= len(YEARS) - 1 and t < tc - .3 else 0.0
    kk = min(max(k, 0.0), len(YEARS) - 1.0); j0 = int(kk); fr = kk - j0; j1 = min(j0 + 1, len(YEARS) - 1)
    top = lambda j: (7.0 if isp(YEARS[j]) else .6) * (1.0)
    x = ((YEARS[j0] - 2028) + (YEARS[j1] - YEARS[j0]) * fr) * .5
    z = (top(j0) + (top(j1) - top(j0)) * fr) + .45 + 1.1 * 4 * fr * (1 - fr) + .0
    cen[-1] = (x, 0, z); sc[-1] = (.34 * vis, .34 * vis, .34 * vis + 1e-4)
    return cen, sc

# ---------- camera
def look(pos, tgt, roll=0.0):
    d = Vector(tgt) - Vector(pos); q = d.to_track_quat('-Z', 'Y'); return q
def _trial_w(t):
    """0 outside the row trials, 1 inside; eased in at the first trial and out when the square returns (sq2)"""
    e = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1.0, max(0.0, x)))
    return e((t - t2) / .7) - e((t - cue('sq2', 28.0)) / .7)
def SCALE_L(t): return 1.0 - .36 * _trial_w(t)
def _yrs_w(t):
    e = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1.0, max(0.0, x)))
    ty = [ts for d, ts in STAGES if d == ('yrs',)][0]; tc = [ts for d, ts in STAGES if d == ('cal',)][0]
    return e((t - ty) / .5) - e((t - tc) / .5)
def SHIFT_Y(t): return -.15 * _trial_w(t) - .12 * _yrs_w(t)

def cam_pose(t):
    """authored shots; returns (pos, target, lens)."""
    i = 0
    for k, (d, ts) in enumerate(STAGES):
        if t >= ts: i = k
    d, ts = STAGES[i]; te = STAGES[i + 1][1] if i + 1 < len(STAGES) else DUR; w = te - ts
    if d[0] == 'sq':
        if i == 0:  # hook: low push-in over the square, then rise
            u = sm2(t / max(.1, cue('sq_rise', 3.0)))
            pos = (-3.0 + 3.0 * u, -7.2 + 1.5 * u - 0 * u, 1.3 + 8.5 * u); tgt = (0, 0 + 0.2 * (1 - u), .2)
            v = min(1.0, max(0.0, (t - cue('sq_rise', 3.0)) / (10.0 - cue('sq_rise', 3.0))))    # slow orbit-and-dolly over the slab from the end of the rise to 10 s, back on the original pose at 10 s
            sw = math.sin(math.pi * v); pos = (pos[0] + 3.0 * math.sin(2 * math.pi * v), pos[1] - .9 * sw, pos[2] - 1.6 * sw); tgt = (tgt[0] + .8 * math.sin(2 * math.pi * v), tgt[1], tgt[2])
            return pos, tgt, 30 + 8 * u
        u = sm((t - ts) / 1.4)
        if t > cue('sq3', 1e9) - .0 and i == len(STAGES) - 1: return (-1.5 + 1.5 * sm((t - ts) / 4.0), -9.5, 8.5 + 1.2 * sm((t - ts) / 4.0)), (0, -1.0, .2), 34
        return (0, -8.0 + 1 * u, 13.5 - 1 * u), (0, 0, 0), 34
    if d[0] == 'strip':
        n = d[1]
        if n in SW and n != 43: return (0.0, -10.8, 14.0), (0.0, -.8, 0.0), 33
        if n == 43:
            u = sm((t - ts) / max(1.0, w)); return (0.0, -10.8 + 2.4 * u, 14.0 - 6.6 * u), (0.0, -.8 - 1.6 * u, 0.0), 33 + 2 * u
        u = sm2((t - ts) / max(.6, w))
        if n == 2: return (-5.5 + 11.0 * u, -11.5, 12.5 - 1.0 * u), (0.0, -1.2, 0.0), 34
        if n == 3: return (0.0, -12.5 + 2.5 * u, 15.0 - 5.5 * u), (0.0, -1.8 - 1.0 * u, 0.0), 34
        if n == 5: return (3.2 - 3.2 * u, -10.5 + 2.2 * u, 9.0 - 4.2 * u), (0.0, -3.0 - 1.2 * u, .2), 36
        return (5.5 - 11.0 * u, -11.5, 12.5 - 1.0 * u), (0.0, -1.2, 0.0), 34
    if d[0] == 'line':
        u = sm2((t - ts) / max(.8, w))
        return (-4.0 + u * 160.0, -5.2, 2.4 + 1.2 * u), (-1.5 + u * 160.0 + 10, 0, .1), 28
    if d[0] == 'yrs':     # one wide, nearly static shot: the whole number line 2017..2039 inside the safe zone, so every label sits on its pillar
        u = sm((t - ts) / max(1.0, w))
        uu = (t - ts) / max(1.0, w); return (-.7 * math.cos(math.pi * uu) , -19.4 + 1.6 * sm(uu), 5.6 - .6 * sm(uu)), (0.0, 0, 3.0), 24
    if d[0] == 'cal':
        u = sm((t - ts) / 2.2)
        return (-2.0 + 2.0 * u, -7.4 + .5 * u, 10.2 + 1.4 * u), (0, .3, 0), 27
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
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 2.2; sun.angle = math.radians(6); sun.color = (1.0, .93, .82)
so = bpy.data.objects.new('sun', sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(48), math.radians(8), math.radians(-28))
wd = bpy.data.worlds.new('w'); wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']; bg.inputs[0].default_value = (.93, .88, .76, 1); bg.inputs[1].default_value = .55; sc.world = wd
# camera rays see a flat paper tone (so the horizon melts into the ground); lighting uses the soft warm sky above
bg2 = nt.nodes.new('ShaderNodeBackground'); bg2.inputs[0].default_value = (.815, .705, .485, 1); bg2.inputs[1].default_value = 1.0
lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader'); out = nt.nodes['World Output']
nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(bg2.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs['Surface'])

LAB = {}   # name -> function(t) -> world point (Vector)
def world_pts(t, c, i_stage_desc):
    pts = {}
    pts['sq'] = Vector((0, 0, CS * 2.2)); pts['extra'] = Vector((0, 0, CS * 3.2))
    pts['sqcorner'] = Vector((22 * P, -22 * P, CS))
    d = i_stage_desc
    if d[0] == 'strip':
        pts['end'] = Vector((0, -5.2, 1.05))
    for j, y in enumerate(YEARS):
        if isp(y): pts['y%d' % y] = Vector(((y - 2028) * .5, 0, 7.4))
    pts['gap1'] = Vector((((2017 + 2027) / 2 - 2028) * .5, 0, 7.4)); pts['gap2'] = Vector((((2027 + 2029) / 2 - 2028) * .5, 0, 7.4)); pts['gap3'] = Vector((((2029 + 2039) / 2 - 2028) * .5, 0, 7.4))
    pts['cal'] = Vector((0, 0, .5))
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
    frame.hide_render = not (d == ('sq',) and t < cue('sq3', 1e9) + 6)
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
