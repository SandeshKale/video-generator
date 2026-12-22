"""Mahabharata ki ginti — film in Blender (option 2: CPU photoreal stills moved with real depth parallax). Every frame is a pure function of t.
usage: /usr/bin/python3 film.py --at t1,t2,...  OUTDIR        (spot frames)
       /usr/bin/python3 film.py T0 T1 FPS OUTDIR SAMPLES        (range; skips frames that exist)
Plates: gen/<id>.png + gen/<id>_depth.png -> subdivided grid displaced toward the camera by depth, emission-shaded, filmed by a perspective camera
that moves (push / truck / pedestal), so near and far parts separate like a real camera move. Tokens: gen/tok_*_cut.png as upright cut-out cards
standing at real depths on a sand floor. Text through scripts/blender_text.py in the same 1080x1920 render (no denoise)."""
import sys, os, math, json, time
import numpy as np, bpy
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = R + '/gen'
sys.path.insert(0, '/home/user/video-generator/scripts'); import blender_text as BT
FONTS = '/home/user/video-generator/assets/fonts'
YATRA = FONTS + '/yatra-one/yatra-one-merged-400.ttf'   # devanagari + latin subsets merged (digits, ?, x)
MONO = BT.PLEX_SEMI; NUMF = BT.INTER_XBOLD
SAND = '#D9B26A'; BRONZE = '#B8732E'; ASH = '#2B3440'; CONCH = '#F1EADA'; VERM = '#C8352A'; INK = '#0E0B08'
def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def lin(h): return tuple(((c + .055) / 1.055) ** 2.4 if c > .04045 else c / 12.92 for c in hx(h)) + (1,)
def ss(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def seg(t, a, b): return ss((t - a) / max(1e-6, b - a))
def lerp(a, b, k): return a + (b - a) * k
# ------------------------------------------------------------------ scene helpers (rebuilt every frame)
CAM = None; TXT = []
def reset():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    for c in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.textures):   # images stay loaded across frames
        for b in list(c): c.remove(b)
    for im in list(bpy.data.images):
        if im.name not in KEEP: bpy.data.images.remove(im)
    TXT.clear()
_imgs = {}; KEEP = set()
def img(path):
    if path not in _imgs or _imgs[path].name not in bpy.data.images: _imgs[path] = bpy.data.images.load(path, check_existing=True); KEEP.add(_imgs[path].name)
    return _imgs[path]
def emit_mat(path=None, color=None, alpha=False, strength=1.0, fade=1.0):
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = strength
    if path:
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(path); tx.interpolation = 'Linear'; tx.extension = 'EXTEND'; nt.links.new(tx.outputs[0], e.inputs[0])
        if alpha:
            tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); ml = nt.nodes.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = fade; nt.links.new(tx.outputs[1], ml.inputs[0]); nt.links.new(ml.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); return m
    else:
        e.inputs[0].default_value = lin(color)
        if fade < .999:
            tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = max(0., fade); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); return m
    nt.links.new(e.outputs[0], out.inputs[0]); return m
def camera(loc, look, lens=35):
    global CAM
    cd = bpy.data.cameras.new('c'); cd.lens = lens; cd.clip_start = .05; cd.clip_end = 500          # default sensor (36 mm, AUTO fit = the 1920 px height)
    CAM = bpy.data.objects.new('c', cd); bpy.context.scene.collection.objects.link(CAM); bpy.context.scene.camera = CAM; CAM.location = loc
    from mathutils import Matrix, Vector
    f = Vector(np.array(look, float) - np.array(loc, float)).normalized(); r = f.cross(Vector((0, 1, 0))).normalized(); u = r.cross(f)   # world is Y-up: no roll
    CAM.rotation_mode = 'XYZ'; CAM.rotation_euler = Matrix((r, u, -f)).transposed().to_euler(); bpy.context.view_layer.update(); return CAM
