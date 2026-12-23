"""boyaci: 818900ca salon -> duvar maskesi (R arka, G sağ, B sol); c606afdb -> rulo parçası; duvar pürüzü dokusu"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,zk,numpy as np,cv2
from PIL import Image
O=foto.R+'media/boyaci/';os.makedirs(O,exist_ok=True);G='/tmp/ey/fab/bo/'
im=foto.ac('818900ca').convert('RGB');W=2000;H=round(W*im.height/im.width);im=im.resize((W,H),Image.LANCZOS);z=W/1700;A=np.asarray(im).astype('f4')
def n(*p):return[(a/1700,b/1135)for a,b in p]
def pol(*p):
    m=np.zeros((H*2,W*2),'u1')
    for q in p:cv2.fillPoly(m,[np.round(np.array(q)*z*2).astype('i4')],255,cv2.LINE_AA)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
E=G+'esya.png'
if not os.path.exists(E) or '-s' in sys.argv:
    zk.birles(zk.maske(im,n((880,630),(1240,720),(800,680))),zk.maske(im,n((1460,430),(1600,420))),zk.maske(im,n((1650,850),(1560,620),(1470,900)),n((1550,480),(1400,700))),zk.maske(im,n((790,520),(800,500)),n((850,520))),zk.maske(im,n((622,640),)),zk.maske(im,n((1548,823),))).save(E)
es=np.asarray(Image.open(E)).astype('f4')/255
ayk=pol([(1478,517),(1489,517),(1486,556),(1445,720),(1393,914),(1379,912),(1430,720),(1466,556)],[(1486,517),(1512,517),(1511,556),(1488,720),(1459,1046),(1443,1044),(1469,720),(1485,556)],[(1510,517),(1524,517),(1538,556),(1602,720),(1635,800),(1700,968),(1700,1000),(1690,1000),(1677,968),(1606,800),(1573,720),(1511,556)],[(1493,478),(1502,478),(1502,520),(1493,520)]);pri=pol([(1525,803),(1570,812),(1570,846),(1525,836)])
cer=pol(*[[(973,330),(1026,317),(1026,403),(973,416)],[(1025,316),(1110,288),(1110,373),(1025,383)],[(1112,291),(1176,272),(1176,345),(1112,358)],[(1025,380),(1088,369),(1088,467),(1025,475)],[(1087,365),(1138,356),(1138,435),(1087,441)],[(945,426),(985,418),(985,473),(945,476)],[(987,412),(1027,404),(1027,475),(987,478)]])
san=pol([(556,597),(684,597),(686,668),(556,706)]);kub=pol([(155,604),(212,604),(212,668),(155,668)]);sak=pol([(66,645),(190,645),(190,730),(66,730)]);
kan=pol([(741,602),(750,593),(775,588.5),(800,587),(834,586),(834,582.5),(880,592),(933,597),(980,595),(1100,602),(1116,602.5),(1160,604.5),(1192,607),(1201,604.5),(1202,607),(1250,610),(1285,612),(1304,617),(1313,624),(1316,640),(1316,700),(1314,790),(1290,806),(1306,858),(1190,870),(740,800)])
aba=pol([(1363,366),(1412,354.5),(1435,341),(1500,332),(1568,314.5),(1575,315),(1601,319),(1675,309.5),(1681,390),(1686,471),(1630,473.5),(1610,480),(1500,489),(1407,493.5),(1363,493)])
arka=pol([(187,284),(446,328),(705,371),(705,421),(720,424),(720,653),(279,700),(279,652),(187,657)]);sag=pol([(705,371),(1179,161),(1541,-4),(1704,-4),(1704,937),(1658,921),(1531,889),(1299,823),(757,760),(757,403),(705,421)]);sol=pol([(-4,203),(65,263),(130,278),(187,289),(187,657),(130,658),(28,702),(22,815),(-4,830)])
def ince(d,tam,sy,esik):
    """tam: duvarın geometrisi, sy: kaba eşya maskesi; kenar bandında duvar rengine uzaklıktan saydamlık"""
    s=(sy>.4).astype('u1');ic=cv2.erode(s,np.ones((2*d+1,)*2,'u1'));dis=cv2.dilate(s,np.ones((2*d+5,)*2,'u1'));g=((dis==0)&(tam>.9)).astype('f4')
    k=(0,0);w=cv2.GaussianBlur(g,k,42)[...,None]+1e-4;r=cv2.GaussianBlur(A*g[...,None],k,42)/w;f=np.abs(cv2.GaussianBlur(A,k,.8)-r).max(2);a=1-np.clip((f-esik)/22,0,1);a=np.where(dis==0,1,np.where(ic>0,0,a));return a*tam
nes=np.maximum.reduce([es,cer,san,kub,sak,kan,aba,ayk,pri])
ma=ince(9,arka,nes,17);ms=ince(9,sag,nes,17);ml=ince(9,sol,nes,20)
# sandalyenin telleri ve kablo: ince koyu çizgiler
L=A.mean(2);ko=np.clip((cv2.GaussianBlur(L,(0,0),14)-L-16)/20,0,1)*cv2.dilate((san>0).astype('u1'),np.ones((15,15)));ma*=1-ko
ms*=1-np.maximum.reduce([kan,aba,ayk,pri,cv2.dilate(cer,np.ones((3,3)))]);M=np.dstack([ma,ms,ml]);M=cv2.GaussianBlur(M,(0,0),.7)
Image.fromarray((np.clip(cv2.resize(M,(1400,round(1400*H/W)),interpolation=cv2.INTER_AREA),0,1)*255).astype('u1')).save(O+'maske.webp',quality=88,method=6)
im.resize((1700,round(1700*H/W)),Image.LANCZOS).save(O+'salon.webp',quality=74,method=6);im.resize((1100,round(1100*H/W)),Image.LANCZOS).save(O+'salon-s.webp',quality=70,method=6)
for ad,r in(('petrol',(16,84,97)),('safran',(226,164,38))):
    r=np.array(r,'f4');sh=(L/206)[...,None];t=M.max(2)[...,None];o=A*(1-t)+np.clip(r*sh**1.15,0,255)*t;Image.fromarray(o.astype('u1')).save(G+ad+'.jpg',quality=90)
# rulo
R=foto.ac('c606afdb').convert('RGB').resize((1400,1400),Image.LANCZOS)
if not os.path.exists(G+'rulo.png') or '-s' in sys.argv:
    q=lambda *p:[(a/1000,b/1000)for a,b in p]
    zk.birles(zk.maske(R,q((640,135),(560,140),(730,130)),q((640,250),(300,200))),zk.maske(R,q((722,770),(715,740)),q((600,700),(900,600))),zk.maske(R,q((740,920),(700,960),(810,960)),q((500,900),(900,850)))).save(G+'rulo.png')
rm=np.asarray(Image.open(G+'rulo.png')).astype('f4')/255
tel=np.zeros((2800,2800),'u1');cv2.polylines(tel,[np.round(np.array([(757,140),(778,145),(784,172),(774,208),(712,300),(705,322),(707,440),(713,600),(717,728)])*2.8).astype('i4')],False,255,30,cv2.LINE_AA);tel=cv2.resize(tel,(1400,1400),interpolation=cv2.INTER_AREA).astype('f4')/255
al=np.maximum(rm,tel);RA=np.asarray(R);x0,y0,x1,y1=[int(v*1.4) for v in(520,92,846,1000)];r=np.dstack([RA,al*255]).astype('u1')[y0:y1,x0:x1];Image.fromarray(r,'RGBA').save(O+'rulo.webp',quality=80,method=6);z2=Image.new('RGBA',(x1-x0,y1-y0),(240,120,160,255));z2.alpha_composite(Image.fromarray(r,'RGBA'));z2.convert('RGB').save(G+'r.jpg');print('rulo',r.shape,'silindir merkezi',((640-520)/(846-520),(135-92)/(1000-92)),'silindir eni',(757-527)/(846-520))
print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})
# rulonun silindiri ayrı: gri doku (boya rengi sayfada verilir) ve gölge
r=np.dstack([RA,al*255]).astype('f4')[y0:y1,x0:x1];h,w=r.shape[:2];cy=int(.105*h);cx=int(.735*w)
sil=np.zeros((h,w),'f4');sil[:cy,:cx]=r[:cy,:cx,3]/255
g=r[...,:3].mean(2);g=g/np.percentile(g[sil>.9],82)*225;g=np.clip(g,60,255);r2=r.copy();r2[...,:3]=np.where((sil>.05)[...,None],g[...,None],r[...,:3])
z=cv2.resize(r2,(300,round(300*h/w)),interpolation=cv2.INTER_AREA);Image.fromarray(z.astype('u1'),'RGBA').save(O+'rulo.webp',quality=82,method=6)
s2=cv2.resize(sil,(300,round(300*h/w)),interpolation=cv2.INTER_AREA)[:92];s2=np.clip(s2*1.05,0,1);Image.fromarray(np.dstack([np.full(s2.shape,255.)]*3+[s2*255]).astype('u1'),'RGBA').save(O+'silindir.webp',quality=70,method=6)
gl=cv2.copyMakeBorder(cv2.resize(al[y0:y1,x0:x1],(150,round(150*h/w)),interpolation=cv2.INTER_AREA),20,20,20,20,cv2.BORDER_CONSTANT);gl=cv2.GaussianBlur(gl,(0,0),6);Image.fromarray(np.dstack([gl*0]*3+[gl*110]).astype('u1'),'RGBA').save(O+'golge.webp',quality=50,method=6)
print(z.shape,s2.shape,gl.shape,{f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})
