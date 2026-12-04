"""Mahabharata ki ginti v2 -- a cinematic, lit, animated Blender film (creator feedback 2 Dec 2026: "Blender components should be animated
and have motion; cinematic, not a school-like study video"). Real free assets (Blendkit elephant with its walk, rigged horse driven by the
same walk, rigged warrior posed/marching by code), Nishita sky + real sun, ambientCG ground, wind banners, dust; EXR (Combined + Depth)
-> tools/post.py grade. One process renders one shot range; each frame is a pure function of t (= frame / 24).
usage: /usr/bin/python3 film2.py SHOT T0 T1 OUTDIR [samples] [--at t1,t2]"""
import sys, os, json, math, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
import bpy
from mathutils import Vector
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TM='):-1]); SEN = {s['id']: s for s in TM['sentences']}; WD = TM['words']; END = TM['end']
import re as _re
SKM = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ज़':'ज','क़':'क','ख़':'ख','ड़':'र','ई':'इ','ऊ':'उ','आ':'अ'}
def sk(t): t = _re.sub(r'[़्ँंःा-ौ।,.?!:;—\'" \-]', '', t); return ''.join(SKM.get(c, c) for c in t)
def C(sid, sub, nth=0):
    s = SEN[sid]; ks = [sk(x) for x in sub.split('|')]; n = 0
    for w in WD[s['k0']:s['k1'] + 1]:
        if any(k and (k in sk(w[0]) or k == w[0].strip()) for k in ks):
            if n == nth: return w[1]
            n += 1
    print('CUE MISS', sid, sub, file=sys.stderr); return (s['t0'] + s['t1']) / 2
def T0(sid): return SEN[sid]['t0']
def pop(t, a, d=.4): return ss((t - a) / d)
def ease(t, a, b): return ss((t - a) / max(1e-3, b - a))
# shot boundaries: a shot starts .25 s before its first sentence (the cut lands just before the words)
SHOT_SID = [('hook', 's1'), ('adi', 's2'), ('patti', 's3'), ('ladder', 's4'), ('totals', 's5'), ('army', 's6'), ('stri', 's8'), ('toll', 's9'), ('clash', 's11'), ('epic', 's12'), ('eighteen', 's14'), ('ask', 's15')]
def shot_range(name):
    st = [0.0] + [T0(s) - .25 for _, s in SHOT_SID[1:]] + [END]
    i = [n for n, _ in SHOT_SID].index(name); return st[i], st[i + 1]
META = {}
# ================================================================== shot: hook (army marching into the dawn)
def build_hook():
    sc = bpy.context.scene; S = {}
    sk_, sun_l, S['sun'] = sky(sun_el=3.5, sun_az=8, strength=.45, haze=0); ground(size=80000, scale=12000, disp=.5)
    wc, wa, _, wr = load('indian_warrior.blend', 'warrior'); lo, hi = bounds(wc); s = 1.8 / (hi[2] - lo[2])
    for o in wr: o.scale = (s,) * 3; o.rotation_euler = (0, 0, math.radians(180)); o.location = (0, 0, 0)
    warrior_setup(wa); S['wa'] = wa
    sp, _, _, spr = load('spear.blend', 'spear'); lo2, hi2 = bounds(sp); ssc = 2.6 / max(hi2 - lo2)
    for o in list(sp.objects): wc.objects.link(o); sp.objects.unlink(o)
    for o in spr: o.scale = (ssc,) * 3; o.parent = wa; o.parent_type = 'BONE'; o.parent_bone = 'c_hand_fk.r'; o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
    wc.instance_offset = (0, 0, 0); hide_master(wc); S['ranks'] = []
    for r in range(6):
        for c in range(7):
            e = instance(wc, name=f'w{r}{c}'); S['ranks'].append((e, (c - 3) * 1.25 + random.Random(r * 9 + c).uniform(-.15, .15), r * 1.6 + random.Random(c * 7 + r).uniform(-.2, .2)))
    ec, ea, eact, er = load('elephant.blend', 'elephant'); lo3, hi3 = bounds(ec); es = 3.3 / (hi3[2] - lo3[2])
    for o in er: o.scale = (es,) * 3; o.rotation_euler = (0, 0, math.radians(90))
    strip_anim(ea); S['ea'], S['eact'], S['er'] = ea, eact[0], er
    hc, ha, _, hr = load('draft_horse.blend', 'horse'); lo4, hi4 = bounds(hc); hs = 1.75 / (hi4[2] - lo4[2])
    for o in hr: o.scale = (hs,) * 3; o.rotation_euler = (0, 0, math.radians(-90)); o.location = (0, 0, 0)
    strip_anim(ha); S['ha'] = ha; hc.instance_offset = (0, 0, 0); hide_master(hc); S['horses'] = [instance(hc, name=f'h{i}') for i in range(3)]
    S['banners'] = [standard(-9 + i * 4.5, 26 + (i % 2) * 3, 5.5, ['#C8352A', '#D9B26A'][i % 2]) for i in range(5)]
    S['cam'] = camera(28, fstop=4.0, focus=9)
    return S
