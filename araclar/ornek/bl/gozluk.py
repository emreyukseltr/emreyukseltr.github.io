# v/bin/python gozluk.py <olcek> <ornek> <on|uc> <model:renk> …  → gz/<gorunum>_<model>_<renk>.png  (birim: cm)
# v/bin/python gozluk.py cerceve  → gz/cam.json (camların görüntüdeki yüzde konumları)
import sys, os, math, json
from shapely.geometry import Polygon, Point, box, LineString
from shapely.ops import unary_union
from shapely import affinity
os.makedirs('gz', exist_ok=True)
GEN, YUK, PXCM = 1440, 620, 96.0      # önden görünüm: 15 cm x 6,46 cm

# --- cam biçimleri (mm, sağ cam: +x dışa doğru; merkez 0,0) ---
CAM = {
    'ada': dict(dbl=21, n=[(0, 23.6), (13, 20.6), (22.4, 9.5), (24, -1.5), (20.2, -14), (10.5, -21.6), (-1.5, -23.2), (-13.6, -19.4), (-22, -9.4), (-24, 2.6), (-20.8, 13.6), (-11.8, 21.2)]),
    'derya': dict(dbl=18.5, n=[(0, 18.6), (15, 18.9), (24.4, 16.8), (27.2, 9.6), (25.6, -3), (20.6, -14.2), (10.4, -19.4), (-3, -19.6), (-15, -17.2), (-22, -8.6), (-24.4, 3), (-24.6, 12), (-20.6, 17.2), (-11, 18.4)]),
    'selin': dict(dbl=17.5, n=[(0, 17.2), (13, 19.8), (24, 22.2), (28.8, 19.6), (27.6, 10.4), (24.2, -2), (17.2, -13.8), (6.4, -19.4), (-5.6, -19.2), (-16.4, -13.2), (-22.4, -3.2), (-23.6, 7.6), (-19.4, 13.8), (-10.6, 15.4)]),
    'kaptan': dict(dbl=14.5, n=[(0, 21.6), (13, 21.4), (23.8, 17.2), (28.4, 7.2), (27.2, -6), (20.6, -19), (10, -26.4), (-1, -27), (-12.4, -20.6), (-21.4, -9), (-26, 4.4), (-25, 14.6), (-17, 20.4), (-8.4, 21.4)]),
    'defne': dict(dbl=22, n=[(0, 20.4), (12.6, 19.2), (21, 13.8), (23.8, 4.6), (21.8, -7), (15.2, -16.8), (5.2, -21.6), (-6, -21.4), (-15.8, -16.4), (-21.8, -6.4), (-23.4, 5), (-20.6, 14.2), (-12.4, 19.2)]),
}
METAL = ('ada', 'kaptan')


def egri(n, say=132):
    """kapalı Catmull-Rom, sonra eşit aralıkla örnekler"""
    P = []
    m = len(n)
    for i in range(m):
        a, b, c, d = n[i - 1], n[i], n[(i + 1) % m], n[(i + 2) % m]
        for k in range(24):
            t = k / 24
            P.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    r = Polygon(P).buffer(3).buffer(-6).buffer(3).exterior
    return [r.interpolate(i / say, normalized=True).coords[0] for i in range(say)]


def yarim(ad):
    c = CAM[ad]
    p = egri(c['n'])
    g = max(x for x, _ in p) - min(x for x, _ in p)
    mrk = c['dbl'] / 2 - min(x for x, _ in p)
    return [(x + mrk, z) for x, z in p], mrk, g


def camlar(ad):
    s, m, g = yarim(ad)
    return Polygon(s), Polygon([(-x, z) for x, z in s]), m


