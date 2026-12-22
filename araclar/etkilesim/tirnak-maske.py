"""Tırnak maskesi: R=örtü, G=tırnak boyunca konum (0 dip, 1 uç), B=parlaklık. -> media/tirnak/maske.webp (hero.webp'nin y 560-1160 bölümü)"""
import cv2,numpy as np
from PIL import Image
a=cv2.imread('media/tirnak/hero.webp');H,W=a.shape[:2]
N=[ # çokgen, dip, uç
 ([(-30,612),(18,617),(45,632),(66,662),(79,700),(80,740),(71,788),(52,838),(34,867),(12,864),(-30,850)],(12,617),(28,870)),
 ([(212,697),(232,685),(256,682),(284,694),(303,722),(311,758),(313,800),(309,850),(301,895),(288,919),(270,917),(240,896),(212,874),(199,845),(196,800),(199,750),(204,718)],(255,683),(288,920)),
 ([(481,597),(505,587),(528,591),(550,612),(568,650),(578,696),(582,742),(579,772),(562,757),(538,748),(508,742),(492,718),(480,686),(471,652),(469,618)],(503,588),(580,772)),
]
import sys,json
E=json.load(open('araclar/etkilesim/tirnak-ek.json')) if len(sys.argv)<2 else []
N+= [([tuple(q) for q in e[0]],e[1],e[2]) for e in E]
M=np.zeros((H,W),np.float32);T=np.zeros((H,W),np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
for P,d,u in N:
    p=np.array(P,np.float32);n=len(p);c=[]
    for i in range(n):
        p0,p1,p2,p3=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        for t in np.linspace(0,1,12,endpoint=False): c.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    m=np.zeros((H*2,W*2),np.uint8);cv2.fillPoly(m,[np.round(np.array(c)*2).astype(np.int32)],255,cv2.LINE_AA)
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255;m=cv2.GaussianBlur(m,(0,0),1.3)
    v=np.array(u,np.float32)-np.array(d,np.float32);t=((xx-d[0])*v[0]+(yy-d[1])*v[1])/(v@v)
    k=m>M;T[k]=np.clip(t,0,1)[k];M=np.maximum(M,m)
L=cv2.GaussianBlur(a,(0,0),1.2).astype(np.float32)@np.array([.114,.587,.299],np.float32)
o=np.dstack([M*255,T*255*(M>.004),L*(M>.004)]).clip(0,255).astype(np.uint8)[560:1160]
Image.fromarray(o).save('media/tirnak/maske.webp',lossless=True,method=6)
b=a.astype(np.float32);b=b*(1-M[...,None]*.6)+np.array([60,20,160])*M[...,None]*.6
cv2.imwrite('/tmp/claude-0/s/317149020415/scratchpad/a/tm.png',b[560:1200].astype(np.uint8))