def upd_hook(S, t):
    a, b = shot_range('hook'); u = (t - a) / (b - a); march = 1.15
    warrior_pose(S['wa'], t, walk=1.0)
    for e, x, y in S['ranks']: e.location = (x, 6 + y + march * t, 0)
    quad_walk(S['ea'], S['eact'], t, 1.0)
    for o in S['er']: o.location = (-7.5 + 1.25 * t, 17, 0)
    quad_walk(S['ha'], S['eact'], t, 1.25, 9)
    for i, h in enumerate(S['horses']): h.location = (7.5 - 1.45 * t + 2.4 * i, 12 + 1.3 * i, 0)
    bpy.context.scene.frame_set(int(t * 24))                                 # wave modifiers follow the scene frame
    k = ease(t, a, b); aim(S['cam'], (lerp(1.6, .6, k), lerp(-3.0, 1.5, k), lerp(1.1, 2.4, k)), (lerp(.2, 0, k), 30, lerp(2.4, 2.0, k)))
    S['cam'].data.dof.focus_distance = lerp(8, 7, k)
    META.update(haze=.0025, haze_start=12, rays=.4, exposure=-.3, warm=.06, sat=1.12)
# ================================================================== shared units (masters at the origin, hidden; placed by instances)
def units(S, spear=True, warrior=True, horse=True, elephant=True):
    if warrior:
        wc, wa, _, wr = load('indian_warrior.blend', 'warrior'); lo, hi = bounds(wc); sc_ = 1.8 / (hi[2] - lo[2])
        for o in wr: o.scale = (sc_,) * 3; o.location = (0, 0, -.04)
        warrior_setup(wa); S['wa'] = wa; S['wc'] = wc
        if spear:
            sp, _, _, spr = load('spear.blend', 'spear'); lo2, hi2 = bounds(sp); ssc = 2.6 / max(hi2 - lo2)
            for o in list(sp.objects): wc.objects.link(o); sp.objects.unlink(o)
            for o in spr: o.scale = (ssc,) * 3; o.parent = wa; o.parent_type = 'BONE'; o.parent_bone = 'c_hand_fk.r'; o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
        wc.instance_offset = (0, 0, 0); hide_master(wc)
    if horse:
        hc, ha, _, hr = load('draft_horse.blend', 'horse'); lo, hi = bounds(hc); hs = 1.75 / (hi[2] - lo[2])
        for o in hr: o.scale = (hs,) * 3; o.location = (0, 0, 0)
        strip_anim(ha); S['ha'] = ha; S['hc'] = hc; hc.instance_offset = (0, 0, 0); hide_master(hc)
    if elephant:
        ec, ea, eact, er = load('elephant.blend', 'elephant'); lo, hi = bounds(ec); es = 3.3 / (hi[2] - lo[2])
        for o in er: o.scale = (es,) * 3; o.location = (0, 0, 0)
        strip_anim(ea); S['ea'] = ea; S['ec'] = ec; S['eact'] = eact[0]; ec.instance_offset = (0, 0, 0); hide_master(ec)
    return S
def patti_collection(S, name='patti', spin=0.0):
    """one patti as a collection of instances: chariot + elephant at the back, 3 horses, 5 foot soldiers in front (facing -Y), 6 x 5 m"""
    col = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(col)
    def put(src, x, y, rz):
        e = bpy.data.objects.new('p_' + src.name, None); e.instance_type = 'COLLECTION'; e.instance_collection = src; col.objects.link(e); e.location = (x, y, 0); e.rotation_euler = (0, 0, rz); return e
    put(S['ec'], -1.6, 1.6, math.radians(-90)); put(S['rc'], 1.2, 1.7, math.radians(-90))
    for k in range(3): put(S['hc'], -1.8 + k * 1.8, 0, math.radians(-90))
    for k in range(5): put(S['wc'], -2.0 + k * 1.0, -1.6, 0)
    hide_master(col); return col
def ratha_collection(S):
    root, wheels = build_ratha('ratha_m'); col = bpy.data.collections.new('ratha'); bpy.context.scene.collection.children.link(col)
    def walk(o):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
        for ch in o.children: walk(ch)
    walk(root); root.scale = (1.2,) * 3; hide_master(col); S['rc'] = col; S['rwheels'] = wheels; return col
def grid_cells(n, cell):
    k = math.ceil(math.sqrt(n)); pts = sorted(((i - (k - 1) / 2) * cell, (j - (k - 1) / 2) * cell) for i in range(k) for j in range(k))
    pts.sort(key=lambda p: (round(math.hypot(*p), 3), math.atan2(p[1], p[0]))); return pts[:n]
