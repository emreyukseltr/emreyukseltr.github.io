# slayt.py saat… : odanın saat resimlerini (gerekirse ovalı) büyütür → media/butik-otel/sSS.webp (kapı pervazları kırpılmış) ve sSS-m.webp
import sys,subprocess,os
from PIL import Image
M='/home/user/emreyukseltr.github.io/media/butik-otel/'
for sa in sys.argv[1:]:
    k=f'ham/s{sa}o.png' if os.path.exists(f'ham/s{sa}o.png') else f'ham/s{sa}.png'
    subprocess.run(['bash','/tmp/ey/yr/bb.sh','/tmp/ey/otl','s'+sa,k],check=True,stdout=subprocess.DEVNULL)
    a=Image.open(f'b/s{sa}k.png').convert('RGB');W,H=a.size;d=a.crop((round(.105*W),0,round(.908*W),H));d.save(M+f's{sa}.webp',quality=76,method=6);w=round(H*.7);x=(W-w)//2;m=a.crop((x,0,x+w,H));m.save(M+f's{sa}-m.webp',quality=74,method=6)
    print(sa,d.size,os.path.getsize(M+f's{sa}.webp')//1024,m.size,os.path.getsize(M+f's{sa}-m.webp')//1024,'KB',flush=True)
