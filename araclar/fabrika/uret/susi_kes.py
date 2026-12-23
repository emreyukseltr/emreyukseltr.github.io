# suşi parçalarını fotoğraflardan keser -> /tmp/ey/fab/su/<ad>.png (python3 -I değil; araclar/fabrika içinden: python3 uret/susi_kes.py [ad…])
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import foto,zk,numpy as np
from PIL import Image,ImageFilter
C='/tmp/ey/fab/su/'
# tahta 732x1100, taş 734x1100 ölçeğinde noktalar: ad:(foto,[(artı noktalar)],[eksi],kutu)
T,S,E='93d5428c','1a986864','e2199586'
P={
'ebi1':(S,[(230,140),(270,170),(110,72)],[(320,300)],(45,50,318,226)),'ebi2':(S,[(490,190),(440,220),(620,90)],[(355,300)],(402,64,650,275)),
'sake1':(S,[(200,330),(130,250),(290,420)],[(60,400)],(98,218,320,452)),'sake2':(S,[(530,750),(600,690),(430,820)],[(355,650)],(388,650,668,860)),
'mag1':(S,[(180,720),(90,665),(270,770)],[(200,850)],(52,625,298,810)),'mag2':(S,[(500,360),(570,300),(420,430)],[(600,430)],(384,258,622,470)),
'avo1':(S,[(140,500),(200,550),(270,560),(100,540)],[(300,450)],(66,414,314,614)),'avo2':(S,[(330,970),(350,900),(250,1010),(300,1030)],[(150,900)],(186,844,404,1090)),
'una3':(S,[(440,600),(510,570),(590,520)],[(600,650)],(366,468,658,662)),
'una1':(T,[(130,340),(205,330),(300,340)],[(300,470),(420,330)],(42,280,380,392)),'una2':(T,[(110,430),(205,440),(320,450)],[(300,345),(300,540)],(28,388,390,496)),
'tam1':(T,[(120,550),(208,540),(300,545)],[(300,450),(300,660)],(62,476,366,615)),'tam2':(T,[(120,660),(210,660),(300,660)],[(300,560),(300,760)],(76,606,372,722)),
'fut1':(T,[(480,160),(440,140),(520,200)],[(610,170)],(400,92,552,238)),'fut2':(T,[(620,170),(590,140),(660,200)],[(480,160)],(546,96,690,250)),
'hos1':(T,[(476,290),(440,290)],[(590,300)],(410,228,540,360)),'hos2':(T,[(588,300),(620,320)],[(476,290)],(526,240,646,362)),
'gun1':(T,[(460,440),(430,490),(490,390)],[(600,460)],(376,360,536,552)),'gun2':(T,[(594,450),(570,390),(600,520)],[(460,450)],(532,356,662,552)),
'cal1':(T,[(445,630),(390,610),(500,640),(440,570)],[(600,640)],(354,546,530,716)),'cal2':(T,[(600,630),(560,680),(660,620)],[(445,630)],(522,550,690,722)),
'tur1':(T,[(435,790),(370,800),(500,760),(450,860)],[(610,800)],(336,706,526,880)),'tur2':(T,[(605,790),(550,760),(690,800),(620,860)],[(435,790)],(512,706,710,884)),
'yes1':(T,[(425,950),(360,950),(490,960),(430,1010)],[(600,960)],(326,866,520,1040)),'yes2':(T,[(595,960),(540,930),(660,960),(600,1020)],[(425,950)],(504,878,680,1048)),
'mak1':(T,[(142,796),(110,800)],[(265,800)],(80,734,216,860)),'mak2':(T,[(265,798),(240,790)],[(142,796)],(206,736,322,864)),
'mak3':(T,[(150,920),(120,930)],[(275,915)],(84,858,220,980)),'mak4':(T,[(276,915),(250,920)],[(150,920)],(212,856,338,976)),
'zen':(T,[(300,220),(330,250),(250,200),(270,180)],[(140,160)],(196,130,420,300)),'vas':(T,[(138,165),(120,190)],[(300,220)],(72,98,208,238)),
'gyo1':(E,[(740,370),(790,385)],[(850,300)],(630,318,852,432)),'gyo2':(E,[(645,450),(700,460)],[(800,480)],(540,392,752,500)),'gyo3':(E,[(565,530),(620,540)],[(700,560)],(458,470,670,592)),
}
OL={T:(732,1100),S:(734,1100),E:(900,600)}
Kk={}
def ac(i):
    if i not in Kk:
        a=foto.ac(i).convert('RGB');a.thumbnail((3000,3000),Image.LANCZOS)
        if i==T: # sarı ışığı dengele
            x=np.asarray(a,'f4')/255;x=x**1.0;x*=np.array([.985,1.0,1.13]);a=Image.fromarray((x.clip(0,1)*255).astype('u1'))
        Kk[i]=a
    return Kk[i]
