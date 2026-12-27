# derinlik: python3 dr.py in.png out.webp [w]
import sys;sys.path.insert(0,'/tmp/ey/zk')
import zk,numpy as np
from PIL import Image,ImageFilter
im=Image.open(sys.argv[1]).convert('RGB');d=zk.derin(im);d=d if isinstance(d,Image.Image) else Image.fromarray(np.asarray(d));print(d.size,d.mode,d.getextrema());d.convert('L').save(sys.argv[2])