def patti_proxy(S):
    """same footprint and colours as one patti, as 10 boxes: used where a patti is a few pixels wide (keeps 21,870 pattis inside 15 GB)"""
    col = bpy.data.collections.new('pattiLo'); bpy.context.scene.collection.children.link(col)
    def box(x, y, sx, sy, sz, m):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (sx, sy, sz); o.location = (x, y, sz / 2); o.data.materials.append(m)
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    grey, wood, brown, man = mat_pbr('lo_e', '#6E6A66', .8), mat_pbr('lo_r', '#7A4A26', .6), mat_pbr('lo_h', '#5A3A24', .7), mat_pbr('lo_w', '#3A2A22', .7)
    box(-1.6, 1.6, 1.4, 3.4, 3.0, grey); box(1.2, 1.7, 1.6, 2.2, 1.6, wood)
    for k in range(3): box(-1.8 + k * 1.8, 0, .5, 2.2, 1.6, brown)
    for k in range(5): box(-2.0 + k * 1.0, -1.6, .45, .35, 1.8, man)
    hide_master(col); return col
def block_collection(S, n, cell, name, src=None):
    col = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(col)
    for (x, y) in grid_cells(n, cell):
        e = bpy.data.objects.new('b', None); e.instance_type = 'COLLECTION'; e.instance_collection = src or S['patti']; col.objects.link(e); e.location = (x, y, 0)
    hide_master(col); return col
# ================================================================== adi: palm leaves by diya light
def build_adi():
    S = {}; _, sd, _ = sky(-8, 40, strength=.02, haze=0); sd.energy = 0
    wn = bpy.context.scene.world.node_tree; [wn.links.remove(l) for l in list(wn.links) if l.to_node.type == 'BACKGROUND']; wn.nodes['Background'].inputs[0].default_value = (.002, .0015, .001, 1)
    wl = bpy.data.lights.new('warm', 'AREA'); wl.energy = 25; wl.size = .6; wl.color = (1, .6, .3); wo = bpy.data.objects.new('warm', wl); bpy.context.scene.collection.objects.link(wo); wo.location = (.9, -.6, .55); wo.rotation_euler = (math.radians(55), 0, math.radians(55))
    tb = bpy.data.objects.new('t', None); bpy.ops.mesh.primitive_plane_add(size=24); tbl = bpy.context.object; tbl.data.materials.append(mat_pbr('table', '#5A3820', .45, tex=WOODTEX, scale=.8))
    S['leaves'] = []
    for i in range(9):
        lf = palm_leaf(i, hi=True, length=1.0); lf.location = (0, -.11 * i + .45, .006 + .004 * (9 - i)); lf.rotation_euler = (0, 0, math.radians(random.Random(i).uniform(-2.5, 2.5))); S['leaves'].append(lf)
    S['flame'], S['fire'] = diya((.42, -.42, .0), 1.6)
    moon = bpy.data.lights.new('m', 'AREA'); moon.energy = 8; moon.size = 3; moon.color = (.55, .65, 1); mo = bpy.data.objects.new('m', moon); bpy.context.scene.collection.objects.link(mo); mo.location = (-2, 2, 3); mo.rotation_euler = (.6, -.5, 0)
    S['cam'] = camera(50, fstop=1.8, focus=.6); return S
def upd_adi(S, t):
    a, b = shot_range('adi'); k = ease(t, a, b); at = C('s2', 'अक्षौहिणी|अक्षा'); lift = back_out(pop(t, at - .35, .9))
    top = S['leaves'][0]; top.location.z = .05 + .09 * lift; top.rotation_euler.x = math.radians(-18 * lift); top.location.y = .45 + .06 * lift
    fl = 1 + .18 * math.sin(t * 23) * math.sin(t * 7.3 + 1); S['fire'].data.energy = 56 * fl; S['flame'].scale.z = 2.4 * (1 + .1 * math.sin(t * 19))
    aim(S['cam'], (lerp(-.1, .05, k), lerp(-1.05, -.85, k), lerp(.42, .34, k)), (lerp(.05, .12, k), lerp(.05, .2, k), .03)); S['cam'].data.dof.focus_distance = lerp(1.15, .98, k)
    META.update(haze=0, rays=0, exposure=.55, warm=.08, teal=0, bloom=.35, vig=.45, contrast=1.1)
def back_out(x):
    x = max(0., min(1., x)); c = 1.4; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
