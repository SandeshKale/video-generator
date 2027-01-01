# exec'd by film.py: the sun-arc plate (S5), the year chart (S6) and the lighthouse + sea + sky set (S7-S9).  Units: plates 1 unit ~ 1 chart unit; lighthouse set 1 unit = 5 m.
SETS = {'globe': [GL, ATM, RIB] + list(PIN_IP[:2]) + PIN_IP[2] + list(PIN_DG[:2]) + PIN_DG[2], 'plate': [], 'chart': [], 'lh': []}
def reg(name, o): SETS[name].append(o); return o
def quad(cx, cz, w, h, mat, y=0.0, rot=0.):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(cx, y, cz), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.scale = (w, h, 1); o.data.materials.append(mat); return o
def poly(points, color, w=.04, strength=2.0, mat=None):
    cu = bpy.data.curves.new('p', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); sp.points.add(len(points) - 1)
    for i, p in enumerate(points): sp.points[i].co = (p[0], p[1], p[2], 1)
    cu.bevel_depth = w; cu.bevel_resolution = 2; cu.fill_mode = 'FULL'; o = bpy.data.objects.new('poly', cu); sc.collection.objects.link(o); o.data.materials.append(mat or emat(color, 1, strength)); return o
M_PLATE = emat('#0B1740', 1, 1.0); M_GRID = emat('#26357a', 1, 1.0); M_CREAM = emat(CREAM, 1, 1.0); M_GOLD = emat(GOLD, 1, 1.0); M_ICE = emat(ICE, 1, 1.0); M_CORAL = emat(CORAL, 1, 1.0)
# ------------------------------------------------------------------ S5 sun-arc plate (offset x = 100)
OA = Vector((100, 0, 0))
def ax(h): return OA.x + (h - 11.25) * .52
def az(alt): return alt * .085
PL = {}
reg('plate', quad(OA.x, 2.3, 7.4, 8.4, M_PLATE, y=.3))
for h in range(6, 17, 2): reg('plate', quad(ax(h), 2.0, .012, 7.4, M_GRID, y=.25))                              # vertical hour grid
for a in (20, 40, 60): reg('plate', quad(OA.x, az(a), 6.9, .012, M_GRID, y=.25))                                # altitude grid
PL['axis'] = reg('plate', quad(OA.x, 0, 6.9, .05, M_CREAM)); PL['tick'] = [reg('plate', quad(ax(h), 0, .03, .22, M_CREAM)) for h in range(6, 17, 2)]
def arc_pts(p, date, step=.1):
    r = geo.sunrise_ist(p[1], p[0], date)[0]; s = geo.sunset_ist(p[1], p[0], date); pts = []; t = r
    while t < s: pts.append((ax(t), 0, az(max(0, geo.altitude(p[1], p[0], date, t))))); t += step
    pts.append((ax(s), 0, 0)); return pts
