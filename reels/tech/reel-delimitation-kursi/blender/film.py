# Delimitation reel film: one Blender world (board + sets), every frame a pure function of t, timing from audio/timeline.json.
# usage: /usr/bin/python3 film.py START END FPS OUTDIR [W H SAMP]      (frames START..END-1 of the global frame list at FPS)
import sys, os, math, random, time, json, bpy, bmesh
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(R, '..', '..', '..', 'scripts')); import blender_text as BT
F0, F1, FPS, OUT = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
W = int(sys.argv[5]) if len(sys.argv) > 5 else 720; H = int(sys.argv[6]) if len(sys.argv) > 6 else 1280; SAMP = int(sys.argv[7]) if len(sys.argv) > 7 else 16
os.makedirs(OUT, exist_ok=True)
# ---------------- timing (voice) ----------------
TLP = os.environ.get('TL', R + '/audio/timeline.json'); SJ = json.load(open(R + '/script.json'))['sentences']
if os.path.exists(TLP): TLs = {s['id']: s for s in json.load(open(TLP))['sentences']}
else:
    TLs = {}; t = 0.0
    for s in SJ:
        n = len(s['B'].split()); d = n / 2.9; ws = s['B'].split(); TLs[s['id']] = dict(start=t, end=t + d, words=[[w, t + d * i / n, t + d * (i + 1) / n] for i, w in enumerate(ws)]); t += d + s.get('pause_after', .5)
def ST(i): return TLs[f's{i}']['start']
def EN(i): return TLs[f's{i}']['end']
def WS(i, frag, k=0):
    ws = [w for w in TLs[f's{i}']['words'] if any(f in w[0] for f in frag.split('|'))]
    return ws[min(k, len(ws) - 1)][1] if ws else ST(i)
