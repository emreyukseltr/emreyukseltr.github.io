# genis.py foto çıkış.png [kare] : fotoğrafı geniş bir tuvalin ortasına koyar, çevresini aynalı-bulanık doldurur (klein tamamlasın)
import sys,numpy as np
from PIL import Image,ImageFilter
a=Image.open(sys.argv[1]).convert('RGB');W=H=768;w=512;h=round(512*a.height/a.width);q=a.resize((w,h),Image.LANCZOS);x=(W-w)//2;y=(H-h)//2
A=np.asarray(q);X=np.abs((np.arange(W)-x)%(2*w)-0);X=np.where(X<w,X,2*w-1-X);Y=(np.arange(H)-y)%(2*h);Y=np.where(Y<h,Y,2*h-1-Y)
r=Image.fromarray(A[Y][:,X]).filter(ImageFilter.GaussianBlur(9));r.paste(q,(x,y));r.save(sys.argv[2])