# ================================================================== patti: one unit assembles on its words, camera orbits
def build_patti():
    S = {}; S['skyn'], _, S['sun'] = sky(sun_el=3.5, sun_az=195, strength=.35, haze=0); ground(size=600000, scale=90000)
    units(S); ratha_collection(S)
    S['rat'] = instance(S['rc'], name='r'); S['ele'] = instance(S['ec'], name='e'); S['hor'] = [instance(S['hc'], name=f'h{k}') for k in range(3)]; S['war'] = [instance(S['wc'], name=f'w{k}') for k in range(5)]
    S['flags'] = [standard(-8 + 4 * k, 9 + (k % 2) * 2, 5, ['#C8352A', '#D9B26A'][k % 2]) for k in range(5)]
    S['cam'] = camera(32, fstop=3.2, focus=10); return S
def upd_patti(S, t):
    a, b = shot_range('patti'); k = ease(t, a, b); bpy.context.scene.frame_set(int(t * 24))
    cR, cE, cH, cW = C('s3', 'रथ|रत'), C('s3', 'हाथी|हाती'), C('s3', 'घोड़े|गोड़े|घोड़'), C('s3', 'पैदल|पाइडल')
    u = ease(t, cR - .9, cR + .5); S['rat'].location = (lerp(-14, 1.2, u), 1.7, 0); S['rat'].rotation_euler = (0, 0, 0)
    for w in S['rwheels']: w.rotation_euler = (0, -(S['rat'].location.x + 14) / .6, 0)
    u = ease(t, cE - 1.4, cE + .6); S['ele'].location = (lerp(14, -1.6, u), 1.6, 0); S['ele'].rotation_euler = (0, 0, math.radians(-90)); quad_walk(S['ea'], S['eact'], t if u < 1 else cE + .6, 1.0)
    u = ease(t, cH - 1.0, cH + .7); quad_walk(S['ha'], S['eact'], t if u < 1 else cH + .7, 1.5, 11)
    for j, h in enumerate(S['hor']): h.location = (lerp(-12 - 2 * j, -1.8 + j * 1.8, u), 0, 0); h.rotation_euler = (0, 0, math.radians(90))
    u = ease(t, cW - 1.2, cW + .8); warrior_pose(S['wa'], t, walk=1.0 - ease(t, cW + .5, cW + 1.0))
    for j, w in enumerate(S['war']): w.location = (-2.0 + j * 1.0, lerp(-14, -1.6, u), 0); w.rotation_euler = (0, 0, 0)
    ang = math.radians(lerp(-30, 26, k)); r = lerp(15, 12, k); aim(S['cam'], (r * math.sin(ang), r * math.cos(ang), lerp(3.8, 2.6, k)), (0, -.5, 1.2)); S['cam'].data.dof.focus_distance = r
    META.update(haze=.0022, haze_start=16, rays=.45, exposure=-.3, warm=.07, contrast=1.3, sat=1.15)
# ================================================================== ladder: x3 seven times, then x10 -- the formation multiplies, camera cranes to the sky
def build_ladder():
    S = {}; S['skyn'], _, S['sun'] = sky(sun_el=4.0, sun_az=10, strength=.35, haze=0); ground(size=600000, scale=90000, disp=1.0)
    units(S); ratha_collection(S); S['patti'] = patti_collection(S)
    S['cells'] = grid_cells(2187, 8.0); S['inst'] = []
    for (x, y) in S['cells']:
        e = bpy.data.objects.new('pi', None); e.instance_type = 'COLLECTION'; e.instance_collection = S['patti']; bpy.context.scene.collection.objects.link(e); e.location = (x, y, -50); S['inst'].append(e)
    S['blk'] = block_collection(S, 2187, 8.0, 'blk2187', src=patti_proxy(S)); S['blocks'] = [instance(S['blk'], (-1 if False else 0, 0, -400), name=f'B{k}') for k in range(10)]
    S['cam'] = camera(30); return S
def upd_ladder(S, t):
    a, b = shot_range('ladder'); t3a = C('s4', 'तीन'); t3b = C('s4', 'और') - .15; t10 = C('s4', 'दस'); dt = (t3b - t3a) / 7
    st = 0 if t < t3a else min(7, int((t - t3a) / dt) + 1); n = 3 ** st
    prev = 3 ** max(0, st - 1); ts = t3a + (st - 1) * dt; rise = ease(t, ts, ts + .45) if st > 0 else 1
    tenx = ease(t, t10 - .1, t10 + 1.0)
    for i, e in enumerate(S['inst']):
        if tenx > .02 or i >= n: e.location.z = -60; continue
        e.location.z = 0 if i < prev else lerp(-9, 0, rise)
    span = 8.0 * math.sqrt(max(n, 1)); h = lerp(span * 1.05 + 10, span * 1.05 + 10, 1)
    for k, B in enumerate(S['blocks']):
        if tenx <= .02: B.location.z = -400; continue
        gx, gy = (k % 5 - 2) * 390, (.5 if k < 5 else -.5) * 400; B.location = (gx * tenx, gy * tenx, 0 if k == 0 else lerp(-30, 0, ease(t, t10 + k * .06, t10 + k * .06 + .5)))
    hcam = span * 1.15 + 12; hs = ease(t, a, t3a + .3); hcam = lerp(12, hcam, max(hs, .0)) if t < t3a + .3 else hcam
    p0 = Vector((0, -hcam * 1.25, hcam * .62)); p1 = Vector((0, -2100, 420)); aim(S['cam'], p0.lerp(p1, tenx), Vector((0, hcam * .15, 0)).lerp(Vector((0, 250, 0)), tenx))
    META.update(haze=.00006, haze_start=200, rays=0, exposure=-.35, warm=.08, contrast=1.38, sat=1.15)   # sun sits below the frame here: no rays, light haze (the first grade washed the field out)
