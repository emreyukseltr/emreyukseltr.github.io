import sys;sys.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/fabrika')
import foto
from PIL import Image
# (ad, foto, kutu oran x0,y0,x1,y1)
for ad,i,k in [('fistik','cc206f0d',(.53,.08,.84,.62)),('cikolata','e070afe9',(.36,.2,.65,.98)),('frambuaz','4aa123e7',(.16,.14,.75,.7)),('vanilya','17f52023',(.34,.19,.66,.5)),('karadut','535b2d16',(.36,.27,.72,.56)),('kaymak','7eba4ba0',(.36,.17,.64,.8))]:
    im=foto.ac(i).convert('RGB');W,H=im.size;c=im.crop((int(k[0]*W),int(k[1]*H),int(k[2]*W),int(k[3]*H)));c.save(f'/tmp/ey/don/{ad}.png');print(ad,c.size)
