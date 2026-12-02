"""Cinematic kit for the Mahabharata film (v2): lit Cycles world, real free assets (Blendkit animated elephant + rigged horse share one
Rigify quadruped rig, so the elephant's walk drives both; rigged warrior posed), Nishita sky with a real sun, ambientCG ground,
volumetric haze for god rays, wind-blown banners, drifting dust. Every frame is set from t (scene frame for actions, transforms by code)."""
import bpy, math, os, sys
from mathutils import Vector, Matrix
BK = '/tmp/art/bk'; GROUND = '/tmp/art/dl/ground/Ground109/Ground109_1K-JPG_'
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (1,)
def ss(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def setup(w=720, h=1280, samples=24):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1; sc.cycles.transmission_bounces = 2; sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 4.0; sc.cycles.volume_max_steps = 64; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .05
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.file_format = 'PNG'
    sc.render.fps = 24; return sc
def sky(sun_el=8, sun_az=200, strength=.35, haze=0.02):
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    s = nt.nodes.new('ShaderNodeTexSky'); s.sky_type = 'MULTIPLE_SCATTERING' if hasattr(s, 'sky_type') and 'MULTIPLE_SCATTERING' in [i.identifier for i in s.bl_rna.properties['sky_type'].enum_items] else 'NISHITA'
    s.sun_elevation = math.radians(sun_el); s.sun_rotation = math.radians(sun_az); s.altitude = 200; s.air_density = 1.4; s.aerosol_density = 3.0
    bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs[1].default_value = strength * .7; o = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(s.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], o.inputs[0])
    if haze > 0:
        v = nt.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = haze; v.inputs['Color'].default_value = (1, .86, .7, 1); v.inputs['Anisotropy'].default_value = .6
        nt.links.new(v.outputs[0], o.inputs['Volume'])
    d = bpy.data.lights.new('sun', 'SUN'); d.energy = 5.5 * max(.15, math.sin(math.radians(max(sun_el, 2)))) ** .5; d.angle = math.radians(1.5); d.color = (1, .78, .55)
    L = bpy.data.objects.new('sun', d); sc.collection.objects.link(L)
    el, az = math.radians(sun_el), math.radians(sun_az); dirv = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))
    L.rotation_euler = (-dirv).to_track_quat('-Z', 'Y').to_euler(); return s, d, L
def ground(size=400, scale=60, disp=.6):
    bpy.ops.mesh.primitive_plane_add(size=size); g = bpy.context.object; g.name = 'ground'
    md = g.modifiers.new('sub', 'SUBSURF'); md.subdivision_type = 'SIMPLE'; md.levels = md.render_levels = 6
    tx = bpy.data.textures.new('dn', 'CLOUDS'); tx.noise_scale = 18; dm = g.modifiers.new('d', 'DISPLACE'); dm.texture = tx; dm.strength = disp
    m = bpy.data.materials.new('ground'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs['UV'], mp.inputs[0])
    def tex(n, col=True):
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(GROUND + n + '.jpg', check_existing=True)
        if not col: t.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs[0], t.inputs[0]); return t
    c = tex('Color'); hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .85; hs.inputs['Value'].default_value = 1.05; nt.links.new(c.outputs[0], hs.inputs['Color']); nt.links.new(hs.outputs[0], b.inputs['Base Color'])
    r = tex('Roughness', False); nt.links.new(r.outputs[0], b.inputs['Roughness'])
    n = tex('NormalGL', False); nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 1.2; nt.links.new(n.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal'])
    g.data.materials.append(m); return g
def load(fn, name):
    with bpy.data.libraries.load(f'{BK}/{fn}', link=False) as (fr, to):
        to.objects = [n for n in fr.objects if not n.startswith(('WGT', 'Sphere', 'cs_'))]; to.actions = list(fr.actions)
    col = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(col); arm = None
    for o in to.objects:
        if o is None: continue
        col.objects.link(o)
        if o.type == 'ARMATURE' and (arm is None or o.name in ('rig', 'Indian Warrior')): arm = o
    roots = [o for o in to.objects if o is not None and o.parent is None]
    return col, arm, list(to.actions), roots
def bounds(col):
    bpy.context.view_layer.update(); lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in col.objects:
        if o.type != 'MESH' or o.hide_render: continue
        for c in o.bound_box:
            p = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, p)); hi = Vector(map(max, hi, p))
    return lo, hi
def instance(col, loc=(0, 0, 0), rot=0.0, scale=1.0, name='inst'):
    e = bpy.data.objects.new(name, None); e.instance_type = 'COLLECTION'; e.instance_collection = col; bpy.context.scene.collection.objects.link(e)
    e.location = loc; e.rotation_euler = (0, 0, rot); e.scale = (scale,) * 3; return e
