"""perde: a14f21ea salonu -> hareketli süs silinmiş oda, ön cisim maskesi (R), lamba payı (G), bulanık dış ışık"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,zk,numpy as np,cv2
from PIL import Image
O=foto.R+'media/perde/';os.makedirs(O,exist_ok=True);G='/tmp/ey/fab/pd/';W,H=2400,1350
im=foto.ac('a14f21ea').convert('RGB').resize((W,H),Image.LANCZOS);A=np.asarray(im).copy()
QU=[[(252,-15),(634,34),(619,838),(229,842)],[(1293,240),(1471,262),(1463,808),(1289,820)],[(1592,262),(1828,240),(1832,809),(1594,812)],[(1965,216),(2155,152),(2158,838),(1970,822)]]
def mas(ad,art,eksi,kutu):
    f=G+ad+'.npy'
    if not os.path.exists(f):
        m=zk.maske(im,[(x/W,y/H) for x,y in art],[(x/W,y/H) for x,y in eksi],kutu=(kutu[0]/W,kutu[1]/H,kutu[2]/W,kutu[3]/H));np.save(f,np.asarray(m).astype('u1'))
    return np.load(f).astype('f4')/255
def onler():
    return {'bitki':mas('bitki',[(230,570),(300,640),(320,690),(500,540),(480,575),(420,770),(100,590),(150,740),(320,840)],[(420,300),(560,900),(80,450),(480,640),(700,300)],(0,500,570,1230)),
    'koltuk':mas('koltuk',[(700,900),(1200,860),(1350,800),(480,830),(1000,1000)],[(560,650),(1500,700),(420,760)],(430,715,1610,1330)),
    'abajur':mas('abajur',[(1500,350),(1500,440),(1420,340),(1570,440)],[(1320,400),(1700,400)],(1382,290,1620,488)),
    'masa':mas('masa',[(1550,775),(1800,780),(1560,765)],[(1700,700),(1650,830)],(1510,745,1850,1050)),
    'sandalye':mas('sandalye',[(1660,800),(1660,900),(1640,760)],[(1760,740),(1550,780)],(1585,735,1755,1040))}
if __name__=='__main__' and sys.argv[1:2]==['bak']:
    D=A.copy().astype('f4');R=[(255,0,0),(0,120,255),(255,200,0),(0,220,90),(255,0,220)]
    for (ad,m),c in zip(onler().items(),R):print(ad,m.mean());D=D*(1-m[...,None]*.55)+np.array(c)*m[...,None]*.55
    D=D.astype('u1').copy()
    for q in QU:cv2.polylines(D,[np.array(q,'i4')],True,(0,0,0),3)
    Image.fromarray(D).resize((1800,1012),Image.LANCZOS).save(G+'../g/c1.jpg',quality=88)
def temiz():
    """pencerenin önündeki süs ve küçük tel heykel silinir (ölçüler 4 kat büyütülmüş kesitten okundu)"""
    f=lambda q:np.round(np.array(q,'f4')/4+[1560,0]).astype('i4');D=cv2.cvtColor(A,cv2.COLOR_RGB2BGR);tel=np.zeros((H,W),'u1');taş=tel.copy()
    for q in [[(518,100),(518,820)],[(277,930),(275,470),(272,400),(290,310),(330,235),(400,175),(480,157),(540,162),(585,182),(620,212),(645,238),(690,300),(735,420),(745,510),(735,590),(733,1010)],[(440,570),(450,500),(490,460),(518,452),(560,468),(595,515),(607,580)],
              [(640,1000),(640,880),(660,800),(700,752),(735,752),(775,795),(805,870),(815,930),(822,1020)],[(138,1245),(140,1130),(158,1040),(200,965),(270,912),(310,905),(370,930),(410,980),(430,1030),(432,1070)],[(277,930),(277,1040)]]:cv2.polylines(tel,[f(q)],False,1,5)
    for x0,y0,x1,y1 in [(402,560,478,735),(558,575,654,742),(255,1015,295,1060)]:c=f([(x0,y0),(x1,y1)]);taş[c[0][1]:c[1][1],c[0][0]:c[1][0]]=1
    # altın taş pencere pervazının üstünde: yanındaki pervazdan kaydırarak
    x0,y0=f([(480,795)])[0];x1,y1=f([(556,964)])[0];y0-=1
    yama=D[y0-2:y1-2,x0+19:x1+19].copy()
    D=cv2.inpaint(D,tel,3,cv2.INPAINT_TELEA);k=np.zeros((y1-y0,x1-x0),'f4');k[1:-1,1:-1]=1;k=cv2.GaussianBlur(k,(0,0),.8)[...,None];D[y0:y1,x0:x1]=(D[y0:y1,x0:x1]*(1-k)+yama*k).astype('u1')
    D2=cv2.inpaint(D,taş,7,cv2.INPAINT_TELEA);gur=np.random.default_rng(2).normal(0,2.2,D.shape[:2])[...,None];D=np.clip(D2+gur*taş[...,None],0,255).astype('u1')
    # camın içi: göğe göre koyu kalan her küçük parça
    cam=np.zeros((H,W),'u1');cv2.fillPoly(cam,[f([(172,1062),(1028,985),(1028,1945),(232,1945),(232,1200),(172,1200)])],1)
    bg=cv2.morphologyEx(D,cv2.MORPH_CLOSE,np.ones((47,47)));bg=cv2.GaussianBlur(bg,(0,0),5);b=((bg.astype('i4')-D).max(2)>7).astype('u1')*cam;b=cv2.dilate(b,np.ones((7,7)))*cam
    k=cv2.GaussianBlur(b.astype('f4'),(0,0),1.2)[...,None]*cam[...,None];D=(D*(1-k)+bg*k).astype('u1')
    def kop(x0,y0,x1,y1,dx,dy):
        k=np.zeros((y1-y0,x1-x0),'f4');k[2:-2,2:-2]=1;k=cv2.GaussianBlur(k,(0,0),1)[...,None];D[y0:y1,x0:x1]=(D[y0:y1,x0:x1]*(1-k)+D[y0+dy:y1+dy,x0+dx:x1+dx]*k).astype('u1')
    kop(1612,380,1624,430,9,0);kop(1576,700,1612,742,0,-44)
    return cv2.cvtColor(D,cv2.COLOR_BGR2RGB)
if __name__=='__main__' and len(sys.argv)==1:
    D=temiz();on=onler();m=np.zeros((H,W),'f4')
    for a in on.values():m=np.maximum(m,a)
    kol=np.array([(1479,298),(1466,282),(1447,276),(1430,281),(1406,303),(1386,334),(1371,372),(1356,438),(1346,520),(1338,620),(1332,690),(1329,740)],'i4');t=np.zeros((H,W),'u1');cv2.polylines(t,[kol],False,255,8,cv2.LINE_AA);m=np.maximum(m,t/255.)
    y,x=np.mgrid[0:H,0:W].astype('f4');d=np.hypot(x-1502,(y-500)*np.where(y>500,.8,1.15));g=.62*np.exp(-(d/300)**2)+.33*np.exp(-(d/820)**2);g=np.maximum(g*(1-on['abajur']),on['abajur'])
    # dış ışık: ön cisimler sayılmadan bulanık
    ag=(1-cv2.dilate(m,np.ones((9,9))))[...,None];q=np.zeros((H,W),'u1')
    for k in QU:cv2.fillPoly(q,[np.array(k,'i4')],255)
    ag=ag*(q[...,None]/255.)+1e-4;s=11;num=cv2.GaussianBlur(D.astype('f4')*ag,(0,0),s);den=cv2.GaussianBlur(ag.astype('f4'),(0,0),s)[...,None];num2=cv2.GaussianBlur(D.astype('f4')*ag,(0,0),90);den2=cv2.GaussianBlur(ag.astype('f4'),(0,0),90)[...,None]
    w=np.clip(den*4,0,1);bl=np.clip((num+num2*.02)/(den+den2*.02),0,255)
    im2=Image.fromarray(D);mk=np.dstack([m*255,g*255,on['abajur']*255]).astype('u1')
    for ad,(x0,x1),wd in(('',(0,W),2000),('-m',(1040,2280),1000)):
        h=round(H*wd/(x1-x0));im2.crop((x0,0,x1,H)).resize((wd,h),Image.LANCZOS).save(O+'oda%s.webp'%ad,quality=70,method=6);Image.fromarray(mk[:,x0:x1]).resize((wd//2,h//2),Image.LANCZOS).save(O+'maske%s.webp'%ad,quality=80,method=6);Image.fromarray(bl.astype('u1')[:,x0:x1]).resize((wd//8,h//8),Image.LANCZOS).save(O+'dis%s.webp'%ad,quality=80,method=6)
    Image.fromarray(np.hstack([np.asarray(im2.crop(c).resize((700,700),Image.LANCZOS)) for c in((1500,650,1700,850),(1560,340,1700,480),(1640,0,1780,140))])).save(G+'../g/c1.jpg',quality=88);print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})
