"""mobilya: boş oda fotoğrafı; duvardaki tablo çevresindeki duvar renginden doldurularak silinir"""
import sys,os,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import foto
from PIL import Image
im=foto.ac('6f358693');W=2000;im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS);a=np.asarray(im,'f4');H=a.shape[0]
x0,x1,y0,y1=[round(v*W/1000) for v in(548,822,108,304)]
def kiy(f):return f.mean(0)
# dört kenardan içeri doğru ağırlıklı harman (Coons yaması)
u=np.linspace(0,1,x1-x0,dtype='f4')[None,:,None];v=np.linspace(0,1,y1-y0,dtype='f4')[:,None,None];b=cv2.GaussianBlur(a,(0,0),5)
S,Sg,U,A=b[y0:y1,x0][:,None],b[y0:y1,x1][:,None],b[y0,x0:x1][None],b[y1,x0:x1][None];c=[b[y0,x0],b[y0,x1],b[y1,x0],b[y1,x1]]
P=S*(1-u)+Sg*u+U*(1-v)+A*v-(c[0]*(1-u)*(1-v)+c[1]*u*(1-v)+c[2]*(1-u)*v+c[3]*u*v)
P+=np.random.default_rng(3).normal(0,1.6,P.shape[:2]+(1,));a[y0:y1,x0:x1]=P
o=Image.fromarray(a.clip(0,255).astype('u1')).crop((round(.17*W),0,W,H));o=o.resize((1500,round(o.height*1500/o.width)),Image.LANCZOS)
o.save(foto.R+'media/mobilya/bos-oda.webp',quality=76,method=6);m=o.crop((round(1500*.2),round(o.height*.1),1500,o.height));m.resize((900,round(m.height*900/m.width)),Image.LANCZOS).save(foto.R+'media/mobilya/bos-oda-m.webp',quality=72,method=6);print(o.size,m.size)
o.save('/tmp/ey/fab/duvar.jpg')
