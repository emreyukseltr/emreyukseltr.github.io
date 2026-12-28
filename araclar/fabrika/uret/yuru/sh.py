import sys
from PIL import Image,ImageDraw
o,k,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=[Image.open(f).convert('RGB') for f in sys.argv[4:]];F=[f.resize((W,round(W*f.height/f.width)),3) for f in F];h=max(f.height for f in F);S=Image.new('RGB',(W*k,h*((len(F)+k-1)//k)))
for i,f in enumerate(F):S.paste(f,(i%k*W,i//k*h));ImageDraw.Draw(S).text((i%k*W+4,i//k*h+2),sys.argv[4+i].split('/')[-1],fill='#fff')
S.save(o,quality=86)