# ================================================================== totals: four pillars rise 1 : 1 : 3 : 5, each carrying its unit
def build_totals():
    S = {}; S['skyn'], _, S['sun'] = sky(sun_el=3.5, sun_az=12, strength=.35, haze=0); ground(size=600000, scale=90000)
    units(S); ratha_collection(S); S['pil'] = []
    for j, (unit, m) in enumerate((('rc', 1), ('ec', 1), ('hc', 3), ('wc', 5))):
        p = stone_pillar(1, 1.7 if unit in ('rc', 'ec') else 1.3); p.location = (j * 7.0 - 10.5, 0, 0); u = instance(S[unit], name='u' + unit)
        S['pil'].append((p, u, m, unit))
    S['flags'] = [standard(-16 + 8 * k, 14, 6, ['#C8352A', '#D9B26A'][k % 2]) for k in range(5)]
    S['cam'] = camera(26, fstop=5.6, focus=22); return S
def upd_totals(S, t):
    a, b = shot_range('totals'); k = ease(t, a, b); bpy.context.scene.frame_set(int(t * 24)); cues = [C('s5', 'रथ|रत'), C('s5', 'हाथी|हाती'), C('s5', 'घोड़े|गोड़े|घोड़'), C('s5', 'पैदल')]
    quad_walk(S['ea'], S['eact'], t * .25, 1.0); quad_walk(S['ha'], S['eact'], t * .25, 1.0, 20); warrior_pose(S['wa'], t, walk=0)
    for (p, u, m, unit), c in zip(S['pil'], cues):
        g = ease(t, c - .35, c + .45); h = .05 + 2.2 * m * g; p.scale.z = h; sh = .03 * math.sin(t * 40) * (1 - g) * (g > .01)
        p.location.x += 0; u.location = (p.location.x + sh, 0, h); u.rotation_euler = (0, 0, math.radians({'rc': 0, 'ec': 180, 'hc': 180, 'wc': 0}[unit] - 90 + (90 if unit == 'wc' else 0)))
    x = lerp(-11, 0, k); aim(S['cam'], (x, lerp(-21, -34, k), lerp(2.0, 9.0, k)), (x * .5, 0, lerp(2.5, 6.0, k)))
    META.update(haze=.0016, haze_start=28, rays=.55, exposure=-.3, warm=.08, contrast=1.3, sat=1.15)
# ================================================================== army: 18 akshauhinis rise across the plain (aerial)
def build_army():
    S = {}; S['skyn'], _, S['sun'] = sky(sun_el=3.5, sun_az=20, strength=.35, haze=0); ground(size=600000, scale=90000, disp=1.2)
    units(S); ratha_collection(S); S['patti'] = patti_collection(S); S['blk'] = block_collection(S, 400, 8.0, 'blk400')
    S['B'] = []
    for side in (-1, 1):
        for k in range(9):
            r, c = divmod(k, 3); e = instance(S['blk'], name='A'); S['B'].append((e, ((c - 1) * 230, side * (260 + r * 220))))
    S['flags'] = [standard(-300 + 75 * k, 0, 9, ['#C8352A', '#D9B26A'][k % 2]) for k in range(9)]
    for p, bn in S['flags']: p.scale = (4, 4, 4); bn.scale = (4, 4, 4); bn.location.z = 9 * 4 - 1.15 * 4; bn.location.x = p.location.x
    S['cam'] = camera(24); return S
def upd_army(S, t):
    a, b = shot_range('army'); k = ease(t, a, b); bpy.context.scene.frame_set(int(t * 24)); a18 = C('s6', 'अठारह|18')
    for j, (e, (x, y)) in enumerate(S['B']):
        g = ease(t, a18 - .6 + j * .09, a18 - .2 + j * .09); e.location = (x, y, lerp(-25, 0, g))
    ang = math.radians(lerp(-24, 12, k)); r = lerp(750, 1300, k); hgt = lerp(70, 230, k)
    aim(S['cam'], (r * math.sin(ang), -r * math.cos(ang), hgt), (0, 0, 0))
    META.update(haze=.00025, haze_start=250, rays=.5, exposure=-.25, warm=.08, contrast=1.32, sat=1.15)
