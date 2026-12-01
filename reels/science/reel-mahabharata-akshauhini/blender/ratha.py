"""Two-wheeled war chariot (ratha) built procedurally in Blender and rendered as a transparent cut-out (gen/tok_ratha_cut.png),
because the image model kept drawing four-wheeled carts. Side view with a slight three-quarter turn, lit to match the photo tokens."""
import bpy, math, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = 1024; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
def mat(name, col, rough=.6, metal=0.0, noise=True):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if noise:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 40; n.inputs['Detail'].default_value = 6
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 12); tc = nt.nodes.new('ShaderNodeTexCoord')
        nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs[0])
        cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = tuple(c * .55 for c in col[:3]) + (1,); cr.color_ramp.elements[1].color = col
        nt.links.new(n.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = col
    return m
def woodtex(m):
    """ambientCG Wood099 (CC0) colour map, box-projected, replaces the noise wood"""
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(R + '/gen/tex/wood099_color.jpg'); tx.projection = 'BOX'; tx.projection_blend = .3
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2, 2, 2); nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], tx.inputs[0]); nt.links.new(tx.outputs[0], b.inputs['Base Color']); return m
WOOD = mat('wood', (.42, .25, .12, 1)); WOOD = woodtex(WOOD); DARK = mat('dark', (.22, .13, .07, 1)); BRZ = mat('bronze', (.72, .48, .2, 1), .35, 1.0, False); FLAG = mat('flag', (1.0, .3, .02, 1), .8, 0, False)
def add(obj, m): obj.data.materials.append(m); return obj
def cyl(r, d, loc, rot=(0, 0, 0), m=WOOD, v=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); return add(bpy.context.object, m)
def box(s, loc, m=WOOD, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = s; return add(o, m)
def wheel(z):
    bpy.ops.mesh.primitive_torus_add(major_radius=.62, minor_radius=.045, location=(0, .62, z), rotation=(0, 0, 0)); add(bpy.context.object, DARK)
    bpy.ops.mesh.primitive_torus_add(major_radius=.66, minor_radius=.02, location=(0, .62, z)); add(bpy.context.object, BRZ)
    cyl(.09, .22, (0, .62, z), m=BRZ)
    for i in range(8):
        a = i / 8 * math.pi; cyl(.022, 1.22, (0, .62, z), rot=(0, math.pi / 2, a), m=WOOD, v=8)
for z in (-.55, .55): wheel(z)
cyl(.04, 1.3, (0, .62, 0), rot=(math.pi / 2, 0, 0), m=DARK)                     # axle
box((1.2, .07, .95), (0, .8, 0))                                                   # standing platform
for x in (-.58, .58):
    for z in (-.45, .45): cyl(.025, .5, (x, 1.05, z), rot=(math.pi / 2, 0, 0), m=WOOD, v=8)                # railing posts
box((1.2, .04, .04), (0, 1.3, -.45), BRZ); box((1.2, .04, .04), (0, 1.3, .45), BRZ); box((.04, .04, .95), (.58, 1.3, 0), BRZ)
box((.05, .5, .95), (.6, 1.05, 0), DARK)                                           # front guard
cyl(.035, 1.3, (1.2, .74, 0), rot=(0, math.pi / 2 - .08, 0), m=DARK)            # draught pole
box((.05, .05, 1.0), (1.82, .8, 0), DARK)                                          # yoke
cyl(.015, 1.4, (-.5, 1.5, .4), rot=(math.pi / 2, 0, 0), m=DARK, v=8)                                         # flag staff
bpy.ops.mesh.primitive_plane_add(size=1, location=(-.24, 2.0, .4)); f = bpy.context.object; f.scale = (.45, .26, 1)
bpy.ops.object.transform_apply(scale=True); add(f, FLAG); f.data.vertices[0].co.x += .2                                         # pennant
for o in bpy.context.scene.objects: o.rotation_euler.x += 0
cd = bpy.data.cameras.new('c'); cd.type = 'ORTHO'; cd.ortho_scale = 4.0; cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (.8 + 3.5 * math.sin(.35), 1.15, 9 * math.cos(.35)); cam.rotation_euler = (0, .35, 0)
cam.location = (.75 + 9 * math.sin(.35), 1.2, 9 * math.cos(.35))
ld = bpy.data.lights.new('s', 'SUN'); ld.energy = 3.5; ld.angle = .2; L = bpy.data.objects.new('s', ld); sc.collection.objects.link(L); L.rotation_euler = (-.9, .6, .2)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.75, .7, .62, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7
sc.render.filepath = R + '/gen/tok_ratha_cut.png'; sc.render.image_settings.color_mode = 'RGBA'; bpy.ops.render.render(write_still=True)
from PIL import Image
im = Image.open(sc.render.filepath); bb = im.getbbox(); im = im.crop(bb); im.save(sc.render.filepath)
