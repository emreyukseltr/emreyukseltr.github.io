# son.py ad kaynak.png [duz=a,b,c] : son boy + derinlik → media/steakhouse
import sys,subprocess,numpy as np,os
sys.path.insert(0,'/tmp/ey/zk')
import zk,cv2
from PIL import Image
M='/home/user/emreyukseltr.github.io/media/steakhouse/'
ad,k=sys.argv[1:3];duz=[float(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else None
if not os.path.exists(f'b/{ad}.png') or os.path.getmtime(f'b/{ad}.png')<os.path.getmtime(k):
    subprocess.run(['/tmp/ey/mm/root/envs/t/bin/python','/tmp/ey/mm/buyut.py',k,f'b/{ad}.png'],check=True)
subprocess.run(['python3','karis.py',ad,k],check=True)
im=Image.open(f'b/{ad}k.png');w=1680 if im.width>im.height else 1080
im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(M+ad+'.webp',quality=78,method=6)
d=zk.derin(Image.open(k).convert('RGB'));a=np.asarray(d,'f4')
if duz:   # duvar düzlemi: orta değer çevresini tek uzaklığa oturt
    o,g,y=duz;t=np.clip(1-(np.abs(a/255-o)-g)/g,0,1);a=a*(1-t)+255*y*t
s=448/max(a.shape);a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);Image.fromarray(a.clip(0,255).astype('u1')).convert('RGB').save(M+ad+'z.webp',lossless=True,method=6)
print(ad,os.path.getsize(M+ad+'.webp')//1024,'KB',os.path.getsize(M+ad+'z.webp')//1024,'KB')
