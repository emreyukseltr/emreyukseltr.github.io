import sys;sys.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/fabrika')
import foto,zk
from PIL import Image
im=foto.ac('cc206f0d').convert('RGB');s=.42;im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);W,H=im.size
c=(.605*W,.58*H);r=im.rotate(13,resample=Image.BICUBIC,center=c);k=r.crop((int(.45*W),int(.28*H),int(.95*W),int(1.0*H)));k.save('/tmp/ey/don/kulah.png');print(k.size)
w,h=k.size;m=zk.maske(k,[(.3,.5),(.28,.65)],[(.6,.8),(.8,.3)],yum=2);m.save('/tmp/ey/don/m-kul.png')
o=Image.new('RGB',(w*2,h));o.paste(k,(0,0));o.paste(m.convert('RGB'),(w,0));o.save('/tmp/ey/fab/g/s8.jpg');
