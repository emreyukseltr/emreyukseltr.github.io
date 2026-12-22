s = open('gozluk.py', encoding='utf-8').read()


def d(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


d("def sahne():", "def sahne(metal=True):")
d("    s = sahne()\n    gozluk(ad, renk)", "    s = sahne(ad in METAL)\n    gozluk(ad, renk)")
d("q.color = (.62, .64, .67, 1) if GOR == 'on' else (.40, .42, .45, 1)",
  "q.color = ((.62, .64, .67, 1) if GOR == 'on' else (.40, .42, .45, 1)) if metal else ((.07, .07, .075, 1) if GOR == 'on' else (.15, .155, .165, 1))")
d("hed = Vector((-.35, 4.3, -.35))", "hed = Vector((-.95, 4.5, -.35))")
d("k.angle = 2 * math.atan(19.6 / 2 / uz)", "k.angle = 2 * math.atan(20.2 / 2 / uz)")
d("bsdf('buz', (.50, .74, .92), .05, tr=.80)", "bsdf('buz', (.50, .76, .97), .05, tr=.38, sss=.35)")
d("bsdf('pudra', (.93, .50, .43), .06, tr=.62)", "bsdf('pudra', (.96, .50, .42), .06, tr=.25, sss=.4)")
d("bsdf('bal', (.96, .50, .06), .05, tr=.80)", "bsdf('bal', (.98, .47, .035), .05, tr=.38, sss=.4)")
open('gozluk.py', 'w', encoding='utf-8').write(s)
print('tamam')
