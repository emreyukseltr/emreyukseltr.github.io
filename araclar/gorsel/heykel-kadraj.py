# dikey heykel çekimini iki kadraja açar; kenarları videonun kendi arka planıyla sürdürür. ileri-geri döngü (son kareden başlar)
import subprocess,sys,numpy as np
def g1(a,s,axis=0):
  r=int(3*s);k=np.exp(-np.arange(-r,r+1)**2/2/s/s);k/=k.sum();b=np.pad(a,((r,r),(0,0)),'edge')
  return np.stack([np.convolve(b[:,c],k,'valid') for c in range(a.shape[1])],1).astype(np.float32)
m=sys.argv[1];W,H,left=(1296,1080,237) if m=='m' else (1920,1080,905)
SW,SH=748,1330;top=int(.137*SH)
p=subprocess.run(['ffmpeg','-v','error','-i','v1/v.mov','-vf',f'scale={SW}:{SH}:flags=lanczos,crop={SW}:{H}:0:{top}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
v=np.frombuffer(p,np.uint8).reshape(-1,H,SW,3);n=len(v)
F=110;w=np.ones(SW);t=np.linspace(0,1,F);t=t*t*(3-2*t);w[:F]=t;w[-F:]=t[::-1];w=w[None,:,None]
rng=np.random.default_rng(1);noise=rng.normal(0,1.1,(H,W,1))
def kur(f):
  f=f.astype(np.float32);L=g1(np.median(f[:,:60],1),14,axis=0);R=g1(np.median(f[:,-60:],1),14,axis=0)
  x=np.arange(W);o=np.empty((H,W,3),np.float32)
  k=np.clip((x-left)/SW,0,1)[None,:,None];k=k*k*(3-2*k);o[:]=L[:,None]*(1-k)+R[:,None]*k
  o[:,left:left+SW]=o[:,left:left+SW]*(1-w)+f*w
  # uzaklaştıkça karart
  d=np.maximum(left-x,0)/max(left,1);e=np.maximum(x-left-SW,0)/max(W-left-SW,1);dk=(1-.55*d)*(1-.35*e)
  return np.clip(o*dk[None,:,None]+noise,0,255).astype(np.uint8)
K=[kur(f) for f in v]
seq=K[::-1][:]+K[1:-1]
from PIL import Image
Image.fromarray(seq[0]).save(f'poster-{m}.png');Image.fromarray(K[0]).save(f'ilk-{m}.png')
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','slow','-crf',sys.argv[2],'-pix_fmt','yuv420p','-profile:v','high','-g','60','-movflags','+faststart','-an',f'heykel-{m}.mp4'],stdin=subprocess.PIPE)
for k in seq:q.stdin.write(k.tobytes())
q.stdin.close();q.wait()
