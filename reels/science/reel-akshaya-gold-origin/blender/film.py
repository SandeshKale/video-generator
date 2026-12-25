#!/usr/bin/env /usr/bin/python3
"""Blender hero shots for the Akshaya Tritiya gold-origin reel (bpy 5.x pip module, run with /usr/bin/python3).
usage: /usr/bin/python3 blender/film.py SHOT OUTDIR W H SAMPLES [FPS=12]    SHOT = ring | nucleus | coins | earth | nebula
Every frame is a pure function of t (ring/nucleus/earth: analytic transforms; coins: a sequentially baked rigid-body drop, same result every run).
No text in Blender (captions/labels live in the page). Credits: HDRI = Poly Haven CC0 (assets/hdri), Earth = NASA Blue Marble/Black Marble (assets/space)."""
import bpy, math, os, sys, random
import numpy as np
from mathutils import Vector, Euler
HERE = os.path.dirname(os.path.abspath(sys.argv[0] if '__file__' not in globals() else __file__)); REPO = os.path.normpath(os.path.join(HERE, '../../../..'))
SHOT, OUT, W, Hh, SAMP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); FPS = int(sys.argv[6]) if len(sys.argv) > 6 else 12
DUR = float(os.environ.get("DUR", "6")); os.makedirs(OUT, exist_ok=True)
GOLD = (1.0, 0.62, 0.17, 1)   # linear base colour of 22 K gold

def base(world_hdri=None, strength=1.0, cam_dark=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = W, Hh; sc.render.resolution_percentage = 100; sc.render.image_settings.file_format = 'PNG'
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); N = nt.nodes; L = nt.links.new
    out = N.new('ShaderNodeOutputWorld'); bg = N.new('ShaderNodeBackground'); L(bg.outputs[0], out.inputs[0])
    if world_hdri:
        env = N.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(REPO, 'assets/hdri', world_hdri)); L(env.outputs[0], bg.inputs['Color'])
        bg.inputs['Strength'].default_value = strength
        if cam_dark:     # reflections use the HDRI, the camera sees near-black
            lp = N.new('ShaderNodeLightPath'); mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = strength; mr.inputs['To Max'].default_value = 0.0
            L(lp.outputs['Is Camera Ray'], mr.inputs['Value']); L(mr.outputs['Result'], bg.inputs['Strength'])
    else:
        bg.inputs['Color'].default_value = (0.003, 0.006, 0.01, 1); bg.inputs['Strength'].default_value = 1.0
    return sc

def gold_mat(name='gold', rough=0.16, tint=GOLD):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = tint; b.inputs['Metallic'].default_value = 1.0; b.inputs['Roughness'].default_value = rough; return m

def cam(loc, target, lens=70, fstop=None, focus=None):
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.scene.collection.objects.link(c); bpy.context.scene.camera = c
    c.data.lens = lens; c.data.sensor_width = 36
    if fstop: c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop
    set_cam(c, loc, target, focus); return c
def set_cam(c, loc, target, focus=None):
    c.location = loc; d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if c.data.dof.use_dof: c.data.dof.focus_distance = focus if focus else d.length

