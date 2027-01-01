# python3 hafif.py a b … : film/v/<ad>.bin döngüsünden zayıf bilgisayar için hafif kopya yapar (film/h/<ad>.bin). Kare küçüldüğü için çözme ve çizim yarıya iner.
# Büyük döngüler değişince (film.js va…vr) bu da yeniden çalıştırılır. Dosya düzeni aynıdır (kutu.py).
import sys,os,struct,subprocess
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../media/kuyumcu/film');os.makedirs(K+'/h',exist_ok=True)
BOY=dict(a=640,b=960,e=560,f=560,i=680,j=800,p=480,r=480)
for ad in sys.argv[1:]:
    b=open(f'{K}/v/{ad}.bin','rb').read();n,G,boy=struct.unpack_from('<3I',b);L=struct.unpack_from('<%dI'%n,b,12);o=12+12*n
    assert len(b)==o+sum(L),ad
    d=[b'DKIF'+struct.pack('<HH4sHHIIII',0,32,b'VP90',boy,boy*3//2,60,1,n,0)]
    for k in range(n): d.append(struct.pack('<IQ',L[k],k)+b[o:o+L[k]]);o+=L[k]
    B=BOY.get(ad,600);y=B//2;q='42' if ad in 'ghijklmn' else '38';g='8' if ad=='a' else '12'
    F=f'[0]split[x][y];[x]crop={boy}:{boy}:0:0,scale={B}:{B}:flags=lanczos,pad={B}:{B+y}:0:0:black[r];[y]crop={boy//2}:{boy//2}:0:{boy},scale={y}:{y}:flags=area[m];[r][m]overlay=0:{B}:format=yuv420'
    r=subprocess.run(['ffmpeg','-v','error','-f','ivf','-i','-','-filter_complex',F,'-c:v','libvpx-vp9','-crf',q,'-b:v','0','-g',g,'-keyint_min',g,'-lag-in-frames','16','-auto-alt-ref','1','-row-mt','1','-threads','2','-deadline','good','-cpu-used','2','-f','ivf','-'],input=b''.join(d),capture_output=True,check=True).stdout
    p=32;C=[]
    while p<len(r): z=struct.unpack_from('<I',r,p)[0];C.append(r[p+12:p+12+z]);p+=12+z
    assert len(C)==n,(ad,len(C))
    yol=f'{K}/h/{ad}.bin';open(yol,'wb').write(struct.pack('<%dI'%(n+3),n,int(g),B,*map(len,C))+b''.join(C));print(ad,boy,'→',B,len(b)//1024,'→',sum(map(len,C))//1024,'KB',flush=True)
    subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'kutu.py'),yol],check=True)
