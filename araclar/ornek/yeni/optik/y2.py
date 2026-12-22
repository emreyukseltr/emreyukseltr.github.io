p = '/tmp/ey/yeni/optik/'


def d(f, a, b, n=1):
    s = open(p + f, encoding='utf-8').read()
    assert s.count(a) == n, (s.count(a), a[:90])
    open(p + f, 'w', encoding='utf-8').write(s.replace(a, b))


# uzun saçlı yüz: ön saç yüz çizgisini tamamen örtsün
d('govde.html', '<path class="kr" d="M112 47c-11 26-37 34-55 51-7 7-11 18-14 34-6-52 14-95 69-96 55 1 75 44 69 96-3-16-7-27-14-34-18-17-44-25-55-51z"/>',
  '<path class="kr" d="M112.500 47C101 73 75 81 57 98 50 105 44 118 40 146 32 118 27 62 112.500 36 198 62 193 118 185 146 181 118 175 105 168 98 150 81 124 73 112.500 47z"/>')
print('tamam')
