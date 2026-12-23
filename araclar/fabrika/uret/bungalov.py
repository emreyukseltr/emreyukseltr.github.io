"""Ayaz Dağ Evleri: gece manzarası (62867ecc), gökyüzü maskesi, derinlik, evin ışıkları, ay ve gerçek yıldızlar.
Yıldızlar ve takımyıldız çizgileri: d3-celestial 0.7.35 (Olaf Frohn, BSD-3; npm pack d3-celestial, YIL ile yolu verin)."""
import os,sys,json,base64,struct
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import foto,zk,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
Lz=Image.LANCZOS;O=os.path.join(foto.R,'media/bungalov/');os.makedirs(O,exist_ok=True);YIL=os.environ.get('YIL','/tmp/ey/yildiz/package/data/')
def manzara():
    im=foto.ac('62867ecc').convert('RGB').resize((2250,1500),Lz);A=np.asarray(im).astype(np.float32);H,W=A.shape[:2]
    R,G,B=A[...,0],A[...,1],A[...,2];mx=A.max(2)+1e-3
    B5=cv2.medianBlur(np.asarray(im),7).astype(np.float32);b5=B5.max(2)+1e-3
    st=(np.maximum(B5[...,1],B5[...,2])-B5[...,0])/b5;y=np.arange(H)[:,None]/H
    g=((st>.46)&(y<.50)).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(g);g=(l==l[4,W//2]).astype(np.uint8)
    g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));h=1-g;n,l,s,_=cv2.connectedComponentsWithStats(h)
    for i in range(1,n):
        if s[i,4]<900:g[l==i]=1
    # kenarı fotoğrafa oturt: sınır bandında renk farkından yumuşak maske
    f=(np.maximum(G,B)-R);f=np.maximum(f,cv2.medianBlur(np.clip(f,0,255).astype(np.uint8),3));k9=np.ones((3,3),np.uint8);ic=cv2.erode(g,k9,iterations=9);ds=cv2.dilate(g,k9,iterations=7)
    lo=np.where(np.arange(W)[None]>1840,15.,17.);a=1-np.clip((f-lo)/17,0,1);a[ic>0]=0;a[ds==0]=1
    n,l,q,_=cv2.connectedComponentsWithStats((a>.35).astype(np.uint8))
    for i in range(1,n):
        if q[i,4]<400:a[l==i]=0
    a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.7)
    # kara düşmüş sahte yıldızlar
    for k in(5,9):
        M=cv2.medianBlur(A.astype(np.uint8),k).astype(np.float32);d=(A-M).max(2);kn=cv2.GaussianBlur(np.abs(cv2.Laplacian(M.max(2),cv2.CV_32F)),(0,0),9)
        t=np.clip((d-9)/9,0,1)*(kn<5.5);t=cv2.dilate(t,np.ones((3,3)));A=A*(1-t[...,None])+M*t[...,None]
    # gökyüzü rengini kenardan sil
    dl=cv2.dilate((a>.98).astype(np.uint8),np.ones((3,3)));F=cv2.inpaint(A.astype(np.uint8),(1-dl)*(cv2.dilate(dl,np.ones((15,15)))),3,cv2.INPAINT_TELEA).astype(np.float32);A=np.where(a[...,None]<.98,F,A);A[a==0]=cv2.blur(A,(9,9))[a==0]
    P=np.dstack([np.clip(A,0,255),a*255]).astype(np.uint8);P=Image.fromarray(P,'RGBA');P.save('/tmp/ey/fab/bg/P.png')
    # derinlik (yakın 1)
    D=derin(im);Image.fromarray((D*255).astype(np.uint8)).resize((900,600),Lz).save(O+'derin.webp',quality=70,method=6)
    P.resize((2100,1400),Lz).crop((0,0,2100,1400)).save(O+'dag.webp',quality=70,method=6,alpha_quality=70,exact=False)
    P.crop((130,0,2050,1500)).resize((1216,950),Lz).save(O+'dag-m.webp',quality=70,method=6,alpha_quality=70)
