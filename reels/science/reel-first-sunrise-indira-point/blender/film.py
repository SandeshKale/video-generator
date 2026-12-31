"""First-sunrise film (Blender Cycles, flat emission design + one dawn set). Every frame is a pure function of t.
usage: python3 film.py F0 F1 FPS OUTDIR W H SAMPLES      (frames F0..F1-1, absolute index; t = f / FPS)
Text = scripts/blender_text.py crisp overlay (rendered at 1080x1920, no denoise) composited over the beauty pass (W x H).
Worlds: the globe (NASA Blue/Black Marble, real sun vector, three sunrise lines), a sun-arc plate, a year chart, a lighthouse + sea set."""
import sys, os, math, json, datetime, subprocess, bpy
HERE = os.path.dirname(os.path.abspath(__file__)); R_ = os.path.dirname(HERE); sys.path.insert(0, '/home/user/video-generator/scripts'); sys.path.insert(0, HERE)
import blender_text as BT, geo
from mathutils import Vector, Matrix
F0, F1, FPS = int(sys.argv[-7]), int(sys.argv[-6]), float(sys.argv[-5]); OUT = sys.argv[-4]; W, H, SAMP = int(sys.argv[-3]), int(sys.argv[-2]), int(sys.argv[-1])
if not os.path.exists('/tmp/sunrise_fonts/khand-700-merged.ttf'): subprocess.run([sys.executable, R_ + '/tools/mkfont.py'], check=True)
KH = '/tmp/sunrise_fonts/khand-700-merged.ttf'; HD = '/tmp/sunrise_fonts/hind-600-merged.ttf'; MONO = BT.PLEX_BOLD
s_ = open(R_ + '/site/timing.js').read(); TM = json.loads(s_[s_.index('=') + 1:].rstrip().rstrip(';')); WORDS = TM['words']; GR = {g['group']: g for g in TM['groups']}
SEN = {x['id']: x for x in TM['sentences']}
def skel(t): return ''.join(ch for ch in t if ch.isalnum() or '\u0900' <= ch <= '\u097f')
def WC(gid, key, dflt=.4):
    """start time of the first word of group gid containing key (Hindi spellings vary, so a miss falls back to the group start + dflt)"""
    for w in WORDS:
        if w[3] == gid and skel(key) in skel(w[0]): return w[1]
    return GR[gid]['start'] + dflt