PL['cur'] = reg('plate', quad(OA.x, 3.2, .05, 6.9, emat(CREAM, .55, 1.4), y=.2)); PL['curg'] = reg('plate', quad(OA.x, 3.2, .2, 6.9, emat(GOLD, .05, 1.0), y=.22))
PTS_IP = arc_pts(geo.IP, UNIT); PTS_DG = arc_pts(geo.DONG, UNIT)
PL['arc_ip'] = reg('plate', poly(PTS_IP, GOLD, .06, 1.0)); PL['arc_dg'] = reg('plate', poly(PTS_DG, ICE, .06, 1.0))
BEAD_IP = reg('plate', obj('uv_sphere', (0, -.1, 0), emat('#fff1c2', 1, 3.0), radius=.17)); BEAD_DG = reg('plate', obj('uv_sphere', (0, -.1, 0), emat('#f2f7ff', 1, 3.0), radius=.17))
for k in ('arc_ip', 'arc_dg'): PL[k].data.bevel_factor_end = 0.0
N_IP, N_DG = geo.noon_ist(geo.IP[0], UNIT), geo.noon_ist(geo.DONG[0], UNIT)
PL['noon_ip'] = reg('plate', quad(ax(N_IP), 2.9, .035, 5.8, emat(GOLD, .6, 1.0), y=.2)); PL['noon_dg'] = reg('plate', quad(ax(N_DG), 2.0, .035, 4.0, emat(ICE, .6, 1.0), y=.2))
PL['bracket'] = reg('plate', quad((ax(N_IP) + ax(N_DG)) / 2, 5.75, abs(ax(N_IP) - ax(N_DG)) + .05, .07, M_CREAM))
RS_IP, RS_DG = geo.sunrise_ist(geo.IP[1], geo.IP[0], UNIT)[0], geo.sunrise_ist(geo.DONG[1], geo.DONG[0], UNIT)[0]; SS_IP, SS_DG = geo.sunset_ist(geo.IP[1], geo.IP[0], UNIT), geo.sunset_ist(geo.DONG[1], geo.DONG[0], UNIT)
PL['dot_ip'] = reg('plate', obj('uv_sphere', (ax(RS_IP), -.05, 0), M_GOLD, radius=.12)); PL['dot_dg'] = reg('plate', obj('uv_sphere', (ax(RS_DG), -.05, 0), M_ICE, radius=.12))
PL['day_ip'] = reg('plate', quad((ax(RS_IP) + ax(SS_IP)) / 2, -.55, ax(SS_IP) - ax(RS_IP), .09, M_GOLD)); PL['day_dg'] = reg('plate', quad((ax(RS_DG) + ax(SS_DG)) / 2, -1.05, ax(SS_DG) - ax(RS_DG), .09, M_ICE))
for k in ('day_ip', 'day_dg'): PL[k].scale.x = .0001
# ------------------------------------------------------------------ S6 year chart (offset x = 200)
OC = Vector((200, 0, 0)); GAPS = geo.gap_series(); D0 = GAPS[0][0]
def cx_(i): return OC.x + (i - 182) * .0182
def cz_(m): return 4.5 + m * .075
reg('chart', quad(OC.x, 3.3, 7.6, 8.0, M_PLATE, y=.3))
CH = {}
CH['zero'] = reg('chart', quad(OC.x, cz_(0), 6.8, .05, M_CREAM)); gi = [i for i, (d, g) in enumerate(GAPS) if g > 0]
i_a = min(i for i, (d, g) in enumerate(GAPS) if d >= datetime.date(2026, 10, 14)); i_b = min(i for i, (d, g) in enumerate(GAPS) if d >= datetime.date(2027, 3, 1))
CH['zone_s'] = reg('chart', quad((cx_(i_a) + cx_(i_b)) / 2, cz_(15), cx_(i_b) - cx_(i_a), cz_(30) - cz_(0), emat(GOLD, .28, 1.1), y=.2)); CH['zone_n'] = reg('chart', quad((cx_(i_b) + cx_(364)) / 2, cz_(-27), cx_(364) - cx_(i_b), cz_(-60) - cz_(0), emat(ICE, .3, 1.0), y=.2))
for k in ('zone_s', 'zone_n'): CH[k].scale.x = .0001
PTS_CH = [(cx_(i), 0, cz_(g)) for i, (d, g) in enumerate(GAPS)]
CH['curve'] = reg('chart', poly(PTS_CH, CREAM, .05, 1.0)); CH['curve'].data.bevel_factor_end = 0.0
BEAD_CH = reg('chart', obj('uv_sphere', (0, -.12, 0), emat('#fff1c2', 1, 3.0), radius=.17))
i_j = min(i for i, (d, g) in enumerate(GAPS) if d >= UNIT)
CH['mark'] = reg('chart', obj('uv_sphere', (cx_(i_j), -.1, cz_(GAPS[i_j][1])), M_GOLD, radius=.15)); CH['mline'] = reg('chart', quad(cx_(i_j), (cz_(GAPS[i_j][1]) + cz_(0)) / 2, .035, abs(cz_(GAPS[i_j][1]) - cz_(0)), M_GOLD, y=-.05))
CH['x1'] = reg('chart', quad(cx_(i_a), 3.0, .03, 6.2, emat(GOLD, .7, 1.0), y=.1)); CH['x2'] = reg('chart', quad(cx_(i_b), 3.0, .03, 6.2, emat(ICE, .7, 1.0), y=.1))
# ------------------------------------------------------------------ S7-S9 lighthouse set (offset y = 400); 1 unit = 5 m
OL = Vector((0, 400, 0)); LH = {}
M_RED = dmat('#c8372d', .55); M_WHT = dmat('#efe6d6', .55); M_ROCK = dmat('#222a38', .9); M_DARK = dmat('#3a1210', .6)
LH['sea'] = reg('lh', obj('grid', OL + Vector((0, 120, 0)), None, x_subdivisions=140, y_subdivisions=140, size=700))
sm_ = dmat('#0b3550', .09, .8); LH['sea'].data.materials.append(sm_); sm_.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .15
WV = LH['sea'].modifiers.new('wave', 'WAVE'); WV.height = .05; WV.width = 3.5; WV.narrowness = 1.8; WV.speed = 0; WV.start_position_x = 0; WV.start_position_y = 0; WV.use_normal = True
tx = bpy.data.textures.new('n', 'CLOUDS'); tx.noise_scale = 4.0; DS = LH['sea'].modifiers.new('d', 'DISPLACE'); DS.texture = tx; DS.strength = .03; DS.texture_coords = 'OBJECT'
LHG = bpy.data.objects.new('lhg', None); sc.collection.objects.link(LHG); LHG.location = OL
LH['rock'] = reg('lh', obj('ico_sphere', OL + Vector((0, 0, .1)), M_ROCK, subdivisions=4, radius=1.6)); LH['rock'].scale = (1.5, 1.4, .72)
bd = bpy.data.textures.new('rk', 'VORONOI'); bd.noise_scale = .3; dm_ = LH['rock'].modifiers.new('d', 'DISPLACE'); dm_.texture = bd; dm_.strength = .25
TOW = []
for i in range(5):
    z0 = 1.0 + i * 1.4; r0 = .95 - i * .07; r1 = .95 - (i + 1) * .07
    c = obj('cone', OL + Vector((0, 0, z0 + .7)), M_RED if i % 2 == 0 else M_WHT, radius1=r0, radius2=r1, depth=1.4, vertices=48); reg('lh', c); TOW.append(c)
