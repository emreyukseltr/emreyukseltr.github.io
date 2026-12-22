# kullanılmayan yazı tipi ve görselleri listeler
import os,re,glob
R='/home/user/emreyukseltr.github.io/';os.chdir(R)
T=''.join(open(f,encoding='utf-8',errors='ignore').read() for f in glob.glob('*.html')+glob.glob('*.js')+glob.glob('*.css')+glob.glob('media/**/*.js',recursive=True)+glob.glob('onizleme/**/*.html',recursive=True)+glob.glob('sitemap.xml')+glob.glob('*.json')+glob.glob('*.webmanifest'))
for f in sorted(glob.glob('media/**/*',recursive=True)):
    if os.path.isdir(f) or f.endswith('.js'):continue
    b=os.path.basename(f);k=re.sub(r'(-s|-m)?\.(webp|jpg|png|woff2|mp4)$','',b)
    if b in T:continue
    if k and k in T:continue
    print(f,os.path.getsize(f)//1024,'KB')
