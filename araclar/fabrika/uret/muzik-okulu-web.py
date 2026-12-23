"""Müzik okulu: render klasöründeki geçişleri ve ses kayıtlarını siteye hazırlar.
python3 muzik-okulu-web.py resim <render klasörü> | ses <npm paketlerinin klasörü>
Ses paketleri (yalnız ses dosyaları kullanılır): @audio-samples/piano-velocity8 1.0.5, tonejs-instrument-{guitar-acoustic,violin,cello}-mp3"""
import subprocess,os,glob,sys,re
K=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/media/muzik-okulu/';os.makedirs(K+'ses',exist_ok=True)
def resim(r):
    from PIL import Image
    x0,x1,o=7/29,17/29,.125/.364
    for g in range(5):
        f=f'{r}/g{g}.png'
        if not os.path.exists(f):continue
        i=Image.open(f).convert('RGB');W,H=i.size;ad='piyano' if g==0 else f'b{g}'
        i.save(K+ad+'.webp',quality=80 if g==0 else 74,method=6);m=i.crop((round(W*x0),0,round(W*x1),H));m.save(K+ad+'-m.webp',quality=80 if g==0 else 74,method=6)
        print(ad,i.size,m.size,os.path.getsize(K+ad+'.webp')//1024,os.path.getsize(K+ad+'-m.webp')//1024,'ust rgb',i.resize((8,H)).getpixel((1,4)),i.resize((8,H)).getpixel((6,4)))
if sys.argv[1]=='resim':resim(sys.argv[2]);sys.exit()
os.chdir(sys.argv[2])
def yol(b,n):return [f for f in glob.glob(b+'/**/*',recursive=True) if os.path.basename(f)==n][0]
O=K+'ses/';P='piano-velocity8-1.0.5/package/'
def cik(src,dst,sn,br,gain=0,fo=0.6):
    t=float(re.search(r'max_volume: ([-0-9.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',src,'-af',f'atrim=0:{sn},volumedetect','-f','null','-'],capture_output=True,text=True).stderr)[1]);gain=(-3.5-t)*.85
    f=f"silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.004,atrim=0:{sn},afade=t=out:st={sn-fo:.2f}:d={fo:.2f},volume={gain}dB"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','44100','-af',f,'-c:a','libmp3lame','-b:a',br,dst],check=True)
for n in ['C3','D#3','F#3','A3','C4','D#4','F#4','A4','C5','D#5','F#5','A5','C6','D#6','F#6','A6','C7']:cik(yol(P,n+'v8.ogg'),O+'p-'+n.replace('#','s')+'.mp3',3.2 if n[-1] in'34' else 2.6,'56k')
def ing(pk,k,L):
    for n,sn in L:cik(yol(pk,n+'.mp3'),O+k+'-'+n+'.mp3',sn,'48k',fo=.5)
ing('tonejs-instrument-guitar-acoustic-mp3-1.1.2/package','g',[('C3',2.2),('E3',2.2),('G3',2.2),('C4',2.2)])
ing('tonejs-instrument-violin-mp3-1.1.1/package','k',[('C5',1.7),('E5',1.7),('G5',1.7)])
ing('cello/package','c',[('C3',1.8),('E3',1.8),('G3',1.8)])
print(sum(os.path.getsize(f) for f in glob.glob(O+'*'))//1024,'KB')