GAL = reg('lh', obj('cylinder', OL + Vector((0, 0, 8.05)), dmat('#1a1d26', .5), radius=.82, depth=.14, vertices=48)); TOW.append(GAL)
LAN = reg('lh', obj('cylinder', OL + Vector((0, 0, 8.55)), emat('#ffd27a', 1, 3.0), radius=.42, depth=.85, vertices=32)); TOW.append(LAN)
ROOF = reg('lh', obj('cone', OL + Vector((0, 0, 9.3)), M_DARK, radius1=.55, radius2=.05, depth=.65, vertices=32)); TOW.append(ROOF)
BEAM = reg('lh', obj('cone', OL + Vector((0, 0, 8.55)), emat('#ffe2a0', .16, 2.0), radius1=.08, radius2=3.4, depth=60, vertices=32)); BEAM.parent = LHG
BEAM.rotation_euler = (0, math.pi / 2, 0); BEAM.location = (30, 0, 8.55)
for o in [LH['rock']] + TOW: o.parent = LHG; o.location = o.location - OL
LHG_Z0 = 0.0
SUN = reg('lh', obj('uv_sphere', (0, 0, 0), emat('#ffe2a8', 1, 5.0), radius=3.6, segments=48, ring_count=24)); SUNGLOW = reg('lh', obj('uv_sphere', (0, 0, 0), emat('#ffb060', .07, 2.0), radius=9, segments=32, ring_count=16))
SUNGLOW2 = reg('lh', obj('uv_sphere', (0, 0, 0), emat('#ff9a55', .035, 2.0), radius=18, segments=32, ring_count=16)); SUNGLOW3 = reg('lh', obj('uv_sphere', (0, 0, 0), emat('#ff8a50', .022, 2.0), radius=32, segments=32, ring_count=16))
CLOUDS = []
for k in range(14):
    c = reg('lh', obj('uv_sphere', (0, 0, 0), emat('#e9e3f2', 1, .9), radius=1, segments=24, ring_count=12)); CLOUDS.append((c, (k * 37 % 11) - 5, (k * 53 % 7) * .6, .9 + (k % 5) * .35)); c.scale = (6 + (k % 4) * 2, 2.2, 1.6 + (k % 3) * .5)
