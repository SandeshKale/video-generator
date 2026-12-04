# Mockup shots for the delimitation reel (data-physical): usage: /usr/bin/python3 mock.py BOARD|FEED|FREEZE|LINES t out.png
import sys, os, math, random, time, bpy, bmesh
from mathutils import Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'scripts'))
import blender_text as BT
SHOT, T, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3]
W, H, SAMP = 720, 1280, int(os.environ.get('SAMP', 16)); t0 = time.time()
def lin(h): h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]; return [((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c] + [1]
def ss(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def eo(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'AgX'
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100; BT.init(1080, 1920)
def mat(c, r=.5, metal=0, trans=0, ior=1.45):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(c); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = metal
    if trans: b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = ior
    return m
def box(sz, loc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = sz; o.data.materials.append(m); return o
def world(c1='#c9c3b9', c2='#8d8780', st=1.0):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = lin(c1); bg.inputs[1].default_value = st; o = nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0], o.inputs[0])
def lights(key=(60, -40, 55), e=4.0):
    d = bpy.data.lights.new('k', 'SUN'); d.energy = e; d.angle = .06; d.color = (1, .93, .82); o = bpy.data.objects.new('k', d); sc.collection.objects.link(o); o.rotation_euler = (math.radians(key[0]), 0, math.radians(key[2]))
    a = bpy.data.lights.new('r', 'AREA'); a.energy = 600; a.size = 8; a.color = (.75, .88, 1); ao = bpy.data.objects.new('r', a); sc.collection.objects.link(ao); ao.location = (-6, 6, 7); ao.rotation_euler = (math.radians(50), 0, math.radians(-135))
    f = bpy.data.lights.new('f', 'AREA'); f.energy = 400; f.size = 10; fo = bpy.data.objects.new('f', f); sc.collection.objects.link(fo); fo.location = (0, -6, 9); fo.rotation_euler = (math.radians(20), 0, 0)
def cam(loc, tgt, lens=40):
    c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def sweep():
    box((60, 60, .1), (0, 0, -.55), mat('#c9c3b9', .8))
MAT = {'old': mat('#c8ccd1', .32, 1), 'new': mat('#8fd0d4', .08, 0, .85), 'wom': mat('#d4521c', .45), 'brass': mat('#d2b07a', .3, 1), 'walnut': mat('#5b3a26', .55), 'tile': mat('#3a3f46', .45)}
def chair_mesh():
    bm = bmesh.new()
    def add(sx, sy, sz, x, y, z):
        r = bmesh.ops.create_cube(bm, size=1); vs = r['verts']; bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=vs); bmesh.ops.translate(bm, vec=(x, y, z), verts=vs)
    add(.8, .8, .12, 0, 0, .5); add(.8, .12, .9, 0, -.34, .95)
    for x in (-.32, .32):
        for y in (-.32, .32): add(.1, .1, .5, x, y, .24)
    me = bpy.data.meshes.new('chair'); bm.to_mesh(me); bm.free(); return me
CH = chair_mesh()
# tile grid (col,row, old, new) from the brief; totals checked 543/824
TILES = "JK 5 0 5/8 LA 6 0 1/2 CH 4 0 1/2 PB 4 1 13/20 HP 5 1 4/6 HR 4 2 10/15 UK 5 2 5/8 RJ 3 3 25/38 DL 4 3 7/11 UP 5 3 80/120 BR 6 3 40/60 SK 7 3 1/2 ML 8 3 2/3 AR 9 3 2/3 GJ 2 4 26/39 MH 3 4 48/72 MP 4 4 29/44 CG 5 4 11/17 JH 6 4 14/21 WB 7 4 42/63 AS 8 4 14/21 NL 9 4 1/2 DD 2 5 2/3 GA 3 5 2/3 TS 5 5 17/26 OD 6 5 21/32 TR 8 5 2/3 MN 9 5 2/3 KA 4 6 28/42 AP 5 6 25/38 MZ 8 6 1/2 LD 3 7 1/2 KL 4 7 20/30 TN 5 7 39/59 PY 6 7 1/2 AN 8 8 1/2".split()
TL = [(TILES[i], int(TILES[i+1]), int(TILES[i+2]), *map(int, TILES[i+3].split('/'))) for i in range(0, len(TILES), 4)]
assert sum(t[3] for t in TL) == 543 and sum(t[4] for t in TL) == 824
PITCH = 1.12
def tpos(c, r): return ((c - 5.5) * PITCH, -(r - 4) * PITCH)
def build_board(show_new=0.0, feed_tile='UP', women=0.0):
    box((10.4, 10.6, .25), (0, 0, -.3), MAT['walnut'])
    rnd = random.Random(1947); chairs = []
    for code, c, r, old, new in TL:
        x0, y0 = tpos(c, r); box((1.0, 1.0, .08), (x0, y0, -.12), MAT['tile'])
        k = math.ceil(math.sqrt(new)); pitch = .9 / k; n0 = -(k - 1) / 2
        for i in range(new):
            gx, gy = i % k, i // k; px = x0 + (n0 + gx) * pitch + rnd.uniform(-.004, .004); py = y0 + (n0 + gy) * pitch + rnd.uniform(-.004, .004)
            isnew = i >= old; o = bpy.data.objects.new('ch', CH); sc.collection.objects.link(o); s = pitch * .9
            o.scale = (s, s, s); o.rotation_euler = (0, 0, rnd.uniform(-.08, .08)); o.location = (px, py, -.08); tenth = (i + 1) % 10 == 0 and not isnew
            m = MAT['brass'] if tenth else (MAT['new'] if isnew else MAT['old']); o.data = CH; o.data.materials.clear() if False else None
            o.active_material = m if False else None
            chairs.append((o, code, i, old, new, isnew, m, rnd.random()))
    return chairs
def apply_chairs(chairs, new_prog, feed_code=None, women=0.0):
    """new_prog: 0..1 progress of the +50% assembly (feed_code tile first, then rest); women: fraction of ALL seats turned accent"""
    tot_new = sum(1 for c in chairs if c[5]); k = 0
    for o, code, i, old, new, isnew, m, rr in chairs:
        o.hide_render = False
        slot = o.material_slots
        if not o.data.materials or True:
            pass
    return
# material per instance needs per-object slots: link to object, not data
def set_mat(o, m):
    o.data = o.data.copy() if False else o.data
    if len(o.material_slots) == 0: o.data.materials.append(m)
    o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
def label(s, font, px, u, v, fill='#1c1d20', dist=5, outline=None, align='center'):
    return BT.label(sc.camera, s, font, px, fill=fill, u=u, v=v, dist=dist, outline=outline, align=align)
texts = []
world(); lights(); sweep()
if SHOT in ('BOARD', 'FEED', 'WOMEN'):
    ch = build_board()
    for o, code, i, old, new, isnew, m, rr in ch: set_mat(o, MAT['wom'] if False else m)
    feed_t = {'BOARD': 0.0, 'FEED': T, 'WOMEN': 99}[SHOT]
    # +50% assembly: every new chair arrives (UP/BR/TN first) ; progress by t; arrival offset by tile order + random
    order = {c[0]: n for n, c in enumerate(sorted(TL, key=lambda x: -x[4]))}
    for o, code, i, old, new, isnew, m, rr in ch:
        if isnew:
            tA = .15 + order[code] * .028 + (i - old) / max(1, new - old) * .9; u = (feed_t - tA) / .35
            if u <= 0: o.hide_render = True
            else: o.location.z = -.08 + (1 - eo(u)) * 1.6; o.rotation_euler.z += (1 - eo(u)) * 1.2
        if SHOT == 'WOMEN':
            wf = ss((T - 0.2 * (1 - 0.0)) / 2.5)
            if rr < wf * .333: set_mat(o, MAT['wom'])
    if SHOT == 'BOARD':
        c = cam((0, -11.2, 15.2), (0, -.9, 0), 44); texts += [label('KAM BACHCHE', BT.ANTON, 118, 0, .405, '#1c1d20'), label('= KAM KURSI?', BT.ANTON, 118, 0, .345, '#d4521c'), label('543', BT.INTER_XBOLD, 190, 0, -.33, '#1c1d20'), label('1 chair = 1 seat in Lok Sabha', BT.PLEX_SEMI, 40, 0, -.395, '#4a4a4a')]
    elif SHOT == 'FEED':
        c = cam((.6, -4.4, 5.6), (.6, .9, 0), 40); n_up = int(80 + 40 * ss((T - .9) / 2.2)); texts += [label('+50% FOR EVERY STATE', BT.ANTON, 92, 0, .39, '#1c1d20'), label(f'UP  80 → {n_up}', BT.INTER_XBOLD, 92, 0, -.36, '#d4521c'), label('Source: PRS, Constitution (132nd Amendment) Bill', BT.PLEX_SEMI, 28, 0, -.405, '#4a4a4a')]
    else:
        c = cam((0, -2.2, 17.5), (0, -.5, 0), 40); texts += [label('1 IN 3 CHAIRS', BT.ANTON, 118, 0, .405, '#1c1d20'), label('FOR WOMEN', BT.ANTON, 118, 0, .345, '#d4521c'), label('33% of 824 ≈ 275  (our arithmetic)', BT.PLEX_SEMI, 40, 0, .34, '#4a4a4a')]
elif SHOT == 'FREEZE':
    box((9, 9, .25), (0, 0, -.3), MAT['walnut'])
    box((4.2, 4.2, .08), (0, 0, -.12), MAT['tile'])
    rnd = random.Random(3)
    for i in range(54):
        gx, gy = i % 9, i // 9; o = bpy.data.objects.new('ch', CH); sc.collection.objects.link(o); o.scale = (.34, .34, .34); o.location = (-1.5 + gx * .375 + rnd.uniform(-.01, .01), -1.0 + gy * .4, -.08); set_mat(o, MAT['brass'] if (i + 1) % 10 == 0 else MAT['old'])
    # acrylic block lowers over the chairs, with a hairline crack plane
    z = 3.2 * (1 - eo((T - .2) / 1.4)); ice = box((4.0, 3.2, 1.7), (0, .35, .85 + z), mat('#bfe6ee', .05, 0, 1.0, 1.31)); ice.modifiers.new('b', 'BEVEL').width = .08
    c = cam((0, -6.5, 5.5), (0, .3, .5), 40); texts += [label('FROZEN SINCE 1971', BT.ANTON, 96, 0, .39, '#1c1d20'), label('543 → 543', BT.INTER_XBOLD, 130, 0, -.34, '#d4521c'), label('Source: PRS Issues paper, Nov 2026', BT.PLEX_SEMI, 28, 0, -.405, '#4a4a4a')]
elif SHOT == 'LINES':
    box((9, 9, .25), (0, 0, -.3), MAT['walnut']); box((7.6, 7.6, .08), (0, 0, -.12), MAT['tile'])
    brick = mat('#c7503a', .55); pale = mat('#ece2cf', .6)
    rnd = random.Random(5); homes = [(-2.6, 2.2), (-1.4, 2.6), (1.5, 2.4), (2.7, 1.5), (-2.2, -.6), (.2, .3), (2.0, -1.2), (-.8, -2.4), (1.6, -2.7), (-2.8, -2.2)]
    for (x, y) in homes:
        box((.55, .55, .45), (x, y, .12), pale); box((.62, .62, .1), (x, y, .42), brick)
    # pencil lines drawn as growing inlays, by t; a second set later redraws the line (a village switches side)
    segs = [((-3.3, .9), (3.3, 1.0)), ((.6, 3.3), (.7, -3.3)), ((-3.3, -1.6), (1.0, -1.5))]
    for n, ((x1, y1), (x2, y2)) in enumerate(segs):
        p = ss((T - .3 - n * .6) / 1.0)
        if p > 0:
            L = math.hypot(x2 - x1, y2 - y1) * p; ang = math.atan2(y2 - y1, x2 - x1); cx = x1 + (x2 - x1) * p / 2; cy = y1 + (y2 - y1) * p / 2
            box((L, .09, .06), (cx, cy, -.06), mat('#1c1d20', .6), (0, 0, ang))
    # voxel/brick pawns (faceless): body box + head cube + studs
    for k, (x, y) in enumerate([(-2.0, 1.5), (-.2, 1.9), (2.2, 2.6), (.9, -.2), (-1.2, -1.2)]):
        px = x + (.35 if k == 3 and T > 2.5 else 0); mm = [mat('#2f6f8f', .5), mat('#e0a82e', .5), mat('#3a8f5a', .5), mat('#d4521c', .5), mat('#7a4aa8', .5)][k]
        box((.22, .15, .26), (px, y, .2), mm); box((.15, .15, .15), (px, y, .43), mat('#f0c9a0', .6)); box((.08, .08, .03), (px, y, .52), mm)
    c = cam((0, -5.4, 7.0), (0, .2, 0), 38); texts += [label('THE REAL GAME: THE LINES', BT.ANTON, 84, 0, .39, '#1c1d20'), label('Commission: govt-appointed chair + CEC + State EC', BT.PLEX_SEMI, 34, 0, -.36, '#4a4a4a'), label('Source: PRS, Delimitation (Second) Bill', BT.PLEX_SEMI, 28, 0, -.405, '#4a4a4a')]
beauty = OUT.replace('.png', '_b.png'); ov = OUT.replace('.png', '_o.png')
sc.render.filepath = beauty; bpy.ops.render.render(write_still=True)
allo = [o for o in sc.objects if o.type == 'MESH' or o.type == 'LIGHT']
BT.render_overlay(ov, texts, allo, samples=2); BT.composite(beauty, ov, OUT); print(f'{SHOT} t={T} done in {time.time() - t0:.1f}s ({W}x{H}, {SAMP} spp)')
