# kesimler: zeminden ayır, büyüt ; python3 kk.py k-antrikot …
import sys,subprocess,os,numpy as np
sys.path.insert(0,'/tmp/ey/zk')
import zk
from PIL import Image
M='/home/user/emreyukseltr.github.io/media/steakhouse/'
for a in sys.argv[1:]:
    f=f'ham/{a}.png';subprocess.run(['/tmp/ey/mm/root/envs/t/bin/python','/tmp/ey/mm/buyut.py',f,f'b/{a}.png'],check=True);subprocess.run(['python3','karis.py',a,f],check=True)
    im=Image.open(f'b/{a}k.png').convert('RGB');r=zk.kes(im,1);r=r if r.mode=='RGBA' else r.convert('RGBA');bb=r.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox();r=r.crop(bb);s=900/max(r.size);r=r.resize((round(r.width*s),round(r.height*s)),Image.LANCZOS) if s<1 else r
    r.save(M+a+'.webp',quality=82,method=6);print(a,r.size,os.path.getsize(M+a+'.webp')//1024)
