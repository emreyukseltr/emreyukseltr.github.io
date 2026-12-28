# otur.py sayfa d|m kaynak_sahne uzaklık yükseklik onarılmış.png ad : derinliği çıkarır, motorun o kameradaki kendi derinliğine oturtur → <ad>z.png + yakin/uzak
import sys,json,subprocess,os,numpy as np,cv2
from PIL import Image
sf,k,kay,cz,cy,im,ad=sys.argv[1:8];cz,cy=float(cz),float(cy);R='/home/user/emreyukseltr.github.io/';J=json.load(open(os.environ.get('SAHNE',R+f'araclar/fabrika/s/{sf}.sahne.json')))[k]
s=next(x for x in J['s'] if x['r']==kay);zf=R+f'media/{sf}/'+s['z'];zf=zf if os.path.exists(zf) else s['z']
a=Image.open(im).convert('RGB');W,H=(448,round(448*a.height/a.width)) if a.width>a.height else (round(448*a.width/a.height),448)
d=np.asarray(Image.open(zf).convert('L').resize((W*3,H*3),Image.BICUBIC),'f4')/255;A=1/s['uzak'];B=1/s['yakin']-A;z=1/(A+B*d)
F=.46630766;ia=a.width/a.height;g=s.get('genis',1);u=(np.arange(W*3)+.5)/(W*3);v=(np.arange(H*3)+.5)/(H*3);X=(2*u-1)[None]*F*ia*z*g;Y=(1-2*v)[:,None]*F*z*g-(cy-s.get('oy',0));Z=z-(cz-s['of'])*s.get('ol',1)
with np.errstate(all='ignore'):px=((X/(Z*F*ia)+1)/2*W);py=((1-Y/(Z*F))/2*H)
ok=(Z>.12)&(px>=0)&(px<W)&(py>=0)&(py<H);E=np.full((H,W),1e9,'f4');np.minimum.at(E,(py[ok].astype(int),px[ok].astype(int)),Z[ok]);iz=1/E;k_=E<1e8
subprocess.run(['python3','/tmp/ey/yr/dr.py',im,ad+'z0.png'],check=True,stdout=subprocess.DEVNULL)
e=np.asarray(Image.open(ad+'z0.png').convert('L').resize((W,H),Image.BOX),'f4')/255;m=k_.copy()
for _ in range(6):
    b,c=np.polyfit(e[m],iz[m],1);r=np.abs(c+b*e-iz);m=k_&(r<np.quantile(r[k_],.8)+1e-6)
# düz oturtma yetmezse tek yönlü eğriyle: her derinlik basamağının motordaki ortancası
q=np.quantile(e[k_],np.linspace(0,1,25));M=[];O=[]
for p,r_ in zip(q[:-1],q[1:]):
    w=k_&(e>=p)&(e<=r_)
    if w.sum()>40:M.append(np.median(e[w]));O.append(np.median(iz[w]))
M=np.array(M);O=np.maximum.accumulate(O);O=np.convolve(np.pad(O,1,'edge'),[.25,.5,.25],'valid');M,i=np.unique(M,return_index=True);O=O[i]
E1=np.asarray(Image.open(ad+'z0.png').convert('L'),'f4')/255;E1=cv2.resize(E1,(W,H),interpolation=cv2.INTER_AREA)
f=lambda x:np.where(x<M[0],np.maximum(O[0]-b*(M[0]-x),O[0]*.7),np.where(x>M[-1],O[-1]+b*(x-M[-1]),np.interp(x,M,O)));N=f(E1);df=np.where(k_,iz-N,0).astype('f4');q9=np.quantile(np.abs(df),.97);df=cv2.medianBlur(((df.clip(-q9,q9)/q9*127)+128).round().astype('u1'),45).astype('f4');df=cv2.GaussianBlur((df-128)/127*q9,(0,0),14);N=(N+df).astype('f4');lo,hi=float(N.min()),float(N.max());n=np.clip((N-lo)/(hi-lo),0,1)
g_=lambda A_:round(float(1/np.median(A_[H//5:H//3,W//2-20:W//2+20])),3)
print(ad,'"yakin":',round(1/hi,3),'"uzak":',round(1/lo,3),'orta: motor',g_(iz),'yeni',g_(N),'fark',round(float(np.median(np.abs(N-iz)[k_])),4));Image.fromarray((n*255).round().astype('u1')).save(ad+'z.png')
