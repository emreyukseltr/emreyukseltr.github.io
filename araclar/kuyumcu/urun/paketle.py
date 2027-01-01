# Blender çıktılarını sayfa dosyalarına çevirir: cikti/u-<ad>.png → media/kuyumcu/urun/<ad>.webp, cikti/v-<ad>/ → <ad>.mp4 (ileri geri döngü) ve ilk karesi <ad>.webp
import os,glob,subprocess
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__));C=os.environ.get('CIKTI',B+'/cikti')+'/';O=os.environ.get('HEDEF',B+'/../../../media/kuyumcu/urun')+'/';os.makedirs(O,exist_ok=True)
for a in 'alyans tektas set bilezik ceyrek olcu gravur zincir parilti'.split():
    if os.path.exists(C+'u-%s.png'%a):Image.open(C+'u-%s.png'%a).convert('RGB').save(O+a+'.webp',quality=84,method=6);print(a,os.path.getsize(O+a+'.webp')//1024,'KB')
for a in ('altin','vitrin'):
    F=sorted(glob.glob(C+'v-%s/*.png'%a))
    if len(F)<20:print(a,'eksik:',len(F));continue
    Image.open(F[0]).convert('RGB').save(O+a+'.webp',quality=86,method=6)
    L=C+'v-%s.txt'%a;open(L,'w').write(''.join("file '%s'\nduration 0.0416667\n"%os.path.abspath(f) for f in F+F[-2:0:-1]))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',L,'-vf','fps=24,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryslow','-crf','23','-profile:v','high','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart','-an',O+a+'.mp4'],check=True)
    print(a,len(F),'kare',os.path.getsize(O+a+'.mp4')//1024,'KB')