CLOUDS2 = []
for k in range(14):
    c = reg('lh', obj('uv_sphere', (0, 0, 0), emat('#a9a0c6', 1, .8), radius=1, segments=24, ring_count=12)); CLOUDS2.append(c)
CLOUDS3 = []
for k in range(9):
    c = reg('lh', obj('uv_sphere', (0, 0, 0), emat('#fff3ef', 1, 1.1), radius=1, segments=24, ring_count=12)); CLOUDS3.append(c)
# lighthouse details: door, windows, gallery rail
DET = []
door = reg('lh', obj('cube', OL + Vector((0, -.96, 1.55)), dmat('#3a1210', .6), size=1)); door.scale = (.22, .05, .4); DET.append(door)
for zz in (3.6, 5.2, 6.7):
    w_ = reg('lh', obj('cube', OL + Vector((0, -(.93 - (zz - 1) * .05 / 1.4), zz)), emat('#ffd27a', 1, 1.8), size=1)); w_.scale = (.1, .05, .16); DET.append(w_)
rail = reg('lh', obj('torus', OL + Vector((0, 0, 8.32)), dmat('#1a1d26', .5), major_radius=.8, minor_radius=.025, major_segments=48, minor_segments=8)); DET.append(rail)
for ang in range(0, 360, 30):
    px_ = .8 * math.cos(math.radians(ang)); py_ = .8 * math.sin(math.radians(ang)); post = reg('lh', obj('cylinder', OL + Vector((px_, py_, 8.2)), dmat('#1a1d26', .5), radius=.02, depth=.3, vertices=8)); DET.append(post)
for o in DET: o.parent = LHG; o.location = o.location - OL
# sky gradient world for the lighthouse set
SKY = {}
def make_sky():
    wd = bpy.data.worlds.new('sky'); wd.use_nodes = True; nt = wd.node_tree; nt.nodes.clear(); tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); mp = nt.nodes.new('ShaderNodeMapRange'); cr = nt.nodes.new('ShaderNodeValToRGB'); bg = nt.nodes.new('ShaderNodeBackground'); ou = nt.nodes.new('ShaderNodeOutputWorld')
    mp.inputs[1].default_value = -.02; mp.inputs[2].default_value = .75; nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], mp.inputs[0]); nt.links.new(mp.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], ou.inputs[0])
    cr.color_ramp.elements.new(.18); SKY['cr'] = cr; SKY['bg'] = bg; SKY['w'] = wd
make_sky()
# per-stage sky colours: (horizon, mid, zenith) keyed by stage 0 night .. 1 first gold
STAGES = [(('#0e1a46', '#0a1236', '#050a1c')), ('#2b3f86', '#16275f', '#08113a'), ('#f08a4b', '#6a4d86', '#1a2358'), ('#ffc46b', '#c78a7a', '#3a5a9a')]
def sky_at(p):
    p = max(0., min(.999, p)) * (len(STAGES) - 1); i = int(p); k = p - i
    def mix(a, b):
        ca, cb = lin(a), lin(b); return tuple(lerp(x, y, k) for x, y in zip(ca, cb))
    SKY['cr'].color_ramp.elements[0].color = mix(STAGES[i][0], STAGES[i + 1][0]); SKY['cr'].color_ramp.elements[1].color = mix(STAGES[i][1], STAGES[i + 1][1]); SKY['cr'].color_ramp.elements[2].color = mix(STAGES[i][2], STAGES[i + 1][2])
    SKY['bg'].inputs[1].default_value = lerp(.6, 1.3, p / (len(STAGES) - 1))
SUNLAMP = bpy.data.lights.new('sun', 'SUN'); SUNLAMP.energy = 2.0; SUNLAMP.angle = .03; SUNLAMPO = bpy.data.objects.new('sun', SUNLAMP); sc.collection.objects.link(SUNLAMPO)
