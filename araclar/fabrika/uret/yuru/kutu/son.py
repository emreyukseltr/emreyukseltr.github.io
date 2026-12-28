# ham kareler → renk → 2 kat büyütme → alfa → cik/<ad>.png (2240 en) ; son.py ad…
import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *;from kutu2 import bak
os.chdir('/tmp/ey/yr/v');os.makedirs('cik',exist_ok=True);R='/home/user/emreyukseltr.github.io/media/'
def buyut(a,ad):
    yaz(a,f'cik/_{ad}.png');subprocess.run(['/tmp/ey/mm/root/envs/t/bin/python','/tmp/ey/mm/buyut.py',f'cik/_{ad}.png',f'cik/_{ad}2.png'],check=True,stdout=subprocess.DEVNULL)
    b=oku(f'cik/_{ad}2.png');s=cv2.resize(a,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC);return b*.8+s*.2
def alfa(f,Y,dz,dy):
    a=np.asarray(Image.open(R+f).getchannel('A'),'f4');m,_=bak(a,Y,dz,dy,2240,1280);m=cv2.GaussianBlur(m,(0,0),1.6);return np.clip((m-127)*1.6+127,0,255)
def kirp(a):
    h,w=a.shape[:2];return np.asarray(Image.fromarray(a.clip(0,255).round().astype('u1')).crop((round(.13*w),round(.07*h),w,round(.94*h))).resize((w,h),Image.LANCZOS),'f4')
def dolgu(a,p,kip):
    U=cv2.copyMakeBorder(a,p,p,0,0,kip);return U
def yamala(a,kay,hed):
    # duvar yaması: kay=(x,y,w,h) bölgesi hed merkezine yumuşakça
    x,y,w,h=kay;s=a[y:y+h,x:x+w].clip(0,255).astype('u1');m=np.zeros((h,w),'u1');m[5:-5,5:-5]=255
    return cv2.seamlessClone(s,a.clip(0,255).astype('u1'),m,hed,cv2.NORMAL_CLONE).astype('f4')
ton=lambda a,g=1.22,k=.93:255*(a.clip(0,255)/255)**g*k
def sicak(K,ref,x0=410,x1=680):
    # taş duvarın soğuk ışığını ref'teki taşın tonuna çeker
    t=lambda a:cv2.cvtColor((a/255).astype('f4').clip(0,1),cv2.COLOR_RGB2LAB);k,r=t(K),t(ref)
    def m(l):return ((l[...,0]>58)&(l[...,0]<93)&(np.hypot(l[...,1],l[...,2])<24)).astype('f4')
    mk,mr=m(k),m(r);h=mr[:,:]>0;h[:,310:690]=False;hd=np.median(r[h],0);mk[:,x0:x1]=0;b=lambda a:cv2.GaussianBlur(a,(0,0),70)
    W=b(mk)+1e-3
    for c in(1,2):lo=b(k[...,c]*mk)/W;k[...,c]+=(hd[c]-lo)*.88*cv2.GaussianBlur(np.clip((k[...,0]-14)/30,0,1),(0,0),3)
    lo=b(k[...,0]*mk)/W;k[...,0]*=np.clip((hd[0]*.97+3)/(lo+3),.7,1.1)**.8
    return cv2.cvtColor(k,cv2.COLOR_LAB2RGB).clip(0,1)*255
def yap(ad):
    al=None
    if ad=='S2':a=renk(oku('kS2.png'),oku('gS2-0.85.png'))
    if ad=='A2':a=renk(oku('kA2.png'),oku('gA2-2.2.png'));al=alfa('butik-otel/avlu.webp',AVLU,1.0,0)
    if ad=='A3':a=renkL(oku('kA3.png'),oku('gA3.png'));al=alfa('butik-otel/avlu.webp',AVLU,1.8,0)
    if ad=='R1':
        b=buyut(oku('kR1.png'),ad);m=np.asarray(Image.open('mR1.png').resize((2240,1280),Image.BICUBIC),'f4');yaz(kirp(b),'cik/R1o.png');yaz(kirp(b),'cik/R1.png',255-kirp(m));return
    if ad=='D1':
        b=buyut(sicak(oku('kD1.png'),oku('kD2.png')),ad);m=np.asarray(Image.open('mR1.png').resize((2240,1280),Image.BICUBIC),'f4');yaz(b,'cik/D1.png',255-kirp(m));return
    if ad in('D2','D3'):
        a=oku('kD2.png') if ad=='D2' else sicak(oku('kD3.png'),oku('kD2.png'),215,850);m=np.asarray(Image.open('mR1.png').resize((2240,1280),Image.BICUBIC),'f4');m,_=bak(kirp(m),ODA2,.7 if ad=='D2' else 1.4,0,2240,1280);yaz(buyut(a,ad),f'cik/{ad}.png',255-np.clip((cv2.GaussianBlur(m,(0,0),1.5)-127)*1.5+127,0,255));return
    if ad=='R0':
        a=renk(oku('kR0.png'),oku('gR0.png'),1/10,.6,1.3,.8);b=buyut(yamala(a,(905,100,150,150),(1040,382)),ad);yaz(dolgu(b,276,cv2.BORDER_REFLECT_101),'cik/R0.png');return
    if ad=='T0':
        b=buyut(renk(oku('kT0.png'),oku('gT0.png'),1/10,.6,1.3,.7),ad);p=160;U=dolgu(b,p,cv2.BORDER_REPLICATE);g=cv2.GaussianBlur(U,(0,0),28);c=np.clip((p+28-np.arange(U.shape[0]))/56,0,1)[:,None,None];yaz(U*(1-c)+g*c,'cik/T0.png');return
    if ad=='I2':
        a=renk(oku('kI2.png'),oku('gI-0.9.png'),1/14,.6,1.3,.7);g=oku('gI-0.9.png')
        for x0,y0,x1,y1 in((338,242,432,304),(734,242,830,304)):
            m=np.zeros(a.shape[:2],'f4');m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),3)[...,None];a=a*(1-m)+g*m
        al=alfa('balikci/iskele.webp',ISK,.9,0)
    if ad=='I3':a=renk(oku('kI3.png'),oku('gI-1.65.png'),1/14,.6,1.3,.7);al=alfa('balikci/iskele.webp',ISK,1.65,0)
    if ad=='F1':a=renk(oku('kF1b.png'),oku('gF1.png'),1/14,.6,1.3,.7)
    if ad=='F2':a=renk(oku('kF2.png'),oku('gF2.png'),1/14,.6,1.3,.7)
    yaz(buyut(a,ad),f'cik/{ad}.png',al)
for a in sys.argv[1:]:yap(a);print(a,flush=True)
