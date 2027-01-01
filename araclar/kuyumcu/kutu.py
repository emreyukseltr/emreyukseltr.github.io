# python3 kutu.py media/kuyumcu/film/v/a.bin … : VP9 döngülerine her karede yüzüğün kapladığı kutuyu ekler (sayfa yalnız o parçayı çizer).
# Dosya düzeni: uint32 kare sayısı, anahtar aralığı, boy; uint32 paket boyları; uint16 x0,y0,x1,y1 (kare başına, 4'ün katı); paketler
import sys,struct,subprocess,numpy as np
for yol in sys.argv[1:]:
    b=open(yol,'rb').read();n,G,boy=struct.unpack_from('<3I',b);L=struct.unpack_from('<%dI'%n,b,12);bas=12+4*n
    if len(b)==bas+8*n+sum(L): bas+=8*n
    assert len(b)==bas+sum(L),yol
    P=b[bas:];o=0;d=[b'DKIF'+struct.pack('<HH4sHHIIII',0,32,b'VP90',boy,boy*3//2,60,1,n,0)]
    for k in range(n): d.append(struct.pack('<IQ',L[k],k)+P[o:o+L[k]]);o+=L[k]
    y=boy//2;r=subprocess.run(['ffmpeg','-v','error','-f','ivf','-i','-','-vf',f'crop={y}:{y}:0:{boy}','-f','rawvideo','-pix_fmt','gray','-'],input=b''.join(d),capture_output=True,check=True).stdout
    m=np.frombuffer(r,np.uint8).reshape(n,y,y)<246;K=[]
    for f in m:
        X=np.where(f.any(0))[0];Y=np.where(f.any(1))[0]
        K+=[max(4,(2*X[0]-8)//4*4),max(4,(2*Y[0]-8)//4*4),min(boy-4,(2*X[-1]+13)//4*4),min(boy-4,(2*Y[-1]+13)//4*4)]
    open(yol,'wb').write(b[:12+4*n]+struct.pack('<%dH'%(4*n),*K)+P)
    K=np.array(K).reshape(-1,4);print(yol.split('/')[-1],boy,'kutu ortalama %.0f%%'%(100*((K[:,2]-K[:,0])*(K[:,3]-K[:,1])).mean()/boy**2),K.min(0),K.max(0))