def hide_master(col):
    lc = bpy.context.view_layer.layer_collection.children.get(col.name)
    if lc: lc.exclude = True
def camera(lens=32, fstop=None, focus=None):
    cd = bpy.data.cameras.new('cam'); cd.lens = lens; cd.clip_start = .1; cd.clip_end = 3000; cd.sensor_width = 36
    if fstop:
        cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop; cd.dof.focus_distance = focus or 10
    c = bpy.data.objects.new('cam', cd); bpy.context.scene.collection.objects.link(c); bpy.context.scene.camera = c; return c
def aim(cam, loc, tgt, roll=0.0):
    cam.location = loc; d = Vector(tgt) - Vector(loc); q = d.to_track_quat('-Z', 'Y'); cam.rotation_euler = q.to_euler()
    if roll: cam.rotation_euler.rotate_axis('Z', roll)
def banner_cloth(w=1.2, h=2.2, color='#C8352A', trim='#D9B26A'):
    """a wind-blown pennant: subdivided plane with a Wave modifier whose time comes from the scene frame"""
    bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.scale = (w, h, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    p.rotation_euler = (math.pi / 2, 0, 0); bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    for v in p.data.vertices: v.co.x += w / 2
    s = p.modifiers.new('s', 'SUBSURF'); s.subdivision_type = 'SIMPLE'; s.levels = s.render_levels = 4
    wv = p.modifiers.new('w', 'WAVE'); wv.use_normal = False; wv.use_y = False; wv.use_x = True; wv.height = .12; wv.width = .9; wv.speed = .12; wv.narrowness = 1.2; wv.start_position_x = 0
    vg = p.vertex_groups.new(name='free'); vg.add([v.index for v in p.data.vertices], 1.0, 'REPLACE')
    for v in p.data.vertices: vg.add([v.index], min(1, v.co.x / w), 'REPLACE')
    wv.vertex_group = 'free'
    m = bpy.data.materials.new('cloth'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(color); b.inputs['Roughness'].default_value = .85
    b.inputs['Sheen Weight'].default_value = .4; b.inputs['Transmission Weight'].default_value = 0; m.use_backface_culling = False
    try: b.inputs['Subsurface Weight'].default_value = .15
    except Exception: pass
    p.data.materials.append(m); return p
def pole(h=4.5, r=.03):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=10); o = bpy.context.object; o.location.z = h / 2
    m = bpy.data.materials.new('wood'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = lin('#3B2414'); o.data.materials.append(m); return o
def standard(x, y, h=4.5, color='#C8352A'):
    """banner on a pole; returns the pole (banner parented)"""
    p = pole(h); p.location = (x, y, h / 2); b = banner_cloth(color=color); b.location = (x, y, h - 1.15); return p, b

# ------------------------------------------------------------------ rig poses (all from t)
def warrior_setup(arm):
    pb = arm.pose.bones
    for b in ('c_hand_ik.l', 'c_hand_ik.r', 'c_foot_ik.l', 'c_foot_ik.r'):
        if b in pb and pb[b].get('ik_fk_switch') is not None: pb[b]['ik_fk_switch'] = 1.0       # FK arms and legs
    for b in pb: b.rotation_mode = 'XYZ'
def warrior_pose(arm, t, walk=0.0, phase=0.0, spear=True):
    """arms down (spear arm forward), optional march cycle (walk 0..1 blends idle -> stride), breathing"""
    pb = arm.pose.bones; w = 2 * math.pi * 0.95 * t + phase; s = math.sin(w) * walk
    pb['c_arm_fk.l'].rotation_euler = (math.radians(-18 * s), 0, math.radians(62))
    pb['c_arm_fk.r'].rotation_euler = (math.radians(-12 if spear else 18 * s), 0, math.radians(-58))
    pb['c_forearm_fk.r'].rotation_euler = (0, 0, math.radians(-10 if spear else 0))
    for side, sg in (('l', 1), ('r', -1)):
        th = pb['c_thigh_fk.' + side]; lg = pb['c_leg_fk.' + side]; a = math.sin(w + (0 if side == 'l' else math.pi)) * walk
        th.rotation_euler = (math.radians(28 * a), 0, 0); lg.rotation_euler = (math.radians(-max(0, -math.cos(w + (0 if side == 'l' else math.pi))) * 40 * walk), 0, 0)
    if 'c_spine_02.x' in pb: pb['c_spine_02.x'].rotation_euler = (math.radians(1.2 * math.sin(2 * math.pi * .25 * t + phase)), 0, 0)
    if 'c_root_master.x' in pb: pb['c_root_master.x'].location = (0, 0, abs(math.cos(w)) * .03 * walk)
def _fcurves(act):
    if hasattr(act, 'fcurves') and len(getattr(act, 'fcurves', [])): return list(act.fcurves)
    out = []
    for L in getattr(act, 'layers', []):
        for st in L.strips:
            for sl in act.slots:
                cb = st.channelbag(sl)
                if cb: out += list(cb.fcurves)
    return out
_FC = {}
def apply_action(arm, act, frame):
    """evaluate every F-curve of `act` at `frame` and write it into this rig's pose (per-rig time, no shared scene frame)"""
    if act.name not in _FC: _FC[act.name] = _fcurves(act)
    for fc in _FC[act.name]:
        try:
            owner, prop = fc.data_path.rsplit('.', 1); tgt = arm.path_resolve(owner)
            v = getattr(tgt, prop)
            if hasattr(v, '__len__'): v[fc.array_index] = fc.evaluate(frame)
            else: setattr(tgt, prop, fc.evaluate(frame))
        except Exception: pass
def quad_walk(arm, act, t, speed=1.0, offset=0.0):
    """loop the elephant's 50-frame walk on any rig with the same Rigify bone names, at this rig's own time"""
    f0, f1 = act.frame_range; n = f1 - f0; fr = f0 + ((t * 24 * speed + offset) % n); apply_action(arm, act, fr); return fr
def strip_anim(arm):
    if arm.animation_data: arm.animation_data.action = None
def exr_setup():
    sc = bpy.context.scene; sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth = '16'
    sc.render.image_settings.exr_codec = 'DWAA'; sc.view_layers[0].use_pass_z = True
def sun_uv(cam, sun_obj):
    from bpy_extras.object_utils import world_to_camera_view
    d = sun_obj.matrix_world.to_3x3() @ Vector((0, 0, 1)); p = cam.location + d * 2000
    v = world_to_camera_view(bpy.context.scene, cam, p); return (v.x, 1 - v.y, v.z)

# ------------------------------------------------------------------ props built here (Z-up)
WOODTEX = '/tmp/art/dl/wood/Wood099_1K-JPG_Color.jpg'
LEAVES = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/gen/leaves'
def mat_pbr(name, col, rough=.6, metal=0., tex=None, scale=2.0, emit=None, estr=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Base Color'].default_value = lin(col)
    if tex:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex, check_existing=True); t.projection = 'BOX'; t.projection_blend = .3
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale,) * 3
        nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], t.inputs[0])
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0
        nt.links.new(t.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = lin(col); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value = lin(emit); b.inputs['Emission Strength'].default_value = estr
    return m
def _add(o, m, parent=None):
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o
def build_ratha(name='ratha'):
    """two-wheeled war chariot facing +X, wheels on the Y axle; returns (root, [wheel empties]) -- spin wheels about local Y"""
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    W = mat_pbr('rwood', '#9A6A3C', .55, tex=WOODTEX, scale=3); D = mat_pbr('rdark', '#4A2E18', .6, tex=WOODTEX, scale=3); B = mat_pbr('rbronze', '#B8862E', .3, 1.0); F = mat_pbr('rflag', '#D8541A', .8)
    wheels = []
    for y in (-.62, .62):
        hub = bpy.data.objects.new('wheel', None); bpy.context.scene.collection.objects.link(hub); hub.parent = root; hub.location = (0, y, .62); wheels.append(hub)
        bpy.ops.mesh.primitive_torus_add(major_radius=.6, minor_radius=.045, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0)); _add(bpy.context.object, D, hub)
        bpy.ops.mesh.primitive_torus_add(major_radius=.64, minor_radius=.018, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0)); _add(bpy.context.object, B, hub)
        bpy.ops.mesh.primitive_cylinder_add(radius=.09, depth=.2, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0)); _add(bpy.context.object, B, hub)
        for i in range(8):
            a = i / 8 * math.pi; bpy.ops.mesh.primitive_cylinder_add(radius=.022, depth=1.18, vertices=8, location=(0, 0, 0), rotation=(0, a, 0)); _add(bpy.context.object, W, hub)
    bpy.ops.mesh.primitive_cylinder_add(radius=.035, depth=1.36, location=(0, 0, .62), rotation=(math.pi / 2, 0, 0)); _add(bpy.context.object, D, root)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, .82)); o = bpy.context.object; o.scale = (1.15, .95, .06); _add(o, W, root)
    for x in (-.55, .55):
        for y in (-.45, .45):
            bpy.ops.mesh.primitive_cylinder_add(radius=.024, depth=.5, vertices=8, location=(x, y, 1.08)); _add(bpy.context.object, W, root)
    for y in (-.45, .45):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, y, 1.32)); o = bpy.context.object; o.scale = (1.15, .04, .04); _add(o, B, root)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(.58, 0, 1.06)); o = bpy.context.object; o.scale = (.05, .95, .5); _add(o, D, root)
    bpy.ops.mesh.primitive_cylinder_add(radius=.035, depth=2.0, location=(1.5, 0, .82), rotation=(0, math.pi / 2 - .06, 0)); _add(bpy.context.object, D, root)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(2.45, 0, .9)); o = bpy.context.object; o.scale = (.06, 1.2, .06); _add(o, D, root)
    bpy.ops.mesh.primitive_cylinder_add(radius=.016, depth=1.7, vertices=8, location=(-.5, .4, 1.7)); _add(bpy.context.object, D, root)
    fl = banner_cloth(.55, .36, '#D8541A'); fl.parent = root; fl.location = (-.5, .4, 2.35)
    return root, wheels