DUR = EN(17) + 3.2                                            # end card holds 3.2 s after the last word
# scenes (index = first sentence)
SC = dict(hook=ST(1), n543=ST(2), rule=ST(3), freeze=ST(4), pop=ST(5), proj=ST(6), plus=ST(8), votes=ST(10), women=ST(12), lines=ST(14), law=ST(16), cta=ST(17))
# ---------------- helpers ----------------
def lin(h): h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]; return [((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c] + [1]
def ss(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def eo(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def lerp(a, b, u): return a + (b - a) * u
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'AgX'; sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100; BT.init(1080, 1920)
def mat(c, r=.5, metal=0, trans=0, ior=1.45):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(c); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = metal
    if trans: b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = ior
    return m
M = dict(old=mat('#c8ccd1', .32, 1), new=mat('#8fd0d4', .08, 0, .85), wom=mat('#d4521c', .45), brass=mat('#d2b07a', .3, 1), walnut=mat('#5b3a26', .55), tile=mat('#3a3f46', .45), floor=mat('#c9c3b9', .8),
         ghost=mat('#d4521c', .3), ink=mat('#1c1d20', .6), pale=mat('#ece2cf', .6), brick=mat('#c7503a', .55), ice=mat('#bfe6ee', .05, 0, 1.0, 1.31), cream=mat('#f1ead9', .5))
def box(sz, loc, m, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = sz; o.data.materials.append(m); return o
def setm(o, m):
    if len(o.material_slots) == 0: o.data.materials.append(m)
    o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = lin('#c9c3b9'); bg.inputs[1].default_value = 1.0; nt.links.new(bg.outputs[0], nt.nodes.new('ShaderNodeOutputWorld').inputs[0])
box((900, 900, .1), (0, 0, -.55), M['floor'])
cam_d = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cam_d); sc.collection.objects.link(cam); sc.camera = cam; cam_d.shift_y = -0.11
def light(kind, e, loc, rot, size=8, col=(1, 1, 1)):
    d = bpy.data.lights.new('l', kind); d.energy = e; d.color = col
    if kind == 'AREA': d.size = size
    if kind == 'SUN': d.angle = .06
    o = bpy.data.objects.new('l', d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = cam; return o
light('SUN', 4.0, (0, 0, 0), (math.radians(35), math.radians(-12), math.radians(-25)), col=(1, .93, .82))
light('AREA', 500, (-5, 4, 6), (math.radians(20), math.radians(-30), 0), 8, (.75, .88, 1)); light('AREA', 350, (0, -2, 4), (0, 0, 0), 10)
# ---------------- chair + board ----------------
def chair_mesh():
    bm = bmesh.new()
    def add(sx, sy, sz, x, y, z):
        r = bmesh.ops.create_cube(bm, size=1); vs = r['verts']; bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=vs); bmesh.ops.translate(bm, vec=(x, y, z), verts=vs)
    add(.8, .8, .12, 0, 0, .5); add(.8, .12, .9, 0, -.34, .95)
    for x in (-.32, .32):
        for y in (-.32, .32): add(.1, .1, .5, x, y, .24)
    me = bpy.data.meshes.new('chair'); bm.to_mesh(me); bm.free(); return me
CH = chair_mesh()
TILES = "JK 5 0 5/8 LA 6 0 1/2 CH 4 0 1/2 PB 4 1 13/20 HP 5 1 4/6 HR 4 2 10/15 UK 5 2 5/8 RJ 3 3 25/38 DL 4 3 7/11 UP 5 3 80/120 BR 6 3 40/60 SK 7 3 1/2 ML 8 3 2/3 AR 9 3 2/3 GJ 2 4 26/39 MH 3 4 48/72 MP 4 4 29/44 CG 5 4 11/17 JH 6 4 14/21 WB 7 4 42/63 AS 8 4 14/21 NL 9 4 1/2 DD 2 5 2/3 GA 3 5 2/3 TS 5 5 17/26 OD 6 5 21/32 TR 8 5 2/3 MN 9 5 2/3 KA 4 6 28/42 AP 5 6 25/38 MZ 8 6 1/2 LD 3 7 1/2 KL 4 7 20/30 TN 5 7 39/59 PY 6 7 1/2 AN 8 8 1/2".split()
TL = [(TILES[i], int(TILES[i+1]), int(TILES[i+2]), *map(int, TILES[i+3].split('/'))) for i in range(0, len(TILES), 4)]
assert sum(t[3] for t in TL) == 543 and sum(t[4] for t in TL) == 824
PITCH = 1.12
def tpos(c, r): return ((c - 5.5) * PITCH, -(r - 4) * PITCH)
box((10.4, 10.6, .25), (0, 0, -.3), M['walnut'])
rnd = random.Random(1947); CHAIRS = []
ORDER = {c[0]: n for n, c in enumerate(sorted(TL, key=lambda x: -x[4]))}
for code, c, r, old, new in TL:
    x0, y0 = tpos(c, r); box((1.0, 1.0, .08), (x0, y0, -.12), M['tile'])
    k = math.ceil(math.sqrt(new)); pitch = .9 / k; n0 = -(k - 1) / 2
    for i in range(new):
        gx, gy = i % k, i // k; px = x0 + (n0 + gx) * pitch + rnd.uniform(-.004, .004); py = y0 + (n0 + gy) * pitch + rnd.uniform(-.004, .004)
        o = bpy.data.objects.new('ch', CH); sc.collection.objects.link(o); s = pitch * .9; o.scale = (s, s, s); yaw = rnd.uniform(-.08, .08); o.rotation_euler = (0, 0, yaw); o.location = (px, py, -.08)
        isnew = i >= old; tenth = (i + 1) % 10 == 0 and not isnew; setm(o, M['brass'] if tenth else (M['new'] if isnew else M['old']))
        CHAIRS.append(dict(o=o, code=code, i=i, old=old, new=new, isnew=isnew, base=(px, py, -.08, yaw), rr=rnd.random(), tenth=tenth, mat=o.material_slots[0].material))
BYCODE = {}
for ch in CHAIRS: BYCODE.setdefault(ch['code'], []).append(ch)
# ---------------- sets ----------------
FZ = (60, 0); PO = (-60, 0); VT = (0, 60); LN = (60, 60); SCL = (9.5, 0)
def at(o, s): o.location = (o.location[0] + s[0], o.location[1] + s[1], o.location[2]); return o
# freeze set: tile of 54 chairs under a lowering acrylic block
at(box((9, 9, .25), (0, 0, -.3), M['walnut']), FZ); at(box((4.2, 4.2, .08), (0, 0, -.12), M['tile']), FZ)
fr = random.Random(3)
for i in range(54):
    gx, gy = i % 9, i // 9; o = bpy.data.objects.new('ch', CH); sc.collection.objects.link(o); o.scale = (.34, .34, .34); o.location = (FZ[0] - 1.5 + gx * .375 + fr.uniform(-.01, .01), FZ[1] - 1.0 + gy * .4, -.08); setm(o, M['brass'] if (i + 1) % 10 == 0 else M['old'])
ICE = at(box((4.0, 3.2, 1.7), (0, .35, .85), M['ice']), FZ); ICE.modifiers.new('b', 'BEVEL').width = .08
# population set: two stacks of 1-crore bricks (55 and 121), plus a row of 543 static seat tiles? -> one plate of chairs
at(box((9, 9, .25), (0, 0, -.3), M['walnut']), PO); BR1 = []; BR2 = []
for n in range(55):
    BR1.append(at(box((1.1, .55, .068), (-1.6 + (n % 2) * .02, 0, .035 + n * .07), M['pale']), PO))
for n in range(121):
    BR2.append(at(box((1.1, .55, .068), (1.6 + (n % 2) * .02, 0, .035 + n * .07), M['brick']), PO))
for n in range(30):
    o = bpy.data.objects.new('ch', CH); sc.collection.objects.link(o); o.scale = (.3, .3, .3); o.location = (PO[0] + (-2.7 + (n % 10) * .6), PO[1] - 3.0 - (n // 10) * .55, -.08); setm(o, M['old'])
# votes set: bars vs average line (1% = .06 units); brass ruler pieces every 10%
at(box((9, 7, .25), (0, 0, -.3), M['walnut']), VT)
BAR_TN = at(box((1.0, 1.4, .5), (0, 1.2, .25), M['new']), VT); BAR_BH = at(box((1.0, 1.4, .5), (0, -1.2, .25), M['old']), VT)
at(box((.08, 5.2, .6), (0, 0, .3), M['ink']), VT)
for k in range(-3, 4):
    if k: at(box((.06, 5.0, .02), (k * 1.0, 0, .02), M['brass']), VT)
# scale set (rule): beam + two crowds of pawns
at(box((.3, .3, 2.4), (0, 0, 1.0), M['walnut']), SCL); BEAM = at(box((3.6, .18, .16), (0, 0, 2.3), M['brass']), SCL); P1 = at(box((1.3, 1.0, .1), (-1.7, 0, 1.5), M['brass']), SCL); P2 = at(box((1.3, 1.0, .1), (1.7, 0, 1.5), M['brass']), SCL)
PAWN_COL = ['#2f6f8f', '#e0a82e', '#3a8f5a', '#d4521c', '#7a4aa8', '#2f6f8f', '#e0a82e', '#3a8f5a']
PAWNS = []
def pawn(x, y, z, c):
    a = box((.22, .15, .26), (x, y, z + .13), mat(c, .5)); b = box((.15, .15, .15), (x, y, z + .34), mat('#f0c9a0', .6)); d = box((.08, .08, .03), (x, y, z + .44), mat(c, .5)); return [a, b, d]
for sdx, sx0 in ((0, -1.7), (1, 1.7)):
    for n in range(8): PAWNS.append((sdx, n, pawn(SCL[0] + sx0 + ((n % 4) - 1.5) * .3, SCL[1] + ((n // 4) - .5) * .3, 1.55, PAWN_COL[n])))
# lines set: village + commission table
at(box((9, 9, .25), (0, 0, -.3), M['walnut']), LN); at(box((7.6, 7.6, .08), (0, 0, -.12), M['tile']), LN)
HOMES = [(-2.6, 2.2), (-1.4, 2.6), (1.5, 2.4), (2.7, 1.5), (-2.2, -.6), (.2, .3), (2.0, -1.2), (-.8, -2.4), (1.6, -2.7), (-2.8, -2.2)]
for (x, y) in HOMES: at(box((.55, .55, .45), (x, y, .12), M['pale']), LN); at(box((.62, .62, .1), (x, y, .42), M['brick']), LN)
SEGS = [((-3.3, .9), (3.3, 1.0)), ((.6, 3.3), (.7, -3.3)), ((-3.3, -1.6), (1.0, -1.5))]; LINE_OBJ = [at(box((1, .09, .06), (0, 0, -.06), M['ink']), LN) for _ in SEGS]
VP = [pawn(LN[0] + x, LN[1] + y, 0, PAWN_COL[k]) for k, (x, y) in enumerate([(-2.0, 1.5), (-.2, 1.9), (2.2, 2.6), (.9, -.2), (-1.2, -1.2)])]
CT = at(box((3.2, 1.0, .5), (0, -4.6, .25), M['walnut']), LN)
# law set pegs along the board's south edge (28 states, 14 needed)
PEGS = []
for n in range(28):
    o = box((.22, .22, .5), (-4.2 + n * .31, -6.3, .25), M['old'] if n < 14 else M['tile']); PEGS.append(o)
BOARD_ABS = [o for o in sc.objects if o.type == 'MESH']
# ---------------- labels ----------------
LAB = []      # dict(o, t0, t1, fade)
def L(s, font, px, u, v, fill, t0, t1, outline=None, align='center'):
    o = BT.label(cam, s, font, px, fill=fill, u=u, v=v, dist=5, outline=outline, align=align); LAB.append(dict(o=o, t0=t0, t1=t1)); return o
INK = '#1c1d20'; ACC = '#d4521c'; SUB = '#4a4a4a'; TEAL = '#1d6b72'
def PAPER(s, font, px, u, v, t0, t1, fill=INK):   # label on a paper plate for legibility over the brown base
    return L(s, font, px, u, v, fill, t0, t1, outline=('#f3ecdc', 5))
# ---------------- camera keys ----------------
def P(o, loc, tgt, lens=40): return (Vector((o[0] + loc[0], o[1] + loc[1], loc[2])), Vector((o[0] + tgt[0], o[1] + tgt[1], tgt[2])), lens)
MAIN = (0, 0); UPp = tpos(5, 3); TNp = tpos(5, 7); BRp = tpos(6, 3)
KEYS = [  # (time, (loc, tgt, lens))  authored moves; between keys: ease-in-out; holds have a 2% creep
 (0.0, P(MAIN, (0, -11.2, 15.2), (0, -.9, 0), 44)),
 (SC['n543'] + .2, P(MAIN, (0, -11.2, 15.2), (0, -.9, 0), 44)),
 (SC['n543'] + 1.6, P(MAIN, (UPp[0] + 1.3, UPp[1] - 2.7, 2.5), (UPp[0], UPp[1], .25), 40)),
 (SC['rule'] - .1, P(MAIN, (UPp[0] + 1.3, UPp[1] - 2.7, 2.5), (UPp[0] + .1, UPp[1], .25), 40)),
 (SC['rule'] + 1.0, P(SCL, (0, -7.4, 3.6), (0, 0, 1.7), 40)),
 (SC['freeze'] - .1, P(SCL, (0, -7.4, 3.6), (0, 0, 1.7), 40)),
 (SC['freeze'] + .9, P(FZ, (0, -6.5, 5.5), (0, .3, .6), 40)),
 (SC['pop'] - .1, P(FZ, (0, -6.5, 5.5), (0, .3, .6), 40)),
 (SC['pop'] + .9, P(PO, (0, -12.5, 5.0), (0, 0, 3.6), 40)),
 (SC['proj'] - .1, P(PO, (0, -12.5, 5.0), (0, 0, 3.6), 40)),
 (SC['proj'] + 1.0, P(MAIN, (4.4, -8.4, 6.6), (-.4, -1.4, 0), 40)),
 (SC['plus'] - .1, P(MAIN, (4.4, -8.4, 6.6), (-.4, -1.4, 0), 40)),
 (SC['plus'] + 1.0, P(MAIN, (UPp[0] + .6, UPp[1] - 3.6, 4.4), (UPp[0], UPp[1], .2), 40)),
 (WS(9, '824|आठ') - .3, P(MAIN, (UPp[0] + .6, UPp[1] - 3.6, 4.4), (UPp[0], UPp[1], .2), 40)),
 (WS(9, '824|आठ') + 1.4, P(MAIN, (0, -11.2, 15.2), (0, -.9, 0), 44)),
 (SC['votes'] - .1, P(MAIN, (0, -11.2, 15.2), (0, -.9, 0), 44)),
 (SC['votes'] + .9, P(VT, (0, -6.2, 8.4), (0, 0, .3), 40)),
 (SC['women'] - .35, P(VT, (0, -6.2, 8.4), (0, 0, .3), 40)),
 (SC['women'] + .45, P(MAIN, (0, -2.2, 17.5), (0, -.5, 0), 40)),
 (SC['lines'] - .1, P(MAIN, (0, -2.2, 17.5), (0, -.5, 0), 40)),
 (SC['lines'] + .9, P(LN, (0, -5.4, 7.0), (0, .2, 0), 38)),
 (SC['law'] - .1, P(LN, (0, -5.4, 7.0), (0, .2, 0), 38)),
 (SC['law'] + .9, P(MAIN, (0, -9.8, 9.4), (0, -4.6, 0), 42)),
 (SC['cta'] - .1, P(MAIN, (0, -9.8, 9.4), (0, -4.6, 0), 42)),
 (SC['cta'] + 1.4, P(MAIN, (0, -15.5, 21.5), (0, -.9, 0), 44)),
 (DUR, P(MAIN, (0, -15.0, 21.0), (0, -.9, 0), 44))]
KEYS.sort(key=lambda k: k[0])
def camera_at(t):
    for a, b in zip(KEYS, KEYS[1:]):
        if a[0] <= t <= b[0]:
            u = ss((t - a[0]) / max(1e-6, b[0] - a[0])); pa, pb = a[1], b[1]
            if (pa[0] - pb[0]).length < 1e-6: u = 0
            return pa[0].lerp(pb[0], u), pa[1].lerp(pb[1], u), lerp(pa[2], pb[2], u)
    p = KEYS[-1][1]; return p
# ---------------- per-frame state ----------------
HOOK_END = ST(2) - .3
def state(t):
    # new chairs: assembly feed starts on the word for 'fifty percent' in s8; tile order by size; mat swap for women
    f0 = WS(8, 'पचास|पचा', 0) - .3; dur = max(6.0, (WS(9, '824|आठ') - f0) + 1.0)
    for ch in CHAIRS:
        o = ch['o']; px, py, pz, yaw = ch['base']; o.hide_render = False; o.location = (px, py, pz); o.rotation_euler = (0, 0, yaw)
        if ch['isnew']:
            tA = f0 + (ORDER[ch['code']] * .06 + (ch['i'] - ch['old']) / max(1, ch['new'] - ch['old']) * .5) * dur / 1.6; u = (t - tA) / .45
            if u <= 0: o.hide_render = True
            else: o.location = (px, py, pz + (1 - eo(u)) * 1.6); o.rotation_euler = (0, 0, yaw + (1 - eo(u)) * 1.2)
        # projection ghosts (TN loses 7, KL loses 5; UP gains 9, BR 6): old chairs lift, orange ghosts appear
        if t >= SC['proj'] and t < SC['plus'] + .5:
            if ch['code'] in ('TN', 'KL') and not ch['isnew'] and ch['i'] >= ch['old'] - (7 if ch['code'] == 'TN' else 5):
                u = ss((t - (WS(6, 'बत्तीस|बतीस|32') - .2)) / 1.0); o.location = (px, py, pz + u * .9); setm(o, M['ghost']); o.hide_render = (u > .98)
        if ch['code'] in ('UP', 'BR') and ch['isnew']: pass
        if not (t >= SC['proj'] and t < SC['plus'] + .5): setm(o, ch['mat'])
    # women: every third seat of every tile becomes accent, progressive
    wf = ss((t - (WS(12, 'एक तिहाई|तिहाई') - .2)) / 3.0)
    if wf > 0:
        for ch in CHAIRS:
            if ch['rr'] < wf * .333: setm(ch['o'], M['wom'])
    # freeze block
    ICE.location = (FZ[0], FZ[1] + .35, .85 + 3.4 * (1 - eo((t - (WS(4, 'रोक|राक') - .2)) / 1.2)) if t > SC['freeze'] - .5 else 5)
    # population stacks (1 brick = 1 crore)
    n1 = min(55, int(55 * ss((t - (WS(5, 'पचपन') - .1)) / 1.6))); n2 = min(121, int(121 * ss((t - (WS(5, 'इक्कीस|इक्कीस') - .2)) / 2.6)))
    for k, b in enumerate(BR1): b.hide_render = k >= n1
    for k, b in enumerate(BR2): b.hide_render = k >= n2
    # votes bars: TN +32%, Bihar -22% around the average line (1% = .06)
    hT = .1 * 32 * ss((t - (WS(10, 'बत्तीस|32') - .3)) / 1.0) + .02; hB = .1 * 22 * ss((t - (WS(10, 'बाईस|बाइस|22') - .3)) / 1.0) + .02
    BAR_TN.scale = (hT, 1.4, .5); BAR_TN.location = (VT[0] + hT / 2, VT[1] + 1.2, .25)
    BAR_BH.scale = (hB, 1.4, .5); BAR_BH.location = (VT[0] - hB / 2, VT[1] - 1.2, .25)
    # rule scale: beam tilts to equal at the 'barabar' word
    tilt = .22 * (1 - ss((t - (WS(3, 'बराबर') - .1)) / .8)) if t > SC['rule'] else .22
    BEAM.rotation_euler = (0, tilt, 0); P1.location = (SCL[0] - 1.7 * math.cos(tilt), SCL[1], 2.3 + 1.7 * math.sin(tilt) - .8); P2.location = (SCL[0] + 1.7 * math.cos(tilt), SCL[1], 2.3 - 1.7 * math.sin(tilt) - .8)
    for sdx, n, parts in PAWNS:
        base = P1.location if sdx == 0 else P2.location; ox = ((n % 4) - 1.5) * .3; oy = ((n // 4) - .5) * .3 + 0
        for j, ob in enumerate(parts): ob.location = (base[0] + ox, base[1] + oy, base[2] + .08 + (.13, .34, .44)[j])
    # lines drawn on words (ST(14)): 3 segments, 0.9 s each
    for n, ((x1, y1), (x2, y2)) in enumerate(SEGS):
        p = ss((t - (WS(14, 'लकीर') + .2 + n * .7)) / 1.0); ob = LINE_OBJ[n]; ob.hide_render = p <= 0
        if p > 0:
            Ln = math.hypot(x2 - x1, y2 - y1) * p; ang = math.atan2(y2 - y1, x2 - x1); ob.scale = (Ln, .09, .06); ob.location = (LN[0] + x1 + (x2 - x1) * p / 2, LN[1] + y1 + (y2 - y1) * p / 2, -.06); ob.rotation_euler = (0, 0, ang)
    sh = ss((t - (WS(15, 'पक्षपात|पक्ष') - .2)) / 1.2) * .5
    for ob in VP[3]: ob.location = (ob.location[0], ob.location[1], ob.location[2]); 
    # pegs: first 14 'needed' marked; none ratified (reported) -> all stay grey except brass marker
    for n, o in enumerate(PEGS): setm(o, M['brass'] if n == 13 else (M['old'] if n < 14 else M['tile']))
    # labels fade
    for lb in LAB:
        fin = 1.0 if lb['t0'] <= 0 else ss((t - lb['t0']) / .25); a = min(fin, 1 - ss((t - (lb['t1'] - .25)) / .25)) if lb['t1'] else fin; BT.set_alpha(lb['o'], a)
# readings (dynamic counters re-made per frame)
DYN = {}
def dyn(key, text, *a, **k):
    if key in DYN and DYN[key][0] == text: return DYN[key][1]
    if key in DYN: bpy.data.objects.remove(DYN[key][1], do_unlink=True)
    o = BT.label(cam, text, *a, **k); DYN[key] = (text, o); return o
def counters(t):
    objs = []
    n = 543 if t < WS(8, 'पचास|पचा') - .3 else int(543 + 281 * ss((t - (WS(8, 'पचास|पचा') - .3)) / max(6.0, WS(9, '824|आठ') - WS(8, 'पचास|पचा') + 1.0)))
    if SC['n543'] - .2 <= t < SC['rule']: pass
    if t >= SC['plus'] and t < SC['votes']:
        objs.append(dyn('cnt', f'{n}', BT.INTER_XBOLD, 170, fill=ACC, u=0, v=-.09, dist=5, outline=('#f3ecdc', 6), align='center'))
    if t < SC['n543'] + 3.5:
        objs.append(dyn('c0', '543', BT.INTER_XBOLD, 190, fill=INK, u=0, v=-.09, dist=5, outline=('#f3ecdc', 6), align='center'))
    return objs
# ---------------- text plan ----------------
def plan():
    wh = '#f3ecdc'
    L('KAM BACHCHE', BT.ANTON, 118, 0, .385, INK, 0, SC['n543'] - .2); L('= KAM KURSI?', BT.ANTON, 118, 0, .325, ACC, 0, SC['n543'] - .2)
    L('1 chair = 1 seat in Lok Sabha', BT.PLEX_SEMI, 40, 0, -.155, SUB, 0, SC['n543'] + 3.5, outline=(wh, 5))
    PAPER('UP: 80 seats', BT.INTER_XBOLD, 76, 0, .385, SC['n543'] + 1.2, SC['rule'], INK); PAPER('brass chair = every 10th', BT.PLEX_SEMI, 38, 0, .31, SC['n543'] + 1.8, SC['rule'])
    L('EQUAL PEOPLE PER CHAIR', BT.ANTON, 100, 0, .385, INK, SC['rule'] + .8, SC['freeze'], outline=(wh, 5)); L('to REDRAW AFTER EVERY CENSUS = DELIMITATION', BT.PLEX_SEMI, 32, 0, .31, SUB, WS(3, 'डिलिमिटेशन|डिलिमि|डिलि') - .3, SC['freeze'], outline=(wh, 5))
    L('FROZEN SINCE 1971', BT.ANTON, 100, 0, .385, INK, SC['freeze'] + .6, SC['pop'], outline=(wh, 5)); L('543 to 543', BT.INTER_XBOLD, 128, 0, -.09, ACC, WS(4, 'रोक|राक') + .5, SC['pop'], outline=(wh, 6)); L('Source: PRS, Issues paper (Nov 2026)', BT.PLEX_SEMI, 32, 0, .265, SUB, SC['freeze'] + 1.0, SC['pop'], outline=(wh, 5))
    L('1971: 55 crore', BT.INTER_XBOLD, 54, -.19, .385, INK, WS(5, 'पचपन') - .1, SC['proj'], outline=(wh, 5)); L('2011: 121 crore', BT.INTER_XBOLD, 54, .2, .385, ACC, WS(5, 'इक्कीस') - .1, SC['proj'], outline=(wh, 5)); L('1 brick = 1 crore people · same 543 chairs', BT.PLEX_SEMI, 32, 0, .31, SUB, WS(5, 'पचपन') - .1, SC['proj'], outline=(wh, 5))
    L('IF SEATS FOLLOWED POPULATION*', BT.ANTON, 84, 0, .385, INK, SC['proj'] + .6, SC['plus'] - .2, outline=(wh, 5)); L('TN 39 to 32     UP 80 to 89', BT.INTER_XBOLD, 68, 0, -.09, ACC, WS(6, 'बत्तीस|32') - .3, SC['plus'] - .2, outline=(wh, 6)); L('*PRS ESTIMATE, not an outcome (2011 census, 543 seats)', BT.PLEX_SEMI, 32, 0, .265, SUB, WS(6, 'बत्तीस|32') - .3, SC['plus'] - .2, outline=(wh, 5))
    L('+50% FOR EVERY STATE', BT.ANTON, 100, 0, .385, INK, SC['plus'], SC['votes'], outline=(wh, 5)); L('Parliament passed it · law not complete yet', BT.PLEX_SEMI, 32, 0, .31, SUB, SC['plus'] + 1.0, SC['votes'], outline=(wh, 5))
    L('UP 80 to 120   TN 39 to 59', BT.INTER_XBOLD, 62, 0, -.155, ACC, WS('8b', 'एक सौ बीस|बीस|120') - .3, SC['votes'], outline=(wh, 6))
    L('STATE SHARE FROZEN TILL 2051', BT.ANTON, 72, 0, -.03, TEAL, WS(9, '2051|इक्यावन') - .4, SC['votes'], outline=(wh, 5)); L('Source: PRS, Constitution (132nd Amendment) Bill', BT.PLEX_SEMI, 32, 0, .265, SUB, SC['plus'] + 1.0, SC['votes'], outline=(wh, 5))
    L('ONE VOTE, SAME VALUE?', BT.ANTON, 104, 0, .385, INK, SC['votes'] + .6, SC['women'], outline=(wh, 5)); L('vs national average (PRS, 2027 projection)', BT.PLEX_SEMI, 32, 0, .31, SUB, SC['votes'] + 1.0, SC['women'], outline=(wh, 5))
    L('TN +32%', BT.INTER_XBOLD, 72, -.22, -.09, TEAL, WS(10, 'बत्तीस|32') - .2, SC['women'], outline=(wh, 6)); L('BIHAR -22%', BT.INTER_XBOLD, 72, .22, -.09, ACC, WS(10, 'बाईस|बाइस|22') - .2, SC['women'], outline=(wh, 6))
    L('1 IN 3 CHAIRS', BT.ANTON, 118, 0, .385, INK, SC['women'] + .8, SC['lines'], outline=(wh, 5)); L('FOR WOMEN', BT.ANTON, 118, 0, .325, ACC, SC['women'] + .8, SC['lines'], outline=(wh, 5))
    L('today ~14% (reported)   to   33% of 824 = ~275', BT.PLEX_SEMI, 38, 0, -.15, SUB, max(WS(12, 'चौदह') - .2, SC['women'] + .9), ST(13) - .1, outline=(wh, 5)); L('WHEN? only after the first delimitation', BT.PLEX_SEMI, 40, 0, -.15, INK, ST(13) + .2, SC['lines'], outline=(wh, 5)); L('2029 depends on how fast the Commission works', BT.PLEX_SEMI, 32, 0, -.155, ACC, WS(13, '2029|उनतीस') - .2, SC['lines'], outline=(wh, 5))
    L('THE REAL GAME: THE LINES', BT.ANTON, 88, 0, .385, INK, SC['lines'] + .6, SC['law'], outline=(wh, 5)); L('Commission chair: chosen by the government', BT.PLEX_SEMI, 38, 0, -.15, INK, WS(14, 'अध्यक्ष') - .3, ST(15), outline=(wh, 5))
    L('OPPOSITION FEAR: lines may favour one side', BT.PLEX_SEMI, 38, 0, -.15, ACC, WS(15, 'विपक्षी') - .1, WS(15, 'दावा') - .2, outline=(wh, 5)); L("GOVT CLAIM: no state loses a seat", BT.PLEX_SEMI, 38, 0, -.15, TEAL, WS(15, 'दावा') - .1, SC['law'], outline=(wh, 5)); L('Source: PRS, Delimitation (Second) Bill', BT.PLEX_SEMI, 32, 0, .265, SUB, SC['lines'] + 1.0, SC['law'], outline=(wh, 5))
    L('NOT LAW YET', BT.ANTON, 130, 0, .385, ACC, SC['law'] + .4, SC['cta'], outline=(wh, 6)); L('needs 14 of 28 states + President', BT.PLEX_SEMI, 38, 0, .31, INK, WS(16, 'चौदह') - .2, SC['cta'], outline=(wh, 5)); L('Lok Sabha 363–166 · Rajya Sabha 3 Dec  (REPORTED)', BT.PLEX_SEMI, 32, 0, .265, SUB, SC['law'] + 1.0, SC['cta'], outline=(wh, 5))
    L('A: SEATS BY POPULATION', BT.INTER_XBOLD, 62, 0, .385, TEAL, SC['cta'] + .6, DUR - 3.2, outline=(wh, 6)); L('B: SHARE STAYS FROZEN', BT.INTER_XBOLD, 62, 0, .31, ACC, SC['cta'] + .9, DUR - 3.2, outline=(wh, 6))
plan(); BT.init(1080, 1920)
EVENTS = dict(feed0=WS(8, 'पचास|पचा'), ice=WS(4, 'रोक|राक'), proj=WS(6, 'बत्तीस|32'), law=SC['law'], stamp=SC['law'] + .4, women=WS(12, 'तिहाई'), lines=WS(14, 'लकीर'), dur=DUR, scenes=SC)
json.dump(EVENTS, open(OUT + '/events.json', 'w'), indent=1); json.dump(EVENTS, open(R + '/audio/events.json', 'w'), indent=1)
N = int(round(DUR * FPS)); t00 = time.time()
for f in ([int(x) for x in os.environ['FRAMES'].split(',')] if os.environ.get('FRAMES') else range(F0, min(F1, N))):
    t = f / FPS; fn = f'{OUT}/b{f:05d}.png'; fo = f'{OUT}/o{f:05d}.png'; ff = f'{OUT}/f{f:05d}.png'
    if os.path.exists(ff): continue
    lo, tg, lens = camera_at(t); cam.location = lo; cam.data.lens = lens; cam.rotation_euler = (tg - lo).to_track_quat('-Z', 'Y').to_euler()
    state(t); dyns = counters(t); allo = [o for o in sc.objects if o.type in ('MESH', 'LIGHT') and o not in [lb['o'] for lb in LAB] and o not in [d[1] for d in DYN.values()]]
    for k, d in list(DYN.items()):
        if d[1] not in dyns: d[1].hide_render = True
        else: d[1].hide_render = False
    sc.render.filepath = fn; bpy.ops.render.render(write_still=True)
    texts = [lb['o'] for lb in LAB if lb['o'].data.materials[0].node_tree.nodes[lb['o']['alpha_node']].inputs[1].default_value > .01] + dyns
    BT.render_overlay(fo, texts, allo + [lb['o'] for lb in LAB] + [d[1] for d in DYN.values()], samples=2)
    BT.composite(fn, fo, ff); os.remove(fn); os.remove(fo)
    print(f'frame {f}/{N} t={t:.2f} {time.time() - t00:.0f}s', flush=True)
