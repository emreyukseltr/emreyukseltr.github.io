"""Dondurma: kesilmiş topları ve külahı siteye yazar."""
import cv2,numpy as np
from PIL import Image
G='/tmp/ey/don/';M='/home/user/emreyukseltr.github.io/media/dondurma/';import os;os.makedirs(M,exist_ok=True)
D={'fistik':24,'cikolata':-4,'frambuaz':2,'vanilya':0,'karadut':-6,'kaymak':3};top=0
for ad,don in D.items():
    im=Image.open(G+'t-'+ad+'.png').convert('RGBA');a=np.asarray(im).astype(np.float32)
    if ad=='kaymak':  # külahtan bulaşan kahverengi köşe
        lab=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_RGB2LAB).astype(int);h,w=lab.shape[:2];k=((lab[...,2]>133)&(np.mgrid[0:h,0:w][1]<w*.28)&(np.mgrid[0:h,0:w][0]>h*.45)).astype(np.uint8);k=cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15))),None,iterations=5);a[...,3]*=1-cv2.GaussianBlur(k.astype(np.float32),(0,0),2.5)
        a[...,3]=np.where(a[...,3]<8,0,a[...,3]);n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8));a[...,3]*=cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),None,iterations=4)
    ku=max(3,int(a.shape[1]*{'fistik':.012,'kaymak':.006}.get(ad,.002)));e=(a[...,3]>128).astype(np.uint8);R=max(9,int(a.shape[1]*(.05 if ad=='kaymak' else .012)))|1;e=cv2.morphologyEx(cv2.copyMakeBorder(e,60,60,60,60,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(R,R)))[60:-60,60:-60];e=cv2.morphologyEx(e,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(R,R)))
    if ad=='kaymak':  # kapanan oyukların rengini çevreden al
        w0=(a[...,3]>200).astype(np.float32);bl=cv2.GaussianBlur(a[...,:3]*w0[...,None],(0,0),9)/np.maximum(cv2.GaussianBlur(w0,(0,0),9)[...,None],1e-3);a[...,:3]=np.where(w0[...,None]>0,a[...,:3],bl)
    a[...,3]=np.clip((cv2.GaussianBlur(cv2.erode(e,cv2.getStructuringElement(2,(2*ku+1,2*ku+1))).astype(np.float32),(0,0),a.shape[1]/420)-.3)/.5,0,1)*255
    a[...,:3]*=a[...,3:]/255;im=Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA').rotate(don,Image.BICUBIC,expand=True);b=np.asarray(im).astype(np.float32);al=b[...,3:];b[...,:3]=np.where(al>0,b[...,:3]*255/np.maximum(al,1),0)
    im=Image.fromarray(b.clip(0,255).astype(np.uint8),'RGBA');im=im.crop(im.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox());w=620;im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    f=Image.new('RGBA',(w+8,im.height+8),(0,0,0,0));f.paste(im,(4,4));f.save(M+f'top-{ad}.webp',quality=80,method=6,alpha_quality=88);top+=os.path.getsize(M+f'top-{ad}.webp');print(ad,f.size,round(f.height/f.width,3))
k=Image.open(G+'t-kulah.png');k.save(M+'kulah.webp',quality=80,method=6,alpha_quality=88);print(top//1024,os.path.getsize(M+'kulah.webp')//1024)