# ================================================================== stri: night after the war
def build_stri():
    S = {}; _, sd, _ = sky(-4, 60, strength=.06, haze=0); sd.energy = 0; ground(size=400, scale=70)
    root, wheels = build_ratha('broken'); root.location = (1.0, 5, -.2); root.rotation_euler = (math.radians(14), math.radians(-8), math.radians(30))
    w = wheels[1]; w.parent = None; w.location = (-1.4, 3.6, .06); w.rotation_euler = (math.radians(86), 0, math.radians(20))
    bn = banner_cloth(1.4, 2.4, '#7A1F18'); bn.location = (-2.2, 7, .05); bn.rotation_euler = (math.radians(4), 0, math.radians(-20)); bn.modifiers['w'].height = .03
    sp, _, _, spr = load('spear.blend', 'spear'); lo, hi = bounds(sp); s = 2.6 / max(hi - lo)
    for o in spr: o.scale = (s,) * 3; o.location = (2.6, 3.2, .9); o.rotation_euler = (math.radians(12), math.radians(14), 0)
    S['fl'], S['fire'] = diya((.2, 1.6, .03), 2.2)
    moon = bpy.data.lights.new('m', 'SUN'); moon.energy = .35; moon.color = (.55, .65, 1); mo = bpy.data.objects.new('m', moon); bpy.context.scene.collection.objects.link(mo); mo.rotation_euler = (.9, .3, .8)
    fires = bpy.data.lights.new('f', 'POINT'); fires.energy = 900; fires.color = (1, .45, .15); fo = bpy.data.objects.new('f', fires); bpy.context.scene.collection.objects.link(fo); fo.location = (6, 22, 2)
    S['emb'] = embers(160); S['cam'] = camera(35, fstop=2.2, focus=5); return S
def upd_stri(S, t):
    a, b = shot_range('stri'); k = ease(t, a, b); bpy.context.scene.frame_set(int(t * 24)); embers_at(S['emb'], t, 1, 2, 7)
    fl = 1 + .2 * math.sin(t * 21) * math.sin(t * 6.1 + 2); S['fire'].data.energy = 12 * fl
    aim(S['cam'], (lerp(-1.0, -.3, k), lerp(-3.2, -1.4, k), lerp(.55, .75, k)), (.2, 4.5, .6)); S['cam'].data.dof.focus_distance = lerp(5.5, 4.0, k)
    META.update(haze=.012, haze_start=8, haze_col=[.35, .4, .6], rays=0, exposure=.75, warm=.04, teal=.1, bloom=.4, vig=.5)
# ================================================================== toll: one army block vs a 421-block red column rising into the sky
def build_toll(clash=False):
    S = {}; S['skyn'], _, S['sun'] = sky(sun_el=4, sun_az=240, strength=.4, haze=0); ground(size=8e6, scale=1.2e6, disp=2)   # the camera climbs 42 km: the plain must reach past its horizon
    units(S); ratha_collection(S); S['patti'] = patti_collection(S); S['blk'] = block_collection(S, 144, 8.0, 'blk144'); S['one'] = instance(S['blk'], (-140, 0, 0), name='one')
    S['flags'] = [standard(-190 + 25 * k, -60, 9, ['#C8352A', '#D9B26A'][k % 2]) for k in range(5)]
    for p, bn in S['flags']: p.scale = (2.5, 2.5, 2.5); bn.scale = (2.5, 2.5, 2.5); bn.location.z = 22.5 - 2.9
    rm = mat_pbr('red', '#B8231A', .35, emit='#FF3A1A', estr=.35)
    bpy.ops.mesh.primitive_cube_add(size=1); c = bpy.context.object; c.scale = (96, 96, 96); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for v in c.data.vertices: v.co.z += 48
    bv = c.modifiers.new('bv', 'BEVEL'); bv.width = 3; ar = c.modifiers.new('ar', 'ARRAY'); ar.use_relative_offset = False; ar.use_constant_offset = True; ar.constant_offset_displace = (0, 0, 100); ar.count = 1
    c.data.materials.append(rm); c.location = (120, 0, 0); S['col'] = c
    bpy.ops.mesh.primitive_cube_add(size=96); d = bpy.context.object; d.data.materials.append(rm); S['drop'] = d          # the next block falling onto the stack
    gl = bpy.data.lights.new('redglow', 'POINT'); gl.energy = 5e5; gl.color = (1, .25, .1); go = bpy.data.objects.new('redglow', gl); bpy.context.scene.collection.objects.link(go); go.location = (60, -80, 60)
    S['leaves'] = [palm_leaf(k, length=1.0) for k in range(10)] if clash else []
    S['cam'] = camera(24 if not clash else 26); S['cam'].data.clip_start = 1; S['cam'].data.clip_end = 2e7; return S   # 3 km default clip hid the plain under a 42 km climb
