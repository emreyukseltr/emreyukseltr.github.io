# gen2.py ad ana_foto ana_derinlik yakin uzak geniş_çizim : ortasına aslını yumuşakça geri koyar, derinliği ana sahneye oturtur → g/<ad>.png, g/<ad>z.png ve yakin/uzak/genis değerleri
import sys,subprocess,numpy as np
from PIL import Image,ImageFilter
ad,ana,az,y,u,gc=sys.argv[1:7];y,u=float(y),float(u)
A=Image.open(ana).convert('RGB');G=Image.open(gc).convert('RGB');K=2;W=768*K;w=512*K;h=round(512*A.height/A.width)*K;x=(W-w)//2;t=(W-h)//2
G=G.resize((W,W),Image.LANCZOS);q=A.resize((w,h),Image.LANCZOS);n=28*K;m=np.minimum(np.minimum.outer(np.arange(h),np.full(w,1e9)),np.minimum(np.arange(h)[::-1][:,None],np.minimum(np.arange(w),np.arange(w)[::-1])[None]));m=np.clip(m/n,0,1);m=m*m*(3-2*m)
G.paste(q,(x,t),Image.fromarray((m*255).astype('u1')));G.save(f'g/{ad}.png')
G.resize((768,768),Image.LANCZOS).save(f'g/{ad}_k.png');subprocess.run(['python3','/tmp/ey/yr/dr.py',f'g/{ad}_k.png',f'g/{ad}z.png'],check=True)
d=np.asarray(Image.open(f'g/{ad}z.png').convert('L'),'f4')/255;e=np.asarray(Image.open(az).convert('L').resize((512,h//K),Image.BOX),'f4')/255
c=d[t//K:t//K+h//K,128:640][20:-20,20:-20];e=e[20:-20,20:-20];iz=1/u+(1/y-1/u)*e;k=np.isfinite(iz)&(e>.02)
for _ in range(4):
    B,a=np.polyfit(c[k],iz[k],1);r=np.abs(a+B*c-iz);k=(e>.02)&(r<np.quantile(r[k],.9)+1e-6)
z=lambda v:1/max(v,.02);print(ad,'yakin',round(z(a+B),3),'uzak',round(z(a),3),'genis',round(768/(h/K),4),'oran',round(A.width/A.height,4),'artık',round(float(r[k].mean()),4))
