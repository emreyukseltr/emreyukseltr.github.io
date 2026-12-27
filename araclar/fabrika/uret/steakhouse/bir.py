# src/ parçalarını tek kaynakta birleştirir
P='/home/user/emreyukseltr.github.io/araclar/fabrika/s/steakhouse.txt'
G='/tmp/ey/stk/src/'
s=open(P).read()
bas=s.split('=== css\n')[0]
f=bas+'=== css\n'+open(G+'css.txt').read()+'=== html\n'+open(G+'html.txt').read()+'=== js\n'+open(G+'js.txt').read()
open(P,'w').write(f)
print(len(f))
