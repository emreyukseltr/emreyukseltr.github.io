import sys,os,glob
from PIL import Image
K=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../media/meslek'));os.makedirs(K,exist_ok=True);t=0
for f in sorted(glob.glob(sys.argv[1]+'/*.png')):
    im=Image.open(f).convert('RGB');d=f.endswith('-d.png');im=im.resize((1100,688) if d else (520,1040),Image.LANCZOS)
    o=K+'/'+os.path.basename(f)[:-3]+'webp';im.save(o,'WEBP',quality=74,method=6);t+=os.path.getsize(o)
print(len(glob.glob(K+'/*.webp')),'resim',t//1024,'KB')
