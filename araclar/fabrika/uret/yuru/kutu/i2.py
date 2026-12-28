import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *
os.chdir('/tmp/ey/yr/v')
D=Image.open('cik/I2.png');A=np.asarray(D.getchannel('A'),'f4');a=np.asarray(D.convert('RGB')).copy()
a=a.astype('f4')
for x0,x1,l,r in((655,884,(604,650),(885,897)),(1450,1694,(1428,1448),(1698,1750))):
    y0,y1=466,630;L=np.median(a[y0:y1,l[0]:l[1]],1);R=np.median(a[y0:y1,r[0]:r[1]],1);t=((np.arange(x0,x1)-x0)/(x1-x0))[None,:,None];p=L[:,None]*(1-t)+R[:,None]*t+np.random.default_rng(1).normal(0,1.1,(y1-y0,x1-x0,1))
    m=np.zeros((y1-y0,x1-x0),'f4');m[9:-9,9:-9]=1;m=cv2.GaussianBlur(m,(0,0),4)[...,None];a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+p*m
yaz(a,'cik/I2b.png',A)