def ss(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def light(kind, loc, energy, size, color=(1, 1, 1), target=(0, 0, 0)):
    l = bpy.data.objects.new('l', bpy.data.lights.new('l', kind)); l.data.energy = energy; l.data.color = color
    if kind == 'AREA': l.data.size = size
    l.location = loc; l.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(l); return l

def render_loop(setter):
    sc = bpy.context.scene; n = int(DUR * FPS); only = [int(x) for x in os.environ.get('PREVIEW', '').split(',') if x]
    for i in (only or range(n)):
        p = f'{OUT}/' + (f'p_{i:04d}.png' if only else f'f_{i:04d}.png')
        t = i / FPS; setter(t, i)
        if os.path.exists(p): continue
        sc.render.filepath = p; bpy.ops.render.render(write_still=True); print('frame', i, '/', n, flush=True)

# ------------------------------------------------------------------ RING: a 22K ring spun on dark satin, macro push-out
def shot_ring():
    sc = base('brown_photostudio_02.hdr', 1.3, True)
    bpy.ops.mesh.primitive_plane_add(size=40); fl = bpy.context.object; m = bpy.data.materials.new('satin'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.006, 0.008, 0.012, 1); b.inputs['Roughness'].default_value = 0.38; b.inputs['Specular IOR Level'].default_value = 0.18; fl.data.materials.append(m)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.13, major_segments=128, minor_segments=48); ring = bpy.context.object; ring.name = 'ring'
    ring.scale = (1.0, 1.0, 1.9); bpy.ops.object.shade_smooth(); ring.data.materials.append(gold_mat())
    bpy.context.view_layer.update(); ring.location = (0, 0, 1.13)          # stands on its band: rim touches the satin plane
    ring.rotation_euler = (math.radians(90), 0, 0)
    light('AREA', (-4, -3, 5), 700, 3.0, (1.0, 0.93, 0.82), (0, 0, 1)); light('AREA', (4, 2, 3), 260, 2.5, (0.7, 0.85, 1.0), (0, 0, 1))
    c = cam((0, -4.2, 1.2), (0, 0, 1.1), lens=85, fstop=2.2, focus=4.2)
    def setter(t, i):
        k = ss(t / DUR)
        from mathutils import Quaternion
        q = Euler((math.radians(90), 0, 0)).to_quaternion()
        spin = Quaternion((0, 0, 1), math.radians(40 + 150 * (1 - (1 - t / DUR) ** 2)))        # world-Z spin, decelerating
        ring.rotation_mode = 'QUATERNION'; ring.rotation_quaternion = spin @ q
        loc = (lerp(0.1, 0.0, k), lerp(-4.2, -8.6, k), lerp(1.0, 1.8, k)); set_cam(c, loc, (0, 0, lerp(1.1, 1.0, k)), None)
        c.data.dof.focus_distance = (Vector(loc) - Vector((0, 0, 1.1))).length - 0.9
    render_loop(setter)

