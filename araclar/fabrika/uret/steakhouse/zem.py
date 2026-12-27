# zem.py derinlik.png x y0 y1 [ufuk] : zemin noktalarından yakin/uzak ayarı (H=1 birim, F=tan(aci/2)=1)
import sys,numpy as np
from PIL import Image
d=np.asarray(Image.open(sys.argv[1]).convert('L'),'f4')/255;H,W=d.shape;x,y0,y1=[float(v) for v in sys.argv[2:5]];yh=float(sys.argv[5]) if len(sys.argv)>5 else 0
Y=np.linspace(y0,y1,24);D=np.array([d[min(H-1,int(v*H)),int(x*W)-3:int(x*W)+4].mean() for v in Y]);yy=1-2*Y
b,a=np.polyfit(D,yy,1);A=(yh-a);B=-b;print(sys.argv[1].split('/')[-1],'artık',round(float(np.abs(a+b*D-yy).max()),3),'yakin/H',round(1/(A+B),3),'uzak/H',round(1/A,3) if A>0 else ('eksi',round(A,3)))
