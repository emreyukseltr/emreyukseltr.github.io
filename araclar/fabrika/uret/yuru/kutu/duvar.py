# ana duvar (sofra karesinin pikselleri ×4, kırpma x 560…1712, y 240…1120)
from tek import *
X0,Y0,GW,GH,Q=560,240,1152,880,4
F2=oku('cik/F2.png');C2=(3.4,.0257,0.)
k=.92/1.42
def f2s(x,y):return 1120+(x-1120)*k,640+(y-640)*k-( C2[1]-CS[1])/(B*1.42)*1280*1.0
# yansıma katmanı: derzsiz, lambasız
R=cv2.morphologyEx(F2.astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(13,13))).astype('f4')
lm=np.zeros((1280,2240),'u1')
L2=oku('l2.png');lu=L2.mean(2);b=(lu>105).astype('u1');b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((19,19),'u1'));n,L,S,_=cv2.connectedComponentsWithStats(b)
ii=[i for i in range(1,n) if S[i,4]>12000 and 300<S[i,1]+S[i,3]<760 and S[i,1]>150];print('lambalar',[S[i].tolist() for i in ii]);la=np.isin(L,ii).astype('u1')
for r in range(la.shape[0]):
    for i in ii:
        q=np.flatnonzero(L[r]==i)
        if len(q):la[r,q[0]:q[-1]+1]=1
la=cv2.morphologyEx(la,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));la=cv2.morphologyEx(la,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)));la=(cv2.GaussianBlur(la.astype('f4'),(0,0),6)>.5).astype('u1')
lm[0:480,560:1760]=cv2.resize(la,(1200,480),interpolation=cv2.INTER_AREA);lm=cv2.dilate(lm,np.ones((25,25),'u1'));lm[:180,560:1760]=1
sm=cv2.resize(R[:640],(1120,320),interpolation=cv2.INTER_AREA).clip(0,255).astype('u1');sm=cv2.inpaint(sm,cv2.resize(lm[:640],(1120,320),interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA);sm=cv2.resize(sm.astype('f4'),(2240,640));mm=lm[:640,:,None]>0;R[:640]=np.where(mm,sm,R[:640])
# teraziden kalan leke: soldaki simetriğinden
yy,xx=np.mgrid[:1280,:2240].astype('f4');q=cv2.GaussianBlur(((xx>1592)&(yy>250)|(xx>1480)&(yy>322)&(yy<362)).astype('f4'),(0,0),7)[...,None];R=R*(1-q)+cv2.remap(R,(2282-xx),yy,cv2.INTER_LINEAR)*q
# aşağısı: temiz satırların sütun ortalaması
c=R[492:528].mean(0);yk=512
for y in range(470,1280):
    t=(y-yk)/420;a=np.clip((y-470)/40,0,1);p=cv2.GaussianBlur(c[None],(0,0),2+max(t,0)*14)[0]*(1-.38*np.clip(t,0,1));R[y]=R[y]*(1-a)+p*a
g=R[...,1];w=np.clip((g-np.maximum(R[...,0],R[...,2])-6)/14,0,1)*np.clip((yy-398)/14,0,1);R[...,2]=R[...,2]*(1-w)+np.maximum(R[...,2],.68*g)*w;R[...,0]=R[...,0]*(1-w)+np.minimum(R[...,0],.42*g)*w;R*=(1-.16*w)[...,None]
R=cv2.GaussianBlur(R,(0,0),2.2);yaz(R,'r1.png')
# fayans
W,H=GW*Q,GH*Q;X,Y=np.meshgrid((np.arange(W,dtype='f4')+.5)/Q+X0,(np.arange(H,dtype='f4')+.5)/Q+Y0);P=(1700-571)/30;tx=(X-571)/P;ty=(Y-259)/P;ix,iy=np.floor(tx).astype(int),np.floor(ty).astype(int);fx,fy=(tx-ix)*P,(ty-iy)*P
n_=64;ra=rng.uniform(-1,1,(n_,n_,3)).astype('f4');r=ra[iy%n_,ix%n_]
sx=X+r[...,0]*2.6+(fx/P-.5)*r[...,2]*3;sy=Y+r[...,1]*2.6
sx=np.clip(sx,571+9,1700-9);sy=np.maximum(sy,259+10);mx=(sx-1120)/k+1120;my=(sy+(C2[1]-CS[1])/(B*1.42)*1280-640)/k+640
D=cv2.remap(R,mx.astype('f4'),my.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);D*=(1+.055*r[...,2])[...,None]
de=np.minimum(np.minimum(fx,P-fx),np.minimum(fy,P-fy));D*=(1+.10*np.exp(-np.minimum(fy,99)/2.2)-.13*np.exp(-(P-fy)/2.6)-.05*np.exp(-(P-fx)/2.4))[...,None]
low=cv2.resize(cv2.GaussianBlur(cv2.resize(D,(GW,GH),interpolation=cv2.INTER_AREA),(0,0),16),(W,H));ll=low.mean(2,keepdims=True)
G=np.array([176,190,182],'f4')*(.46+.0052*ll)*(1-.25)+low*.25*1.6;gw=.86;m=(1-yum((de-gw+.35)/.7))[...,None];sh=(np.exp(-np.maximum(de-gw,0)/.9)*.28)[...,None];D=D*(1-sh);D=D*(1-m)+G*m*(1+.05*cv2.GaussianBlur(rng.normal(size=(H,W)).astype('f4'),(0,0),3)[...,None]*3)
D+=cv2.GaussianBlur(rng.normal(size=(H,W)).astype('f4'),(0,0),1.6)[...,None]*3.2
# lambalar
mx=((X-1120)/k+1120-560)*2-.5;my=((Y+(C2[1]-CS[1])/(B*1.42)*1280-640)/k+640)*2-.5
lc=cv2.dilate(L2,np.ones((3,3)))*0+L2;er=cv2.erode(la,np.ones((5,5),'u1'));lc=np.where(er[...,None]>0,L2,cv2.inpaint(L2.astype('u1'),((cv2.dilate(la,np.ones((9,9),'u1'))-er)>0).astype('u1'),5,cv2.INPAINT_TELEA).astype('f4'))
LA=cv2.GaussianBlur(cv2.erode(la,np.ones((3,3),'u1')).astype('f4'),(0,0),1.6);a_=cv2.remap(LA,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)[...,None];c_=cv2.remap(lc,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*np.array([1.09,1.02,1.03],'f4')
so=oku('cik/F1t.png');tel=[]
for i in ii:
    ys=S[i,1];q=S[i,0]+np.flatnonzero(la[ys+30,S[i,0]:S[i,0]+S[i,2]]);xc=(q[0]+q[-1])/2;x_,y_=f2s(560+xc/2,(ys+4)/2);s=cv2.GaussianBlur(so[232:250].mean((0,2))[None],(0,0),1)[0];j=int(x_)-14+np.argmin(s[int(x_)-14:int(x_)+15]);tel.append((x_,y_,j));print('kordon',round(x_,1),round(y_,1),j)
    xt=x_+(j+.5-x_)*np.clip((y_-Y)/(y_-259),0,1);dd=np.abs(X-xt);kr=(1-yum((dd-1.5)/.8))*(Y<y_+1.5);D=D*(1-kr[...,None])+np.array([34,32,30],'f4')*(1+.8*np.exp(-((X-xt+.6)/.5)**2))[...,None]*kr[...,None]
D=D*(1-a_)+c_*a_;yaz(D,'d4.png')
