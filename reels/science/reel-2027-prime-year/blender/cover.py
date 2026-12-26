"""Cover still (cover-exclusive composition: low 3/4 view of the leftover cubes, never used in the reel). python cover.py out.png [samples]"""
import sys, runpy, os
out = sys.argv[1]; smp = sys.argv[2] if len(sys.argv) > 2 else '40'
sys.argv = ['scene.py', '0', '-1', smp, '/tmp/p27cover']
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scene.py'))
import bpy, math
from mathutils import Vector
sc = g['sc']; cam = g['cam']; camd = g['camd']; STAGES = g['STAGES']
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920
g['set_frame'](0)   # square layout
cam.location = (3.2, -4.2, 1.15); cam.rotation_mode = 'QUATERNION'
cam.rotation_quaternion = (Vector((0.0, 0.0, 0.25)) - Vector(cam.location)).to_track_quat('-Z', 'Y'); camd.lens = 42
camd.dof.use_dof = True; camd.dof.focus_distance = (Vector((0, 0, .25)) - Vector(cam.location)).length; camd.dof.aperture_fstop = 2.8
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
