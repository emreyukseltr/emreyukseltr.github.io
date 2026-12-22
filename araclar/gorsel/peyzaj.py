import cv2,numpy as np
rs=np.random.RandomState(4)
def oku(p):return cv2.imread('n/%s.png'%p)
def hsv(im,h=None,s=1,v=1,dh=0,mask=None):
    x=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);H=x[...,0]
    if h is not None:H=np.full_like(H,h)
    H=(H+dh)%180;o=np.dstack([H,np.clip(x[...,1]*s,0,255),np.clip(x[...,2]*v,0,255)]).astype(np.uint8);o=cv2.cvtColor(o,cv2.COLOR_HSV2BGR)
    if mask is not None:o=(im*(1-mask[...,None])+o*mask[...,None])
    return o.astype(np.uint8)
def doseme(t,w,h,N=1000):
    t=cv2.resize(t,(w,h),interpolation=cv2.INTER_AREA);o=np.zeros((N+h,N+w,3),np.uint8)
    for i,y in enumerate(range(0,N,h)):
        for j,x in enumerate(range(0,N,w)):
            q=t
            if j%2:q=q[:,::-1]
            if i%2:q=q[::-1]
            o[y:y+h,x:x+w]=q
    return o[:N,:N]
def dik(t,N=1000,p=170,o=46,dene=90):
    t=t.astype(np.float32);h,w=t.shape[:2];O=np.zeros((N+p,N+p,3),np.float32);st=p-o
    for y in range(0,N,st):
        for x in range(0,N,st):
            en=None
            for _ in range(dene if x or y else 1):
                a=rs.randint(0,h-p);b=rs.randint(0,w-p);q=t[a:a+p,b:b+p];c=0
                if x:c+=((q[::3,:o:3]-O[y:y+p:3,x:x+o:3])**2).mean()
                if y:c+=((q[:o:3,::3]-O[y:y+o:3,x:x+p:3])**2).mean()
                if en is None or c<en[0]:en=(c,q)
            q=en[1];M=np.ones((p,p),np.float32)
            def kes(E):
                C=E.copy()
                for i in range(1,len(C)):
                    l=np.r_[1e9,C[i-1,:-1]];r=np.r_[C[i-1,1:],1e9];C[i]+=np.minimum(np.minimum(l,r),C[i-1])
                j=int(C[-1].argmin());R=[j]
                for i in range(len(C)-2,-1,-1):
                    a=max(0,j-1);j=a+int(C[i,a:j+2].argmin());R.append(j)
                return R[::-1]
            if x:
                for i,j in enumerate(kes(((q[:,:o]-O[y:y+p,x:x+o])**2).sum(2))):M[i,:j]=0
            if y:
                for i,j in enumerate(kes(((q[:o]-O[y:y+o,x:x+p])**2).sum(2).T)):M[:j,i]=0
            M=cv2.GaussianBlur(M,(0,0),1)[...,None] if (x or y) else M[...,None]
            O[y:y+p,x:x+p]=O[y:y+p,x:x+p]*(1-M)+q*M
    return np.clip(O[:N,:N],0,255).astype(np.uint8)