def upd_toll(S, t):
    a, b = shot_range('toll'); bpy.context.scene.frame_set(int(t * 24)); tb = C('s9', 'करोड़|करोड')
    g = ease(t, tb - .2, b - .4); n = max(1, int(1 + 420 * g ** 1.7)); S['col'].modifiers['ar'].count = n; top = 100 * n
    ph = (t * 6) % 1; S['drop'].location = (120, 0, top + 48 + (1 - ph) ** 2 * 380); S['drop'].hide_render = n >= 421
    pre = ease(t, a, tb); up = ease(t, tb - .1, b - .2)
    if t < tb:
        aim(S['cam'], (lerp(-330, -280, pre), lerp(-250, -210, pre), lerp(22, 30, pre)), (lerp(-140, -60, pre), 0, lerp(6, 30, pre)))
    else:
        H = top + 96; ang = math.radians(lerp(-35, -10, up)); dist = lerp(330, 420, up); cz = max(30, H - 260)      # ride up beside the stack, just under its top
        aim(S['cam'], (120 + dist * math.sin(ang), -dist * math.cos(ang), cz), (120, 0, cz + lerp(60, 140, up)))
    META.update(haze=.00008, haze_start=500, rays=.35, exposure=-.15, warm=.07, contrast=1.25)
def upd_clash(S, t):
    a, b = shot_range('clash'); k = ease(t, a, b); bpy.context.scene.frame_set(int(t * 24)); S['col'].modifiers['ar'].count = 421; S['drop'].hide_render = True
    ang = math.radians(lerp(-62, 38, k)); r = lerp(260, 200, k); cx = -10
    aim(S['cam'], (cx + r * math.sin(ang), -r * math.cos(ang), lerp(18, 34, k)), (cx, 0, lerp(55, 160, k)))
    cp = S['cam'].location; fwd = (Vector((cx, 0, 90)) - cp).normalized(); side = fwd.cross(Vector((0, 0, 1))).normalized()
    for j, lf in enumerate(S['leaves']):
        u = ((t - a) * .55 + j / 10) % 1.0; base = cp + fwd * (5 + (j % 4) * 1.6)
        lf.location = base + side * lerp(-4, 4, u) + Vector((0, 0, lerp(1.6, -1.4, u) + .4 * math.sin(u * 8 + j)))
        lf.rotation_euler = (u * 7 + j, u * 4 + j * .5, u * 3)
    META.update(haze=.00008, haze_start=500, rays=.4, exposure=-.15, warm=.08, contrast=1.25)
# ================================================================== epic: wind lifts the leaves by diya light
def build_epic():
    return build_adi()
def upd_epic(S, t):
    a, b = shot_range('epic'); k = ease(t, a, b)
    for i, lf in enumerate(S['leaves']):
        g = ease(t, a + .6 + i * .32, a + 1.6 + i * .32) - ease(t, b - 2.2 + i * .05, b - .8 + i * .05) * .9
        lf.location.z = .006 + .004 * (9 - i) + .12 * g; lf.rotation_euler.x = math.radians(-35 * g * (1 + .3 * math.sin(t * 3 + i)))
    fl = 1 + .25 * math.sin(t * 27) * math.sin(t * 5.3 + 1); S['fire'].data.energy = 56 * fl
    aim(S['cam'], (lerp(.25, -.1, k), lerp(-.75, -.55, k), lerp(.95, .7, k)), (lerp(.1, 0, k), .12, .03)); S['cam'].data.dof.focus_distance = lerp(1.25, .95, k)
    META.update(haze=0, rays=0, exposure=.55, warm=.08, teal=0, bloom=.38, vig=.45, contrast=1.1)
# ================================================================== eighteen: 18 standards rise, 18 armies appear, 18 leaves fly past
def build_eighteen():
    S = build_army(); S['std'] = []
    for k in range(18):
        p, bn = standard(-110 + 13 * k, -880, 10, ['#C8352A', '#D9B26A'][k % 2]); p.scale = (5, 5, 5); bn.scale = (5, 5, 5); S['std'].append((p, bn))
    S['lv'] = [palm_leaf(k, length=1.0) for k in range(18)]; return S
