# python3 bak.py <cikti.png> <renk> <dosya…> : saydam görselleri düz renk üstünde yan yana dizer
import sys
from PIL import Image
c,r,*F=sys.argv[1:];r=tuple(int(r[i:i+2],16) for i in (1,3,5));I=[Image.open(f).convert('RGBA') for f in F];k=int((len(I)*1.0)**.5+.999) if len(I)>5 else len(I)
w=max(i.width for i in I);h=max(i.height for i in I);k=min(k if len(I)<=5 else 6,len(I));s=(len(I)+k-1)//k;O=Image.new('RGB',(w*k,h*s),r)
for n,i in enumerate(I):O.paste(i,((n%k)*w,(n//k)*h),i)
O.save(c);print(O.size)
