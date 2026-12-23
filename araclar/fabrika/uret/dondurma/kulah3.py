import sys;sys.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/fabrika')
import zk,cv2,numpy as np
from PIL import Image
G='/tmp/ey/don/';k=Image.open(G+'kulah-b.png').convert('RGB');w,h=k.size;bi=np.load(G+'bi.npy');a=np.asarray(k).astype(np.float32);U=667.;X=lambda x:x/U*w;Y=lambda y:y/488.*h
el=np.asarray(zk.maske(k,[(.62,.8),(.55,.65),(.75,.85),(.42,.83)],[(.27,.7),(.85,.3),(.32,.45),(.95,.85)],yum=2)).astype(np.float32)/255
pa=np.asarray(zk.maske(k,[(.175,.62),(.17,.83),(.21,.94)],[(.27,.7),(.08,.7),(.1,.95)],yum=2)).astype(np.float32)/255
np.save(G+'el.npy',el);np.save(G+'pa.npy',pa)
o=np.hstack([(np.dstack([m]*3)*255).astype(np.uint8) for m in(el,pa)]);Image.fromarray(o).resize((1800,round(1800*h/(2*w)))).save('/tmp/ey/fab/g/s8.jpg')
