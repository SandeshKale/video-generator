"""Mahabharata ki ginti — film in Blender (option 2: CPU photoreal stills moved with real depth parallax). Every frame is a pure function of t.
usage: /usr/bin/python3 film.py --at t1,t2,...  OUTDIR        (mockup / spot frames)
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
    TXT.clear()
_imgs = {}
def img(path):
    if path not in _imgs or _imgs[path].name not in bpy.data.images: _imgs[path] = bpy.data.images.load(path, check_existing=True)
    return _imgs[path]
def emit_mat(path=None, color=None, alpha=False, strength=1.0):
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = strength
    if path:
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(path); tx.interpolation = 'Linear'; tx.extension = 'EXTEND'; nt.links.new(tx.outputs[0], e.inputs[0])
        if alpha:
            tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(tx.outputs[1], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); return m
    else: e.inputs[0].default_value = lin(color)
    nt.links.new(e.outputs[0], out.inputs[0]); return m
def camera(loc, look, lens=35):
    global CAM
    cd = bpy.data.cameras.new('c'); cd.lens = lens; cd.clip_start = .05; cd.clip_end = 500          # default sensor (36 mm, AUTO fit = the 1920 px height)
    CAM = bpy.data.objects.new('c', cd); bpy.context.scene.collection.objects.link(CAM); bpy.context.scene.camera = CAM; CAM.location = loc
    from mathutils import Matrix, Vector
    f = Vector(np.array(look, float) - np.array(loc, float)).normalized(); r = f.cross(Vector((0, 1, 0))).normalized(); u = r.cross(f)   # world is Y-up: no roll
    CAM.rotation_mode = 'XYZ'; CAM.rotation_euler = Matrix((r, u, -f)).transposed().to_euler(); bpy.context.view_layer.update(); return CAM
def plate(pid, z=-20.0, height=None, depth_amt=6.0, sub=(180, 315), lens=35, ycen=0.0):
    """photo plate filling the frame for a camera at the origin looking -Z; near pixels pushed toward the camera by depth_amt units"""
    im = Image.open(f'{G}/{pid}.png'); w, h = im.size; H = height or (abs(z) * 36 / lens) * 1.16; W = H * w / h
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub[0], y_subdivisions=sub[1], size=1); o = bpy.context.object; o.scale = (W, H, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = (0, ycen, z); tex = bpy.data.textures.new('d', 'IMAGE'); tex.image = img(f'{G}/{pid}_depth.png'); tex.extension = 'EXTEND'
    md = o.modifiers.new('disp', 'DISPLACE'); md.texture = tex; md.texture_coords = 'UV'; md.direction = 'Z'; md.strength = depth_amt; md.mid_level = 0.0
    o.data.materials.append(emit_mat(f'{G}/{pid}.png')); return o
def card(path, x, y, z, h, rot=0.0):
    """upright cut-out (RGBA) standing on y = floor level, facing +Z"""
    im = Image.open(path); w, hh = im.size; W = h * w / hh
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (W, h, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = (x, y + h / 2, z); o.rotation_euler = (0, rot, 0); o.data.materials.append(emit_mat(path, alpha=True)); return o
def quad(x0, y0, x1, y1, z, color, strength=1.0):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (x1 - x0, y1 - y0, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = ((x0 + x1) / 2, (y0 + y1) / 2, z); o.data.materials.append(emit_mat(color=color, strength=strength)); return o
def floor(y, color, z0=-60, z1=5, w=80):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (w, z1 - z0, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = (-math.pi / 2, 0, 0); o.location = (0, y, (z0 + z1) / 2); o.data.materials.append(emit_mat(color=color)); return o
def txt(s, font, px, fill, u, v, align='center', alpha=1.0, outline=(INK, 4)):
    if alpha <= .01: return
    o = BT.label(CAM, s, font, px, fill=fill, u=u, v=v, dist=2.0, align=align, outline=outline);
    if alpha < .99: BT.set_alpha(o, alpha)
    TXT.append(o); return o
def tag(s, u=-.36, v=-.165): txt(s, MONO, 22, '#E8DFCB', u, v, 'left', outline=(INK, 3))
# ------------------------------------------------------------------ scenes (mockup set; the full build adds the rest)
def sc_hook(t, u):
    k = ss(u); camera((lerp(0, .9, k), lerp(0, .35, k), lerp(0, -5.5, k)), (lerp(0, .5, k), lerp(-.4, -.2, k), -40))
    plate('plain_dawn', z=-22, depth_amt=9)
    txt('कितने योद्धा?', YATRA, 104, CONCH, 0, .33); txt('महाभारत ख़ुद हिसाब देता है', YATRA, 52, SAND, 0, .265)
    tag('AI IMAGE · ILLUSTRATION', -.40, -.165)
def sc_patti(t, u):
    k = ss(u); camera((lerp(-.7, .7, k), 1.7, 7.2), (lerp(-.15, .15, k), 1.25, -3), lens=30)
    quad(-60, 4, 60, 60, -45, ASH); quad(-60, -30, 60, 4.02, -44.9, '#6E5A3C'); floor(0, '#B89A62', z0=-60, z1=30)
    T = {n: f'{G}/tok_{n}_cut.png' for n in ('chariot', 'elephant', 'horse', 'soldier')}
    card(T['elephant'], -1.35, 0, -4.2, 3.3); card(T['chariot'], 1.75, 0, -4.0, 2.3)          # back row: 1 elephant, 1 chariot
    for i in range(3): card(T['horse'], -1.9 + i * 1.9, 0, -1.6, 1.75)                          # middle row: 3 horses
    for i in range(5): card(T['soldier'], -2.4 + i * 1.2, 0, 1.4, 1.6)                          # front row: 5 foot soldiers
    txt('पत्ति', YATRA, 110, CONCH, 0, .34)
    for i, (n, c) in enumerate((('1', 'रथ'), ('1', 'हाथी'), ('3', 'घोड़े'), ('5', 'पैदल'))):
        x = -.33 + i * .22; txt(n, NUMF, 64, SAND, x, .262); txt(c, YATRA, 40, CONCH, x, .226)
    tag('AI IMAGES · ADI PARVA 2', -.40, -.165)
def sc_toll(t, u):
    k = ss(u); camera((0, lerp(.6, 9.5, ss(u * 1.15)), 11), (0, lerp(.4, 10.2, ss(u * 1.15)), -10))
    plate('dusk_after', z=-26, depth_amt=8, ycen=4.5, height=48)
    quad(-1.9, 0, -.8, 1.1, 2.0, CONCH)                                       # 39 lakh = one block
    n = 421; hcol = 1.1 * n                                                   # 166 crore = 421 blocks (to scale), column far above the frame
    quad(.6, 0, 1.7, hcol, 2.0, VERM)
    for i in range(1, 40): quad(.6, i * 1.1 - .03, 1.7, i * 1.1 + .03, 2.01, '#7A1F18')
    txt('39 लाख', YATRA, 60, CONCH, -.17, .03); txt('166 करोड़', YATRA, 70, '#F3B3A8', .02, .33)
    txt('421×', NUMF, 120, CONCH, .02, .25); tag('AI IMAGE · STRI PARVA 26 · BARS TO SCALE', -.40, -.165)
SC = {'hook': sc_hook, 'patti': sc_patti, 'toll': sc_toll}
def frame(name, t, u, out, samples=6):
    reset(); sc = bpy.context.scene
    w = bpy.data.worlds.get('w') or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0.0
    SC[name](t, u); sc.render.filepath = out; bpy.ops.render.render(write_still=True)
def setup(samples=6):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False; sc.view_settings.view_transform = 'Standard'
    sc.cycles.max_bounces = 0; sc.cycles.transparent_max_bounces = 16; sc.render.film_transparent = False
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100; sc.render.filter_size = 1.0; BT.init(1080, 1920)
    sc.render.image_settings.file_format = 'PNG'
if __name__ == '__main__':
    if '--mock' in sys.argv:
        out = sys.argv[-1]; os.makedirs(out, exist_ok=True); setup(6)
        for name, u in (('hook', .15), ('hook', .85), ('patti', .3), ('patti', .8), ('toll', .05), ('toll', .7)):
            t1 = time.time(); frame(name, 0, u, f'{out}/{name}_{int(u * 100):02d}.png'); print(name, u, round(time.time() - t1, 1), 's', flush=True)
