p = '/tmp/ey/yeni/optik/'


def d(f, a, b, n=1):
    s = open(p + f, encoding='utf-8').read()
    assert s.count(a) == n, (s.count(a), a[:90])
    open(p + f, 'w', encoding='utf-8').write(s.replace(a, b))


# ekran boyu değişince (telefonda adres çubuğu gizlenir) fotoğraf baştan başlamasın; yalnız genişlik değişirse aynı yer ölçeklenir
d('betik.js', "if(Y.mod==='foto'||Y.mod==='isr'){if(Y.src)isaretle()}});", "var r=ay.clientWidth/(Y.w||1);if(Y.src&&Y.T&&Math.abs(r-1)>.002){Y.T.k*=r;Y.T.x*=r;Y.T.y*=r;tuval()}});")
d('betik.js', "x=cv.getContext('2d'),T=Y.T,", "x=cv.getContext('2d'),T=Y.T,", 1)
d('betik.js', "function tuval(){var q=Math.min(2,devicePixelRatio||1),w=ay.clientWidth,", "function tuval(){var q=Math.min(2,devicePixelRatio||1),w=Y.w=ay.clientWidth,")
print('tamam')