if sys.argv[1] == 'cerceve':
    R = {}
    for ad in CAM:
        s, l, m = camlar(ad)
        s = s.buffer(.7)
        px = lambda x, z: (round((x / 10 * PXCM + GEN / 2) / GEN * 100, 2), round((YUK / 2 - z / 10 * PXCM) / YUK * 100, 2))
        q = [s.exterior.interpolate(i / 40, normalized=True).coords[0] for i in range(40)]
        R[ad] = {'c': [px(m, 0)[0], px(m, 0)[1]], 'p': [px(x, z) for x, z in q]}
    json.dump(R, open('gz/cam.json', 'w'))
    print({k: v['c'] for k, v in R.items()})
    sys.exit()

import bpy
from mathutils import Vector
OL, SP, GOR = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
GOLGE = GOR == 'golge'
CIK = GOR
GOR = 'uc' if GOLGE else GOR
BUK = 1 / 150.0     # ön yüzün hafif kavisi: y = x^2 * BUK (cm)


def y_(x):
    return x * x * BUK * 1.0


def sahne(metal=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    c = s.cycles
    c.device = 'CPU'
    c.samples = SP
    c.use_adaptive_sampling = True
    c.adaptive_threshold = .015
    c.use_denoising = True
    c.max_bounces = 10
    c.transmission_bounces = 8
    c.transparent_max_bounces = 16
    c.caustics_reflective = False
    c.caustics_refractive = False
    c.film_transparent_glass = False
    s.render.film_transparent = True
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'
    s.render.resolution_percentage = int(OL * 100)
    s.view_settings.view_transform = 'Standard'
    s.view_settings.look = 'None'
    s.render.threads_mode = 'FIXED'
    s.render.threads = 4
    k = bpy.data.cameras.new('k')
    o = bpy.data.objects.new('k', k)
    s.collection.objects.link(o)
    s.camera = o
    if GOR == 'on':
        s.render.resolution_x, s.render.resolution_y = GEN, YUK
        k.type = 'ORTHO'
        k.sensor_fit = 'HORIZONTAL'
        k.ortho_scale = GEN / PXCM
        o.location = (0, -60, 0)
        o.rotation_euler = (math.pi / 2, 0, 0)
    else:
        s.render.resolution_x, s.render.resolution_y = 1200, 760
        k.type = 'PERSP'
        k.sensor_fit = 'HORIZONTAL'
        az, el, uz = math.radians(-33), math.radians(13), 62
        hed = Vector((-.95, 4.5, -.35))
        o.location = hed + Vector((math.sin(az) * math.cos(el) * uz, -math.cos(az) * math.cos(el) * uz, math.sin(el) * uz))
        o.rotation_euler = (hed - o.location).to_track_quat('-Z', 'Y').to_euler()
        k.angle = 2 * math.atan(20.2 / 2 / uz)
    # ortam: üstü aydınlık, altı gri; yansımalarda şerit ışıklar
    w = bpy.data.worlds.new('w')
    s.world = w
    w.use_nodes = True
    n = w.node_tree
    bg = n.nodes['Background']
    tc = n.nodes.new('ShaderNodeTexCoord')
    sp = n.nodes.new('ShaderNodeSeparateXYZ')
    rp = n.nodes.new('ShaderNodeValToRGB')
    n.links.new(tc.outputs['Generated'], sp.inputs[0])
    mr = n.nodes.new('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = -1
    n.links.new(sp.outputs['Z'], mr.inputs['Value'])
    n.links.new(mr.outputs[0], rp.inputs[0])
    e = rp.color_ramp.elements
    e[0].position, e[0].color = (.22, (.16, .17, .18, 1)) if GOR == 'on' else (.3, (.12, .13, .14, 1))
    e[1].position, e[1].color = .78, (.95, .97, 1, 1)
    q = rp.color_ramp.elements.new(.52)
    q.color = ((.62, .64, .67, 1) if GOR == 'on' else (.40, .42, .45, 1)) if metal else ((.07, .07, .075, 1) if GOR == 'on' else (.15, .155, .165, 1))
    n.links.new(rp.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = .62

    def isik(ad, yer, bak, guc, bx, by, renk=(1, 1, 1)):
        l = bpy.data.lights.new(ad, 'AREA')
        l.shape = 'RECTANGLE'
        l.energy, l.size, l.size_y, l.color = guc, bx, by, renk
        a = bpy.data.objects.new(ad, l)
        s.collection.objects.link(a)
        a.location = yer
        a.rotation_euler = (Vector(bak) - Vector(yer)).to_track_quat('-Z', 'Y').to_euler()
    isik('ust', (-6, -14, 22), (0, 0, 0), 5200, 24, 7)
    isik('sol', (-24, -16, 4), (0, 0, 0), 2300, 4, 16, (1, .98, .95))
    isik('sag', (22, -12, 7), (0, 0, 0), 1500, 5, 14, (.94, .97, 1))
    isik('arka', (4, 24, 14), (0, 3, 0), 2200, 18, 8)
    return s


def bsdf(ad, renk, rug=.1, met=0, tr=0, ior=1.49, coat=1.0, sss=0):
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    I = p.inputs
    I['Base Color'].default_value = (*renk, 1)
    I['Roughness'].default_value = rug
    I['Metallic'].default_value = met
    I['Transmission Weight'].default_value = tr
    I['IOR'].default_value = ior
    I['Coat Weight'].default_value = coat
    I['Coat Roughness'].default_value = .03
    if sss:
        I['Subsurface Weight'].default_value = sss
        I['Subsurface Radius'].default_value = (1, .5, .25)
        I['Subsurface Scale'].default_value = .25
    return m


def havana(ad, acik, koyu, olc=1.0, es=(.47, .60), tr=.0):
    m = bsdf(ad, acik, .1, tr=tr, sss=.25)
    n = m.node_tree
    p = n.nodes['Principled BSDF']
    tc = n.nodes.new('ShaderNodeTexCoord')
    mp = n.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (.75 * olc, .75 * olc, 1.25 * olc)
    mp.inputs['Rotation'].default_value = (0, .5, 0)
    t = n.nodes.new('ShaderNodeTexNoise')
    t.inputs['Scale'].default_value = 1.05
    t.inputs['Detail'].default_value = 3.2
    t.inputs['Roughness'].default_value = .52
    t.inputs['Distortion'].default_value = 1.15
    r = n.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = es[0], (*acik, 1)
    r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = es[1], (*koyu, 1)
    o = r.color_ramp.elements.new((es[0] + es[1]) / 2)
    o.color = (acik[0] * .52, acik[1] * .36, acik[2] * .3, 1)
    n.links.new(tc.outputs['Object'], mp.inputs[0])
    n.links.new(mp.outputs[0], t.inputs['Vector'])
    n.links.new(t.outputs[0], r.inputs[0])
    n.links.new(r.outputs[0], p.inputs['Base Color'])
    return m


def cammal(ad, ton=None):
    """ince cam: saydam + açıya bağlı yansıma; ton verilirse güneş camı"""
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    n = m.node_tree
    n.nodes.clear()
    o = n.nodes.new('ShaderNodeOutputMaterial')
    t = n.nodes.new('ShaderNodeBsdfTransparent')
    g = n.nodes.new('ShaderNodeBsdfGlossy')
    g.inputs['Roughness'].default_value = .02
    g.inputs['Color'].default_value = (.82, 1, .93, 1)
    f = n.nodes.new('ShaderNodeFresnel')
    f.inputs['IOR'].default_value = 1.6
    x = n.nodes.new('ShaderNodeMixShader')
    if ton:
        tc = n.nodes.new('ShaderNodeTexCoord')
        sp = n.nodes.new('ShaderNodeSeparateXYZ')
        r = n.nodes.new('ShaderNodeValToRGB')
        mr = n.nodes.new('ShaderNodeMapRange')
        mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = -2.4, 1.9
        r.color_ramp.elements[0].color = (*ton[0], 1)
        r.color_ramp.elements[1].color = (*ton[1], 1)
        n.links.new(tc.outputs['Object'], sp.inputs[0])
        n.links.new(sp.outputs['Z'], mr.inputs['Value'])
        n.links.new(mr.outputs[0], r.inputs[0])
        n.links.new(r.outputs[0], t.inputs[0])
    az = n.nodes.new('ShaderNodeMath')
    az.operation = 'MULTIPLY'
    az.inputs[1].default_value = .30 if GOR == 'on' else .52
    n.links.new(f.outputs[0], az.inputs[0])
    n.links.new(az.outputs[0], x.inputs[0])
    n.links.new(t.outputs[0], x.inputs[1])
    n.links.new(g.outputs[0], x.inputs[2])
    n.links.new(x.outputs[0], o.inputs[0])
    return m


def ekle(ad, V, F, m, duz=True):
    me = bpy.data.meshes.new(ad)
    me.from_pydata(V, [], F)
    me.update()
    o = bpy.data.objects.new(ad, me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(m)
    if duz:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o


def levha(ad, poly, kal, pah, m, yy=0.0):
    """şekli (mm) kalınlaştırıp kenarlarını yuvarlar; ön yüz y=yy-kal/2"""
    cu = bpy.data.curves.new(ad, 'CURVE')
    cu.dimensions = '2D'
    cu.fill_mode = 'BOTH'
    cu.extrude = kal / 2 - pah
    cu.bevel_depth = pah
    cu.bevel_resolution = 5
    p = poly.buffer(-pah * 10)
    for q in (p.geoms if hasattr(p, 'geoms') else [p]):
        for halka in [q.exterior] + list(q.interiors):
            L = halka.length
            N = max(24, int(L / 1.1))
            s = cu.splines.new('POLY')
            s.points.add(N - 1)
            for i in range(N):
                a = halka.interpolate(i / N, normalized=True).coords[0]
                s.points[i].co = (a[0] / 10, a[1] / 10, 0, 1)
            s.use_cyclic_u = True
    o = bpy.data.objects.new(ad, cu)
    bpy.context.scene.collection.objects.link(o)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    bpy.data.objects.remove(o)
    for v in me.vertices:
        x, z, d = v.co
        v.co = (x, yy - d + y_(x), z)
    me.flip_normals()
    q = bpy.data.objects.new(ad, me)
    bpy.context.scene.collection.objects.link(q)
    me.materials.clear()
    me.materials.append(m)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    try:
        me.set_sharp_from_angle(angle=math.radians(35))
    except Exception:
        pass
    return q


def tel(ad, N, r, m, kapali=False, cz=16):
    """nokta dizisi boyunca yuvarlak tel (cm)"""
    cu = bpy.data.curves.new(ad, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = r
    cu.bevel_resolution = 6
    cu.use_fill_caps = True
    s = cu.splines.new('POLY')
    s.points.add(len(N) - 1)
    for i, a in enumerate(N):
        s.points[i].co = (*a, 1)
    s.use_cyclic_u = kapali
    s.use_smooth = True
    o = bpy.data.objects.new(ad, cu)
    bpy.context.scene.collection.objects.link(o)
    cu.materials.append(m)
    return o


def loft(ad, kes, m):
    """kes: her biri aynı sayıda noktalı kapalı kesitler (cm)"""
    V, F = [], []
    n = len(kes[0])
    for k in kes:
        V += k
    for i in range(len(kes) - 1):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    F.append(tuple(range(n - 1, -1, -1)))
    F.append(tuple(range((len(kes) - 1) * n, len(kes) * n)))
    return ekle(ad, V, F, m)


def cam(ad, poly, m, yy):
    c = poly.centroid
    dis = [poly.exterior.interpolate(i / 120, normalized=True).coords[0] for i in range(120)]
    V = [(c.x / 10, 0, c.y / 10)]
    F = []
    HL = 16
    for h in range(1, HL + 1):
        t = h / HL
        for x, z in dis:
            V.append(((c.x + (x - c.x) * t) / 10, 0, (c.y + (z - c.y) * t) / 10))
    for i in range(120):
        F.append((0, 1 + i, 1 + (i + 1) % 120))
    for h in range(HL - 1):
        for i in range(120):
            a, b = 1 + h * 120, 1 + (h + 1) * 120
            F.append((a + i, b + i, b + (i + 1) % 120, a + (i + 1) % 120))
    W = []
    for x, _, z in V:
        dx, dz = x - c.x / 10, z - c.y / 10
        W.append((x, yy + y_(x) - .28 + (dx * dx + dz * dz) / (2 * 11.5), z))
    return ekle(ad, W, F, m)


RENK = {
    'siyah': lambda: bsdf('siyah', (.006, .006, .007), .07),
    'havana': lambda: havana('havana', (.52, .17, .022), (.014, .005, .003), es=(.44, .57)),
    'buz': lambda: bsdf('buz', (.50, .76, .97), .05, tr=.38, sss=.35),
    'bordo': lambda: bsdf('bordo', (.30, .004, .022), .07),
    'pudra': lambda: bsdf('pudra', (.96, .50, .42), .06, tr=.25, sss=.4),
    'bal': lambda: bsdf('bal', (1.0, .40, .022), .05, tr=.38, sss=.4),
    'yesil': lambda: bsdf('yesil', (.004, .10, .052), .07),
    'altin': lambda: bsdf('altin', (.94, .64, .30), .17, 1, coat=.3),
    'gumus': lambda: bsdf('gumus', (.80, .82, .85), .17, 1, coat=.3),
    'mat': lambda: bsdf('mat', (.012, .012, .014), .3, .4, coat=.25),
}
GUNES = {'altin': ((.52, .66, .50), (.07, .13, .085)), 'gumus': ((.70, .74, .80), (.10, .11, .14)), 'mat': ((.42, .42, .44), (.045, .045, .05))}


def yuvdik(bx, bz, r, n=8):
    """yuvarlatılmış dikdörtgen kesit (x,z)"""
    P = []
    for (sx, sz, a0) in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n):
            a = math.radians(a0 + 90 * i / (n - 1))
            P.append((sx * (bx - r) + r * math.cos(a), sz * (bz - r) + r * math.sin(a)))
    return P


def sap(ad, yon, x0, z0, m, metal, uc=None):
    """kulak arkasına giden sap; y arkaya doğru"""
    K = []
    U = 14.2
    for i in range(49):
        t = i / 48
        s = t * U
        d = max(0, s - 9.6)
        z = z0 - .0012 * s * s - (d * d) * .088
        y = .12 + s * (1 - .02 * t) - (d * d) * .012
        x = x0 + .010 * s * s * (1 if s < 9.6 else 1) * .35 - max(0, s - 7) * .055
        if metal:
            bx, bz = (.055, .11) if t < .62 else (.13 + .04 * math.sin((t - .62) / .38 * math.pi), .17 + .08 * math.sin((t - .62) / .38 * math.pi))
        else:
            bx = .20 - .04 * t
            bz = .62 - .30 * min(1, t * 1.7) + .10 * max(0, (t - .72) / .28)
            if t > .96:
                q = (t - .96) / .04
                bz *= math.sqrt(max(.05, 1 - q * q * .9))
                bx *= math.sqrt(max(.05, 1 - q * q * .8))
        K.append([(yon * (x + a), y + y_(x0), z + b) for a, b in yuvdik(bx, bz, min(bx, bz) * .8)])
    if metal and uc:
        k = 30
        loft(ad + 't', K[:k + 1], m)
        loft(ad + 'u', K[k:], uc)
    else:
        loft(ad, K, m)


def pul(x, z, m, yy, a=.13, b=.08):
    V, F = [], []
    for h in range(5):
        r = math.cos(h / 4 * math.pi / 2)
        for i in range(24):
            t = i / 24 * 2 * math.pi
            V.append((x + a * r * math.cos(t), yy - .035 * math.sin(h / 4 * math.pi / 2), z + b * r * math.sin(t)))
    for h in range(4):
        for i in range(24):
            F.append((h * 24 + i, h * 24 + (i + 1) % 24, (h + 1) * 24 + (i + 1) % 24, (h + 1) * 24 + i))
    return ekle('pul', V, F, m)


def yastik(yon, x, z, m, telm):
    """burun yastığı"""
    V, F = [], []
    A, B = 20, 12
    for i in range(B + 1):
        p = math.pi * i / B
        for j in range(A):
            t = 2 * math.pi * j / A
            a, b, c = .34 * math.sin(p) * math.cos(t), .62 * math.cos(p), .11 * math.sin(p) * math.sin(t)
            kx = a * .55 + c * .8
            V.append((yon * (x + kx - b * .28), .62 - a * .75 + c * .4, z + b))
    for i in range(B):
        for j in range(A):
            F.append((i * A + j, i * A + (j + 1) % A, (i + 1) * A + (j + 1) % A, (i + 1) * A + j))
    ekle('yastik', V, F, m)


def gozluk(ad, renk):
    sag, sol, mrk = camlar(ad)
    ana = RENK[renk]()
    celik = bsdf('celik', (.78, .80, .82), .2, 1, coat=0)
    dis = max(x for x, _ in sag.exterior.coords)
    ust = max(z for _, z in sag.exterior.coords)
    ton = GUNES.get(renk) if ad == 'kaptan' and GOR == 'uc' else None
    cm = cammal('cam', ton)
    if ad in METAL:
        R = .085
        for c, s in ((sag, 1), (sol, -1)):
            N = [c.exterior.interpolate(i / 160, normalized=True).coords[0] for i in range(160)]
            tel('cember', [(x / 10, y_(x / 10), z / 10) for x, z in N], R, ana, True)
        ic = min(x for x, _ in sag.exterior.coords)

        def ustz(x, taraf=1):
            k = sag.exterior.intersection(LineString([(x, -60), (x, 60)]))
            zz = [p.y for p in (k.geoms if hasattr(k, 'geoms') else [k])]
            return max(zz) if taraf > 0 else min(zz)
        if ad == 'ada':
            xb = ic + 1.2
            zb = 6.4
            tel('kopru', [((xb * (1 - 2 * i / 28)) / 10, -.04 - .10 * math.sin(math.pi * i / 28), (zb + 3.4 * math.sin(math.pi * i / 28) ** .8) / 10) for i in range(29)], .095, ana)
        else:
            xb = ic + 7
            tel('kopru1', [((xb * (1 - 2 * i / 28)) / 10, -.05, (ustz(xb) + .9 * math.sin(math.pi * i / 28)) / 10) for i in range(29)], .085, ana)
            xc = ic + .6
            tel('kopru2', [((xc * (1 - 2 * i / 28)) / 10, -.03 - .05 * math.sin(math.pi * i / 28), (4.6 + 2.6 * math.sin(math.pi * i / 28)) / 10) for i in range(29)], .085, ana)
        ys = bsdf('silikon', (.93, .95, .96), .22, tr=.86, ior=1.42, coat=.2)
        for s in (1, -1):
            yx, yz = ic * .72, -7.6
            yastik(s, yx / 10, yz / 10, ys, ana)
            a = (s * (ic + 1.4) / 10, .02, (yz + 6.6) / 10)
            b = (s * (yx + .4) / 10, .60, yz / 10)
            tel('kol', [tuple(a[k] + (b[k] - a[k]) * t + (.10 if k == 1 else 0) * math.sin(math.pi * t) for k in range(3)) for t in [i / 10 for i in range(11)]], .035, ana)
        hz = {'ada': 8.0, 'kaptan': 12.6}[ad]
        hx = max(p.x for p in (lambda k: k.geoms if hasattr(k, 'geoms') else [k])(sag.exterior.intersection(LineString([(0, hz), (200, hz)]))))
        for s in (1, -1):
            k = Polygon([(hx - .5, hz - 1.0), (hx + 2.4, hz - 1.0), (hx + 3.4, hz - .4), (hx + 3.4, hz + 1.0), (hx + 2.4, hz + 1.2), (hx - .5, hz + 1.0)]).buffer(.6)
            k = k if s > 0 else affinity.scale(k, -1, 1, origin=(0, 0))
            levha('uc', k, .22, .05, ana, .02)
            if GOR == 'uc':
                sap('sap', s, (hx + 2.9) / 10, hz / 10, ana, True, bsdf('kilif', (.012, .008, .006), .1) if renk != 'gumus' else bsdf('kilif2', (.012, .012, .014), .1))
    else:
        kal = {'derya': (4.3, 1.7), 'selin': (3.9, 1.5), 'defne': (3.9, 1.2)}[ad]
        L = []
        for c, s in ((sag, 1), (sol, -1)):
            L += [c.buffer(kal[0]), affinity.translate(c.buffer(kal[0] - .5), .5 * s, kal[1])]
        zb = {'derya': 8.6, 'selin': 7.2, 'defne': 7.4}[ad]
        hz = {'derya': 13.2, 'selin': 19.2, 'defne': 9.6}[ad]
        kr = CAM[ad]['dbl'] / 2 + 3
        L.append(box(-kr, zb - 3.2, kr, zb + 3.4))
        hx = max(p.x for p in (lambda k: k.geoms if hasattr(k, 'geoms') else [k])(sag.exterior.intersection(LineString([(0, hz), (200, hz)]))))
        cik = {'derya': 8.4, 'selin': 7.6, 'defne': 8.6}[ad]
        for s in (1, -1):
            if ad == 'selin':
                k = Polygon([(hx - 8, hz - 7), (hx + cik - 1, hz - 2.6), (hx + cik + 1.6, hz + 4.6), (hx - 6, hz + 5.2)])
            else:
                k = box(hx - 2, hz - 4.6, hx + cik, hz + 4.4)
            L.append(k if s > 0 else affinity.scale(k, -1, 1, origin=(0, 0)))
        g = unary_union(L)
        g = g.buffer(3.4).buffer(-3.4)
        if ad == 'defne':
            g = g.difference(affinity.scale(Point(0, zb - 5.6).buffer(4.4), 1.05, 1.15))
        yr = 2.7 if ad == 'selin' else 1.7
        g = g.buffer(-yr).buffer(2 * yr).buffer(-yr)
        g = g.difference(unary_union([sag.buffer(-.4), sol.buffer(-.4)]))
        levha('on', g, .46, .115, ana)
        for s in (1, -1):
            xp = s * (hx + cik * .46) / 10
            if ad != 'selin':
                pul(xp, (hz + .2) / 10, celik, y_(xp) - .232, .15, .062)
            else:
                pul(s * (hx + 1.6) / 10, (hz + 1.0) / 10, celik, y_(xp) - .232, .10, .10)
            if GOR == 'uc':
                sap('sap', s, (hx + cik - 2.2) / 10, (hz - .2) / 10, ana, False)
    cam('camS', sag.buffer(-.1), cm, .10)
    cam('camL', sol.buffer(-.1), cm, .10)
    if GOLGE:
        for q in bpy.context.scene.objects:
            if q.type in ('MESH', 'CURVE'):
                q.visible_camera = False
        # raf: gölge tutucu zemin
        alt = min(z for _, z in sag.exterior.coords) / 10 - (.5 if ad not in METAL else .1)
        me = bpy.data.meshes.new('zemin')
        me.from_pydata([(-30, -20, alt), (30, -20, alt), (30, 40, alt), (-30, 40, alt)], [], [(0, 1, 2, 3)])
        o = bpy.data.objects.new('zemin', me)
        bpy.context.scene.collection.objects.link(o)
        o.is_shadow_catcher = True


for is_ in sys.argv[4:]:
    ad, renk = is_.split(':')
    s = sahne(ad in METAL)
    gozluk(ad, renk)
    s.render.filepath = os.path.abspath(os.environ.get('GZ', 'gz') + '/%s_%s_%s.png' % (CIK, ad, renk))
    import time
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print('BITTI', GOR, ad, renk, round(time.time() - t, 1), flush=True)
