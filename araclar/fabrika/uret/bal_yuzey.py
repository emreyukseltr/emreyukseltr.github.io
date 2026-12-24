"""bal: krep fotoğrafından yükseklik haritası (1500x1000 alanında). python3 uret/bal_yuzey.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import numpy as np,cv2,foto,zk
from PIL import Image
K='/tmp/ey/yp/bal/';m=foto.ac('c49ac772').convert('RGB').resize((1500,1000),Image.LANCZOS);m.save(K+'foto.png')
P=lambda *q:[(x/1500,y/1000) for x,y in q]
u=zk.maske(m,P((520,480),(420,650),(700,400),(560,740)),P((835,560),(780,300),(330,690),(567,900),(200,500)));u.save(K+'ust.png')
s=zk.maske(m,P((520,480),(835,540),(330,700),(790,290),(620,790)),P((567,900),(200,500),(950,500),(560,120)));s.save(K+'yigin.png')
t=zk.maske(m,P((520,480),(567,900),(200,500),(950,500),(560,60)),P((1200,500),(60,100),(60,900)));t.save(K+'tabak.png')
d=zk.derin(m);d.convert('L').save(K+'derin.png')
S=Image.new('RGB',(1500,1000));[S.paste(x.convert('RGB').resize((750,500)),(i%2*750,i//2*500)) for i,x in enumerate([u,s,t,d])];S.save('/tmp/ey/fab/g/x1.png')
