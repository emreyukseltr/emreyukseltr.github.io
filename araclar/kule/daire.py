"""emlak maketindeki daireyi istenen duvar kesiğiyle kurar; kule ve film sahneleri bunu kullanır"""
import bpy,math,random,sys,os
K='/home/user/emreyukseltr.github.io/araclar/etkilesim/emlak-maket.py'
def kur(KES=2.7,ek=''):
    s=open(K,encoding='utf-8').read();a=s.index('KES=1.5');b=s.index('# --- kamera')
    s=s[a:b].replace('KES=1.5','KES=%r'%KES)
    # hızlı küp
    i=s.index("    x0,y0,z0,x1,y1,z1=b;bpy.ops.mesh.primitive_cube_add");j=s.index("    if yuv:",i)
    s=s[:i]+"""    x0,y0,z0,x1,y1,z1=b;me=bpy.data.meshes.new('k');me.from_pydata([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);o=bpy.data.objects.new('k',me);bpy.context.collection.objects.link(o);o.data.materials.append(m)
"""+s[j:]
    s=s.replace('2.3 if 0 else 1.48','min(2.35,KES-.02)').replace('.92,6.28,1.48','.92,6.28,min(2.1,KES-.02)').replace("1.46],siy) for i in range(1,4)","min(2.33,KES-.04)],siy) for i in range(1,4)")
    # ön cephe: tavana yakın, geniş açıklık
    s=s.replace("[(1.0,5.0,0,2.3,1),(7.5,10.2,.85,2.3,1)]","[(.8,5.6,0,2.5,1),(7.2,10.5,.12,2.5,1)]")
    for f,t in ek and ek.items() or []:
        assert f in s,f;s=s.replace(f,t)
    G={'bpy':bpy,'math':math,'random':random,'sys':sys,'os':os};random.seed(4);n=len(bpy.data.objects);exec(compile('import bpy,math,random\nKUT=[];UST=[]\n'+s,'daire','exec'),G)
    return G
