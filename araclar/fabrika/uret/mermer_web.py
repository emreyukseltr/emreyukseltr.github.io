"""mermer: fotoğraf + maske + ışık haritası + plaka dokuları -> media/mermer ve s/mermer.kat.json. `-d` deneme görüntüsü"""
import sys,os,json,numpy as np,cv2
from PIL import Image,ImageFilter
K='/tmp/ey/yp/mermer/';A='leylak siyah visne yesil bej afyon'.split()
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
F=Image.open(K+'foto.png').convert('RGB')
W,H=1500,1000;Fk=np.asarray(F.resize((W,H),Image.LANCZOS)).astype('f4')/255;m=np.asarray(Image.open(K+'m.png').resize((W,H),Image.LANCZOS)).astype('f4')/255;s=np.asarray(Image.open(K+'s.png').resize((W,H),Image.LANCZOS)).astype('f4')/255
P=lin(Fk);Y=P@np.array([.2126,.7152,.0722],'f4')
def kes(a,b,c,d):# iki doğrunun kesişimi
    x1,y1=a;x2,y2=b;x3,y3=c;x4,y4=d;q=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4);return ((x1*y2-y1*x2)*(x3-x4)-(x1-x2)*(x3*y4-y3*x4))/q,((x1*y2-y1*x2)*(y3-y4)-(y1-y2)*(x3*y4-y3*x4))/q
sa=((400,1230),(1240,1149));sag=((1400,1160),(2790,1338));on=((420,1255),(1700,1711));yan=((1850,1711),(2790,1362))
q=[kes(*on,*sa),kes(*sa,*sag),kes(*sag,*yan),kes(*yan,*on)]                      # sol, arka, sağ, ön köşe (3000 ölçüsü)
def H3(p,w):
    A=[];b=[]
    for (x,y),(u,v) in zip(p,w):A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];b+=[u,v]
    return np.append(np.linalg.solve(np.array(A),np.array(b)),1).reshape(3,3)
def oran(p,cx,cy):# dikdörtgenin en/boy oranı (merkez cx,cy; odak kaçış noktalarından)
    h=[np.array([x-cx,y-cy,1.]) for x,y in p];v1=np.cross(np.cross(h[0],h[3]),np.cross(h[1],h[2]));v2=np.cross(np.cross(h[0],h[1]),np.cross(h[3],h[2]));v1/=v1[2];v2/=v2[2];f2=-(v1[0]*v2[0]+v1[1]*v2[1]);G=np.linalg.inv(H3(p,[(0,0),(0,1),(1,1),(1,0)]))
    T=np.array([[1,0,-cx],[0,1,-cy],[0,0,1.]]);G=T@G;n=lambda c:np.sqrt((c[0]**2+c[1]**2)/f2+c[2]**2);return n(G[:,0])/n(G[:,1]),np.sqrt(max(f2,0))
