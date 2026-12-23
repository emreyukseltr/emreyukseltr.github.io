"""havuz: gerçek fotoğraflardan dikişsiz dokular (traverten, toprak, beton, çim) ve palmiye gölgesi. python3 araclar/fabrika/uret/havuz.py"""
import sys,os,numpy as np,cv2
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,B+'/..')
import foto
from PIL import Image
O=foto.R+'media/havuz/'
def dik(a,n,p):
    t=np.linspace(0,1,p,dtype='f4')[None,:,None];r=a[:,:n].copy();r[:,:p]=a[:,:p]*np.sqrt(t)+a[:,n:n+p]*np.sqrt(1-t);return r
def doku(k,b,ad,G,yum=.12,q=70,renk=None,guc=1):
    x,y,w,h=b;p=G//5;a=np.asarray(foto.ac(k).convert('RGB').crop((x,y,int(x+w*1.2),int(y+h*1.2))).resize((G+p,G+p),Image.LANCZOS),'f4');w=h=G;o=a.mean((0,1));a-=cv2.GaussianBlur(a,(0,0),min(w,h)*yum)
    a=dik(a,w,p);a=dik(a.transpose(1,0,2),h,p).transpose(1,0,2)*guc;a=np.clip(a+(np.array(renk,'f4') if renk else o),0,255).astype('u1')
    im=Image.fromarray(a);im.save(O+ad+'.webp',quality=q,method=6);print(ad,o.round(),os.path.getsize(O+ad+'.webp')//1024,'KB');return im
L=[doku('bc19bd60',(20,20,820,820),'tas',768,.16,68,(224,219,209),1.1),
doku('5a8d7b30',(500,300,2600,2600),'toprak',512,.2,60),
doku('0dd4e8eb',(1450,3330,460,460),'beton',512,.12,60,(168,168,164),1.2)]
c=Image.open(foto.R+'media/peyzaj/cim-1.webp').convert('RGB');print(c.size);L.append(c)
m=foto.ac('3740468b').convert('RGB').resize((816,1224),Image.LANCZOS);m=np.asarray(m,'f4');H,W=m.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4');X=X/W-.5;Y=Y/H-.5;U=np.stack([X**a*Y**b for a in range(5) for b in range(5-a)],-1).reshape(-1,15);V=m.reshape(-1,3);w=np.ones(len(V),bool)
for _ in range(6):   # gökyüzünün renk geçişi, palmiye aykırı kalır
    q=np.random.default_rng(1).choice(np.flatnonzero(w),40000);K=np.linalg.lstsq(U[q],V[q],rcond=None)[0];f=np.abs(U@K-V).sum(1);w=f<np.percentile(f[w],80)+6
f=f.reshape(H,W);k=(f>36).astype('u1');k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((3,3),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.isin(l,1+np.flatnonzero(st[1:,4]>3000)).astype('f4');s=1-cv2.GaussianBlur(k,(0,0),2.2)[300:1224,20:];s=cv2.resize(s,(512,int(512*s.shape[0]/s.shape[1])),interpolation=cv2.INTER_AREA)
s=(s*255).astype('u1')
Image.fromarray(s).save(O+'golge.webp',quality=45,method=6);print('golge',os.path.getsize(O+'golge.webp')//1024,'KB');L.append(Image.fromarray(s).convert('RGB'))
t=Image.new('RGB',(5*420,420))
for i,x in enumerate(L):
    d=Image.new('RGB',(420,420));z=x.resize((210,210));[d.paste(z,(u*210,v*210)) for u in(0,1) for v in(0,1)] if i<4 else d.paste(x.resize((420,280)),(0,0));t.paste(d,(i*420,0))
t.save('/tmp/ey/fab/g/doku.png')