# ------------------------------------------------------------------ NUCLEUS: neutrons stream in and some turn into protons until 79 p + 118 n = 197
def shot_nucleus():
    sc = base('blue_photo_studio.hdr', 0.9, True)
    rng = np.random.default_rng(7); N = 197; r = 0.5
    pos = rng.normal(size=(N, 3)); pos /= np.linalg.norm(pos, axis=1)[:, None]; pos *= (rng.random(N) ** (1 / 3))[:, None] * (N ** (1 / 3) * r * 0.95)
    for _ in range(260):             # relax: push overlapping spheres apart, keep the ball compact
        d = pos[:, None, :] - pos[None, :, :]; dist = np.linalg.norm(d, axis=2) + np.eye(N) * 9; ov = np.clip(2 * r * 1.02 - dist, 0, None)
        pos += ((d / dist[:, :, None]) * ov[:, :, None]).sum(1) * 0.5 - pos * 0.02
    pos -= pos.mean(0)
    order = [int(x) for x in np.argsort(np.linalg.norm(pos, axis=1))]; core = set(order[:56])      # iron-56 seed (26 p + 30 n) in the middle
    core_p = set(order[:26]); rest = [i for i in range(N) if i not in core]; rng.shuffle(rest)
    arrive = {i: float(t) for i, t in zip(rest, np.linspace(0.6, 2.6, len(rest)))}                   # neutron arrival times (s)
    turn = {i: 2.9 + 0.025 * k for k, i in enumerate(rest[:53])}                                       # 53 neutrons become protons (beta decay): 26 + 53 = 79 p, 118 n
    mg = gold_mat('proton', 0.22); mn = bpy.data.materials.new('neutron'); mn.use_nodes = True; bn = mn.node_tree.nodes['Principled BSDF']
    bn.inputs['Base Color'].default_value = (0.20, 0.23, 0.30, 1); bn.inputs['Metallic'].default_value = 0.6; bn.inputs['Roughness'].default_value = 0.32
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=24, ring_count=14); proto = bpy.context.object; bpy.ops.object.shade_smooth(); proto.hide_render = True
    def sphere(mat):
        o = bpy.data.objects.new('n', proto.data.copy()); sc.collection.objects.link(o); o.data.materials.clear(); o.data.materials.append(mat); return o
    nobj = {i: sphere(mg if i in core_p else mn) for i in range(N)}
    gtw = {i: sphere(mg) for i in turn}
    light('AREA', (-5, -4, 6), 900, 4.0, (1.0, 0.95, 0.88), (0, 0, 0)); light('AREA', (5, 3, -2), 400, 3.0, (0.6, 0.8, 1.0), (0, 0, 0))
    c = cam((0, -11, 1), (0, 0, 0), lens=38, fstop=5.6, focus=11)
    dirs = rng.normal(size=(N, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    def setter(t, i):
        for j, o in nobj.items():
            if j in core: o.location = pos[j]; o.scale = (1, 1, 1); continue
            k = (t - (arrive[j] - 1.1)) / 1.1                                                          # flight takes 1.1 s, ease-in
            if k <= 0: o.scale = (0, 0, 0); continue
            e = ss(k) ** 1.6; o.location = (pos[j] + dirs[j] * 14) * (1 - e) + pos[j] * e; o.scale = (1, 1, 1)
        for j, o2 in gtw.items():
            s2 = ss((t - turn[j]) / 0.18); o2.location = pos[j]; o2.scale = (s2 * 1.03,) * 3
            if s2 > 0.99: nobj[j].scale = (0, 0, 0)
        ang = math.radians(-20 + 70 * t / DUR); dist = lerp(17.0, 12.5, ss(t / DUR))
        set_cam(c, (dist * math.sin(ang), -dist * math.cos(ang), lerp(2.5, 0.8, ss(t / DUR))), (0, 0, 0), None); c.data.dof.focus_distance = dist
    render_loop(setter)

# ------------------------------------------------------------------ COINS: 90 gold coins dropped onto dark cloth (rigid-body, baked once, same every run)
def shot_coins():
    sc = base('brown_photostudio_02.hdr', 1.1, True)
    bpy.ops.mesh.primitive_plane_add(size=40); fl = bpy.context.object; m = bpy.data.materials.new('cloth'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.006, 0.010, 0.014, 1); b.inputs['Roughness'].default_value = 0.34; b.inputs['Specular IOR Level'].default_value = 0.2; fl.data.materials.append(m)
    bpy.ops.rigidbody.world_add(); sc.rigidbody_world.time_scale = 1.0; sc.rigidbody_world.substeps_per_frame = 10; sc.rigidbody_world.solver_iterations = 30
    bpy.context.view_layer.objects.active = fl; bpy.ops.rigidbody.object_add(type='PASSIVE'); fl.rigid_body.friction = 0.8
    bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=0.07, vertices=48); proto = bpy.context.object; bpy.ops.object.shade_smooth()
    bev = proto.modifiers.new('b', 'BEVEL'); bev.width = 0.012; bev.segments = 2; proto.data.materials.append(gold_mat('coin', 0.2)); proto.hide_render = True; proto.hide_set(True)
    rng = random.Random(11); coins = []
    for k in range(90):
        o = proto.copy(); o.data = proto.data; o.modifiers.clear(); sc.collection.objects.link(o); o.hide_render = False; o.hide_set(False)
        o.location = (rng.uniform(-1.1, 1.1), rng.uniform(-1.1, 1.1), 0.6 + k * 0.11); o.rotation_euler = (rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5), rng.uniform(0, 6.28))
        sub = o.modifiers.new('b', 'BEVEL'); sub.width = 0.012; sub.segments = 2
        bpy.context.view_layer.objects.active = o; bpy.ops.rigidbody.object_add(type='ACTIVE'); o.rigid_body.mass = 1.0; o.rigid_body.friction = 0.55; o.rigid_body.restitution = 0.28; o.rigid_body.collision_shape = 'CYLINDER'; coins.append(o)
    light('AREA', (-4, -4, 6), 800, 3.0, (1.0, 0.92, 0.8), (0, 0, 0.3)); light('AREA', (5, 3, 3), 300, 2.5, (0.75, 0.85, 1.0), (0, 0, 0.3))
    c = cam((0, -9.0, 4.0), (0, 0, 0.5), lens=50, fstop=4.0, focus=9.5)
    sc.frame_start = 1; sc.frame_end = int(DUR * 24) + 1; n = int(DUR * FPS); step = 24 // FPS
    for fr in range(1, sc.frame_end + 1):
        sc.frame_set(fr)
        if (fr - 1) % step == 0 and (fr - 1) // step < n:
            i = (fr - 1) // step; p = f'{OUT}/f_{i:04d}.png'; t = (fr - 1) / 24
            k = ss(t / DUR); set_cam(c, (lerp(-2.6, 2.0, k), lerp(-8.2, -9.4, k), lerp(2.6, 4.6, k)), (0, 0, 0.5), None); c.data.dof.focus_distance = (c.location - Vector((0, 0, 0.5))).length
            if not os.path.exists(p): sc.render.filepath = p; bpy.ops.render.render(write_still=True); print('frame', i, '/', n, flush=True)

