"""Klima: paslı dış ünite fotoğrafı (Pexels fe45f8fc); üstündeki marka yazısı silinir."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import cv2,numpy as np,foto
from PIL import Image
im=foto.ac('fe45f8fc').convert('RGB');im=im.resize((3000,2000),Image.LANCZOS);a=np.asarray(im)[:,:,::-1].copy();m=np.zeros(a.shape[:2],np.uint8);m[428:486,1880:2052]=255
a=cv2.inpaint(a,m,9,cv2.INPAINT_TELEA);im=Image.fromarray(a[:,:,::-1]);M=foto.R+'/media/klima/'
im.resize((1900,1267),Image.LANCZOS).save(M+'dis.webp',quality=66,method=6);im.crop((700,200,2300,1800)).resize((900,900),Image.LANCZOS).save(M+'dis-m.webp',quality=64,method=6)