def plate(pid, z=-20.0, height=None, depth_amt=6.0, sub=(180, 315), lens=35, ycen=0.0, dim=1.0):
    """photo plate filling the frame for a camera at the origin looking -Z; near pixels pushed toward the camera by depth_amt units"""
    im = Image.open(f'{G}/{pid}.png'); w, h = im.size; H = height or (abs(z) * 36 / lens) * 1.16; W = H * w / h
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub[0], y_subdivisions=sub[1], size=1); o = bpy.context.object; o.scale = (W, H, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = (0, ycen, z); tex = bpy.data.textures.new('d', 'IMAGE'); tex.image = img(f'{G}/{pid}_depth.png'); tex.extension = 'EXTEND'
    md = o.modifiers.new('disp', 'DISPLACE'); md.texture = tex; md.texture_coords = 'UV'; md.direction = 'Z'; md.strength = depth_amt; md.mid_level = 0.0
    o.data.materials.append(emit_mat(f'{G}/{pid}.png', strength=dim)); return o
def card(path, x, y, z, h, rot=0.0, a=1.0):
    """upright cut-out (RGBA) standing on y = floor level, facing +Z"""
    im = Image.open(path); w, hh = im.size; W = h * w / hh
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (W, h, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = (x, y + h / 2, z); o.rotation_euler = (0, rot, 0); o.data.materials.append(emit_mat(path, alpha=True, fade=a)); return o
def quad(x0, y0, x1, y1, z, color, strength=1.0, a=1.0):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (x1 - x0, y1 - y0, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = ((x0 + x1) / 2, (y0 + y1) / 2, z); o.data.materials.append(emit_mat(color=color, strength=strength, fade=a)); return o
def floor(y, color, z0=-60, z1=5, w=80):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (w, z1 - z0, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = (-math.pi / 2, 0, 0); o.location = (0, y, (z0 + z1) / 2); o.data.materials.append(emit_mat(color=color)); return o
def txt(s, font, px, fill, u, v, align='center', alpha=1.0, outline=(INK, 4)):
    if alpha <= .01: return
    o = BT.label(CAM, s, font, px, fill=fill, u=u, v=v, dist=2.0, align=align, outline=outline);
    if alpha < .99: BT.set_alpha(o, alpha)
    TXT.append(o); return o
def tag(s, u=-.36, v=-.165): txt(s, MONO, 22, '#E8DFCB', u, v, 'left', outline=(INK, 3))
# ------------------------------------------------------------------ timing (site/timing.js from tools/timing.py)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TM='):-1]); SEN = {s['id']: s for s in TM['sentences']}; WD = TM['words']; END = TM['end']
SKM = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ज़':'ज','क़':'क','ख़':'ख','ड़':'र','ई':'इ','ऊ':'उ','आ':'अ'}
def sk(t):
    import re; t = re.sub(r'[़्ँंःा-ौ।,.?!:;—\'" \-]', '', t); return ''.join(SKM.get(c, c) for c in t)
def C(sid, sub, nth=0, frac=.5):
    """time of the nth word in sentence sid whose skeleton contains sub's skeleton (falls back to a fraction of the sentence)"""
    s = SEN[sid]; ks = [sk(x) for x in sub.split('|')]; n = 0
    for w in WD[s['k0']:s['k1'] + 1]:
        if any(k and (k in sk(w[0]) or k == w[0].strip()) for k in ks):
            if n == nth: return w[1]
            n += 1
    for w in WD[s['k0']:s['k1'] + 1]:          # Whisper may have heard a number as digits
        if any(ch.isdigit() for ch in w[0]) and sub[:1].isdigit():
            if n == nth: return w[1]
            n += 1
    print('CUE MISS', sid, sub, file=sys.stderr); return s['t0'] + (s['t1'] - s['t0']) * frac
def T0(sid): return SEN[sid]['t0']
def pop(t, a, d=.28): return ss((t - a) / d)
def back(x):
    x = max(0., min(1., x)); c1 = 1.5; return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2
LENS = 35
def scr(u, v, z, lens=LENS):
    """world point for screen (u, v) in [-.5,.5] at depth z, camera at the origin looking -Z"""
    hh = abs(z) * 18 / lens; return (u * 2 * hh * 1080 / 1920, v * 2 * hh, z)
def scrq(u0, v0, u1, v1, z, color, a=1.0):
    x0, y0, _ = scr(u0, v0, z); x1, y1, _ = scr(u1, v1, z); return quad(x0, y0, x1, y1, z, color, a=a)
def T(s, font, px, fill, u, v, t, at, align='center', d=.28, rise=.02, outline=(INK, 4)):
    """text that pops in at time `at` (rises slightly while fading in)"""
    k = pop(t, at, d)
    if k <= .01: return
    txt(s, font, px, fill, u, v - (1 - k) * rise, align=align, alpha=k, outline=outline)
def ag(s, t, at, u=-.40, v=.405): T(s, MONO, 22, '#E8DFCB', u, v, t, at, 'left', outline=(INK, 3))
def dip(t, a, b):
    """dark dip at scene joins: fade in from ink over .22 s, out over .18 s (none at the very start)"""
    k = 1.0
    if a > .01: k = min(k, ss((t - a) / .22))
    if b < END - .01: k = min(k, 1 - ss((t - (b - .18)) / .18))
    if k < .99:
        o = BT.label(CAM, ' ', MONO, 10, '#000000', 0, 0, dist=.3)   # placeholder to get camera-parented geometry
        bpy.data.objects.remove(o, do_unlink=True)
        bpy.ops.mesh.primitive_plane_add(size=1); q = bpy.context.object; q.scale = (3, 3, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        from mathutils import Vector
        q.location = CAM.matrix_world @ Vector((0, 0, -.25)); q.rotation_euler = CAM.rotation_euler.copy(); q.data.materials.append(emit_mat(color=INK, fade=1 - k))
# ------------------------------------------------------------------ scenes (no headline text: the objects and the voice carry the meaning)
TOK = {n: f'{G}/tok_{n}_cut.png' for n in ('ratha', 'elephant', 'horse', 'soldier')}
if not os.path.exists(TOK['ratha']): TOK['ratha'] = f'{G}/tok_chariot_cut.png'; CACHE_TAG = 'tmp'
CACHE = '/tmp/art/tex'; os.makedirs(CACHE, exist_ok=True)
def patti_tile():
    """one patti as a little formation: elephant + chariot behind, 3 horses, 5 foot soldiers in front (from the same cut-outs)"""
    p = f'{CACHE}/patti_{TOK["ratha"][-12:-8]}.png'
    if os.path.exists(p): return p
    S = 512; im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    def put(name, cx, by, h):
        t = Image.open(TOK[name]).convert('RGBA'); t = t.crop(t.getbbox()); w = int(t.width * h / t.height); t = t.resize((w, h), Image.LANCZOS); im.alpha_composite(t, (int(cx - w / 2), int(by - h)))
    put('elephant', 150, 250, 210); put('ratha', 370, 250, 150)
    for i in range(3): put('horse', 95 + i * 160, 370, 130)
    for i in range(5): put('soldier', 64 + i * 96, 505, 130)
    im.save(p); return p
def army_tex(n, flash=0.0, new_from=None):
    """n patti tiles in a square-ish grid on a 2048 texture; tiles >= new_from glow warm while flash > 0"""
    key = f'{CACHE}/army2_{TOK["ratha"][-12:-8]}_{n}_{int(flash * 10)}_{new_from}.png'
    if os.path.exists(key): return key
    S = 2048; cols = max(1, math.ceil(math.sqrt(n))); rows = math.ceil(n / cols); c = S / cols; im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    tile = Image.open(patti_tile()); ts = max(2, int(c * .94)); tl = tile.resize((ts, ts), Image.LANCZOS)
    if flash > 0:
        from PIL import ImageEnhance; tg = ImageEnhance.Brightness(tl).enhance(1 + .9 * flash)
    oy = (S - rows * c) / 2
    from PIL import ImageDraw; d = ImageDraw.Draw(im); pad = max(1, int(c * .03))
    for i in range(n):                                   # each patti stands on its own patch of sand, so a big count still reads as a block of army
        x0 = int((i % cols) * c); y0 = int(oy + (i // cols) * c); hot = flash > 0 and new_from is not None and i >= new_from
        d.rectangle([x0 + pad, y0 + pad, int(x0 + c) - pad, int(y0 + c) - pad], fill=(236, 206, 140, 255) if hot else (201, 166, 107, 255))
    for i in range(n):
        x = int((i % cols) * c + (c - ts) / 2); y = int(oy + (i // cols) * c + (c - ts) / 2)
        im.alpha_composite(tg if (flash > 0 and new_from is not None and i >= new_from) else tl, (x, y))
    im.save(key); return key
def tex_plane(path, x, y, z, w, h=None, a=1.0, rx=0.0):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (w, h or w, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = (x, y, z); o.rotation_euler = (rx, 0, 0); o.data.materials.append(emit_mat(path, alpha=True, fade=a)); return o

VERSE = ['एको रथो गजश्चैको नराः पञ्च पदातयः ।', 'त्रयश्च तुरगास्तज्ज्ञैः पत्तिरित्यभिधीयते ॥', 'पत्तिं तु त्रिगुणामेतामाहुः सेनामुखं बुधाः ।',
         'त्रीणि सेनामुखान्येको गुल्म इत्यभिधीयते ॥', 'त्रयो गुल्मा गणो नाम वाहिनी तु गणास्त्रयः ।', 'स्मृतास्तिस्रस्तु वाहिन्यः पृतनेति विचक्षणैः ॥']
def leaf_tex(i, hi=None):
    """palm leaf (Adi Parva 2 verses in ink): yellow-brown leaf, darker edges, two string holes; hi = (colour) underline box on the first line"""
    p = f'{CACHE}/pleaf_{i}_{hi}.png'
    if os.path.exists(p): return p
    from PIL import ImageDraw, ImageFont, ImageFilter; import random
    W, H = 2400, 380; rnd = random.Random(i); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    base = (196 + rnd.randint(-12, 8), 158 + rnd.randint(-12, 8), 92 + rnd.randint(-10, 8))
    d.rounded_rectangle([6, 6, W - 6, H - 6], radius=60, fill=base + (255,))
    for k in range(70):                                   # fibres along the leaf
        y = rnd.randint(14, H - 14); d.line([(20, y), (W - 20, y + rnd.randint(-3, 3))], fill=tuple(max(0, c - rnd.randint(8, 24)) for c in base) + (90,), width=rnd.randint(1, 3))
    edge = Image.new('L', (W, H), 0); ImageDraw.Draw(edge).rounded_rectangle([6, 6, W - 6, H - 6], radius=60, outline=255, width=26); edge = edge.filter(ImageFilter.GaussianBlur(14))
    dark = Image.new('RGBA', (W, H), (70, 45, 20, 255)); im = Image.composite(dark, im, edge.point(lambda v: int(v * .55))); im.putalpha(Image.new('L', (W, H), 0)); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([6, 6, W - 6, H - 6], radius=60, fill=255); im.putalpha(m)
    d = ImageDraw.Draw(im); f = ImageFont.truetype(YATRA, 76, layout_engine=ImageFont.Layout.RAQM)
    for r in range(3):
        line = VERSE[(i * 3 + r) % len(VERSE)] if i == 0 else VERSE[(i + r) % len(VERSE)]
        y = 34 + r * 108
        if hi and r == 0 and i == 0: d.rounded_rectangle([150, y + 6, W - 150, y + 104], radius=18, outline=hi, width=9)
        d.text((180, y), line, font=f, fill=(58, 34, 14, 235))
    for hx in (W * .3, W * .7): d.ellipse([hx - 22, H / 2 - 22, hx + 22, H / 2 + 22], fill=(40, 24, 10, 255))
    im.save(p); return p
def leaf_fan(t, n=11, lift=0.0, hi=None, dim=1.0, z0=-9.0, glow=1.0):
    """palm leaves fanned top-to-bottom on a dark table under diya light; the top leaf lifts toward the camera by `lift`"""
    quad(-60, -60, 60, 60, -40, '#120C07')
    for i in range(n - 1, -1, -1):
        v = .33 - i * .062; rz = (i % 3 - 1) * .035 + (.02 if i % 2 else -.015); x, y, z = scr(.02 * ((i * 7) % 3 - 1), v, z0 - i * .02)
        sh = 1.0 - .045 * i
        o = tex_plane(leaf_tex(i, hi if i == 0 else None), x, y + (lift * .9 if i == 0 else 0), z + (lift * 2.4 if i == 0 else 0), 6.3, 1.0)
        o.rotation_euler = ((-.25 * lift) if i == 0 else 0, 0, rz)
        b = o.data.materials[0].node_tree.nodes.get('Emission'); b.inputs[1].default_value = max(.15, sh * dim * glow)
    x, y, z = scr(.30, -.12, z0 + .5)                       # the diya: clay cup + flame + warm glow
    dy = tex_plane(f'{G}/diya_cut.png', x, y + .2, z + .03, 1.25, 1.25 * 518 / 450 * (1 + .012 * math.sin(t * 13)))   # clay diya: free Blendkit scan (royalty-free), flame added
    dy.data.materials[0].node_tree.nodes.get('Emission').inputs[1].default_value = .85
    gl = f'{CACHE}/glow.png'
    if not os.path.exists(gl):
        from PIL import ImageFilter; g = Image.new('RGBA', (256, 256), (0, 0, 0, 0)); from PIL import ImageDraw; ImageDraw.Draw(g).ellipse([64, 64, 192, 192], fill=(255, 170, 70, 120)); g.filter(ImageFilter.GaussianBlur(40)).save(gl)
    tex_plane(gl, x - .5, y + .55, z + .02, 3.0 * (1 + .04 * math.sin(t * 7)))
def ground_glow(): quad(-60, -60, 60, 60, -40, ASH); quad(-60, -60, 60, -1.6, -39.9, '#232A33')
def stage(c='#B89A62'):
    quad(-60, 4, 60, 60, -45, ASH); quad(-60, -30, 60, 4.02, -44.9, '#5E4C33'); floor(0, c, z0=-60, z1=30)
def sc_hook(t, a, b):
    u = (t - a) / (b - a); k = ss(u); camera((lerp(0, .6, k), lerp(0, .25, k), lerp(0, -3.2, k)), (lerp(0, .35, k), lerp(-.4, -.25, k), -40))
    plate('plain_dawn', z=-22, depth_amt=6); ag('AI IMAGE · ILLUSTRATION', t, 0)
def sc_adi(t, a, b):
    k = ss((t - a) / (b - a)); camera((lerp(-.15, .1, k), lerp(.25, 0, k), lerp(2.0, -.6, k)), (0, lerp(.1, -.05, k), -12))
    leaf_fan(t, lift=back(pop(t, C('s2', 'अक्षौहिणी|अक्षा') - .3, .6)), hi=SAND); ag('ADI PARVA 2 · VERSES SHOWN · ILLUSTRATION', t, a + .2)
def sc_patti(t, a, b):
    k = ss((t - a) / (b - a)); camera((lerp(-.4, .4, k), 3.4, lerp(8.4, 7.6, k)), (lerp(-.1, .1, k), .9, -2.2), lens=30)
    stage()
    cues = [C('s3', 'रथ|रत'), C('s3', 'हाथी|हाती'), C('s3', 'घोड़े|गोड़े'), C('s3', 'पैदल')]
    def drop(at, i=0): return back(pop(t, at + i * .09, .4))
    e = drop(cues[1])
    if e > .01: card(TOK['elephant'], -1.5, (1 - e) * 1.2, -4.4, 3.3, a=min(1, e * 2))
    e = drop(cues[0])
    if e > .01: card(TOK['ratha'], 1.55, (1 - e) * 1.2, -4.2, 2.3, a=min(1, e * 2))
    for i in range(3):
        e = drop(cues[2], i)
        if e > .01: card(TOK['horse'], -1.6 + i * 1.6, (1 - e) * 1.0, -1.6, 1.7, a=min(1, e * 2))
    for i in range(5):
        e = drop(cues[3], i)
        if e > .01: card(TOK['soldier'], -1.6 + i * .8, (1 - e) * .8, 1.3, 1.45, a=min(1, e * 2))
    ag('AI IMAGES · ONE PATTI · ADI PARVA 2', t, a + .2)
def sc_ladder(t, a, b):
    """x3 seven times: the patti formation multiplies (1 -> 3 -> ... -> 2,187); then x10: ten such blocks = one akshauhini"""
    t3a = C('s4', 'तीन'); t3b = C('s4', 'और') - .1; t10 = C('s4', 'दस'); dt = (t3b - t3a) / 7
    st = 0 if t < t3a else min(7, int((t - t3a) / dt) + 1); n = 3 ** st
    tenx = t >= t10 - .1; k10 = ss((t - t10 + .1) / .9)
    camera((0, .2, lerp(0, 4.5, k10)), (0, -.1, -12))
    ground_glow()
    if not tenx:
        fl = 1 - ss((t - (t3a + (st - 1) * dt)) / .4) if st > 0 else 0
        tex_plane(army_tex(n, round(fl, 1), n // 3 if st else None), 0, .15, -10, 4.8)
    else:
        for i in range(10):
            ki = back(pop(t, t10 - .1 + i * .07, .35))
            if ki <= .01: continue
            cx, cy = (i % 5 - 2) * 1.12, (.6 if i < 5 else -.6)
            tex_plane(army_tex(2187), lerp(0, cx, ki), lerp(.15, cy + .15, ki), -10, lerp(4.8, 1.06, ki), a=1.0 if i == 0 else min(1, ki * 1.5))
    ag('AI IMAGES · ADI PARVA 2 · x3 SEVEN TIMES, x10', t, a + .2)
def sc_totals(t, a, b):
    """four bars in the real 1 : 1 : 3 : 5 ratio (chariots, elephants, horses, foot) with the unit standing on top"""
    k = ss((t - a) / (b - a)); camera((lerp(-.15, .15, k), 3.0, 7.6), (0, 2.5, -1), lens=32)
    stage('#9C8253')
    R4 = [('ratha', 1, 'रथ|रत', SAND), ('elephant', 1, 'हाथी|हाती', SAND), ('horse', 3, 'घोड़े|गोड़े', BRONZE), ('soldier', 5, 'पैदल', '#E8D4A6')]
    for i, (tok, m, cue, col) in enumerate(R4):
        at = C('s5', cue); x = -1.8 + i * 1.2; g = ss((t - at) / .7)
        if g <= .01: continue
        h = .95 * m * back(min(1, g * 1.2)) if m else 0
        quad(x - .45, 0, x + .45, h, -1, col); quad(x - .45, h - .05, x + .45, h, -.99, CONCH)
        card(TOK[tok], x, h, -.95, .95 if tok != 'elephant' else 1.15, a=min(1, g * 2))
    ag('ADI PARVA 2 · PER AKSHAUHINI · RATIO TO SCALE', t, a + .2)
def ak_block(): return army_tex(10, 0, None)       # stand-in texture for one akshauhini (ten blocks)
def sc_army(t, a, b):
    k = ss((t - a) / (b - a)); camera((lerp(0, -.3, k), lerp(0, .5, k), lerp(-1.5, 1.0, k)), (0, lerp(-.5, -.3, k), -40))
    plate('plain_two', z=-22, depth_amt=7, dim=.62)
    a18 = C('s6', 'अठारह|18'); tsum = T0('s7'); m = ss((t - tsum) / .9)
    for i in range(18):
        e = back(pop(t, a18 + i * .06, .35))
        if e <= .01: continue
        cu, cv = -.31 + (i % 6) * .124, .2 - (i // 6) * .1
        cu, cv = lerp(cu, 0, m), lerp(cv, .1, m); w = lerp(.11, .42, m)
        x, y, z = scr(cu, cv, -6); hh = 6 * 18 / LENS * 2 * w * 1080 / 1920
        tex_plane(army_tex(2187), x, y, z + i * .001, hh * e, a=min(1, e) * (1 if m < .5 or i == 17 else 1 - m))
    ag('AI IMAGE · 18 x ADI PARVA 2 · OUR SUM', t, a + .2)
def sc_stri(t, a, b):
    k = ss((t - a) / (b - a)); camera((lerp(.2, -.1, k), lerp(-.1, .1, k), lerp(0, -3.4, k)), (0, -.3, -40))
    plate('lamp_night', z=-20, depth_amt=7); ag('STRI PARVA 26 · AI IMAGE', t, a + .2)
def sc_toll(t, a, b):
    """the 39-lakh army as one block; the toll as a red column of 421 such blocks, to scale; the camera cranes up it"""
    tc = T0('s10'); u = ss((t - tc) / max(.5, b - tc - .3))
    camera((0, lerp(.9, 11.5, u), 11), (0, lerp(.6, 12.2, u), -10))
    plate('dusk_after', z=-26, depth_amt=8, ycen=10.0, height=62, dim=.8)
    quad(-2.45, -.03, -1.25, 1.17, 1.99, CONCH); tex_plane(army_tex(2187), -1.85, .57, 2.0, 1.1)
    tb = C('s9', 'करोड़'); g = ss((t - (tb - .3)) / 1.0); hcol = 1.1 * 421 * max(.004, g)
    quad(.8, 0, 1.9, hcol, 2.0, VERM)
    for i in range(1, 421):
        if i * 1.1 > hcol: break
        quad(.8, i * 1.1 - .03, 1.9, i * 1.1 + .03, 2.01, '#7A1F18')
    ag('AI IMAGE · STRI PARVA 26 · BARS TO SCALE', t, a + .2)
def neq(cu, cv, z, s, a):
    for dv in (.012, -.012): scrq(cu - s, cv + dv - .004, cu + s, cv + dv + .004, z, CONCH, a)
    x, y, _ = scr(cu, cv, z); bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; hh = abs(z) * 18 / LENS
    o.scale = (.009 * 2 * hh, .07 * 2 * hh, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.location = (x, y, z + .01); o.rotation_euler = (0, 0, -.45)
    o.data.materials.append(emit_mat(color=CONCH, fade=a))
def sc_clash(t, a, b):
    """one book, two numbers: the manuscript in the middle, the army block on one side, the red toll on the other, an unequal sign between"""
    k = ss((t - a) / (b - a)); camera((0, 0, lerp(0, -.5, k)), (0, 0, -40)); leaf_fan(t, dim=.32, z0=-11)
    e1 = back(pop(t, a + .4, .4)); e2 = back(pop(t, C('s11', 'दो') + .2, .45)); m = C('s11', 'मेल')
    if e1 > .01:
        x, y, z = scr(-.22, .12, -6); tex_plane(army_tex(2187), x, y - (1 - e1) * .3, z, 1.1 * e1, a=min(1, e1))
    if e2 > .01:
        x0, y0, _ = scr(.16, -.04, -6); x1, y1, _ = scr(.28, .40, -6); quad(x0, y0, x1, lerp(y0, y1, min(1, e2)), -6, VERM)
    e3 = back(pop(t, m - .1, .35))
    if e3 > .01: neq(0, .12, -5.9, .035 * e3, min(1, e3))
    ag('ADI PARVA 2 · STRI PARVA 26 · AI IMAGE', t, a + .2)
def sc_epic(t, a, b):
    k = ss((t - a) / (b - a)); camera((lerp(.2, -.2, k), lerp(-.6, .4, k), lerp(-3.5, 3.0, k)), (0, lerp(-.2, .05, k), -12))
    leaf_fan(t, glow=lerp(.7, 1.15, k)); ag('ADI PARVA 2 · ILLUSTRATION', t, a + .2)
def sun_png():
    p = f'{CACHE}/sun.png'
    if not os.path.exists(p):
        from PIL import ImageDraw, ImageFilter; im = Image.new('RGBA', (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse([40, 40, 216, 216], fill=(241, 200, 110, 255)); g = im.filter(ImageFilter.GaussianBlur(18)); g.alpha_composite(im); g.save(p)
    return p
def leaf_png():
    p = f'{CACHE}/leaf.png'
    if not os.path.exists(p):
        Image.open(leaf_tex(3)).resize((512, 81)).save(p)
    return p
def sc_eighteen(t, a, b):
    """18 days (suns), 18 armies (blocks), 18 parvas (manuscript bundles): three rows of eighteen"""
    k = ss((t - a) / (b - a)); camera((lerp(-.12, .12, k), 0, lerp(0, -.5, k)), (0, 0, -40))
    plate('plain_dawn', z=-22, depth_amt=6, dim=.32)
    rows = [('दिन', sun_png(), 1.0), ('अक्षौहिणी', army_tex(2187), 1.0), ('पर्व', leaf_png(), .3)]
    for r, (cue, img_p, asp) in enumerate(rows):
        at = C('s14', cue)
        for i in range(18):
            e = back(pop(t, at - .1 + i * .035, .3))
            if e <= .01: continue
            cu, cv = -.36 + (i % 9) * .09, .30 - r * .165 - (i // 9) * .065
            x, y, z = scr(cu, cv, -6); w = .26 * e
            tex_plane(img_p, x, y, z, w, w * (asp if asp < 1 else 1), a=min(1, e))
    ag('18 DAYS · 18 ARMIES · 18 PARVAS', t, a + .2)
def sc_ask(t, a, b):
    k = ss((t - a) / max(1, b - a)); camera((0, lerp(.2, .6, k), lerp(-1, -3, k)), (0, -.2, -40))
    plate('plain_dawn', z=-22, depth_amt=6, dim=.5)
SCENES = [('hook', sc_hook, 's1'), ('adi', sc_adi, 's2'), ('patti', sc_patti, 's3'), ('ladder', sc_ladder, 's4'), ('totals', sc_totals, 's5'), ('army', sc_army, 's6'),
          ('stri', sc_stri, 's8'), ('toll', sc_toll, 's9'), ('clash', sc_clash, 's11'), ('epic', sc_epic, 's12'), ('eighteen', sc_eighteen, 's14'), ('ask', sc_ask, 's15')]
def bounds():
    st = [0.0] + [T0(s) - .25 for _, _, s in SCENES[1:]] + [END]
    return [(n, f, st[i], st[i + 1]) for i, (n, f, _) in enumerate(SCENES)]
def frame(t, out):
    reset(); sc = bpy.context.scene
    w = bpy.data.worlds.get('w') or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0.0
    for n, f, a, b in bounds():
        if a <= t < b or (b == END and t >= b): f(t, a, b); dip(t, a, b); break
    sc.render.filepath = out; bpy.ops.render.render(write_still=True)
def setup(samples=6):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False; sc.view_settings.view_transform = 'Standard'
    sc.cycles.max_bounces = 0; sc.cycles.transparent_max_bounces = 16; sc.render.film_transparent = False
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100; sc.render.filter_size = 1.0; BT.init(1080, 1920)
    sc.render.image_settings.file_format = 'PNG'
if __name__ == '__main__':
    if '--at' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--at') + 1].split(',')]; out = sys.argv[-1]; os.makedirs(out, exist_ok=True); setup(6)
        for t in ts: t1 = time.time(); frame(t, f'{out}/at_{t:06.2f}.png'); print(t, round(time.time() - t1, 1), 's', flush=True)
    else:
        T0_, T1_, FPS, out, smp = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]); os.makedirs(out, exist_ok=True); setup(smp)
        for i in range(int(round(T0_ * FPS)), int(round(T1_ * FPS))):
            p = f'{out}/f{i:05d}.png'
            if os.path.exists(p): continue
            t1 = time.time(); frame((i + .5) / FPS, p); print(i, round(time.time() - t1, 1), flush=True)
