"""Çizimleri siteye taşır: python3 web.py maket <klasör> | cephe <klasör> | dur <klasör> | film d|m <klasör>"""
import sys,json,math,os,pathlib
from PIL import Image
R=pathlib.Path(os.environ.get('EYR','/home/user/emreyukseltr.github.io'));K=R/'media/kule';S=R/'araclar/fabrika/s';K.mkdir(parents=True,exist_ok=True)
is_=sys.argv[1]
def kb(p):return os.path.getsize(p)//1024
if is_=='maket':
    G=pathlib.Path(sys.argv[2]);o=Image.open(G/'ortam.png').convert('RGBA');o.save(K/'maket.webp',quality=84,method=6,alpha_quality=90)
    f=Image.open(G/'renk.png').convert('RGBA');b=Image.new('RGBA',f.size,(120,118,112,255));b.alpha_composite(f);b.convert('RGB').save(K/'maket-renk.webp',quality=80,method=6)
    z=Image.open(G/'zn.png').convert('RGBA');b=Image.new('RGBA',z.size,(35,128,128,255));b.paste(z.convert('RGB'),mask=z.getchannel('A').point(lambda v:255 if v>127 else 0));b.convert('RGB').save(K/'maket-yer.webp',lossless=True,method=6,quality=100)
    w,h=o.size;w//=2;h//=2;A=Image.new('L',(w,h*5))
    for i,a in enumerate(('salon','yatak','mutfak','cocuk','banyo')):
        q=Image.open(G/f'oda-{a}.png').convert('RGBA');c=Image.new('RGBA',q.size,(0,0,0,255));c.alpha_composite(q);A.paste(c.convert('L').resize((w,h),Image.LANCZOS),(0,h*i))
    A.convert('RGB').save(K/'maket-oda.webp',quality=78,method=6);j=json.load(open(G/'maket.json'))
    (S/'kule.maket.json').write_text(json.dumps({'c':[[round(v,4) for v in q] for q in j['cam']],'k':sorted([[round(v,2) for v in b] for b in j['kut']],key=lambda b:-(b[3]-b[0])*(b[5]-b[2])-(b[4]-b[1])*(b[5]-b[2]))},separators=(',',':')))
    print({n:kb(K/f'{n}.webp') for n in('maket','maket-renk','maket-yer','maket-oda')})
elif is_=='cephe':
    for n in('acik','kapali'):Image.open(f'{sys.argv[2]}/{n}.png').save(K/f'{n}.webp',quality=80,method=6,alpha_quality=80);print(n,kb(K/f'{n}.webp'))
elif is_=='dur':
    for n in('salon','balkon','yatak'):Image.open(f'{sys.argv[2]}/{n}.png').convert('RGB').save(K/f'{n}.webp',quality=80,method=6);print(n,kb(K/f'{n}.webp'))
else:
    import cv2,numpy as np
    from concurrent.futures import ThreadPoolExecutor
    k,G=sys.argv[2],pathlib.Path(sys.argv[3]);BOY={'d':(1600,900),'m':(720,1280)}[k];AN={0,33,55,71};N2=G.parent/{'d':'dk','m':'mk2'}[k]  # ana kareler varsa kendi boyunda çizilmiş olanı kullanılır
    O=K/'film'/k;O.mkdir(parents=True,exist_ok=True);L=sorted(G.glob('[0-9]*.png'));q=int(os.environ.get('Q','64'))
    def yaz(p):
        o=O/(p.stem+'.webp')
        n=int(p.stem);p=N2/p.name if n in AN and (N2/p.name).exists() else p
        if not o.exists() or o.stat().st_mtime<p.stat().st_mtime:
            im=Image.open(p);im=im if n>83 else im.convert('RGB')
            if im.size!=BOY:im=im.resize(BOY,Image.LANCZOS)
            im.save(o,quality=q+(6 if n in(0,33,55,71,76) else 0),method=6,alpha_quality=70)
        return kb(o)
    with ThreadPoolExecutor(3) as x:B=list(x.map(yaz,L))
    def gri(p):
        im=Image.open(p).convert('RGBA');b=Image.new('RGBA',im.size,(90,95,105,255));b.alpha_composite(im);b=b.resize(BOY,Image.LANCZOS) if b.size!=BOY else b;a=np.array(b.convert('L'));s=640/max(a.shape);return cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),s
    N=int(os.environ.get('N','103'));T=[[1,0,0,0]]*(N-1);D={int(p.stem):p for p in L};on=None;sf=cv2.SIFT_create(2500);cl=cv2.createCLAHE(3,(8,8))
    W,H=BOY;zay=[]
    for i in range(N-1):
        if i not in D or i+1 not in D:on=None;continue
        if on is None:g,s=gri(D[i]);on=sf.detectAndCompute(cl.apply(g),None)
        g,s=gri(D[i+1]);ye=sf.detectAndCompute(cl.apply(g),None);M=None
        if on[1] is not None and ye[1] is not None:
            m=[a for a,b in cv2.BFMatcher().knnMatch(on[1],ye[1],k=2) if a.distance<.78*b.distance]
            if len(m)>12:
                A=np.float32([on[0][a.queryIdx].pt for a in m]);C=np.float32([ye[0][a.trainIdx].pt for a in m]);M,ic=cv2.estimateAffinePartial2D(A,C,ransacReprojThreshold=2.5,maxIters=4000)
        on=ye
        if M is None:zay.append(i);continue
        T[i]=[round(float(M[0,0]),5),round(float(M[1,0]),5),round(float(M[0,2]/s),2),round(float(M[1,2]/s),2)]
    # tek karelik ölçüm hatalarını komşularıyla yumuşat
    sc=np.array([math.hypot(t[0],t[1]) for t in T])
    son=json.load(open('/tmp/ey/kule/son.json'))[k];P=S/'kule.film.json';J=json.loads(P.read_text()) if P.exists() else {};J[k]={'n':N,'w':W,'h':H,'o':son,'t':T};P.write_text(json.dumps(J,separators=(',',':')))
    print(k,len(L),'kare',sum(B),'KB, en büyük',max(B),'ölçülemeyen',zay);print(' '.join(f'{v:.2f}' for v in sc))
