# python3 hizli.py a b … : film/v/<ad>.bin döngüsünün her dördüncü karesini tek başına açılabilen kareler olarak yazar (film/q/<ad>.bin, 96 kare).
# Hızlı kaydırmada yüzük çok hızlı döner; aradaki kareleri çözmeden istenen kareye atlanır. Büyük döngüler değişince (film.js va…vr) yeniden çalıştırılır.
# Dosya düzeni kutu.py'dekiyle aynıdır, kutu alanı boştur (sayfa büyük döngününkini kullanır).
import sys,os,struct,subprocess
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../media/kuyumcu/film');os.makedirs(K+'/q',exist_ok=True)
for ad in sys.argv[1:]:
    b=open(f'{K}/v/{ad}.bin','rb').read();n,G,boy=struct.unpack_from('<3I',b);L=struct.unpack_from('<%dI'%n,b,12);o=12+12*n
    d=[b'DKIF'+struct.pack('<HH4sHHIIII',0,32,b'VP90',boy,boy*3//2,60,1,n,0)]
    for k in range(n): d.append(struct.pack('<IQ',L[k],k)+b[o:o+L[k]]);o+=L[k]
    B={'b':880,'j':720}.get(ad,600);y=B//2
    F=f"[0]select='not(mod(n,4))',split[x][y];[x]crop={boy}:{boy}:0:0,scale={B}:{B}:flags=lanczos,pad={B}:{B+y}:0:0:black[r];[y]crop={boy//2}:{boy//2}:0:{boy},scale={y}:{y}:flags=area[m];[r][m]overlay=0:{B}:format=yuv420"
    r=subprocess.run(['ffmpeg','-v','error','-f','ivf','-i','-','-filter_complex',F,'-fps_mode','passthrough','-c:v','libvpx-vp9','-crf','44','-b:v','0','-g','1','-keyint_min','1','-lag-in-frames','0','-auto-alt-ref','0','-threads','1','-deadline','good','-cpu-used','2','-f','ivf','-'],input=b''.join(d),capture_output=True,check=True).stdout
    p=32;C=[]
    while p<len(r): z=struct.unpack_from('<I',r,p)[0];C.append(r[p+12:p+12+z]);p+=12+z
    assert len(C)==n//4 and all((c[0]&4)==0 for c in C),(ad,len(C))   # hepsi anahtar kare
    open(f'{K}/q/{ad}.bin','wb').write(struct.pack('<%dI'%(len(C)+3),len(C),1,B,*map(len,C))+bytes(8*len(C))+b''.join(C));print(ad,B,len(C),sum(map(len,C))//1024,'KB',flush=True)
