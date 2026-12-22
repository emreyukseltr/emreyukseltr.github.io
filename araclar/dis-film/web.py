import glob,os,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as P
k=sys.argv[1];O=f'/home/user/emreyukseltr.github.io/media/dis/film/{k}/';os.makedirs(O,exist_ok=True)
def f(p):
    n=os.path.basename(p)[:-4];n=n[1:] if n[0]=='f' else n
    Image.open(p).convert('RGB').save(O+n+'.webp','webp',quality=82 if k=='d' else 80,method=5);return n,os.path.getsize(O+n+'.webp')
if __name__=='__main__':
    with P(4) as x:r=list(x.map(f,sorted(glob.glob(f'k_{k}/*.png'))))
    a=[s for n,s in r if n[0].isdigit()];b=[s for n,s in r if not n[0].isdigit()]
    print(k,len(a),sum(a)//1024,'KB film; ek',len(b),sum(b)//1024,'KB; en büyük',max(a)//1024)
