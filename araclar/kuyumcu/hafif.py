# python3 hafif.py a b … : film/v/<ad>.bin döngüsünden zayıf bilgisayar için hafif kopya yapar (film/h/<ad>.bin). Kare küçüldüğü için çözme ve çizim yarıya iner.
# Büyük döngüler değişince (film.js va…vz) bu da yeniden çalıştırılır. Dosya düzeni aynıdır (kutu.py).
import sys,os,struct,subprocess
Y=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y);from kutu import ac,kucult
K=os.path.join(Y,'../../media/kuyumcu/film');os.makedirs(K+'/h',exist_ok=True)
BOY=dict(a=640,b=880,e=560,f=560,k=640,l=672,m=720,y=752,n=800,z=832,p=480,r=480)   # 16'nın katı
for ad in sys.argv[1:]:
    n,G,boy,L,bs,d,b=ac(f'{K}/v/{ad}.bin');B=BOY.get(ad,608);q='38' if ad in 'abcdefpr' else '42';g='8' if ad=='a' else '12'
    r=subprocess.run(['ffmpeg','-v','error','-f','ivf','-i','-','-filter_complex','[0]'+kucult(boy,B,bs),'-c:v','libvpx-vp9','-crf',q,'-b:v','0','-g',g,'-keyint_min',g,'-lag-in-frames','16','-auto-alt-ref','1','-row-mt','1','-threads','2','-deadline','good','-cpu-used','2','-f','ivf','-'],input=d,capture_output=True,check=True).stdout
    p=32;C=[]
    while p<len(r): z=struct.unpack_from('<I',r,p)[0];C.append(r[p+12:p+12+z]);p+=12+z
    assert len(C)==n,(ad,len(C))
    yol=f'{K}/h/{ad}.bin';open(yol,'wb').write(struct.pack('<%dI'%(n+3),n,int(g),B,*map(len,C))+bytes(8*n)+struct.pack('<4f',*bs)+bytes(48*n)+b''.join(C));print(ad,boy,'→',B,len(b)//1024,'→',sum(map(len,C))//1024,'KB',flush=True)
    subprocess.run([sys.executable,Y+'/kutu.py',yol],check=True)