def kes(ad):
    i,art,eksi,k=P[ad];a=ac(i);w,h=OL[i];W,H=a.size
    # yakın pencere: SAM küçük parçada daha keskin
    bw,bh=k[2]-k[0],k[3]-k[1];m=.35;q=[max(0,(k[0]-bw*m)/w),max(0,(k[1]-bh*m)/h),min(1,(k[2]+bw*m)/w),min(1,(k[3]+bh*m)/h)]
    b=a.crop((int(q[0]*W),int(q[1]*H),int(q[2]*W),int(q[3]*H)));f=lambda x,y:((x/w-q[0])/(q[2]-q[0]),(y/h-q[1])/(q[3]-q[1]))
    ku=f(k[0],k[1])+f(k[2],k[3]);M=zk.maske(b,[f(*p) for p in art],[p for p in (f(*p) for p in eksi) if 0<=p[0]<=1 and 0<=p[1]<=1],ku)
    import cv2;g=np.asarray(M);n,L,st,_=cv2.connectedComponentsWithStats((g>110).astype('u1'))
    if n>1:
        t=1+np.argmax(st[1:,4]);d=cv2.dilate((L==t).astype('u1'),np.ones((9,9)));g=g*d
    ic=(g>110).astype('u1');do=cv2.morphologyEx(ic,cv2.MORPH_CLOSE,np.ones((15,15)));g=np.maximum(g,do*255*(ic==0)*(cv2.erode(do,np.ones((3,3)))>0));g=cv2.erode(g.astype('u1'),np.ones((3,3)));g=cv2.GaussianBlur(g,(0,0),1.1)
    r=b.convert('RGBA');r.putalpha(Image.fromarray(g));r=r.crop(Image.fromarray(((g>20)*255).astype('u1')).getbbox());r.save(C+ad+'.png');return r
def duz(ad,kapa=17):
    # içi dolu, kenarı yumuşak maske (koyu yosun yarı saydam kalmasın)
    import cv2;r=Image.open(C+ad+'.png').convert('RGBA');p=24;x=np.pad(np.asarray(r),((p,p),(p,p),(0,0)));g=(x[...,3]>64).astype('u1');g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kapa,kapa)))
    c,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea);m=np.zeros_like(g);cv2.drawContours(m,[c],-1,1,-1)
    m=(cv2.GaussianBlur(m.astype('f4'),(0,0),3.2)>.54).astype('u1');m=cv2.erode(m,np.ones((3,3)));a=(cv2.GaussianBlur(m.astype('f4'),(0,0),1.2)*255).astype('u1');x=x.copy();x[...,3]=a
    o=Image.fromarray(x,'RGBA');o=o.crop(o.getchannel('A').getbbox());o.save(C+'t-'+ad+'.png')
