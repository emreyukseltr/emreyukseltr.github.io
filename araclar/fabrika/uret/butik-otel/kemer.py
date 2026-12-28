# avludaki kemerin içine odayı yerleştirir
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys
a=Image.open('ham/avlu1.png').convert('RGB');o=Image.open(sys.argv[1]).convert('RGB');k=4
P=[(212,1062),(212,585),(222,500),(255,425),(310,345),(370,275),(430,225),(482,197),(535,222),(590,268),(650,335),(705,420),(738,500),(750,585),(750,1062)]
P=[(330*k+x,80*k+y) for x,y in P];W,H=a.size
m=Image.new('L',(W*k,H*k));ImageDraw.Draw(m).polygon(P,fill=255);m=m.resize((W,H),Image.BOX).filter(ImageFilter.GaussianBlur(.6))
s=.435;q=o.resize((round(896*s),round(512*s)),Image.LANCZOS);L=Image.new('RGB',a.size);L.paste(q,(round(451-453*s),round(346-512*s)));L=Image.fromarray((np.asarray(L)*np.array([1,.96,.9])).clip(0,255).astype('u1'))
# kapı pervazının iç gölgesi
g=np.asarray(m.filter(ImageFilter.GaussianBlur(5)),'f4')/255;L=Image.fromarray((np.asarray(L)*(.45+.55*np.clip(g*1.05,0,1))[...,None]).astype('u1'))
r=Image.composite(L,a,m);r.save('ham/avlub.png');r.crop((330,80,570,380)).resize((720,900),3).save('p/kemer.png')