def isik():
    k=4;gw,gh=860,480;W=Image.new('L',(gw*k,gh*k),0);d=ImageDraw.Draw(W);L=np.zeros((gh,gw),np.float32);yy,xx=np.mgrid[0:gh,0:gw].astype(np.float32)
    def pen(q,n=2,m=2,g=235):
        q=[((x/2+40)*k,y/2*k) for x,y in q];d.polygon(q,fill=g);e=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
        for i in range(1,n):d.line([e(q[0],q[1],i/n),e(q[3],q[2],i/n)],fill=26,width=9)
        for i in range(1,m):d.line([e(q[0],q[3],i/m),e(q[1],q[2],i/m)],fill=26,width=9)
        d.line(q+[q[0]],fill=40,width=11)
    pen([(1129,402),(1157,398),(1157,489),(1129,493)],1,3);pen([(985,486),(1046,466),(1046,545),(985,563)],2,2);pen([(497,578),(560,586),(560,657),(497,648)],2,2);pen([(622,594),(690,603),(690,676),(622,666)],2,2)
    W=W.resize((gw,gh),Lz)
    for x,y,r,g,sy in((507,258,46,.8,1.),(571,222,34,.55,1.),(264,309,46,.6,1.),(328,318,50,.65,1.),(540,350,120,.62,2.2),(300,372,110,.5,2.4),(515,215,26,.9,1.)):
        L+=g/(1+((xx-x-40)/r)**2+((yy-y)*sy/r)**2)**1.5
    e=np.minimum(np.minimum(xx,gw-1-xx),np.minimum(yy,gh-1-yy));e=np.clip(e/80,0,1);L*=e*e*(3-2*e)
    q=Image.new('L',(gw*2,gh));q.paste(W,(0,0));q.paste(Image.fromarray((np.clip(L/1.6,0,1)*255).astype(np.uint8)),(gw,0));q.save(O+'isik.webp',quality=82,method=6)
def derin(im):
    x=np.asarray(im.resize((770,518),Lz)).astype(np.float32)/255;x=(x-[.485,.456,.406])/[.229,.224,.225];s=zk.S('derin/model.onnx')
    d=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze();d=(d-d.min())/(d.max()-d.min());return cv2.resize(d,im.size,interpolation=cv2.INTER_CUBIC).clip(0,1)
def ay():
    im=foto.ac('ae5b6d15').convert('L');a=np.asarray(im).astype(np.float32);m=cv2.GaussianBlur(a,(0,0),6)>45;ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();r=max(x1-x0,y1-y0)/2+2;cx,cy=(x0+x1)/2,(y0+y1)/2;print('ay',cx,cy,r)
    im=im.rotate(-112,Image.BICUBIC,center=(cx,cy));im.crop((round(cx-r),round(cy-r),round(cx+r),round(cy+r))).resize((320,320),Lz).save(O+'ay.webp',quality=80,method=6)
def yildiz():
    s=json.load(open(YIL+'stars.6.json'))['features'];b=b'';n=0
    for f in sorted(s,key=lambda f:f['properties']['mag']):
        p=f['properties'];ra,de=f['geometry']['coordinates']
        if p['mag']>5.95 or de<-47:continue
        bv=float(p['bv'] or .5);b+=struct.pack('<HhBB',round((ra%360)/360*65535),round(de/90*32767),max(0,min(255,round((p['mag']+1.5)*36))),max(0,min(255,round((bv+.4)*100))));n+=1
    K={f['id']:f['properties']['tr'].replace('\u2005',' ') for f in json.load(open(YIL+'constellations.json'))['features']}
    E={f['id']:f['properties'].get('en','') for f in json.load(open(YIL+'constellations.json'))['features']}
    al='Ori Tau Gem Aur CMa CMi Leo Per Ari Cnc Vir Boo Crv Hya UMa And Peg Lep Cet Lib Sco Her CrB Eri Oph Com'.split();C=[]
    for f in json.load(open(YIL+'constellations.lines.json'))['features']:
        if f['id'] in al:C.append([f['id'],[[[round(x%360,1),round(y,1)] for x,y in l] for l in f['geometry']['coordinates']]])
    j={'n':n,'y':base64.b64encode(b).decode(),'c':C};p=os.path.join(foto.R,'araclar/fabrika/s/bungalov.gok.json');json.dump(j,open(p,'w'),separators=(',',':'));print('yıldız',n,os.path.getsize(p));print({k:(K.get(k),E.get(k)) for k in al})
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or 'yildiz' in a:yildiz()
    if not a or 'ay' in a:ay()
    if not a or 'isik' in a:isik()
    if not a or 'dag' in a:manzara()