# elle çizilen kenarlar (yosun duvarı ve omlet): pencere sol üst köşesi, ölçek, noktalar
COK={'tam1':(50,470,2.647,905,[(946,87),(1110,67),(1250,60),(1395,52),(1410,64),(1540,40),(1660,23),(1713,33),(1723,90),(1733,180),(1750,290),(1738,333),(1560,350),(1395,362),(1255,369),(1100,373),(950,375),(947,250)]),
'tam2':(50,470,2.647,905,[(980,394),(1120,383),(1255,378),(1395,371),(1560,359),(1698,348),(1710,400),(1728,500),(1762,606),(1640,630),(1420,652),(1400,658),(1270,653),(1120,653),(997,652),(987,520)])}
def cok(ad):
    import cv2;x0,y0,k,dx,n=COK[ad];a=ac(P[ad][0]);W,H=a.size;q=np.array([[(x0+(x-dx)/k)/732*W,(y0+y/k)/1100*H] for x,y in n]);m=np.zeros((H,W),'u1');cv2.fillPoly(m,[np.round(q*16).astype('i4')],255,cv2.LINE_AA,4)
    m=(cv2.GaussianBlur(m.astype('f4'),(0,0),4)>127).astype('f4');m=cv2.GaussianBlur(m,(0,0),1.3)*255;r=a.convert('RGBA');r.putalpha(Image.fromarray(m.astype('u1')));r.crop(r.getchannel('A').getbbox()).save(C+'t-'+ad+'.png')
def gunkan(ad,mx,my,ax,ay,ac_):
    # balık yumurtası gerçek fotoğraftan oval alınır, çevresine yosun duvarı eklenir (fotoğrafta duvar yan parçanın altında kalıyor)
    import cv2;a=np.asarray(ac(P[ad][0]).convert('RGB')).astype('f4');H,W=a.shape[:2];k=W/732;r=np.random.default_rng(7);R=int((ay+14)*k);cx,cy=mx*k,my*k
    p=cv2.getRectSubPix(a,(2*R,2*R),(cx,cy));y,x=np.mgrid[:2*R,:2*R].astype('f4')-R;t=np.radians(ac_);u=(x*np.cos(t)+y*np.sin(t))/k;v=(-x*np.sin(t)+y*np.cos(t))/k
    d=((abs(u)/ax)**2.35+(abs(v)/ay)**2.35)**(1/2.35);g=cv2.GaussianBlur(r.normal(size=d.shape).astype('f4'),(0,0),5*k/2.4);g/=g.std();ic=np.clip((1+.012*g-d)*ax*k/2.2,0,1);w=9/ax;dis=np.clip((1+w-d)*ax*k/2.2,0,1)
    n=cv2.GaussianBlur(r.normal(size=d.shape).astype('f4'),(0,0),1.2*k/2.4);n/=n.std();n2=cv2.GaussianBlur(r.normal(size=d.shape).astype('f4'),(0,0),6);n2/=n2.std()
    kn=np.clip((d-1)/w,0,1);is_=(.8+.2*n2*.5+.16*n)*(1+.9*np.exp(-((kn-.55)/.22)**2)*np.clip(.5-.5*(x+y)/R,0,1.2));nori=np.stack([is_*30,is_*34,is_*25],-1)
    gol=1-.55*np.clip(1-(1-d)*ax/7,0,1)**2;p=p*gol[...,None];c=p*ic[...,None]+nori*(1-ic[...,None]);o=np.dstack([c.clip(0,255),dis*255]).astype('u1');im=Image.fromarray(o,'RGBA');im.crop(im.getchannel('A').getbbox()).save(C+'t-'+ad+'.png')
if __name__=='__main__':
    if sys.argv[1:2]==['duz']:
        for ad in P:
            if ad in COK:cok(ad)
            elif ad=='gun1':gunkan(ad,459,460,56,80,-8)
            elif ad=='gun2':gunkan(ad,592,456,50,82,6)
            elif ad not in('una1','una2'):duz(ad)
    else:
        for ad in (sys.argv[1:] or P):kes(ad)
