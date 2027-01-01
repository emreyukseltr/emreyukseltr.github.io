# python3 hizli.py a b … : film/v/<ad>.bin döngüsünün her dördüncü karesini tek başına açılabilen kareler olarak yazar (film/q/<ad>.bin, 96 kare).
# Hızlı kaydırmada yüzük çok hızlı döner; aradaki kareleri çözmeden istenen kareye atlanır. Büyük döngüler değişince (film.js va…vz) yeniden çalıştırılır.
# Dosya düzeni kutu.py'dekiyle aynıdır, kutu alanı boştur (sayfa büyük döngününkini kullanır).
import sys,os,struct,subprocess
Y=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y);from kutu import ac,kucult
K=os.path.join(Y,'../../media/kuyumcu/film');os.makedirs(K+'/q',exist_ok=True)
for ad in sys.argv[1:]:
    n,G,boy,L,bs,d,b=ac(f'{K}/v/{ad}.bin');B={'b':800,'z':752,'n':720,'y':688,'m':672}.get(ad,608)   # 16'nın katı
    r=subprocess.run(['ffmpeg','-v','error','-f','ivf','-i','-','-filter_complex',"[0]select='not(mod(n,4))',"+kucult(boy,B,bs),'-fps_mode','passthrough','-c:v','libvpx-vp9','-crf','44','-b:v','0','-g','1','-keyint_min','1','-lag-in-frames','0','-auto-alt-ref','0','-threads','1','-deadline','good','-cpu-used','2','-f','ivf','-'],input=d,capture_output=True,check=True).stdout
    p=32;C=[]
    while p<len(r): z=struct.unpack_from('<I',r,p)[0];C.append(r[p+12:p+12+z]);p+=12+z
    assert len(C)==n//4 and all((c[0]&4)==0 for c in C),(ad,len(C))   # hepsi anahtar kare
    open(f'{K}/q/{ad}.bin','wb').write(struct.pack('<%dI'%(len(C)+3),len(C),1,B,*map(len,C))+bytes(8*len(C))+struct.pack('<4f',*bs)+bytes(48*len(C))+b''.join(C));print(ad,B,len(C),sum(map(len,C))//1024,'KB',flush=True)
