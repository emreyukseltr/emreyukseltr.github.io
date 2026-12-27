# karis.py ad kaynak : büyütülmüşü asılla karıştırır, hafif gren
import sys,numpy as np
from PIL import Image
for a,k in zip(sys.argv[1::2],sys.argv[2::2]):
    b=np.asarray(Image.open(f'b/{a}.png').convert('RGB'),'f4');c=np.asarray(Image.open(k).convert('RGB').resize((b.shape[1],b.shape[0]),Image.LANCZOS),'f4')
    g=np.random.default_rng(1).normal(size=b.shape[:2]+(1,)).astype('f4')*1.6
    Image.fromarray(np.clip(b*.72+c*.28+g,0,255).astype('u1')).save(f'b/{a}k.png');print(a,b.shape)
