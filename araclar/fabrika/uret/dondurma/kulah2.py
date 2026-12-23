"""Külah + el: arka plan silinir, eski toplar çıkarılır, şekerli kenarın altta kalan kısmı kendi dokusuyla tamamlanır."""
import sys;sys.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/fabrika')
import foto,zk,cv2,numpy as np
from PIL import Image
G='/tmp/ey/don/';s=.52;f=s/.42
im=foto.ac('cc206f0d').convert('RGB');im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);W,H=im.size
c=(.605*W,.58*H);r=im.rotate(13,resample=Image.BICUBIC,center=c,fillcolor=(150,110,95));x0,y0=int(.45*W),int(.28*H);k=r.crop((x0,y0,x0+int(1130*f),y0+int(828*f)));w,h=k.size
al=np.asarray(zk.maske(k,[(.33*1035/1130,.6*988/828),(.6*1035/1130,.72*988/828),(.24*1035/1130,.5*988/828),(.28,.45)],[(.8,.3),(.05,.5),(.7,.2),(.4,.05),(.35,.25)],yum=2)).astype(np.float32)/255
print(w,h);np.save(G+'al.npy',al);k.save(G+'kulah-b.png')
q=zk.S('kes/model.onnx').run(None,{'input_image':zk.X(k,1024,1024)})[0][0,0];q=1/(1+np.exp(-q)) if q.min()<-.01 or q.max()>1.01 else q
bi=cv2.resize(q.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);np.save(G+'bi.npy',bi)
o=np.hstack([np.asarray(k),(np.dstack([al]*3)*255).astype(np.uint8),(np.dstack([bi]*3)*255).clip(0,255).astype(np.uint8)]);Image.fromarray(o).resize((2000,round(2000*h/(3*w)))).save('/tmp/ey/fab/g/s8.jpg')