def upd_eighteen(S, t):
    a, b = shot_range('eighteen'); k = ease(t, a, b); bpy.context.scene.frame_set(int(t * 24))
    cd, ca, cp = C('s14', 'दिन'), C('s14', 'अक्षौहिणी|अक्षाहिनी|अक्षा'), C('s14', 'पर्व')
    for j, (p, bn) in enumerate(S['std']):
        g = ease(t, a + .25 + j * .12, a + .6 + j * .12); p.location.z = lerp(-30, 12.5, g)  # the 18 standards rise one by one while the voice says "18 ka khel dekhiye" (no empty field); bn.location = (p.location.x, p.location.y, p.location.z + 12.5 - 2.9)
    for j, (e, (x, y)) in enumerate(S['B']):
        g = ease(t, ca - .3 + j * .045, ca + .2 + j * .045); e.location = (x, y, lerp(-25, 0, g))
    aim(S['cam'], (lerp(-60, 60, k), lerp(-1150, -1050, k), lerp(60, 230, k)), (lerp(-40, 40, k), 0, lerp(30, 0, k))); cp_ = S['cam'].location  # crane up behind the standards: all 18 armies in frame
    for j, lf in enumerate(S['lv']):
        u = (t - (cp - .3 + j * .05)) / 1.1
        if u <= 0 or u >= 1: lf.location = (0, 0, -500); continue
        lf.location = cp_ + Vector((lerp(-6, 6, u) + math.sin(j) * 1.5, 9 + (j % 5), lerp(2.5, -1.5, u) + math.cos(j * 1.7) * 1.2)); lf.rotation_euler = (u * 6 + j, u * 3, j)
    META.update(haze=.00008, haze_start=500, rays=.4, exposure=-.3, warm=.08, contrast=1.32, sat=1.15)
# ================================================================== ask: a lone warrior on the ridge at sunset
def build_ask():
    S = {}; S['skyn'], _, S['sun'] = sky(sun_el=1.5, sun_az=12, strength=.4, haze=0); ground(size=80000, scale=12000, disp=1.0)
    units(S, horse=False, elephant=False); S['w'] = instance(S['wc'], (0, 6, .3), math.radians(180), name='lone')
    S['flag'] = standard(1.4, 6.4, 4.6, '#C8352A'); S['cam'] = camera(30, fstop=4, focus=8); return S
def upd_ask(S, t):
    a, b = shot_range('ask'); k = ease(t, a, b); bpy.context.scene.frame_set(int(t * 24)); warrior_pose(S['wa'], t, walk=0)
    aim(S['cam'], (lerp(-.8, 1.5, k), lerp(-1.5, -6, k), lerp(1.2, 4.5, k)), (.3, 30, lerp(2.4, 3.5, k))); S['cam'].data.dof.focus_distance = lerp(7.5, 12, k)
    META.update(haze=.002, haze_start=14, rays=.55, exposure=-.35, warm=.08)
SHOTS = {'hook': (build_hook, upd_hook), 'adi': (build_adi, upd_adi), 'patti': (build_patti, upd_patti), 'ladder': (build_ladder, upd_ladder),
         'totals': (build_totals, upd_totals), 'army': (build_army, upd_army), 'stri': (build_stri, upd_stri), 'toll': (build_toll, upd_toll),
         'clash': (lambda: build_toll(True), upd_clash), 'epic': (build_epic, upd_epic), 'eighteen': (build_eighteen, upd_eighteen), 'ask': (build_ask, upd_ask)}

def render_range(name, t0, t1, out, samples):
    sc = setup(540, 960, samples); exr_setup(); random.seed(1)
    S = SHOTS[name][0](); os.makedirs(out, exist_ok=True)
    for i in range(int(round(t0 * 24)), int(round(t1 * 24))):
        p = f'{out}/f{i:05d}.exr'
        if os.path.exists(p): continue
        t = i / 24; META.clear(); SHOTS[name][1](S, t); bpy.context.view_layer.update()
        if 'sun' in S: META['sun'] = list(sun_uv(S['cam'], S['sun']))[:2]
        t1_ = time.time(); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        json.dump(META, open(p[:-4] + '.json', 'w')); print('frame', i, name, round(time.time() - t1_, 1), flush=True)
if __name__ == '__main__':
    name = sys.argv[1]
    if '--at' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--at') + 1].split(',')]; out = sys.argv[2]; smp = int(sys.argv[3]); rw = int(os.environ.get('RW', 540))
        sc = setup(rw, rw * 16 // 9, smp); exr_setup(); random.seed(1); S = SHOTS[name][0](); os.makedirs(out, exist_ok=True)
        for t in ts:
            META.clear(); SHOTS[name][1](S, t); bpy.context.view_layer.update(); META['sun'] = list(sun_uv(S['cam'], S['sun']))[:2] if 'sun' in S else None
            if META['sun'] is None: META.pop('sun')
            i = int(round(t * 24)); p = f'{out}/f{i:05d}.exr'; t1_ = time.time(); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
            json.dump(META, open(p[:-4] + '.json', 'w')); print('frame', i, name, round(time.time() - t1_, 1), flush=True)
    else:
        a, b = shot_range(name); t0 = float(sys.argv[2]) if sys.argv[2] != '-' else a; t1 = float(sys.argv[3]) if sys.argv[3] != '-' else b
        render_range(name, t0, t1, sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 12)
