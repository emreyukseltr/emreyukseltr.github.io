import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
M='/home/user/emreyukseltr.github.io/media/balikci/'
def bas(r,o):
    r=r.crop(r.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox());s=900/max(r.size);r=r.resize((round(r.width*s),round(r.height*s)),Image.LANCZOS);r.save(M+o,quality=82,method=6);print(o,r.size,os.path.getsize(M+o)//1024)
r=Image.open(M+'b-barbun.webp').convert('RGBA');A=np.array(r);n,l,st,_=cv2.connectedComponentsWithStats((A[...,3]>30).astype('uint8'))
p=[]
for i in sorted(np.argsort(-st[1:,4])[:3]+1,key=lambda i:st[i,1]):
    B=A.copy();B[...,3][l!=i]=0;ys,xs=np.where(l==i);pts=np.stack([xs,ys],1).astype('float32');m,e=cv2.PCACompute(pts,None)[:2];ac=np.degrees(np.arctan2(e[0,1],e[0,0]));ac=(ac+90)%180-90
    q=Image.fromarray(B).rotate(ac-3,Image.BICUBIC,expand=True);q=q.crop(q.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox());s=820/q.width;p.append(q.resize((820,round(q.height*s)),Image.LANCZOS));print(ac,q.size)
S=Image.new('RGBA',(960,900));y=10
for i,q in enumerate(p):
    g=Image.new('RGBA',S.size);g.paste((40,10,8,120),(20+[40,0,60][i],y+10),q);g=g.filter(ImageFilter.GaussianBlur(9))
    if i: S=Image.alpha_composite(S,Image.composite(g,Image.new('RGBA',S.size),S.getchannel('A')))   # gölge yalnız alttaki balığa düşer
    k=Image.new('RGBA',S.size);k.paste(q,(20+[40,0,60][i],y));S=Image.alpha_composite(S,k);y+=round(q.height*.8)
bas(S,'b-barbun.webp')
r=Image.open(M+'b-mercan.webp').convert('RGBA');r.save('/tmp/ey/yr/mercan0.png');z=Image.new('RGB',r.size,(198,214,220));z.paste(r,(0,0),r);z.crop((400,120,900,257)).resize((1500,411)).save('/tmp/ey/yr/t4.png')
