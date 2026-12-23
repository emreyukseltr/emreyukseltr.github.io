"""Tek burger fotoğrafını katmanlarına ayırır (SAM 2.1 noktalarıyla): üst ekmek, yeşillik, domates, yumurta, köfte, alt ekmek."""
import sys,os,json,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import zk
from PIL import Image
im=Image.open('/tmp/ey/brg/b0.png').convert('RGB').resize((1850,1700),Image.LANCZOS);p=lambda L:[(x/1480,y/1360) for x,y in L]
N={'ust':([(780,400),(400,480),(1180,540),(700,250)],[(680,570),(890,600),(690,100),(600,60),(1200,680)]),
 'yes':([(890,600),(490,630),(640,567),(1130,675),(1320,680),(150,560),(300,600),(950,640)],[(760,440),(800,720),(330,740),(1240,560),(60,900)]),
 'dom':([(800,710),(1000,735),(270,640),(1265,700),(710,680)],[(890,600),(490,630),(900,800),(330,730),(1130,675)]),
 'yum':([(330,740),(900,810),(1200,800),(600,770),(760,860)],[(800,700),(700,940),(890,600),(1100,740)]),
 'kof':([(500,900),(800,950),(1150,920),(260,940),(1290,860)],[(900,860),(520,1030),(880,1020),(700,1100)]),
 'alt':([(700,1120),(520,1040),(880,1030),(1150,1080),(260,1090),(400,1190)],[(500,900),(800,960),(600,1300),(1350,1200)])}
R={}
for a,(x,y) in N.items():
    m=np.asarray(zk.maske(im,p(x),p(y)),'f4')/255;b=(m>.5).astype('u1');b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((7,7),'u1'));n,l,s,_=cv2.connectedComponentsWithStats(b)
    k=[i for i in range(1,n) if s[i,4]>(500 if a=='yes' else 2500)];R[a]=np.isin(l,k).astype('u1');print(a,len(k),R[a].mean().round(3),flush=True)
np.savez_compressed('/tmp/ey/brg/mask.npz',**R)
A=np.asarray(im,'f4');C={'ust':(255,0,0),'yes':(0,255,0),'dom':(255,0,255),'yum':(255,255,0),'kof':(0,0,255),'alt':(0,255,255)}
for a,m in R.items():A=np.where(m[...,None]>0,A*.45+np.array(C[a])*.55,A)
Image.fromarray(A.astype('u1')).resize((1110,1020)).save('/tmp/ey/brg/m.jpg')
