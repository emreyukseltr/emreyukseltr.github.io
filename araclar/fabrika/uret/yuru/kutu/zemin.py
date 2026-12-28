# salong'un orta döşemesini salon fotoğrafındaki tahtaların kaçış çizgileri boyunca sürdürür
import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *
os.chdir('/tmp/ey/yr/v')
N=1800;G=cv2.resize(oku('cik/_sg2.png'),(N,N),interpolation=cv2.INTER_AREA);S=oku('sal.webp');h,w=S.shape[:2];vx,vy=.499,.471
Y,X=np.mgrid[:N,:N].astype('f4');x=.5+((X+.5)/N-.5)*2.6212/1.75;y=.5+((Y+.5)/N-.5)*2.6212
t=(y-vy)/(1-vy);r=(x-vx)/np.maximum(t,1e-3)          # ışın: y=1'deki x uzaklığı
a,b=.74,.985                                         # kullanılacak döşeme aralığı
q=np.mod((t-b)/(b-a),2);tt=np.where(q<1,b-q*(b-a),a+(q-1)*(b-a));tt=np.where(t<b,t,tt)
sx=((vx+r*tt)*w-.5).astype('f4');sy=((vy+tt*(1-vy))*h-.5).astype('f4');P=cv2.remap(S,sx,sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
lo=cv2.GaussianBlur(P,(0,0),60);nx=(vx*w,vy*h)
m=np.clip((t-.93)/.03,0,1)*np.clip((.165-np.abs(r))/.02,0,1);m=cv2.GaussianBlur(m.astype('f4'),(0,0),2)[...,None]
# uzaklaştıkça ışığı salong'unkiyle eşitle
g=(cv2.GaussianBlur(G,(0,0),60)+4)/(lo+4);k=np.clip((t-1.0)/.8,0,1)[...,None];P=P*(1-k+k*g)
o=G*(1-m)+P*m;Image.fromarray(o.clip(0,255).astype('u1')).save('cik/salong.png');Image.fromarray(o.clip(0,255).astype('u1')).save('/home/user/emreyukseltr.github.io/media/balikci/salong.webp',quality=74,method=6)