def palm_leaf(i=0, hi=False, length=1.0):
    """one palm leaf (2400x380 texture of the Adi Parva verses), lying in XY, long axis X; slight bend"""
    bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.scale = (length, length * 380 / 2400, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    s = p.modifiers.new('s', 'SUBSURF'); s.subdivision_type = 'SIMPLE'; s.levels = s.render_levels = 3
    d = p.modifiers.new('b', 'SIMPLE_DEFORM'); d.deform_method = 'BEND'; d.deform_axis = 'Y'; d.angle = math.radians(8)
    m = bpy.data.materials.new('leaf'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(f'{LEAVES}/leaf_{i % 11}{"_hi" if hi and i == 0 else ""}.png', check_existing=True)
    nt.links.new(t.outputs[0], b.inputs['Base Color']); nt.links.new(t.outputs[1], b.inputs['Alpha']); b.inputs['Roughness'].default_value = .62
    try: b.inputs['Subsurface Weight'].default_value = .2
    except Exception: pass
    p.data.materials.append(m); return p
def diya(loc, scale=1.0):
    """free Blendkit clay diya scan + flame (emissive drop) + flickering warm point light; returns (flame, light)"""
    with bpy.data.libraries.load('/tmp/art/dl/bk_diya/diya.blend', link=False) as (fr, to): to.objects = list(fr.objects)
    for o in to.objects:
        if o is None or o.type != 'MESH': continue
        bpy.context.scene.collection.objects.link(o); o.location = loc; s = 1.4 * scale; o.scale = (s * o.scale[0], s * o.scale[1], s * o.scale[2])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.012 * scale * 1.4, location=(loc[0] - .045 * scale, loc[1], loc[2] + .07 * scale)); fl = bpy.context.object; fl.scale.z = 2.4
    fm = bpy.data.materials.new('flame'); fm.use_nodes = True; nt = fm.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .55, .15, 1); e.inputs[1].default_value = 60
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); fl.data.materials.append(fm); fl.visible_shadow = False
    L = bpy.data.lights.new('fire', 'POINT'); L.energy = 22 * scale * scale; L.color = (1, .58, .25); L.shadow_soft_size = .02
    lo = bpy.data.objects.new('fire', L); bpy.context.scene.collection.objects.link(lo); lo.location = fl.location + Vector((0, 0, .03)); return fl, lo