# ------------------------------------------------------------------ EARTH: NASA Blue/Black Marble, slow spin (assets/space/blender/earth.py)
def shot_earth():
    sys.path.insert(0, os.path.join(REPO, 'assets/space/blender')); from earth import build_earth
    build_earth(sun_dir=(1, -0.55, 0.35), res=(W, Hh), samples=SAMP, cam_dist=6.6, lon_deg=-20.0)
    sc = bpy.context.scene; e = bpy.data.objects['Earth']; sc.cycles.use_denoising = True
    def setter(t, i): e.rotation_euler[2] = math.radians(-20 + 70 * t / DUR * 0 + 20 * t)           # ~20 deg / s: west-to-east turn
    render_loop(setter)


# ------------------------------------------------------------------ NEBULA: an old gas cloud (gold flecks inside) collapses into a young Sun with a small Earth (artwork, not data)
def shot_nebula():
    sc = base(None, 1.0, True); sc.cycles.use_denoising = True
    # tiny star field on the world
    rng = random.Random(5)
    ico = bpy.data.meshes.new('pt'); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0); bm.to_mesh(ico); bm.free()
    def emat(name, col, st):
        m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); em = nt.nodes.new('ShaderNodeEmission'); out = nt.nodes.new('ShaderNodeOutputMaterial')
        em.inputs['Color'].default_value = col; em.inputs['Strength'].default_value = st; nt.links.new(em.outputs[0], out.inputs[0]); return m
    gas = emat('gas', (0.9, 0.30, 0.07, 1), 0.7); fleck = emat('fleck', (1.0, 0.72, 0.2, 1), 3.2); dust = emat('dust', (0.45, 0.52, 0.85, 1), 0.5)
    P = []
    for k in range(2600):
        r0 = 1.9 + 2.0 * math.sqrt(rng.random()); th0 = rng.uniform(0, 6.283); z0 = rng.uniform(-1, 1) * (0.3 + 0.16 * r0) * rng.choice([1, 1, .6])
        kind = 'fleck' if rng.random() < .14 else ('dust' if rng.random() < .2 else 'gas'); sz = (0.032 if kind == 'fleck' else 0.06 if kind == 'gas' else 0.026) * rng.uniform(.6, 1.5)
        o = bpy.data.objects.new('p', ico); o.data.materials.append({'gas': gas, 'fleck': fleck, 'dust': dust}[kind]); sc.collection.objects.link(o); o.scale = (sz, sz, sz); P.append((o, r0, th0, z0, sz))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1.0); sun = bpy.context.object; bpy.ops.object.shade_smooth(); sun.data.materials.append(emat('sun', (1.0, 0.5, 0.1, 1), 2.6))
    sun.visible_shadow = False
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1.0); halo = bpy.context.object; halo.visible_shadow = False; bpy.ops.object.shade_smooth()
    hm = bpy.data.materials.new('halo'); hm.use_nodes = True; nt = hm.node_tree; nt.nodes.clear(); em = nt.nodes.new('ShaderNodeEmission'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); out = nt.nodes.new('ShaderNodeOutputMaterial')
    em.inputs['Color'].default_value = (1.0, 0.55, 0.16, 1); em.inputs['Strength'].default_value = 2.2
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.5; inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.0; sc2 = nt.nodes.new('ShaderNodeMath'); sc2.operation = 'MULTIPLY'; sc2.inputs[1].default_value = 0.42
    nt.links.new(lw.outputs['Facing'], inv.inputs[1]); nt.links.new(inv.outputs[0], pw.inputs[0]); nt.links.new(pw.outputs[0], sc2.inputs[0]); nt.links.new(sc2.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); halo.data.materials.append(hm)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1.0); earth = bpy.context.object; bpy.ops.object.shade_smooth()
    em_ = bpy.data.materials.new('earth'); em_.use_nodes = True; b = em_.node_tree.nodes['Principled BSDF']; tex = em_.node_tree.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(os.path.join(REPO, 'assets/space/earth/blue-marble-topo-bathy-5400.jpg')); em_.node_tree.links.new(tex.outputs[0], b.inputs['Base Color']); em_.node_tree.links.new(tex.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0.55; b.inputs['Roughness'].default_value = 0.7; earth.data.materials.append(em_)
    light('POINT', (0, 0, 0), 26000, 0.6, (1.0, 0.8, 0.5)); c = cam((0, -17.5, 8.0), (0, 0, 0), lens=42)
    def setter(t, i):
        k = t / DUR; cl = ss((k - 0.05) / 0.9)
        for o, r0, th0, z0, sz0 in P:
            r = r0 * (1 - 0.80 * cl); z = z0 * (1 - 0.92 * cl); om = (2.2 * (5.0 / r0) ** 1.5) * (1 + 2.6 * cl) * 0.5
            th = th0 + om * t + 1.8 * cl * (5.0 / r0)
            o.location = (r * math.cos(th), r * math.sin(th), z)
            sh = 0.001 if (ss((k - 0.30) / 0.45) > 0.3 and r < 1.0 + 1.55 * ss((k - 0.30) / 0.45)) else sz0; o.scale = (sh, sh, sh)
        ig = ss((k - 0.30) / 0.45); R = 0.05 + 1.25 * ig; sun.scale = (R, R, R) if ig > 0.01 else (0.001,) * 3; halo.scale = (1.9 * R * (1 + 0.05 * math.sin(2.6 * t)) + 0.001,) * 3
        eg = ss((k - 0.66) / 0.22); ea = -0.5 + 0.14 * t; er = 0.8 * eg + 0.001; earth.scale = (er, er, er); earth.location = (2.75 * math.cos(ea), 2.75 * math.sin(ea), 0.0); earth.rotation_euler[2] = 3.0 * t
        set_cam(c, (lerp(-2.2, 1.8, ss(k)), lerp(-18.0, -15.5, ss(k)), lerp(8.2, 6.4, ss(k))), (0, 0, 0))
    render_loop(setter)


# ------------------------------------------------------------------ COVER: one still, ring standing with coins resting beside it (not a frame of the reel)
def shot_cover():
    sc = base('brown_photostudio_02.hdr', 1.3, True)
    bpy.ops.mesh.primitive_plane_add(size=40); fl = bpy.context.object; m = bpy.data.materials.new('satin'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.006, 0.008, 0.012, 1); b.inputs['Roughness'].default_value = 0.3; fl.data.materials.append(m)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.13, major_segments=128, minor_segments=48); ring = bpy.context.object; ring.scale = (1.0, 1.0, 1.9); bpy.ops.object.shade_smooth(); ring.data.materials.append(gold_mat())
    ring.location = (0, 0, 1.13); ring.rotation_euler = (math.radians(90), 0, math.radians(-28))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=0.07, vertices=64); proto = bpy.context.object; bpy.ops.object.shade_smooth(); proto.data.materials.append(gold_mat('coin', 0.2)); proto.hide_render = True
    rng = random.Random(4)
    for k, (x, y, rz) in enumerate([(1.55, 0.35, 0.4), (2.2, -0.5, 1.2), (1.2, -0.9, 2.0), (-1.9, 0.6, 0.7), (-2.4, -0.3, 2.6), (0.4, 1.2, 1.4)]):
        o = proto.copy(); o.data = proto.data; o.hide_render = False; bpy.context.scene.collection.objects.link(o); o.location = (x, y, 0.035); o.rotation_euler = (0, 0, rz)
    light('AREA', (-4, -3, 5), 800, 3.0, (1.0, 0.93, 0.82), (0, 0, 1)); light('AREA', (4, 2, 3), 300, 2.5, (0.7, 0.85, 1.0), (0, 0, 1))
    c = cam((1.9, -5.2, 2.0), (0.1, 0, 1.0), lens=60, fstop=3.2, focus=5.6)
    sc.render.filepath = f'{OUT}/cover.png'; bpy.ops.render.render(write_still=True); print('cover done')

{'cover': shot_cover, 'ring': shot_ring, 'nucleus': shot_nucleus, 'coins': shot_coins, 'earth': shot_earth, 'nebula': shot_nebula}[SHOT]()
print('done', SHOT)
