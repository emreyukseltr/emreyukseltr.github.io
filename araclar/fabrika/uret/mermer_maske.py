"""mermer: mutfak fotoğrafında taş kaplanacak yerler (3000x2000 ölçüsünde). -> /tmp/ey/yp/mermer/{m,s}.png (m: tezgâh, s: tezgâh arası)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))));import foto,zk,numpy as np,cv2
from PIL import Image
K='/tmp/ey/yp/mermer/';f=foto.ac('14e89239').convert('RGB').resize((3000,2000),Image.LANCZOS);F=np.asarray(f).copy()
def cok(*P):# kenar yumuşatmalı çokgen
    m=np.zeros((2000,3000),'u1')
    for p in P:cv2.fillPoly(m,[np.round(np.array(p,'f8')*16).astype('i4')],255,cv2.LINE_AA,4)
    return m.astype('f4')/255
def L(x,a,b):return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
z=lambda *p:[(1240+x/2,780+y/2) for x,y in p]
ada=cok([(366,1241),(367.5,1235.5),(373,1233),(540,1217),(1240,1149),(1270,1146.3),(1295,1146),(1320,1148.6),(1360,1154),(1400,1160),(2700,1327),(2810,1340.5),(2832,1343),(2836,1347),(2836,1371),(2828,1376),(2700,1424),(1850,1763),(1803,1782.5),(1783,1785),(1765,1782),(1650,1740),(540,1322),(420,1276),(375,1259.5),(367,1255)])
eviye=cok(z((247,889),(300,888),(380,893),(420,880),(470,868),(600,868),(700,873),(850,892),(1000,913),(1150,934),(1250,950),(1180,968),(1100,983),(1050,990),(950,1000),(850,1000),(750,993),(640,976),(575,962),(535,957),(521,948),(510,936),(490,930),(440,930),(380,911),(300,898)))
batar=cok(z((383,560),(462,560),(462,924),(471,930),(471,939),(455,944),(395,944),(378,939),(377,930),(384,922)),z((200,808),(210,802),(238,802),(248,808),(300,804),(345,808),(347,815),(330,825),(270,825),(249,842),(247,862),(250,878),(264,892),(263,905),(245,911),(205,911),(190,904),(191,893),(207,878),(207,862),(200,858)))
_kc=lambda m:cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)));eviye=_kc(eviye);batar=_kc(batar)
bas=[(1652,1073),(1792,1061.5),(1862,1066),(2147,1084),(2350,1097.6),(2921,1135.5),(3001,1140.5)]
arka=cok(bas+[(3001,1200.6),(2560,1162.7),(2080,1126),(1651,1092.5)])
duv=cok([(1794.5,886),(2443.5,882.5),(2444.5,719),(2909,695),(2906,878),(3001,877)]+bas[::-1][:-1])
# öndeki eşyalar: kırpılmış bölgede SAM
C=(1560,640,3000,1240);c=f.crop(C);g=lambda x,y:((x)/1440,(y)/600)
def sam(p,e=(),k=None,h=None):return np.asarray(zk.maske(c,[g(*q) for q in p],[g(*q) for q in e],None if k is None else (k[0]/1440,k[1]/600,k[2]/1440,k[3]/600),h,3)).astype('f4')/255
P={'priz1':((334,394),),'priz2':((625,408),),'tabela':((490,395),(490,430)),'baharat':((735,370),(735,455),(700,420),(765,440)),'kase':((404,390),(404,330),(404,420)),'ocak':((900,475),(1200,490),(1330,500))}
B={'priz1':(313,377,356,413),'priz2':(598,389,652,429),'tabela':(452,356,530,447),'baharat':(677,266,790,467),'kase':(352,284,454,444),'ocak':(740,450,1396,527)}
esya={}
for a in P:
    m=sam(P[a],(),B[a]);M=np.zeros((2000,3000),'f4');M[C[1]:C[3],C[0]:C[2]]=m;esya[a]=M;print(a,round(float(m.sum())))
Image.fromarray((np.maximum.reduce(list(esya.values()))[640:1240,1560:3000]*255).astype('u1')).save('/tmp/ey/fab/g/x3.png')
np.savez_compressed(K+'esya.npz',**esya)
kap=np.maximum.reduce([esya[a] for a in esya])
m=np.maximum(ada*(1-eviye)*(1-batar),arka*(1-kap));s=duv*(1-kap)*(1-np.clip(arka,0,1))
Image.fromarray((m*255).astype('u1')).save(K+'m.png');Image.fromarray((s*255).astype('u1')).save(K+'s.png')
o=F.astype('f4');o=o*(1-m[...,None]*.6)+np.array([255,0,120])*m[...,None]*.6;o=o*(1-s[...,None]*.6)+np.array([0,120,255])*s[...,None]*.6
o=Image.fromarray(o.astype('u1'));S=Image.new('RGB',(1640,1500));S.paste(o.crop((300,640,3000,1840)).resize((1640,729),Image.LANCZOS),(0,0));S.paste(o.crop((1560,860,3000,1240)).resize((1640,433),Image.LANCZOS),(0,735));S.paste(o.crop((1240,1130,1940,1300)).resize((1332,323),Image.LANCZOS),(0,1172));S.save('/tmp/ey/fab/g/x1.jpg',quality=90)
