# python3 kutu.py media/kuyumcu/film/v/a.bin … : VP9 döngülerine her karede yüzüğün kapladığı kutuyu ekler (sayfa yalnız o parçayı çizer).
# Dosya düzeni: uint32 kare sayısı, anahtar aralığı, boy; uint32 paket boyları; uint16 x0,y0,x1,y1 (kare başına, 4'ün katı); float32 taş katmanının yeri (sol, üst, en, boy; halka birimi); uint8 halkanın 12 yatay şeritte kapladığı yerler (kare başına 12 × sol parça, sağ parça; kare eninin 1/256'sı; halkanın boş ortası hiç çizilmez); paketler
import sys,struct,subprocess,numpy as np
def ac(yol):
    b=open(yol,'rb').read();n,G,boy=struct.unpack_from('<3I',b);L=struct.unpack_from('<%dI'%n,b,12);o=28+60*n
    assert len(b)==o+sum(L),yol
    bs=struct.unpack_from('<4f',b,12+12*n);d=[b'DKIF'+struct.pack('<HH4sHHIIII',0,32,b'VP90',boy,boy*3//2,60,1,n,0)]
    for k in range(n): d.append(struct.pack('<IQ',L[k],k)+b[o:o+L[k]]);o+=L[k]
    return n,G,boy,L,bs,b''.join(d),b
# karenin düzeni (sayfadaki duzen() ile aynı): siluetin yan kırpığı, taşın soldan yeri, eni, boyu, taş siluetinin soldan yeri. k2: karenin kenarı (yüzük çapı)
def duzen(B,bs,k2=1.22):
    x=8*int(B*.0375/8+.5);w=8*int(bs[2]/2.36/k2*B/8+.5);h=8*int(bs[3]/2.36/k2*B/8+.5);a=B//2-2*x+8
    assert a+w+8+w//2<=B and h<=B//2,(B,w,h);return x,a,w,h,a+w+8
# bir düzenden başka boydaki düzene geçiren ffmpeg süzgeci
def kucult(b,B,bs):
    x,a,w,h,m=duzen(b,bs);X,A,W,H,M=duzen(B,bs);y=b//2;Y=B//2
    return (f'split=4[r][s][t][u];[r]crop={b}:{b}:0:0,scale={B}:{B}:flags=lanczos+accurate_rnd,pad={B}:{B+Y}:0:0:black[r1];[s]crop={y-2*x}:{y}:0:{b},pad={y}:{y}:{x}:0:white,scale={Y}:{Y}:flags=area,crop={Y-2*X}:{Y}:{X}:0[s1];'
            f'[t]crop={w}:{h}:{a}:{b},scale={W}:{H}:flags=lanczos+accurate_rnd[t1];[u]crop={w//2}:{h//2}:{m}:{b},scale={W//2}:{H//2}:flags=area[u1];[r1][s1]overlay=0:{B}:format=yuv420[q1];[q1][t1]overlay={A}:{B}:format=yuv420[q2];[q2][u1]overlay={M}:{B}:format=yuv420')
# her şeritte halkanın dolu olduğu yer: bir ya da iki parça (f: yarı boy siluette dolu pikseller, x: soldan kırpık). Şerit sınırı sayfadakiyle aynı: 4'ün katına yuvarlanır
def serit(f,x,boy):
    O=[];c=lambda j:int(j*boy/48+.5)*4
    for j in range(12):
        X=np.where(f[max(0,c(j)//2-4):c(j+1)//2+4].any(0))[0]+x
        if not len(X): O+=[0]*4;continue
        g=np.diff(X);k=int(np.argmax(g)) if len(g) else 0;P=[(X[0],X[k]),(X[k+1],X[-1])] if len(g) and g[k]>24 else [(X[0],X[-1])]
        for a,b in P: O+=[max(0,int((2*a-4)*256/boy)),min(255,int((2*b+6)*256/boy)+1)]
        if len(P)<2: O+=[0,0]
    return O
if __name__=='__main__':
  for yol in sys.argv[1:]:
    n,G,boy,L,bs,d,b=ac(yol);x=duzen(boy,bs)[0];y=boy//2;w=y-2*x;r=subprocess.run(['ffmpeg','-v','error','-f','ivf','-i','-','-vf',f'crop={w}:{y}:0:{boy}','-f','rawvideo','-pix_fmt','gray','-'],input=d,capture_output=True,check=True).stdout
    m=np.frombuffer(r,np.uint8).reshape(n,y,w)<246;K=[];O=[];a=boy-2*x
    for f in m:
        X=np.where(f.any(0))[0]+x;Y=np.where(f.any(1))[0]
        K+=[max(2*x,(2*X[0]-8)//4*4),max(4,(2*Y[0]-8)//4*4),min(a,(2*X[-1]+13)//4*4),min(boy-4,(2*Y[-1]+13)//4*4)]
        O+=serit(f,x,boy)
    open(yol,'wb').write(b[:12+4*n]+struct.pack('<%dH'%(4*n),*K)+b[12+12*n:28+12*n]+bytes(O)+b[28+60*n:])
    K=np.array(K).reshape(-1,4);O=np.array(O,int).reshape(-1,2);print(yol.split('/')[-1],boy,'kutu ortalama %.0f%%'%(100*((K[:,2]-K[:,0])*(K[:,3]-K[:,1])).mean()/boy**2),'şerit %.0f%%'%(100*(O[:,1]-O[:,0]).sum()/256/12/n),K.min(0),K.max(0),'yan sınır',2*x,a,flush=True)
