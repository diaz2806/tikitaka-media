#!/usr/bin/env python3
"""Trucos 3D en Blender (Cycles).  Port de futbolin3d/trucos.js con estadio nocturno.
  python3 truco.py TRUCO prueba VOZ.json OUTDIR [PCT]   -> unos fotogramas sueltos (OUTDIR/p_XXXX.png)
  python3 truco.py TRUCO video  VOZ.json OUTDIR [PCT]   -> todos los fotogramas (OUTDIR/f_XXXX.png)
Coordenadas: todo se calcula en el espacio de three.js (Y arriba) y se pasa a Blender con C4."""
import bpy, bmesh, math, json, sys, os, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion

TR, MODE, VOZ, OUT = sys.argv[1:5]
PCT = int(sys.argv[5]) if len(sys.argv) > 5 else 67
FPS = 30
os.makedirs(OUT, exist_ok=True)
random.seed(7)
V3 = lambda x, y, z: Vector((x, y, z))
C4 = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
B = lambda v: (C4 @ v.to_4d()).to_3d()  # punto three -> Blender
Rx = lambda a: Matrix.Rotation(a, 4, 'X'); Ry = lambda a: Matrix.Rotation(a, 4, 'Y'); Rz = lambda a: Matrix.Rotation(a, 4, 'Z')
Tm = lambda p: Matrix.Translation(Vector(p))
def Sm(s):
    s = (s, s, s) if isinstance(s, (int, float)) else s
    return Matrix.Diagonal((*s, 1))