def stone_pillar(h=1.0, r=.8):
    m = mat_pbr('stone', '#B99A72', .85, tex=GROUND + 'Color.jpg', scale=.6)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=1, vertices=12); p = bpy.context.object; p.data.materials.append(m)
    for v in p.data.vertices: v.co.z += .5
    bv = p.modifiers.new('bv', 'BEVEL'); bv.width = .06; bv.segments = 2; return p
def embers(n=140, seed=3):
    rng = random.Random(seed); m = bpy.data.materials.new('ember'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .42, .08, 1); e.inputs[1].default_value = 40
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); out = []
    for i in range(n):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=.012 + rng.random() * .02, subdivisions=1); s = bpy.context.object; s.data.materials.append(m); s.visible_shadow = False
        out.append((s, rng.uniform(-6, 6), rng.uniform(-2, 14), rng.random(), .35 + rng.random() * .5, rng.uniform(-.4, .4)))
    return out
def embers_at(E, t, x0=0, y0=0, h=6.0):
    for s, x, y, ph, sp, dr in E:
        u = (t * sp * .25 + ph) % 1.0; s.location = (x0 + x + dr * math.sin(t * 1.7 + ph * 9) + u * dr * 3, y0 + y, u * h); s.scale = (1 - u,) * 3
import random
