# python3 bakw.py <cikti> <renk> <px/cm oranı> <webp…> : webp'leri düz renkte yan yana
import sys
from PIL import Image
c,r,*F=sys.argv[1:];r=tuple(int(r[i:i+2],16) for i in (1,3,5));I=[Image.open(f).convert('RGBA') for f in F];w=sum(i.width for i in I)+20*len(I);h=max(i.height for i in I);O=Image.new('RGB',(w,h),r);x=0
for i in I:O.paste(i,(x,h-i.height),i);x+=i.width+20
O.save(c);print(O.size)