RXm90 = Rx(-math.pi / 2)  # primitivas de bmesh (eje Z) -> eje Y de three
sm = lambda a, b, x: (lambda y: y * y * (3 - 2 * y))(min(1, max(0, (x - a) / (b - a))))
mix = lambda a, b, k: a + (b - a) * k

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------------------------------------------------------------- materiales
def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
def mat(name, col, rough=.5, metal=0., emit=0., coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    c = hexc(col) if isinstance(col, str) else col
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit
    return m
def attr_mat(name, rough=.5, attr='Col', coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = attr; nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    if coat: b.inputs['Coat Weight'].default_value = coat
    return m

# ---------------------------------------------------------------- geometría
def add_prim(bm, kind, mi, m4=None, **k):
    t = bmesh.new(); rot = True
    if kind == 'sphere': bmesh.ops.create_uvsphere(t, u_segments=k.get('u', 32), v_segments=k.get('v', 17), radius=k['r'])
    elif kind == 'capsule':
        bmesh.ops.create_uvsphere(t, u_segments=k.get('u', 24), v_segments=k.get('v', 17), radius=k['r'])
        for v in t.verts: v.co.z += k['L'] / 2 if v.co.z > 0 else -k['L'] / 2
    elif kind == 'cyl': bmesh.ops.create_cone(t, cap_ends=True, segments=k.get('s', 24), radius1=k['rb'], radius2=k['rt'], depth=k['h'])
    elif kind == 'box':
        bmesh.ops.create_cube(t, size=1); bmesh.ops.scale(t, vec=Vector(k['size']), verts=t.verts)
        bmesh.ops.bevel(t, geom=list(t.edges), offset=k.get('rad', .05), segments=k.get('seg', 3), affect='EDGES', profile=.5); rot = False
    elif kind == 'lathe':  # perfil [(r, y)] alrededor de Y (three)
        s = k.get('s', 36); P = k['prof']; rings = []
        for r, y in P:
            rings.append([t.verts.new((r * math.cos(2 * math.pi * j / s), r * math.sin(2 * math.pi * j / s), y)) for j in range(s)])
        for a, b2 in zip(rings, rings[1:]):
            for j in range(s): t.faces.new((a[j], a[(j + 1) % s], b2[(j + 1) % s], b2[j]))
    elif kind == 'torus':
        R, tb, arc = k['R'], k['tube'], k.get('arc', 2 * math.pi); n1, n2 = k.get('n1', 36), k.get('n2', 12); full = arc >= 2 * math.pi - 1e-6
        cols = n1 if full else n1 + 1; G = []
        for i in range(cols):
            u = arc * i / n1; G.append([t.verts.new(((R + tb * math.cos(2 * math.pi * j / n2)) * math.cos(u), (R + tb * math.cos(2 * math.pi * j / n2)) * math.sin(u), tb * math.sin(2 * math.pi * j / n2))) for j in range(n2)])
        for i in range(n1 if full else n1):
            a, b2 = G[i], G[(i + 1) % cols]
            for j in range(n2): t.faces.new((a[j], b2[j], b2[(j + 1) % n2], a[(j + 1) % n2]))
        rot = False  # el toro de three ya está en el plano XY
    elif kind == 'raw':
        vs = [t.verts.new(p) for p in k['verts']]
        for f in k['faces']: t.faces.new([vs[i] for i in f])
        rot = False
    if kind == 'lathe': rot = False
    m = (m4 or Matrix.Identity(4)) @ (RXm90 if rot else Matrix.Identity(4))
    bmesh.ops.transform(t, matrix=m, verts=t.verts)
    for f in t.faces: f.material_index = mi
    me = bpy.data.meshes.new('tmp'); t.to_mesh(me); bm.from_mesh(me); bpy.data.meshes.remove(me); t.free()
def make_obj(name, bm, mats, smooth=True, angle=40):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    if smooth:
        me.shade_smooth()
        try: me.set_sharp_from_angle(angle=math.radians(angle))
        except Exception: pass
    return o
def place(o, M3):  # M3: matriz de mundo en three
    o.matrix_world = C4 @ M3
def key(o, M3=None, hide=None, f=None):
    if M3 is not None:
        o.rotation_mode = 'QUATERNION'; place(o, M3)
        for p in ('location', 'rotation_quaternion', 'scale'): o.keyframe_insert(p, frame=f)
    if hide is not None:
        o.hide_render = hide; o.keyframe_insert('hide_render', frame=f)

# ---------------------------------------------------------------- curvas (como three.js)
def cr_centripetal(pts):
    P = [Vector(p) for p in pts]; n = len(P)
    def get(t):
        p = (n - 1) * t; i = int(math.floor(p)); w = p - i
        if i >= n - 1: i, w = n - 2, 1.0
        p0 = P[i - 1] if i > 0 else P[0] * 2 - P[1]; p1, p2 = P[i], P[i + 1]
        p3 = P[i + 2] if i + 2 < n else P[n - 1] * 2 - P[n - 2]
        d0 = (p1 - p0).length_squared ** .25; d1 = (p2 - p1).length_squared ** .25; d2 = (p3 - p2).length_squared ** .25
        if d1 < 1e-4: d1 = 1
        if d0 < 1e-4: d0 = d1
        if d2 < 1e-4: d2 = d1
        o = []
        for a in range(3):
            x0, x1, x2, x3 = p0[a], p1[a], p2[a], p3[a]
            t1 = ((x1 - x0) / d0 - (x2 - x0) / (d0 + d1) + (x2 - x1) / d1) * d1
            t2 = ((x2 - x1) / d1 - (x3 - x1) / (d1 + d2) + (x3 - x2) / d2) * d1
            c2 = -3 * x1 + 3 * x2 - 2 * t1 - t2; c3 = 2 * x1 - 2 * x2 + t1 + t2
            o.append(x1 + t1 * w + c2 * w * w + c3 * w ** 3)
        return Vector(o)
    return get
def bezier(a, b, c, d):
    a, b, c, d = map(Vector, (a, b, c, d))
    return lambda t: a * (1 - t) ** 3 + b * 3 * (1 - t) ** 2 * t + c * 3 * (1 - t) * t * t + d * t ** 3
def line(a, b):
    a, b = Vector(a), Vector(b); return lambda t: a.lerp(b, t)
def spaced(fn, n):
    S = [fn(i / 3000) for i in range(3001)]; L = [0.]
    for a, b in zip(S, S[1:]): L.append(L[-1] + (b - a).length)
    out = []; j = 0
    for i in range(n + 1):
        tgt = L[-1] * i / n
        while j < 2999 and L[j + 1] < tgt: j += 1
        w = (tgt - L[j]) / max(1e-9, L[j + 1] - L[j]); out.append(S[j].lerp(S[j + 1], min(1, w)))
    return out

# ---------------------------------------------------------------- parámetros del truco (iguales que trucos.js)
r = .3
BZ = {'panenka': -9, 'vaselina': -6, 'escuadra': -9, 'colocado': -9, 'centro': -9}.get(TR, 0)
BU = V3({'escuadra': -3.0, 'colocado': 3.1, 'cruzado': -3.1, 'trivela': 2.6, 'rosca': -2.9, 'fuerte': 2.8, 'palocorto': -2.6, 'centro': 0}[TR],
        {'escuadra': 2.15, 'colocado': .4, 'cruzado': .4, 'trivela': 1.3, 'rosca': 2.0, 'fuerte': 2.1, 'palocorto': 1.7, 'centro': 1.2}[TR], -21.9)
hitDir = {'rosca': V3(.32, .05, 1), 'fuerte': V3(0, -.05, 1), 'palocorto': V3(0, .3, 1), 'centro': V3(0, -.1, 1), 'escuadra': V3(0, -.14, 1),
          'colocado': V3(.05, .04, 1), 'cruzado': V3(.07, .04, 1), 'trivela': V3(-.38, .05, 1)}[TR].normalized()
PATH = {
    'rosca': cr_centripetal([(0, r, 0), (.9, 1.6, -5), (1.0, 2.6, -10), (.2, 2.9, -15), (-1.6, 2.5, -19), (-2.9, 2.0, -21.75)]),
    'fuerte': bezier((0, r, 0), (.6, 1.0, -7), (1.8, 1.9, -15), (2.8, 2.1, -21.75)),
    'palocorto': bezier((0, r, 0), (-.6, 3.5, -7), (-1.6, 3.7, -13), (-2.6, 1.7, -21.75)),
    'centro': bezier((0, r, BZ), (0, 1.0, -13), (0, 1.2, -18), (0, 1.2, -21.75)),
}[TR]
PN = 160; pp = spaced(PATH, PN)
GUIA = {'rosca': (line((0, r, 0), (0, 1.3, -18.9)), 12), 'fuerte': (bezier((0, r, 0), (.3, 3.0, -8), (.8, 4.4, -15), (1.2, 4.0, -21)), 24),
        'palocorto': (line((0, r, 0), (0, 1.5, -9)), 12), 'centro': (line((0, r, BZ), (-2.6, .5, -19.4)), 12)}[TR]
GEN = {'rosca': ('interior', .1, -1, 1.2, 20), 'fuerte': ('empeine', .1, 1, .6, 6), 'palocorto': ('empeine', .05, -1, 1.1, -8), 'centro': ('empeine', .08, -1, 0, 6)}[TR]
FALTA = TR in ('sinrosca', 'rasa', 'trivela', 'palocorto')
def at(u):
    f = min(1, max(0, u)) * PN; i = min(PN - 1, int(math.floor(f))); return pp[i].lerp(pp[i + 1], f - i)

voz = json.load(open(VOZ)); gaps = [.45, .25, .35, .3, .35, .75, .9]; T0 = 0; SH = []
for i, x in enumerate(voz): SH.append((T0, x['d'] + gaps[i])); T0 += x['d'] + gaps[i]
DUR = T0; G, TC = 5, 1.12
json.dump([[a, d] for a, d in SH], open(os.path.join(OUT, 'shots.json'), 'w'))

# ---------------------------------------------------------------- estadio
M = {}
M['line'] = mat('line', '#f2f2ec', .6)
# césped: franjas de corte + ruido + relieve
g = bpy.data.materials.new('grass'); g.use_nodes = True; nt = g.node_tree; bs = nt.nodes['Principled BSDF']
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
wv = nt.nodes.new('ShaderNodeMath'); wv.operation = 'MULTIPLY'; wv.inputs[1].default_value = math.pi / 3.2; nt.links.new(sep.outputs['Y'], wv.inputs[0])
sn = nt.nodes.new('ShaderNodeMath'); sn.operation = 'SINE'; nt.links.new(wv.outputs[0], sn.inputs[0])
st = nt.nodes.new('ShaderNodeMath'); st.operation = 'GREATER_THAN'; st.inputs[1].default_value = 0; nt.links.new(sn.outputs[0], st.inputs[0])
nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.2; nz.inputs['Detail'].default_value = 6
nz2 = nt.nodes.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 140; nz2.inputs['Detail'].default_value = 3
ramp = nt.nodes.new('ShaderNodeValToRGB'); e = ramp.color_ramp.elements
e[0].position = 0; e[0].color = (*hexc('#143f12'), 1); e[1].position = 1; e[1].color = (*hexc('#2e7426'), 1)
mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = .45; nt.links.new(st.outputs[0], mx.inputs[0])
mx2 = nt.nodes.new('ShaderNodeMath'); mx2.operation = 'MULTIPLY'; mx2.inputs[1].default_value = .35; nt.links.new(nz.outputs['Fac'], mx2.inputs[0]); nt.links.new(mx2.outputs[0], mx.inputs[2])
mx3 = nt.nodes.new('ShaderNodeMath'); mx3.operation = 'MULTIPLY_ADD'; mx3.inputs[1].default_value = .25; nt.links.new(nz2.outputs['Fac'], mx3.inputs[0]); nt.links.new(mx.outputs[0], mx3.inputs[2])
nt.links.new(mx3.outputs[0], ramp.inputs[0]); nt.links.new(ramp.outputs[0], bs.inputs['Base Color'])
bs.inputs['Roughness'].default_value = .85
bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25; nt.links.new(nz2.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
M['grass'] = g
bm = bmesh.new(); add_prim(bm, 'raw', 0, verts=[(-60, 0, -60), (60, 0, -60), (60, 0, 110), (-60, 0, 110)], faces=[(0, 3, 2, 1)])
place(make_obj('pitch', bm, [g], smooth=False), Matrix.Identity(4))
# líneas del campo (metros reales; la portería está en z=-20)
def strip(bm, x0, z0, x1, z1, w=.12):
    d = Vector((x1 - x0, 0, z1 - z0)); n = Vector((-d.z, 0, d.x)).normalized() * w / 2
    a, b = Vector((x0, .006, z0)), Vector((x1, .006, z1))
    add_prim(bm, 'raw', 0, verts=[a + n, a - n, b - n, b + n], faces=[(0, 1, 2, 3)])
bm = bmesh.new()
for seg in [(-34, -20, 34, -20), (-20.16, -20, -20.16, -3.5), (20.16, -20, 20.16, -3.5), (-20.16, -3.5, 20.16, -3.5),
            (-9.16, -20, -9.16, -14.5), (9.16, -20, 9.16, -14.5), (-9.16, -14.5, 9.16, -14.5), (-34, -20, -34, 85), (34, -20, 34, 85), (-34, 32.5, 34, 32.5)]:
    strip(bm, *seg)
arc = [(9.15 * math.sin(a), -9 + 9.15 * math.cos(a)) for a in np.linspace(-.93, .93, 40)]
for (x0, z0), (x1, z1) in zip(arc, arc[1:]): strip(bm, x0, z0, x1, z1)
cc = [(9.15 * math.sin(a), 32.5 + 9.15 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 80)]
for (x0, z0), (x1, z1) in zip(cc, cc[1:]): strip(bm, x0, z0, x1, z1)
add_prim(bm, 'lathe', 0, m4=Tm((0, .007, -9)), prof=[(0, 0), (.15, 0)], s=24)
place(make_obj('lines', bm, [M['line']], smooth=False), Matrix.Identity(4))
# briznas junto al balón (como el InstancedMesh del motor web)
bm = bmesh.new(); t = bmesh.new(); col = []
rng = np.random.default_rng(3)
for i in range(110000):
    rr = 9 * math.sqrt(rng.random()); a = rng.random() * 6.283; x, z = math.cos(a) * rr, math.sin(a) * rr + BZ + .5
    h = (.05 + rng.random() * .07) * max(.03, min(1, (9 - rr) / 4)); tx, tz = (rng.random() - .5) * .05, (rng.random() - .5) * .05; w = .013
    vs = [t.verts.new((x - w, 0, z)), t.verts.new((x + w, 0, z + w * .6)), t.verts.new((x + tx, h, z + tz))]
    t.faces.new(vs); hsl = (.29 + rng.random() * .03, .5, .085 + rng.random() * .07)
    import colorsys; c = colorsys.hls_to_rgb(hsl[0], hsl[2] * 1.15, hsl[1]); c = [v ** 2.2 for v in c]; col += [c, c, c]
me = bpy.data.meshes.new('blades'); t.to_mesh(me); t.free()
ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.array([[*c, 1] for c in col], dtype=np.float32).ravel())
me.materials.append(attr_mat('bladem', .8)); ob = bpy.data.objects.new('blades', me); sc.collection.objects.link(ob); place(ob, Matrix.Identity(4))
# gradas con público (colores sueltos, sin escudos)
crowd = bpy.data.materials.new('crowd'); crowd.use_nodes = True; cn = crowd.node_tree; cb = cn.nodes['Principled BSDF']
tcc = cn.nodes.new('ShaderNodeTexCoord'); vor = cn.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 2.2; cn.links.new(tcc.outputs['Object'], vor.inputs['Vector'])
cr = cn.nodes.new('ShaderNodeValToRGB'); ee = cr.color_ramp.elements; cr.color_ramp.interpolation = 'CONSTANT'
ee[0].color = (*hexc('#2a2f45'), 1); ee[1].position = .82; ee[1].color = (*hexc('#e9e4da'), 1)
for p_, c_ in [(.25, '#3b5bd0'), (.4, '#d8333a'), (.55, '#34384a'), (.7, '#f0b84a')]: el = ee.new(p_); el.color = (*hexc(c_), 1)
cn.links.new(vor.outputs['Color'], cr.inputs[0]); cn.links.new(cr.outputs[0], cb.inputs['Base Color']); cb.inputs['Roughness'].default_value = .9
fl = cn.nodes.new('ShaderNodeTexWhiteNoise'); cn.links.new(tcc.outputs['Object'], fl.inputs['Vector'])
vor2 = cn.nodes.new('ShaderNodeTexVoronoi'); vor2.inputs['Scale'].default_value = 7; cn.links.new(tcc.outputs['Object'], vor2.inputs['Vector'])
thr = cn.nodes.new('ShaderNodeMath'); thr.operation = 'GREATER_THAN'; thr.inputs[1].default_value = .985
sep2 = cn.nodes.new('ShaderNodeSeparateColor'); cn.links.new(vor2.outputs['Color'], sep2.inputs[0]); cn.links.new(sep2.outputs[0], thr.inputs[0])
em = cn.nodes.new('ShaderNodeMath'); em.operation = 'MULTIPLY'; em.inputs[1].default_value = 40; cn.links.new(thr.outputs[0], em.inputs[0])
ad = cn.nodes.new('ShaderNodeMath'); ad.operation = 'ADD'; ad.inputs[1].default_value = 1.1; cn.links.new(em.outputs[0], ad.inputs[0]); cn.links.new(cr.outputs[0], cb.inputs['Emission Color']); cn.links.new(ad.outputs[0], cb.inputs['Emission Strength'])
M['crowd'] = crowd; M['concrete'] = mat('concrete', '#3b3f4a', .8); M['roof'] = mat('roof', '#15171d', .6)
def stand(Mw, length, rows=16):
    bm = bmesh.new()
    for i in range(rows):
        add_prim(bm, 'raw', 0, verts=[(-length / 2, i * .7, -i * .85), (length / 2, i * .7, -i * .85), (length / 2, i * .7, -i * .85 - .85), (-length / 2, i * .7, -i * .85 - .85)], faces=[(0, 3, 2, 1)])
        add_prim(bm, 'raw', 1, verts=[(-length / 2, i * .7 - .7, -i * .85), (length / 2, i * .7 - .7, -i * .85), (length / 2, i * .7, -i * .85), (-length / 2, i * .7, -i * .85)], faces=[(0, 1, 2, 3)])
    add_prim(bm, 'box', 2, size=(length, .5, 16), m4=Tm((0, rows * .7 + 5, -rows * .85 + 4)))
    o = make_obj('stand', bm, [M['crowd'], M['concrete'], M['roof']], smooth=False); place(o, Mw)
stand(Tm((0, 1.2, -27)), 90); stand(Tm((0, 1.2, 93)) @ Ry(math.pi), 90)
stand(Tm((-41, 1.2, 32)) @ Ry(-math.pi / 2), 130); stand(Tm((41, 1.2, 32)) @ Ry(math.pi / 2), 130)
# vallas LED con el nombre de la cuenta
M['board'] = mat('board', '#0b1a4a', .4, emit=2.2); M['boardtxt'] = mat('btxt', '#ffffff', .4, emit=7)
def board(Mw, length):
    bm = bmesh.new(); add_prim(bm, 'box', 0, size=(length, .9, .25), rad=.03, seg=2, m4=Tm((0, .45, 0))); o = make_obj('board', bm, [M['board']], smooth=False); place(o, Mw)
    for k in range(int(length // 18)):
        cu = bpy.data.curves.new('t', 'FONT'); cu.body = 'TIKITAKA DATOS'; cu.size = .55; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .01
        to = bpy.data.objects.new('t', cu); sc.collection.objects.link(to); to.data.materials.append(M['boardtxt'])
        place(to, Mw @ Tm((-length / 2 + 9 + k * 18, .45, .14)) @ Rx(-math.pi / 2) @ Rx(math.pi / 2))
board(Tm((0, 0, -24.5)), 54); board(Tm((-36.5, 0, 30)) @ Ry(math.pi / 2), 108); board(Tm((36.5, 0, 30)) @ Ry(-math.pi / 2), 108)
# focos: torres con paneles que brillan + luces de área
M['lamp'] = mat('lamp', '#fff4e0', .3, emit=60); M['steel'] = mat('steel', '#c9ced6', .25, metal=1)
for x, z in [(-46, -30), (46, -30), (-46, 95), (46, 95)]:
    bm = bmesh.new(); add_prim(bm, 'cyl', 1, m4=Tm((0, 17, 0)), rt=.35, rb=.6, h=34, s=12); add_prim(bm, 'box', 0, size=(7, 3.2, .3), rad=.05, seg=1, m4=Tm((0, 35, 0)))
    o = make_obj('tower', bm, [M['lamp'], M['steel']], smooth=False)
    tgt = V3(0, 0, 0 if z < 0 else 30); ang = math.atan2(tgt.x - x, tgt.z - z); place(o, Tm((x, 0, z)) @ Ry(ang) @ Rx(-.0))
    L = bpy.data.lights.new('flood', 'AREA'); L.energy = 60000 if z < 0 else 40000; L.size = 7; L.color = (1, .95, .86)
    lo = bpy.data.objects.new('flood', L); sc.collection.objects.link(lo)
    pos = V3(x * .92, 33, z * .92 if z < 0 else z - 6); d = (B(V3(tgt.x * .3, 0, -12 if z < 0 else 10)) - B(pos))
    lo.location = B(pos); lo.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
# relleno suave desde la cámara (para que las caras de los muñecos no queden negras)
L = bpy.data.lights.new('fill', 'AREA'); L.energy = 2500; L.size = 20; L.color = (.75, .82, 1)
lo = bpy.data.objects.new('fill', L); sc.collection.objects.link(lo); lo.location = B(V3(0, 18, 25)); lo.rotation_euler = (B(V3(0, 0, -10)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
# cielo de noche
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; wn = w.node_tree
grd = wn.nodes.new('ShaderNodeTexGradient'); tcw = wn.nodes.new('ShaderNodeTexCoord'); mp = wn.nodes.new('ShaderNodeMapping')
mp.inputs['Rotation'].default_value = (0, -math.pi / 2, 0); wn.links.new(tcw.outputs['Generated'], mp.inputs[0]); wn.links.new(mp.outputs[0], grd.inputs[0])
wr = wn.nodes.new('ShaderNodeValToRGB'); we = wr.color_ramp.elements; we[0].position = .5; we[0].color = (*hexc('#1b2a52'), 1); we[1].position = .75; we[1].color = (*hexc('#05070f'), 1)
wn.links.new(grd.outputs['Fac'], wr.inputs[0]); wn.links.new(wr.outputs[0], wn.nodes['Background'].inputs[0]); wn.nodes['Background'].inputs[1].default_value = .6

# ---------------------------------------------------------------- portería y red
M['post'] = mat('post', '#fbfbf8', .25, coat=.5)
bm = bmesh.new()
for x in (-3.66, 3.66): add_prim(bm, 'cyl', 0, m4=Tm((x, 1.27, -20)), rt=.1, rb=.1, h=2.54)
add_prim(bm, 'cyl', 0, m4=Tm((0, 2.5, -20)) @ Rz(math.pi / 2), rt=.1, rb=.1, h=7.52)
for x in (-3.66, 3.66): add_prim(bm, 'cyl', 0, m4=Tm((x, .03, -20.8)) @ Rx(math.pi / 2), rt=.04, rb=.04, h=1.6, s=10); add_prim(bm, 'cyl', 0, m4=Tm((x, 1.25, -21.6)), rt=.04, rb=.04, h=2.5, s=10)
place(make_obj('goal', bm, [M['post']]), Matrix.Identity(4))
M['net'] = mat('net', '#f4f4f0', .7)
def netgrid(name, P0, du, dv, nu, nv):
    t = bmesh.new(); vs = [[t.verts.new(P0 + du * (i / nu) + dv * (j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv): t.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
    me = bpy.data.meshes.new(name); t.to_mesh(me); t.free(); me.materials.append(M['net'])
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); place(o, Matrix.Identity(4))
    wm = o.modifiers.new('w', 'WIREFRAME'); wm.thickness = .022; wm.use_relative_offset = False; return o
back = netgrid('netback', V3(-3.66, 0, -21.6), V3(7.32, 0, 0), V3(0, 2.5, 0), 30, 10)
netgrid('nettop', V3(-3.66, 2.5, -20), V3(7.32, 0, 0), V3(0, 0, -1.6), 30, 7)
for x in (-3.66, 3.66): netgrid('netside', V3(x, 0, -20), V3(0, 0, -1.6), V3(0, 2.5, 0), 7, 10)
back.shape_key_add(name='Basis'); sk = back.shape_key_add(name='bulge'); sk.slider_max = 2
for i, v in enumerate(back.data.vertices):
    p = v.co; x, y = p.x, p.z  # en Blender: z = y de three
    d2 = (x - BU.x) ** 2 + (y - BU.y) ** 2; sk.data[i].co = Vector((p.x, p.y + 1.0 * math.exp(-d2 * 1.6), p.z))

# ---------------------------------------------------------------- muñecos
def player(name, shirt, shorts, hair):
    bm = bmesh.new(); mats = [mat(name + 's', shirt, .3, coat=.6), mat(name + 'p', shorts, .3, coat=.6), mat(name + 'k', '#e0a27a', .35, coat=.3), mat(name + 'b', '#1d1d20', .3, coat=.5), mat(name + 'h', hair, .5), mat(name + 'e', '#151515', .2)]
    add_prim(bm, 'capsule', 0, m4=Tm((0, 1.28, 0)) @ Sm((1.12, 1, .74)), r=.3, L=.42)
    add_prim(bm, 'cyl', 1, m4=Tm((0, .86, 0)) @ Sm((1, 1, .76)), rt=.3, rb=.33, h=.32)
    for x in (-.15, .15):
        add_prim(bm, 'capsule', 2, m4=Tm((x, .5, 0)), r=.115, L=.5); add_prim(bm, 'cyl', 0, m4=Tm((x, .34, 0)), rt=.125, rb=.125, h=.3)
        add_prim(bm, 'box', 3, m4=Tm((x, .12, .06)), size=(.24, .2, .44), rad=.08)
    for s in (-1, 1):
        add_prim(bm, 'capsule', 0, m4=Tm((s * .4, 1.2, 0)) @ Rz(s * .1), r=.095, L=.5); add_prim(bm, 'sphere', 2, m4=Tm((s * .435, .88, 0)), r=.1, u=16, v=11)
    add_prim(bm, 'cyl', 2, m4=Tm((0, 1.76, 0)), rt=.1, rb=.12, h=.16, s=16); add_prim(bm, 'sphere', 2, m4=Tm((0, 1.98, 0)), r=.24)
    prof = [(.255 * math.sin(a), .255 * math.cos(a)) for a in np.linspace(0.001, 1.45, 14)]
    add_prim(bm, 'lathe', 4, m4=Tm((0, 2.0, -.03)) @ Rx(-.35), prof=prof, s=32)
    for x in (-.08, .08): add_prim(bm, 'sphere', 5, m4=Tm((x, 2.0, .222)), r=.03, u=12, v=9)
    return make_obj(name, bm, mats)
gk = player('gk', '#f0b429', '#22252b', '#3a2416')
wall = [player(f'w{i}', '#c9292b', '#f3f0e8', h) for i, h in enumerate(['#2a1a12', '#6b3d1c', '#1a1512', '#b98237'])] if FALTA else []
for i, p in enumerate(wall): place(p, Tm((-1.75 + i * 1.02, .12, -9.15)))

# ---------------------------------------------------------------- balón (12 pentágonos + 20 hexágonos, costuras hundidas)
ph = (1 + 5 ** .5) / 2; pent = []
for a in (-1, 1):
    for b in (-ph, ph): pent += [V3(0, a, b), V3(a, b, 0), V3(b, 0, a)]
pent = [p.normalized() for p in pent]; hexs = []
for i in range(12):
    for j in range(i + 1, 12):
        for k in range(j + 1, 12):
            if pent[i].dot(pent[j]) > .4 and pent[j].dot(pent[k]) > .4 and pent[i].dot(pent[k]) > .4: hexs.append((pent[i] + pent[j] + pent[k]).normalized())
t = bmesh.new(); bmesh.ops.create_icosphere(t, subdivisions=6, radius=1); me = bpy.data.meshes.new('ballm'); t.to_mesh(me); t.free()
co = np.zeros(len(me.vertices) * 3, dtype=np.float64); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); vn = co / np.linalg.norm(co, axis=1, keepdims=True)
Pm = np.array([list(p) for p in pent]); Hm = np.array([list(h) for h in hexs])
dp = np.arccos(np.clip(vn @ Pm.T, -1, 1)) + .045; dh = np.arccos(np.clip(vn @ Hm.T, -1, 1))
allc = np.concatenate([dp, dh], 1); srt = np.sort(allc, 1); ev = srt[:, 1] - srt[:, 0]; seam = np.minimum(1, ev / .045)
ispent = np.argmin(allc, 1) < 12
colr = np.where((seam < .45)[:, None], [.1, .1, .1], np.where(ispent[:, None], [.025, .025, .03], [.93, .92, .88]))
colr = colr ** 2.2
co = vn * (r * (.978 + .022 * np.sqrt(seam)))[:, None]; me.vertices.foreach_set('co', co.ravel())
ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.hstack([colr, np.ones((len(colr), 1))]).astype(np.float32).ravel())
me.materials.append(attr_mat('ballmat', .34, coat=.35)); me.shade_smooth()
skin = bpy.data.objects.new('ball', me); sc.collection.objects.link(skin)
# cara de Tikitaka
M['eyew'] = mat('eyew', '#ffffff', .12, coat=.5); M['eyek'] = mat('eyek', '#101010', .08, coat=.6); M['glint'] = mat('glint', '#ffffff', .1, emit=8)
EP = V3(0, .06, .262)
bm = bmesh.new()
for x in (-.1, .1):
    add_prim(bm, 'sphere', 0, m4=Tm(V3(x, .06, .262) - EP) @ Sm((1, 1.2, .5)), r=.082, u=28, v=19)
    add_prim(bm, 'sphere', 1, m4=Tm(V3(x * .86, .055, .3) - EP) @ Sm((1, 1, .5)), r=.043, u=20, v=15)
    add_prim(bm, 'sphere', 2, m4=Tm(V3(x * .86 + .015, .08, .32) - EP), r=.013, u=10, v=7)
eyes = make_obj('eyes', bm, [M['eyew'], M['eyek'], M['glint']])
bm = bmesh.new()
for x in (-.1, .1): add_prim(bm, 'capsule', 0, m4=Tm((x * 1.08, .19, .235)) @ Rz(math.pi / 2 + (1 if x > 0 else -1) * -.25), r=.014, L=.08, u=10, v=9)
add_prim(bm, 'torus', 0, m4=Tm((0, -.055, .292)) @ Rx(.2) @ Rz(math.pi), R=.065, tube=.014, arc=math.pi, n1=28, n2=10)
facer = make_obj('facerest', bm, [M['eyek']])
# punto de golpeo
M['red'] = mat('red', '#ff3b2f', .4, emit=4)
bm = bmesh.new(); add_prim(bm, 'lathe', 0, prof=[(0, 0), (.055, 0)], s=40); dotA = make_obj('dot', bm, [M['red']], smooth=False)
bm = bmesh.new(); add_prim(bm, 'lathe', 0, prof=[(.08, 0), (.095, 0)], s=48); dotB = make_obj('ring', bm, [M['red']], smooth=False)
DOTQ = Vector((0, 1, 0)).rotation_difference(hitDir).to_matrix().to_4x4()  # lathe plano en XZ: normal +Y

# ---------------------------------------------------------------- bota
def catmull(pts):
    return cr_centripetal(pts)
def loft(S, lift, grow, yMax):
    n, m = 40, 48; cr_ = catmull([(a[1], a[2], a[3]) for a in S]); cx = catmull([(a[0], 0, 0) for a in S]); P = []; F = []
    e = lambda v: math.copysign(abs(v) ** .72, v)
    for i in range(m + 1):
        q = cr_(i / m); x = cx(i / m).x
        for j in range(n + 1):
            a = j / n * 6.2832; c, d = math.cos(a), math.sin(a); h = min(q.y, yMax) / 2
            P.append((x * (1 + grow * .12), lift + h + e(d) * (h + grow), q.z + e(c) * (q.x + grow) * (1 - d * .28 if d > 0 else 1)))
    for i in range(m):
        for j in range(n):
            a = i * (n + 1) + j; b = a + n + 1; F.append((a, b, b + 1, a + 1))
    return P, F
def tube(pts, rad, n=10, seg=24):
    f = cr_centripetal(pts); P = []; F = []
    for i in range(seg + 1):
        p = f(i / seg); tn = (f(min(1, i / seg + .01)) - f(max(0, i / seg - .01))).normalized(); a = tn.orthogonal().normalized(); b = tn.cross(a)
        for j in range(n): P.append(tuple(p + (a * math.cos(2 * math.pi * j / n) + b * math.sin(2 * math.pi * j / n)) * rad))
    for i in range(seg):
        for j in range(n): F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    return P, F
stb = [[-.47, .02, .2, 0], [-.45, .1, .36, 0], [-.4, .15, .47, 0], [-.3, .175, .54, 0], [-.15, .175, .56, 0], [0, .172, .52, 0], [.12, .18, .45, .005], [.25, .2, .37, .012], [.4, .215, .3, .018], [.54, .2, .24, .015], [.65, .16, .19, .005], [.72, .1, .14, -.005], [.755, .02, .08, -.01]]
bm = bmesh.new(); bmats = [mat('bk', '#1a1b20', .32, coat=.6), mat('bw', '#f4f2ec', .45), mat('br', '#e23a2e', .3, coat=.4), mat('sock', '#c9292b', .95)]
P, F = loft(stb, 0, 0, 9); add_prim(bm, 'raw', 0, verts=P, faces=F)
P, F = loft(stb, -.045, .014, .075); add_prim(bm, 'raw', 1, verts=P, faces=F)
for x, z in [(-.32, .1), (-.32, -.1), (.26, .13), (.26, -.13), (.5, .1), (.5, -.1)]: add_prim(bm, 'cyl', 2, m4=Tm((x, -.1, z)), rt=.038, rb=.026, h=.1, s=14)
for i in range(5): add_prim(bm, 'capsule', 1, m4=Tm((.1 + i * .07, .47 - i * .046, 0)) @ Rx(math.pi / 2), r=.013, L=.13, u=10, v=7)
for z in (-1, 1):
    P, F = tube([(-.3, .16, z * .175), (-.1, .15, z * .177), (.08, .2, z * .172), (.2, .3, z * .15)], .022); add_prim(bm, 'raw', 2, verts=P, faces=F)
add_prim(bm, 'lathe', 3, m4=Tm((-.17, 0, 0)), prof=[(.165, .4), (.17, .52), (.158, .62), (.165, .8), (.2, 1.1), (.215, 1.5), (.2, 2.1)], s=36)
add_prim(bm, 'torus', 0, m4=Tm((-.17, .55, 0)) @ Rx(math.pi / 2), R=.168, tube=.028)
boot = make_obj('boot', bm, bmats)

# ---------------------------------------------------------------- estela y guía
cu = bpy.data.curves.new('trail', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); sp.points.add(len(pp) - 1)
for i, p in enumerate(pp): q = B(p); sp.points[i].co = (q.x, q.y, q.z, 1); sp.points[i].radius = .35 + .65 * i / PN
cu.bevel_depth = .045; cu.bevel_resolution = 4; cu.bevel_factor_mapping_start = cu.bevel_factor_mapping_end = 'SPLINE'
trail = bpy.data.objects.new('trail', cu); sc.collection.objects.link(trail); trail.data.materials.append(mat('trailm', '#ffc414', .4, emit=2.2))
gfn, gn = GUIA; M['guia'] = mat('guia', '#ff2a1a', .4, emit=1.6); gdots = []
for j in range(1, gn + 1):
    bm = bmesh.new(); add_prim(bm, 'sphere', 0, r=.11, u=14, v=9); o = make_obj('g', bm, [M['guia']]); place(o, Tm(gfn(j / gn))); gdots.append(o)

cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = .05; cam_d.clip_end = 400; cam_d.dof.use_dof = True

# ---------------------------------------------------------------- coreografía (port de pose() para los trucos GEN)
def pose(t):
    i = len(SH) - 1
    while i and t < SH[i][0]: i -= 1
    D = SH[i][1]; own = t - SH[i][0]; k = min(1, own / D); L = t - SH[min(i, G)][0]
    S = dict(face=False, dot=False, boot=False, guia=0, net=0., u=0., spin=0., show=0., cut=0, fov=42, look=V3(0, 1, -12), fstop=2.8)
    O = V3(0, 0, BZ); at0 = lambda x, y, z: V3(x, y, z) + O
    gkp = V3(0, .12, -19.2); gkrz = 0.
    def tirarse(a, d):
        nonlocal gkp, gkrz
        gkp = V3(d * 1.55 * a, .12 + .25 * math.sin(math.pi * min(1, a)), -19.2); gkrz = -d * 1.25 * a
    corto = lambda x, m=.8: x * (1 - (1 - min(1, L / m)) ** 2.2)
    tipo, vel, dr, late, spd = GEN; pen = TR == 'centro'
    camp = V3(0, 2, 5)
    if i == 0:
        S['u'] = corto(.5 if pen else .55, 1.5); S['show'] = S['u']; S['spin'] = S['u'] * spd
        camp = V3(-.5 + k * .3, 2.0 if pen else 2.3, BZ + 5.2 - k * .5); S['look'] = V3(BU.x * .4, 1.4, -14); S['fov'] = 38; S['fstop'] = 5.6
    if i == 1:
        camp = V3(-4.4 + k * .4, 4.6, BZ + 6.4); S['look'] = V3(-.1, 1.5, BZ - 8); S['fov'] = 46; S['fstop'] = 5.6
        S['guia'] = max(0, int(math.ceil((L - .2) * (gn + 1))))
        if pen: tirarse(sm(.8, 1.5, L) * .9, -1)
    if i == 2:
        camp = at0(mix(.36, .16, k), mix(.42, .34, k), mix(1.75, 1.45, k)); S['look'] = at0(.02, .16, 0); S['fov'] = 43; S['fstop'] = 2.0
        S['dot'] = L > .2; S['dots'] = sm(.2, .45, L) or .001; w_ = (L * 1.6) % 1; S['ring'] = (1 + w_ * .7) * S['dots']
    bootM = None
    if i == 3:
        c = 1.0; a = sm(.05, c, L) if L < c else 1; f = max(0, L - c); S['boot'] = True
        if tipo == 'interior':
            bp_ = V3(1.25, .34, 1.75).lerp(V3(.47, .26, .4), a * a) + V3(-.35, .3, -1.1) * (sm(0, 1.1, f) * 1.1)
            br = Ry(mix(.2, .72, a) + f * .35) @ Rz(mix(-.25, .02, a) + f * .25)
        else:
            bp_ = V3(.12, .95, 2.1).lerp(V3(.04, .4, .8), a * a) + V3(0, .05, -.22) * sm(0, .18, f)
            br = Ry(math.pi / 2) @ Rz(mix(-1.15, -.62, a * a))
        bootM = Tm(bp_ + O) @ br @ Sm(.82)
        S['u'] = f * vel; b = at(S['u'])
        if tipo == 'interior': camp = at0(-1.7 + k * .2, 1.5, -.95 - k * .3); S['look'] = at0(.22 - f * .1, .2, -f * .6); S['fov'] = 40
        else: camp = at0(-1.9 + k * .1, .85, -1.55 - k * .25); S['look'] = at0(.05, .36, .3).lerp(b, .3); S['fov'] = 50
        S['spin'] = max(0, L - 1.0) * spd; S['fstop'] = 2.2
    if i == 4:
        S['u'] = mix(.2, .72, k); S['show'] = S['u']; b = at(S['u']); camp = V3(b.x * .5 + .35, b.y + .45, b.z + 2.7)
        S['look'] = b.copy(); S['look'].y -= .4; S['look'].z -= 1; S['fov'] = 46; S['cut'] = 42; S['spin'] = S['u'] * spd * 3; S['fstop'] = 2.8
        if pen: tirarse(sm(0, .6, L), -1)
    if i >= 5:
        u0 = .45 if pen else .35; c = TC; S['u'] = mix(u0, 1, (L / c) ** .95) if L < c else 1; S['show'] = S['u']; e_ = BU.x
        camp = V3(e_ + mix(3.0, 2.2, sm(0, c, L)), mix(3.9, 2.3, sm(0, c, L)), -23.75)
        S['look'] = V3(e_ * .5, 1.7, -13).lerp(V3(e_, BU.y, -21.5), sm(.45, c + .1, L)); S['fov'] = 50; S['fstop'] = 4.0
        if L > c: ff = L - c; S['net'] = math.exp(-ff * 3) * (1 + .3 * math.sin(ff * 14))
        S['spin'] = S['u'] * spd * 3
        if pen: tirarse(1, -1)
        elif TR != 'fuerte': tirarse(sm(.55, 1.15, L) * .8, dr)
    if i > G or (i == G and L > TC + .4): S['show'] = 0
    b = at(S['u']); bpos = b.copy(); look = S['look']; ballR = Matrix.Identity(4); face = 0.
    if i >= G and L > TC:
        f = L - TC; bpos.y = max(r, b.y - 3.6 * f * f); face = sm(.3, .5, f) if f > .3 else 0
        look = look.lerp(bpos + V3(0, .02, 0), sm(.05, .6, f)); camp = camp.lerp(bpos + V3(.35, .5, -1.75), sm(.1, .85, f))
        tcv = camp - bpos; ballR = Ry(math.atan2(tcv.x, tcv.z)); S['fstop'] = mix(4, 2.0, sm(.1, .85, f))
    if i == len(SH) - 1:
        ballR = ballR @ Rz(.1 * math.sin(own * 5.2)); bpos.y += abs(math.sin(own * 5.2)) * .05; camp = camp.lerp(bpos, .12 * sm(0, 2.2, own))
    S.update(i=i, own=own, L=L, bpos=bpos, ballR=ballR, face=face, camp=camp, look=look, gkp=gkp, gkrz=gkrz, bootM=bootM)
    bk = lambda q: max(.08, 1 - math.exp(-(((own - q) / .055) ** 2)))
    S['blink'] = bk(.5) * bk(2.1) if i == len(SH) - 1 else 1
    return S

def apply(S, f):
    Mb = Tm(S['bpos']) @ S['ballR']
    if S['face'] > 0: skR = hexs[4].rotation_difference(V3(0, .1, 1).normalized()).to_matrix().to_4x4()
    else: sp_ = S['spin']; skR = Rx(.35 - sp_ * .12) @ Ry(sp_ + .5) @ Rz(.15)
    key(skin, Mb @ skR, f=f)
    fs = max(S['face'], .001); Mf = Mb @ Sm(fs) @ Rx(-.2)
    key(facer, Mf, hide=S['face'] <= 0, f=f); key(eyes, Mf @ Tm(EP) @ Sm((1, S['blink'], 1)), hide=S['face'] <= 0, f=f)
    dM = Mb @ Tm(hitDir * (r + .012)) @ DOTQ
    key(dotA, dM @ Sm(S.get('dots', .001)), hide=not S['dot'], f=f); key(dotB, dM @ Sm(S.get('ring', .001)), hide=not S['dot'], f=f)
    key(boot, S['bootM'] if S['bootM'] is not None else Tm((0, -5, 0)), hide=not S['boot'], f=f)
    key(gk, Tm(S['gkp']) @ Rz(S['gkrz']), f=f)
    back.data.shape_keys.key_blocks['bulge'].value = S['net']; back.data.shape_keys.key_blocks['bulge'].keyframe_insert('value', frame=f)
    for j, o in enumerate(gdots): key(o, hide=not (S['guia'] > j), f=f)
    n = max(1, round(S['show'] * PN)); trail.hide_render = S['show'] <= .01; trail.keyframe_insert('hide_render', frame=f)
    cu.bevel_factor_end = n / PN; cu.bevel_factor_start = (max(0, n - S['cut']) / PN) if S['cut'] else 0
    cu.keyframe_insert('bevel_factor_end', frame=f); cu.keyframe_insert('bevel_factor_start', frame=f)
    cp, lk = B(S['camp']), B(S['look']); cam.location = cp; cam.rotation_mode = 'QUATERNION'; cam.rotation_quaternion = (lk - cp).to_track_quat('-Z', 'Y')
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f)
    cam_d.lens = 12 / math.tan(math.radians(S['fov']) / 2); cam_d.keyframe_insert('lens', frame=f)
    focus = (B(S['bpos']) - cp).length if S['i'] not in (0, 1) else (lk - cp).length
    cam_d.dof.focus_distance = focus; cam_d.dof.aperture_fstop = S['fstop']; cam_d.dof.keyframe_insert('focus_distance', frame=f); cam_d.dof.keyframe_insert('aperture_fstop', frame=f)

NF = int(DUR * FPS)
for fr in range(NF): apply(pose(fr / FPS), fr + 1)
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action:
        for fc in getattr(ad.action, 'fcurves', []):
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

# ---------------------------------------------------------------- render
for m_ in bpy.data.materials:  # las superficies que brillan no se muestrean como luces (mucho más rápido, casi igual)
    if m_.name not in ('lamp',):
        try: m_.cycles.emission_sampling = 'NONE'
        except Exception: pass
R = sc.render; R.engine = 'CYCLES'; R.resolution_x, R.resolution_y = 1080, 1920; R.resolution_percentage = PCT; R.fps = FPS
cy = sc.cycles; cy.device = 'CPU'; cy.samples = int(os.environ.get('SPP', 16)); cy.adaptive_threshold = .06; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'
cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.caustics_reflective = cy.caustics_refractive = False
try: cy.use_light_tree = True
except Exception: pass
R.use_persistent_data = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = -.2
R.image_settings.file_format = 'PNG'; R.image_settings.color_depth = '8'; R.image_settings.compression = 15
if MODE == 'prueba':
    frames = [int((a + d * q) * FPS) + 1 for a, d in SH for q in (.15, .7)]
    if len(sys.argv) > 6: frames = [int(x) for x in sys.argv[6].split(',')]
    import time
    for fr in frames:
        sc.frame_set(fr); R.filepath = os.path.join(OUT, f'p_{fr:04d}.png'); t0 = time.time(); bpy.ops.render.render(write_still=True); print('FRAME', fr, round(time.time() - t0, 1), flush=True)
else:
    a = int(sys.argv[6]) if len(sys.argv) > 6 else 1; b = int(sys.argv[7]) if len(sys.argv) > 7 else NF
    sc.frame_start, sc.frame_end = a, b; R.filepath = os.path.join(OUT, 'f_'); bpy.ops.render.render(animation=True)
print('NF', NF, 'DUR', DUR)