o,f=oran(q,1500,1000);print('köşeler',[(round(a),round(b)) for a,b in q],'uzun/kısa',round(o,3),'odak',round(f))
BOY=2.55;EN=BOY/o                                                                # metre
Hz=H3([(x/3000,y/2000) for x,y in q],[(0,0),(0,EN),(BOY,EN),(BOY,0)])            # foto (0-1) -> tezgâh metre
dq=[(1794,886),(2443,882.5),(2921,1135.5),(1792,1061.5)]                          # duvar: sol üst, dolap altı, sağ alt, sol alt
ust=lambda x:886+(882.5-886)*(x-1794)/(2443-1794)
Hd=H3([(1794/3000,ust(1794)/2000),(2921/3000,ust(2921)/2000),(2921/3000,1135.5/2000),(1794/3000,1061.6/2000)],[(0,0),(2.35,0),(2.35,.50),(0,.50)])
# ışık: maske içinde alt zarf (yansımasız yayınık ışık), yansıma = foto - ışık
def yay(a,w,sg):b=cv2.GaussianBlur(a*w,(0,0),sg);c=cv2.GaussianBlur(w,(0,0),sg);return b/np.maximum(c,1e-4)
w=(m>.97).astype('f4');Z=np.where(w>0,Y,9);e=cv2.erode(Z,np.ones((9,9)));e=np.where(e>8,Y,np.minimum(e,.70));D=yay(e,w,26);D=np.minimum(D,yay(np.minimum(Y,.72),w,60))*.93
ud=lambda x,a,b:a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]);yy,xx=np.mgrid[0:H,0:W].astype('f4');xx=xx*2+1;yy=yy*2+1
kn=np.clip((yy-np.maximum(ud(xx,*on),0))/2+.5,0,1)*(xx<1783)+np.clip((yy-ud(xx,*yan))/2+.5,0,1)*(xx>=1783)    # alın (kenar) yüzü
kn=kn*(yy>1190)*((xx>360)&(yy>ud(xx,(420,1255),(1700,1711))-2)|(xx>1783)&(yy>ud(xx,*yan)-2));kb=np.clip((yy-ud(xx,(1651,1079),(3000,1180)))/2+.5,0,1)*(xx>1640)*(yy<1215)*(yy<ud(xx,(1651,1100),(3000,1210)))
iv=((yy>1180)&(yy<1262)&(xx>1360)&(xx<1912)&(Y<.42)&(m>.5)).astype('f4');iv=cv2.GaussianBlur(iv,(0,0),1.2)      # evye kesiminin iç yüzü
kk=np.clip(kn+kb+iv,0,1)*(m>.02);Ds=yay(np.minimum(Y,.8),w*np.clip(kk*1.2-.2,0,1)+1e-6,5);D=D*(1-kk)+Ds*.96*kk
ws=(s>.9).astype('f4');Dd=yay(np.minimum(Y,.6),ws,34);Dd=Dd/np.maximum(yay(Dd,ws,400),1e-4);Dd=np.clip(.36*Dd**.8,.1,.62);gol=np.clip((yy-ust(xx))/46,0,1);Dd=Dd*(.62+.38*gol)
np.savez('/tmp/ey/yp/mermer/isik.npz',D=D,Dd=Dd,m=m,s=s,kk=kk)
ka=(w>0)&(kk<.05)&(Y<.93);ON=np.stack([np.ones(ka.sum()),xx[ka]/3000,yy[ka]/2000],1);RC=np.stack([np.linalg.lstsq(ON,np.clip(P[ka][:,i]/Y[ka],.7,1.3),rcond=None)[0] for i in range(3)],1)   # ışığın rengi: sabit + x + y
C=RC[0]+xx[...,None]/3000*RC[1]+yy[...,None]/2000*RC[2];print('renk',RC.round(3).tolist())
def ornek(T,G,ox,oy,ol):
    u=xx/3000;v=yy/2000;d=G[2,0]*u+G[2,1]*v+G[2,2];a=(G[0,0]*u+G[0,1]*v+G[0,2])/d;b=(G[1,0]*u+G[1,1]*v+G[1,2])/d;h,w=T.shape[:2];return cv2.remap(T,((a*ol+ox)/3*w).astype('f4'),((b*ol+oy)/1.8*h).astype('f4'),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def giydir(ad,ox=.35,oy=.18,ol=.85,duvar=1,par=1.):
    T=lin(np.asarray(Image.open(K+f'p-{ad}.png').convert('RGB')).astype('f4')/255);T=cv2.GaussianBlur(T,(0,0),1.1);t=ornek(T,Hz,ox,oy,ol);d=D[...,None]/.80
    R=np.maximum(P/C-D[...,None],0)*(1-kk[...,None]*.8);R=R*(.62+.38*np.clip(R*4,0,1));c=t*d*C+R*par+.004
    o=P*(1-m[...,None])+c*m[...,None]
    if duvar:td=ornek(T,Hd,ox+.1,oy+.35,.75);o=o*(1-s[...,None])+(td*Dd[...,None]/.62+.012)*s[...,None]
    return np.clip(srgb(np.clip(o,0,1)),0,1)
if '-d' in sys.argv:
    B=sys.argv[sys.argv.index('-d')+1].split(',');S=Image.new('RGB',(1640,1100*((len(B)+1)//2)//2))
    for i,a in enumerate(B):S.paste(Image.fromarray((giydir(a,duvar=i%2 if len(B)>1 else 1)*255).astype('u1')).crop((0,150,1500,1000)).resize((818,463) if len(B)>1 else (1640,929),Image.LANCZOS),((i%2)*822,(i//2)*467))
    S.crop((0,0,1640,467*((len(B)+1)//2) if len(B)>1 else 929)).save('/tmp/ey/fab/g/x1.jpg',quality=92)
if '-w' in sys.argv:
    R='../../media/mermer/';os.makedirs(R,exist_ok=True);bo=lambda f:round(os.path.getsize(f)/1024)
    # tabeladaki yabancı yazıyı sil
    G=np.asarray(F).copy();bz=G[996:1072,2016:2086];lm=(cv2.cvtColor(bz,cv2.COLOR_RGB2GRAY)<165).astype('u1');lm=cv2.dilate(lm,np.ones((5,5),'u1'));lm[60:]=0
    TB=np.zeros(G.shape[:2],'u1');cv2.fillPoly(TB,[np.array([(2020,1003),(2083,1005),(2076,1053),(2018,1049)])],1);yz=((cv2.cvtColor(G,cv2.COLOR_RGB2GRAY)<170)&(TB>0)).astype('u1');yz=cv2.dilate(yz,np.ones((5,5),'u1'))&TB;G=cv2.inpaint(G,yz,5,cv2.INPAINT_TELEA);Fy=Image.fromarray(G)
    for ad,w,k in(('d',2100,80),('m',1400,76)):
        h=w*2//3;Fy.resize((w,h),Image.LANCZOS).save(R+f'mutfak-{ad}.webp',quality=k,method=6)
        # maske sayfası (gri): üstte tezgâh maskesi, ortada ışık, altta tezgâh arası maskesi | ışığı
        X0,Y0,X1,Y1=.118,.530,1.,.896;SX,SY,TX,TY=.594,.342,1.,.576;q=1500 if ad=='d' else 1100;b=q;hh=round(b*(Y1-Y0)*2/3/(X1-X0));sw=round(b*.62);sh=round(sw*(TY-SY)*2/3/(TX-SX))
        def al(a,x0,y0,x1,y1,w,h):A=np.asarray(a);n=A.shape;return cv2.resize(A,(w,h),interpolation=cv2.INTER_AREA) if 0 else np.asarray(Image.fromarray(A.astype('f4')).resize((w,h),Image.LANCZOS,(x0*n[1],y0*n[0],x1*n[1],y1*n[0])))
        M1=np.asarray(Image.open(K+'m.png')).astype('f4')/255;S1=np.asarray(Image.open(K+'s.png')).astype('f4')/255
        Dd2=np.where(s>.02,Dd,yay(Dd,(s>.5).astype('f4'),30));D2=np.where(m>.02,D,yay(D,(m>.5).astype('f4'),12))
        U=np.zeros((hh*2+sh,b),'f4');U[:hh]=al(M1,X0,Y0,X1,Y1,b,hh);U[hh:2*hh]=al(np.sqrt(np.clip(D2,0,1)),X0,Y0,X1,Y1,b,hh);U[2*hh:,:sw]=al(S1,SX,SY,TX,TY,sw,sh);dw=b-sw;U[2*hh:,sw:]=al(np.sqrt(np.clip(Dd2,0,1)),SX,SY,TX,TY,dw,sh)
        Image.fromarray((np.clip(U,0,1)*255+.5).astype('u1')).save(R+f'isik-{ad}.webp',quality=88,method=6);print(ad,(w,h),(b,hh*2+sh),bo(R+f'mutfak-{ad}.webp'),bo(R+f'isik-{ad}.webp'));kat=dict(r=[X0,Y0,X1,Y1],s=[SX,SY,TX,TY]);kat['o'+ad]=[hh/(2*hh+sh),sw/b];KT=globals().setdefault('KT',{});KT.update(kat)
    KT.update(hz=[round(float(v),7) for v in Hz.flatten()],hd=[round(float(v),7) for v in Hd.flatten()],rc=[[round(float(v),4) for v in r] for r in RC],boy=BOY,en=round(EN,3))
    json.dump(KT,open('s/mermer.kat.json','w'),separators=(',',':'))
    P=lin(np.asarray(Fy.resize((W,H),Image.LANCZOS)).astype('f4')/255)
    for a in A:
        Image.fromarray((giydir(a,duvar=0)*255+.5).astype('u1')).resize((1400,933),Image.LANCZOS).save(R+f'ilk-{a}.webp',quality=74,method=6)
        p=Image.open(K+f'p-{a}.png').convert('RGB').filter(ImageFilter.GaussianBlur(.6));p.resize((1800,1080),Image.LANCZOS).save(R+f'{a}-d.webp',quality=84,method=6);p.resize((1200,720),Image.LANCZOS).save(R+f'{a}-m.webp',quality=80,method=6)
        p.crop((900,360,1700,1000)).resize((240,192),Image.LANCZOS).save(R+f'{a}-k.webp',quality=74,method=6);t=[]
        for b in('duz','yarim','tam','kalin'):
            f=K+f'k-{a}-{b}.png'
            if os.path.exists(f):i=Image.open(f);t.append(i)
        if t and t[0].width==1000:
            for b,i in zip(('duz','yarim','tam','kalin'),t):i.crop((125,140,835,532)).resize((560,309),Image.LANCZOS).save(R+f'kenar-{a}-{b}.webp',quality=80,method=6)
        print(a,bo(R+f'{a}-d.webp'),bo(R+f'{a}-m.webp'),bo(R+f'{a}-k.webp'),[bo(R+f'kenar-{a}-{b}.webp') for b in('duz','yarim','tam','kalin') if t and t[0].width==1000])
