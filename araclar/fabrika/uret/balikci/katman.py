# son boy katmanlar: python3 katman.py [m]  → g/iskele.png (camlar saydam) g/salon.png g/tezgah.png
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
def cam(k,c,X,Y,o=62,b=.55):
    a=Image.open(k).convert('RGB');W,H=a.size;s=W/896 if W>H else W/576;m=Image.new('L',(W*2,H*2),255);d=ImageDraw.Draw(m)
    for x0,x1 in X:
        for y0,y1 in Y:d.rectangle((x0*s*2,y0*s*2,x1*s*2,y1*s*2),fill=0)
    m=m.resize((W,H),Image.BOX).filter(ImageFilter.GaussianBlur(.8));t=Image.new('RGB',a.size,(226,235,236));g=Image.composite(a,Image.blend(a,t,b),m).convert('RGBA');g.putalpha(m.point(lambda v:round(o+v*(255-o)/255)));g.save(c)
if __name__=='__main__':
    cam('b/iskelek.png','g/iskele.png',((411.5,447.3),(469.3,505.3)),((177.7,231),(234,266.3),(270.3,300.3)))
    for f in('salon','tezgah'):Image.open(f'b/{f}k.png').convert('RGB').save(f'g/{f}.png')