W=lambda n,im:cv2.imwrite('c/pey/%s.png'%n,im)
import glob
g=cv2.imread(glob.glob('../foto/ham/*a6a8d181*')[0]);h_,w_=g.shape[:2];m=min(h_,w_);g=dik(cv2.resize(g[:m,:m],(560,560),interpolation=cv2.INTER_AREA),p=200,o=60)
g=cv2.addWeighted(g,.72,cv2.GaussianBlur(g,(0,0),6),.28,0)
W('cim-0',hsv(g,s=.72,v=.98,dh=-6));W('cim-1',hsv(g,s=.70,v=.80,dh=-2));W('cim-2',hsv(g,s=.58,v=.86,dh=-22));W('cim-3',hsv(g,s=.30,v=.80,dh=-22))
f=oku('cicek');q=f[200:2248,300:2948];q=cv2.resize(q,(646,500),interpolation=cv2.INTER_AREA);x=cv2.cvtColor(q,cv2.COLOR_BGR2HSV)
pet=((x[...,0]>145)|(x[...,0]<8)).astype(np.float32)*(x[...,1]>50)*(x[...,2]>90);pet=cv2.GaussianBlur(pet.astype(np.float32),(0,0),.8)
fb=dik(cv2.resize(q,(400,310),interpolation=cv2.INTER_AREA));x=cv2.cvtColor(fb,cv2.COLOR_BGR2HSV);pet=((x[...,0]>145)|(x[...,0]<8)).astype(np.float32)*(x[...,1]>50)*(x[...,2]>90);pet=cv2.GaussianBlur(pet.astype(np.float32),(0,0),.8);q=fb;yz=lambda q:q
W('cic-0',yz(hsv(q,v=1.05)));W('cic-1',yz(hsv(q,dh=-24,s=.85,mask=pet)));W('cic-2',yz(hsv(hsv(q,dh=20,s=1.15,mask=pet),v=.95)));W('cic-3',yz(hsv(hsv(q,h=14,s=.75,v=.50,mask=pet),s=.7,v=1.0)))
t=oku('agac')[400:2700,300:2600];t=cv2.resize(t,(420,420),interpolation=cv2.INTER_AREA);b,gg,r=[t[...,i].astype(int) for i in range(3)]
ms=((gg>r-4)&(gg>b+26)).astype(np.uint8);el=np.zeros((420,420),np.uint8);cv2.ellipse(el,(212,218),(196,200),0,0,360,1,-1);ms&=el
ms=cv2.morphologyEx(ms,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));ms=cv2.morphologyEx(ms,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
n,lb,st,_=cv2.connectedComponentsWithStats(ms);i=1+np.argmax(st[1:,4]);ms=(lb==i).astype(np.float32);print(st[i])
al=cv2.GaussianBlur(ms,(0,0),1.2);sx,sy,sw,sh=st[i][:4]
yy,xx=np.mgrid[0:420,0:420];isk=np.clip(1.18-.42*((xx-sx)/sw+(yy-sy)/sh)/2*1.0,.7,1.2)[...,None]
def ag(n,im,a=al):
    o=np.dstack([np.clip(im*isk,0,255),a*255]).astype(np.uint8)[sy:sy+sh,sx:sx+sw];cv2.imwrite('c/pey/%s.png'%n,cv2.resize(o,(300,300),interpolation=cv2.INTER_AREA))
ag('agac-0',hsv(t,s=.85,v=1.22,dh=-4));ag('agac-1',hsv(t,s=.9,v=1.0,dh=4));ag('agac-2',hsv(t,s=1.05,v=1.25,dh=-27))
ag('agac-p',hsv(t,h=167,s=.45,v=1.55))
L=cv2.cvtColor(t,cv2.COLOR_BGR2GRAY).astype(np.float32);hp=np.clip((L-cv2.GaussianBlur(L,(0,0),5))/38+.42,0,1);ag('agac-3',np.dstack([L*.30+26,L*.37+32,L*.46+42]),al*np.clip(hp*1.5-.25,0,1))
s=oku('tas')[1500:4608,0:3456];s=cv2.resize(s,(620,558),interpolation=cv2.INTER_AREA);W('tas',hsv(dik(s,p=200,o=56,dene=160),s=.45,v=1.3))
s=cv2.imread(glob.glob('../foto/ham/*edb8874f*')[0]);s=cv2.resize(s[:2800,:4200],(840,560),interpolation=cv2.INTER_AREA);o=dik(s);o=np.clip(o.astype(np.float32)*np.array([.86,.97,1.06])*1.12,0,255);W('cakil',o.astype(np.uint8))
a=oku('ahsap')[1900:4000,0:2700];a=cv2.resize(a,(900,700),interpolation=cv2.INTER_AREA)
yy,xx=np.mgrid[0:700,0:900].astype(np.float32);G=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);en=(0,)
for A in np.arange(.18,.40,.01):
    for B in np.arange(-.0003,.00031,.0001):
        r=cv2.remap(G,xx,(yy+(A+B*yy)*xx).astype(np.float32),cv2.INTER_LINEAR)[20:430,60:840];v=r.mean(1).std()
        if v>en[0]:en=(v,A,B)
