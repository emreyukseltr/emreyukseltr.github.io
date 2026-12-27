# dolap resimleri: kırp, büyüt, kaydet ; python3 dk.py d1 dolap3 d21 dolap21 …
import sys,subprocess,os
from PIL import Image
M='/home/user/emreyukseltr.github.io/media/steakhouse/'
for a,k in zip(sys.argv[1::2],sys.argv[2::2]):
    im=Image.open(f'ham/{k}.png').convert('RGB');W,H=im.size;im.crop((72,34,832,468)).save(f'k/{a}.png')
    subprocess.run(['/tmp/ey/mm/root/envs/t/bin/python','/tmp/ey/mm/buyut.py',f'k/{a}.png',f'b/{a}.png'],check=True);subprocess.run(['python3','karis.py',a,f'k/{a}.png'],check=True)
    Image.open(f'b/{a}k.png').resize((1500,857),Image.LANCZOS).save(M+a+'.webp',quality=80,method=6);print(a,os.path.getsize(M+a+'.webp')//1024)
