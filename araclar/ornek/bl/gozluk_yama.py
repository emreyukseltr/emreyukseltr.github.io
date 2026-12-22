s = open('gozluk.py', encoding='utf-8').read()


def d(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


# saydam asetat ortamı kırsın (soluk görünmesin)
d("c.film_transparent_glass = True", "c.film_transparent_glass = False")
# kedi gözü daha yumuşak
d("(0, 16.6), (13, 20.2), (24.6, 23.4), (29.4, 20.6), (28, 11)", "(0, 17.2), (13, 19.8), (24, 22.2), (28.8, 19.6), (27.6, 10.4)")
d("g = g.buffer(-1.5).buffer(3).buffer(-1.5)", "yr = 2.7 if ad == 'selin' else 1.7\n        g = g.buffer(-yr).buffer(2 * yr).buffer(-yr)")
# kamera: sol sap da kadraja girsin
d("hed = Vector((.55, 4.1, -.55))", "hed = Vector((-.35, 4.3, -.35))")
d("k.angle = 2 * math.atan(17.4 / 2 / uz)", "k.angle = 2 * math.atan(19.6 / 2 / uz)")
# önden bakışta metal daha aydınlık
d("q.color = (.34, .36, .39, 1)", "q.color = (.62, .64, .67, 1) if GOR == 'on' else (.40, .42, .45, 1)")
d("e[0].position, e[0].color = .3, (.10, .11, .12, 1)", "e[0].position, e[0].color = (.22, (.16, .17, .18, 1)) if GOR == 'on' else (.3, (.12, .13, .14, 1))")
# cam yansıması daha hafif
d("    n.links.new(f.outputs[0], x.inputs[0])\n", "    az = n.nodes.new('ShaderNodeMath')\n    az.operation = 'MULTIPLY'\n    az.inputs[1].default_value = .30 if GOR == 'on' else .52\n    n.links.new(f.outputs[0], az.inputs[0])\n    n.links.new(az.outputs[0], x.inputs[0])\n")
# renkler
d("bsdf('bordo', (.27, .006, .022), .07, tr=.12, sss=.2)", "bsdf('bordo', (.30, .004, .022), .07)")
d("bsdf('yesil', (.006, .115, .062), .07, tr=.22, sss=.15)", "bsdf('yesil', (.004, .10, .052), .07)")
d("bsdf('buz', (.60, .78, .90), .06, tr=.72)", "bsdf('buz', (.50, .74, .92), .05, tr=.80)")
d("bsdf('pudra', (.90, .50, .44), .07, tr=.45)", "bsdf('pudra', (.93, .50, .43), .06, tr=.62)")
d("bsdf('bal', (.93, .46, .07), .06, tr=.74)", "bsdf('bal', (.96, .50, .06), .05, tr=.80)")
d("havana('havana', (.62, .235, .035), (.018, .006, .003))", "havana('havana', (.52, .17, .022), (.014, .005, .003), es=(.44, .57))")
# metal uçlar daha ince
d("Polygon([(hx - .6, hz - 1.9), (hx + 3.4, hz - 1.7), (hx + 4.4, hz - .6), (hx + 4.4, hz + 1.5), (hx + 3, hz + 2.0), (hx - .6, hz + 1.9)]).buffer(.5)",
  "Polygon([(hx - .5, hz - 1.0), (hx + 2.4, hz - 1.0), (hx + 3.4, hz - .4), (hx + 3.4, hz + 1.0), (hx + 2.4, hz + 1.2), (hx - .5, hz + 1.0)]).buffer(.6)")
d("sap('sap', s, (hx + 3.6) / 10", "sap('sap', s, (hx + 2.9) / 10")
# gölge ayrı çizilir: 'golge' görünümünde gözlük kameraya görünmez, yalnız zemindeki gölgesi kalır
d("OL, SP, GOR = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]", "OL, SP, GOR = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]\nGOLGE = GOR == 'golge'\nCIK = GOR\nGOR = 'uc' if GOLGE else GOR")
d("    if GOR == 'uc':\n        # raf", "    if GOLGE:\n        for q in bpy.context.scene.objects:\n            if q.type in ('MESH', 'CURVE'):\n                q.visible_camera = False\n        # raf")
d("os.path.abspath('gz/%s_%s_%s.png' % (GOR, ad, renk))", "os.path.abspath('gz/%s_%s_%s.png' % (CIK, ad, renk))")
open('gozluk.py', 'w', encoding='utf-8').write(s)
print('tamam')
