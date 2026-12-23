"""İkinci burger fotoğrafından ek malzemeler: soğan, turşu, eriyen peynir, kıvırcık."""
import sys,os,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import zk
from PIL import Image
im=Image.open('/tmp/ey/brg/c0.png').convert('RGB').resize((1875,1328),Image.LANCZOS);p=lambda L:[(x/1500,y/1062) for x,y in L]
N={'tur':([[(300,700),(240,750)],[(470,740)],[(760,715)],[(970,705)],[(430,775)]],[(850,765),(600,620),(700,800),(380,720)]),
 'sog':([[(850,765),(700,760)],[(480,840),(560,825)],[(260,805),(330,800)],[(100,810),(200,860)],[(1140,750)]],[(760,715),(300,740),(800,850),(300,900),(797,787)]),
 'ped':([[(600,490),(900,540),(1080,620)],[(700,480),(980,480)],[(300,520),(450,500)],[(1100,560),(880,620)]],[(600,620),(700,400),(1200,590),(300,600),(800,720)]),
 'mar':([[(640,850),(720,900)],[(860,860),(1000,870)],[(1240,870),(1250,790)],[(1400,880)],[(500,930)],[(1040,830),(1130,890)]],[(480,890),(1130,810),(800,800),(320,940),(950,800)])}
R={}
for a,(G,y) in N.items():
    t=None
    for x in G:
        m=(np.asarray(zk.maske(im,p(x),p(y)))>127).astype('u1');print(a,x[0],m.mean().round(3),flush=True)
        if m.mean()<.16:t=m if t is None else np.maximum(t,m)
    R[a]=t
np.savez_compressed('/tmp/ey/brg/mask2.npz',**R)
A=np.asarray(im,'f4');C={'tur':(0,255,255),'sog':(255,0,255),'ped':(0,0,255),'mar':(0,255,0)}
for a,m in R.items():A=np.where(m[...,None]>0,A*.45+np.array(C[a])*.55,A)
Image.fromarray(A.astype('u1')).resize((1125,797)).save('/tmp/ey/brg/m2.jpg')
