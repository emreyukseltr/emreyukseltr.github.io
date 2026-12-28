from PIL import Image,ImageDraw,ImageFilter
import numpy as np
a=Image.open('ham/salon2.png').convert('RGB');t=Image.open('ham/tezgah2.png').convert('RGB');K=896/760
A=np.asarray(a).copy();m=Image.new('L',a.size);ImageDraw.Draw(m).polygon([(350,287),(354,268),(380,254),(560,254),(570,272),(572,287)],fill=255);m=m.filter(ImageFilter.GaussianBlur(1))
B=A.copy();B[250:288,340:580]=A[214:252,340:580];a=Image.composite(Image.fromarray(B),a,m)
P=[(770,385),(868,268),(950,248),(1060,224),(1100,215),(1140,202),(1190,214),(1240,224),(1320,247),(1400,268),(1510,385)];P=[((x-760)*K,y*K) for x,y in P]
k=4;M=Image.new('L',(896*2,1024));ImageDraw.Draw(M).polygon([(x*2,y*2) for x,y in P],fill=255);M=M.resize((896,512),Image.BOX).filter(ImageFilter.GaussianBlur(2))
bx=(8,232,888,452);w,h=(349,248),(565-349,40)
q=t.crop(bx).resize(h,Image.LANCZOS);qm=M.crop(bx).resize(h,Image.LANCZOS)
q=Image.fromarray((np.asarray(q)*np.array([1.0,.965,.92])).clip(0,255).astype('u1'))
a.paste(q,w,qm);a.save('ham/salonb.png');a.crop((300,180,620,410)).resize((1280,920),3).save('p/s.png')