print('ahsap',en);v,A,B=en;a=cv2.remap(a,xx,(yy+(A+B*yy)*xx).astype(np.float32),cv2.INTER_LINEAR)[20:372,60:840];cv2.imwrite('c/ah.png',a)
m=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).mean(1);dk=[i for i in range(2,350) if m[i]==m[max(0,i-9):i+10].min() and m[i]<m.mean()-12];print(dk)
a=a[dk[0]:dk[-1]];n=len(dk)-1;sh=40;h=n*20;t=cv2.resize(a,(int(780*h/a.shape[0]),h),interpolation=cv2.INTER_AREA);o=np.zeros((1000,1000,3),np.uint8);w=t.shape[1]
for y in range(0,1000,20):
    i=rs.randint(0,n);x=-rs.randint(0,w)
    while x<1000:
        q=t[i*20:i*20+20];x0=max(0,x);x1=min(1000,x+w)
        if x1>x0:o[y:y+20,x0:x1]=q[:,x0-x:x1-x]
        if 0<x<1000:o[y:y+20,x:x+1]=o[y:y+20,x:x+1]//3
        x+=w;i=rs.randint(0,n)
W('ahsap',hsv(o,s=1.2,v=.9))
u=oku('su');u=u[200:2700,300:2800];u=cv2.resize(u,(1000,1000),interpolation=cv2.INTER_AREA);l=cv2.GaussianBlur(cv2.cvtColor(u,cv2.COLOR_BGR2GRAY),(0,0),1).astype(np.float32)/255;l=np.clip((l-.15)/.65,0,1)[...,None]
W('su',np.clip((np.array([128,104,24])*(1-l)+np.array([222,214,140])*l),0,255).astype(np.uint8))
c=oku('cati')[1200:2300,600:4800];k=4200/900
y=c[int(104*k):int(184*k),int(208*k):int(405*k)];y=cv2.resize(y,(1000,300),interpolation=cv2.INTER_AREA).astype(np.float32);y=y*.86+cv2.GaussianBlur(y,(0,0),20)*.1
yan=cv2.rotate(cv2.resize(y,(600,300)),cv2.ROTATE_90_CLOCKWISE)
E=np.zeros((600,1000,3),np.float32)
def yuz(p,im,x0,y0,g):
    m=np.zeros((600,1000),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1,cv2.LINE_AA);T=np.zeros_like(E);T[y0:y0+im.shape[0],x0:x0+im.shape[1]]=im*g;E[m>0]=T[m>0]
yuz([(0,0),(1000,0),(700,300),(300,300)],y[::-1],0,0,1.12);yuz([(1000,600),(0,600),(300,300),(700,300)],y,0,300,.86);yuz([(0,0),(0,600),(300,300)],yan,0,0,1.0);yuz([(1000,0),(1000,600),(700,300)],yan[:,::-1],700,0,.68)
L=np.zeros_like(E)
for p,qq in(((0,0),(300,300)),((0,600),(300,300)),((1000,0),(700,300)),((1000,600),(700,300)),((300,300),(700,300))):cv2.line(L,p,qq,(1,1,1),11,cv2.LINE_AA)
L=cv2.GaussianBlur(L,(0,0),1.5);nz=.85+.3*rs.rand(600,1000,1);E=E*(1-L*.75)+L*.75*np.array([112,150,214])*nz
cv2.rectangle(E,(430,150),(520,232),(40,62,110),-1);cv2.rectangle(E,(414,136),(494,212),(150,160,170),-1);cv2.rectangle(E,(430,152),(478,196),(38,40,44),-1);E=cv2.GaussianBlur(E,(0,0),.7)
W('ev',np.clip(E,0,255).astype(np.uint8))
T=np.zeros((1230,2050,3),np.uint8)
for i,n in enumerate('cim-0 cim-1 cim-2 cim-3 cic-0 cic-1 cic-2 cic-3 tas cakil ahsap su'.split()):T[i//5*410:i//5*410+400,i%5*410:i%5*410+400]=cv2.imread('c/pey/%s.png'%n)[:400,:400]
for i,n in enumerate('agac-0 agac-1 agac-2 agac-3 agac-p'.split()):
    q=cv2.imread('c/pey/%s.png'%n,-1).astype(np.float32);q=cv2.resize(q,(195,195));A=q[...,3:]/255;x=820+i*205;T[830:1025,x:x+195]=(q[...,:3]*A+np.array([90,140,120])*(1-A))
T[1030:1230,820:1153]=cv2.resize(cv2.imread('c/pey/ev.png'),(333,200))
cv2.imwrite('c/p.png',T)