G0 = {k: v['start'] for k, v in GR.items()}; DUR = 60.0
B = [0.0, G0['g2'] - .12, G0['g3'] - .12, G0['g4'] - .12, G0['g5'] - .12, G0['g6'] - .12, G0['g7'] - .12, G0['g8'] - .12, GR['g8']['end'] + .6, DUR]   # scene boundaries S1..S9
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (1,)
def ss(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def eo(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def lerp(a, b, k): return a + (b - a) * k
def rng(t, a, b): return ss((t - a) / max(1e-6, b - a))
# palette (own identity): night ultramarine, deep teal, gold = first light / Indira Point / earlier, ice = later / Dong, coral = caveat, cream ink
NIGHT = '#0A1230'; TEAL = '#0F3A4A'; GOLD = '#FFB02E'; ICE = '#BCD4FF'; CORAL = '#FF6B5B'; CREAM = '#F4EBDD'; INKD = '#050a1c'
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; sc.render.film_transparent = False
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100; BT.init(1080, 1920); sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 8
sc.cycles.use_adaptive_sampling = True
UNIT = datetime.date(2027, 1, 1); R = 6.371
# ---------------------------------------------------------------- materials
_MC = {}
def emat(color, alpha=1.0, strength=1.0, key=None):
    k = key or (color, alpha, strength)
    if k in _MC: return _MC[k]
    m = bpy.data.materials.new('e'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = lin(color); em.inputs[1].default_value = strength
    if alpha >= .999: nt.links.new(em.outputs[0], out.inputs[0])
    else:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = alpha; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    m['alpha_node'] = 'Mix Shader' if alpha < .999 else ''; _MC[k] = m; return m
def dmat(color, rough=.6, spec=.3):
    m = bpy.data.materials.new('d'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(color); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec; return m
def setalpha(o, a):
    """per-object emission alpha (own material copy per object so pulses don't leak)"""
    n = o.data.materials[0].node_tree.nodes.get('Mix Shader')
    if n: n.inputs[0].default_value = max(0., min(1., a))
    o['vis'] = a > .003
def unique_mat(o, color, alpha=.9, strength=1.0): m = emat(color, alpha, strength, key=('u', id(o))); o.data.materials.clear(); o.data.materials.append(m)
def obj(prim, loc=(0, 0, 0), mat=None, **kw):
    getattr(bpy.ops.mesh, 'primitive_' + prim + '_add')(location=loc, **kw); o = bpy.context.object
    if mat: o.data.materials.append(mat)
    return o
# ---------------------------------------------------------------- camera + labels
cd = bpy.data.cameras.new('c'); cd.lens = 50; cd.clip_start = .05; cd.clip_end = 2000; cd.shift_y = -.13; cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam; cam.matrix_world = Matrix.Identity(4)
FV = 2 * math.atan(18 / cd.lens); LD = 5.0; HH = LD * math.tan(FV / 2); HW = HH * (1080 / 1920)       # label plane half-extents at distance LD (portrait: fov is the vertical one)
def look(P, T, up=(0, 0, 1)):
    P, T, up = Vector(P), Vector(T), Vector(up); f = (T - P).normalized(); r = f.cross(up).normalized(); u = r.cross(f)
    M = Matrix(((r.x, u.x, -f.x, P.x), (r.y, u.y, -f.y, P.y), (r.z, u.z, -f.z, P.z), (0, 0, 0, 1))); cam.matrix_world = M
LABELS = {}; VIS = []
def lab(text, px, fill, font=KH, outline=(INKD, 5), key=None):
    k = key or (text, px, fill, font)
    if k not in LABELS:
        keep = cam.matrix_world.copy(); cam.matrix_world = Matrix.Identity(4); bpy.context.view_layer.update(); o = BT.label(cam, text, font, px, fill=fill, u=0, v=0, dist=LD, outline=outline, align='center'); path, w1, h1 = BT.text_png(text, font, px, fill, outline, None); o['w1'], o['h1'] = w1, h1; o.hide_render = True; LABELS[k] = o; cam.matrix_world = keep; bpy.context.view_layer.update()
    return LABELS[k]
SAFE_U = (150 / 1080 - .5, 918 / 1080 - .5); SAFE_V = (.5 - 1270 / 1920, .5 - 140 / 1920)
def show(o, u, v, a=1.0, clamp=True):
    """u, v = centre in [-.5, .5] of the frame (v up). Clamped into the safe box above the caption band."""
    hw, hh = o['w1'] / 1080 / 2, o['h1'] / 1920 / 2
    if clamp: u = min(SAFE_U[1] - hw, max(SAFE_U[0] + hw, u)); v = min(SAFE_V[1] - hh, max(SAFE_V[0] + hh, v))
    o.location = (u * 2 * HW, (v + cd.shift_y) * 2 * HH, -LD); BT.set_alpha(o, a)
    if a > .003: VIS.append(o)
def px2uv(x, y): return x / 1080 - .5, .5 - y / 1920                         # pixel (from top-left of the 1080x1920 frame) -> u, v
def proj(P, dy=0):
    from bpy_extras.object_utils import world_to_camera_view
    bpy.context.view_layer.update(); c = world_to_camera_view(sc, cam, Vector(P)); return c.x - .5, c.y - .5
# ---------------------------------------------------------------- globe
LON0 = float(os.environ.get('LON0', '0'))
def ll(lon, lat, r=R):
    a, b = math.radians(lon + LON0), math.radians(lat); return Vector((math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b))) * r
IPV = ll(*geo.IP); DGV = ll(*geo.DONG)
def img(path, cs='sRGB'):
    i = bpy.data.images.load(path); i.colorspace_settings.name = cs; return i
E = '/home/user/video-generator/assets/space/earth/'
def globe():
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160, ring_count=80, radius=R); g = bpy.context.object; bpy.ops.object.shade_smooth()
    m = bpy.data.materials.new('globe'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes
    def n(t, **kw):
        x = N.new(t)
        for k, v in kw.items(): setattr(x, k, v)
        return x
    def L(a, b): nt.links.new(a, b)
    uv = n('ShaderNodeTexCoord'); day = n('ShaderNodeTexImage'); day.image = img(E + 'blue-marble-topo-bathy-5400.jpg'); day.interpolation = 'Cubic'
    nig = n('ShaderNodeTexImage'); nig.image = img(E + 'black-marble-2012-8192.jpg'); nig.interpolation = 'Cubic'
    L(uv.outputs['UV'], day.inputs[0]); L(uv.outputs['UV'], nig.inputs[0])
    geoN = n('ShaderNodeNewGeometry')
    def val(v, name): x = N.new('ShaderNodeValue'); x.outputs[0].default_value = v; x.label = name; x.name = name; return x
    def sunvec(prefix):
        vx, vy, vz = val(0, prefix + 'x'), val(0, prefix + 'y'), val(0, prefix + 'z'); cx = n('ShaderNodeCombineXYZ'); L(vx.outputs[0], cx.inputs[0]); L(vy.outputs[0], cx.inputs[1]); L(vz.outputs[0], cx.inputs[2]); return cx
    def dot(sv): d = n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); L(geoN.outputs['Normal'], d.inputs[0]); L(sv.outputs[0], d.inputs[1]); return d
    sA, sB, sC = sunvec('A'), sunvec('B'), sunvec('C')            # A = the sweeping line, B = 5:26 (gold), C = 5:53 (ice)
    dA = dot(sA)
    # day mask
    dm = n('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); dm.inputs[1].default_value = -.03; dm.inputs[2].default_value = .12; L(dA.outputs['Value'], dm.inputs[0])
    dayc = n('ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); dayc.inputs[0].default_value = 1; L(day.outputs['Color'], dayc.inputs[6]); dayc.inputs[7].default_value = (1.0, .97, .9, 1)
    # night = deep ultramarine + faint continents + warm city lights
    nb = n('ShaderNodeMix', data_type='RGBA', blend_type='ADD'); nb.inputs[0].default_value = 1; nb.inputs[6].default_value = lin('#0A1636'); sc1 = n('ShaderNodeVectorMath', operation='SCALE'); L(day.outputs['Color'], sc1.inputs[0]); sc1.inputs['Scale'].default_value = .09; L(sc1.outputs[0], nb.inputs[7])
    cl = n('ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); cl.inputs[0].default_value = 1; L(nig.outputs['Color'], cl.inputs[6]); cl.inputs[7].default_value = (2.4, 1.5, .55, 1)
    nc = n('ShaderNodeMix', data_type='RGBA', blend_type='ADD'); nc.inputs[0].default_value = 1; L(nb.outputs[2], nc.inputs[6]); L(cl.outputs[2], nc.inputs[7])
    base = n('ShaderNodeMix', data_type='RGBA'); L(dm.outputs[0], base.inputs[0]); L(nc.outputs[2], base.inputs[6]); L(dayc.outputs[2], base.inputs[7])
    W_ = val(.006, 'LW')
    cur = base.outputs[2]
    for sv, colr, nm, inten in ((sC, ICE, 'ice', 3.0), (sB, GOLD, 'gold', 3.0), (sA, '#FFFFFF', 'cur', 2.2)):
        d = dot(sv) if sv is not sA else dA
        sh = n('ShaderNodeMath', operation='SUBTRACT'); L(d.outputs['Value'], sh.inputs[0]); sh.inputs[1].default_value = math.sin(math.radians(-.833))
        ab = n('ShaderNodeMath', operation='ABSOLUTE'); L(sh.outputs[0], ab.inputs[0])
        mr = n('ShaderNodeMapRange'); L(ab.outputs[0], mr.inputs[0]); L(W_.outputs[0], mr.inputs[1]); mr.inputs[2].default_value = 0; mr.inputs[3].default_value = 0; mr.inputs[4].default_value = 1
        pw = n('ShaderNodeMath', operation='POWER'); L(mr.outputs[0], pw.inputs[0]); pw.inputs[1].default_value = 1.6
        gain = val(0, nm + 'gain'); mul = n('ShaderNodeMath', operation='MULTIPLY'); L(pw.outputs[0], mul.inputs[0]); L(gain.outputs[0], mul.inputs[1])
        cc = n('ShaderNodeMix', data_type='RGBA', blend_type='ADD'); cc.inputs[0].default_value = 1; L(cur, cc.inputs[6]); lc = n('ShaderNodeVectorMath', operation='SCALE'); lc.inputs[0].default_value = lin(colr)[:3]; L(mul.outputs[0], lc.inputs['Scale']); L(lc.outputs[0], cc.inputs[7]); cur = cc.outputs[2]
        # make the intensity factor part of the scale: gain value is set per frame (0 = line off)
    em = n('ShaderNodeEmission'); L(cur, em.inputs[0]); out = n('ShaderNodeOutputMaterial'); L(em.outputs[0], out.inputs[0]); g.data.materials.append(m); g.rotation_euler = (0, 0, 0)
    # atmosphere rim
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=R * 1.018); a = bpy.context.object; bpy.ops.object.shade_smooth()
    am = bpy.data.materials.new('atm'); am.use_nodes = True; at = am.node_tree; at.nodes.clear(); lw = at.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5
    sb = at.nodes.new('ShaderNodeMath'); sb.operation = 'SUBTRACT'; sb.inputs[0].default_value = 1.0; at.links.new(lw.outputs['Facing'], sb.inputs[1])
    pw = at.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 4.0; at.links.new(lw.outputs['Facing'], pw.inputs[0])
    ml = at.nodes.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = .9; at.links.new(pw.outputs[0], ml.inputs[0])
    e2 = at.nodes.new('ShaderNodeEmission'); e2.inputs[0].default_value = lin('#6fa8ff'); e2.inputs[1].default_value = 1.6; tr = at.nodes.new('ShaderNodeBsdfTransparent'); mx = at.nodes.new('ShaderNodeMixShader'); o2 = at.nodes.new('ShaderNodeOutputMaterial')
    at.links.new(ml.outputs[0], mx.inputs[0]); at.links.new(tr.outputs[0], mx.inputs[1]); at.links.new(e2.outputs[0], mx.inputs[2]); at.links.new(mx.outputs[0], o2.inputs[0]); a.data.materials.append(am)
    return g, m, a
GL, GM, ATM = globe()
def setsun(prefix, date, hours):
    v = geo.sun_vec(date, hours)
    # the globe's longitudes are rotated by LON0 in ll(); rotate the sun vector the same way
    c, s = math.cos(math.radians(LON0)), math.sin(math.radians(LON0)); v = (v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2])
    for k, x in zip('xyz', v): GM.node_tree.nodes[prefix + k].outputs[0].default_value = x
T_IP = geo.sunrise_ist(geo.IP[1], geo.IP[0], UNIT)[0]; T_DG = geo.sunrise_ist(geo.DONG[1], geo.DONG[0], UNIT)[0]
setsun('B', UNIT, 5 + 26 / 60); setsun('C', UNIT, 5 + 53 / 60)        # fixed lines at the two displayed minutes
def setline(gold=0, ice=0, cur=0, width=.006):
    GM.node_tree.nodes['goldgain'].outputs[0].default_value = gold; GM.node_tree.nodes['icegain'].outputs[0].default_value = ice; GM.node_tree.nodes['curgain'].outputs[0].default_value = cur; GM.node_tree.nodes['LW'].outputs[0].default_value = width
def gcam(lon, lat, d, tilt=0., roll=0., shift=0.):
    """camera d units above surface point (lon,lat), tilted `tilt` rad toward the south, north-up"""
    Tn = ll(lon, lat); up = Tn.normalized(); east = Vector((0, 0, 1)).cross(up).normalized(); north = up.cross(east)
    P = Tn + d * (math.cos(tilt) * up - math.sin(tilt) * north); look(P, Tn, north)
# pins (gold = Indira Point / earlier, ice = Dong / later)
def pin(P, color):
    n = P.normalized(); bpy.ops.mesh.primitive_cylinder_add(radius=.012, depth=.32, location=P + n * .16); st = bpy.context.object; st.data.materials.append(emat(color))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.05, location=P + n * .34); hd = bpy.context.object; hd.data.materials.append(emat(color, 1, 1.2)); rot = n.to_track_quat('Z', 'Y').to_euler(); st.rotation_euler = rot
    rings = []
    for k in range(2):
        bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.035, major_segments=64, minor_segments=8, location=P + n * .02); r = bpy.context.object; r.rotation_euler = rot; unique_mat(r, color, .9, 1.2); r.scale = (.45, .45, .45); r['vis'] = False; rings.append(r)
    return st, hd, rings
PIN_IP = pin(IPV, GOLD); PIN_DG = pin(DGV, ICE)
def pulse(rings, t, t0, scale=.45, period=1.1, n=2):
    for k, r in enumerate(rings):
        if t0 is None: setalpha(r, 0); continue
        ph = ((t - t0) / period - k * .5)
        if ph < 0 or ph > 1.2: setalpha(r, 0); continue
        ph = min(ph, 1); r.scale = (scale * (.15 + ph), scale * (.15 + ph), scale * (.15 + ph)); setalpha(r, (1 - ph) * .9)
def pinvis(pn, on):
    for o in (pn[0], pn[1]): o['vis'] = bool(on)
    if not on:
        for r in pn[2]: setalpha(r, 0)
# ribbon between the pins along the surface (great-circle arc) with draw-on
def arc_curve(a, b, color, w=.035, lift=.05, npts=48, mat=None):
    cu = bpy.data.curves.new('arc', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); sp.points.add(npts - 1)
    for i in range(npts):
        k = i / (npts - 1); p = (a.normalized() * (1 - k) + b.normalized() * k).normalized() * (R + lift + .22 * math.sin(math.pi * k)); sp.points[i].co = (p.x, p.y, p.z, 1)
    cu.bevel_depth = w; cu.bevel_resolution = 2; cu.bevel_factor_end = 0.0; o = bpy.data.objects.new('arc', cu); sc.collection.objects.link(o); o.data.materials.append(mat or emat(color, 1, 2.0)); return o
RIB = arc_curve(IPV, DGV, GOLD, mat=emat('#ffd27a', 1, 1.1))
# world
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = lin('#050A1E'); w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
exec(open(HERE + '/sets.py').read())          # plate sets and the lighthouse set (kept in a second file for readability)
exec(open(HERE + '/scenes.py').read())
