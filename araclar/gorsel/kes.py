from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np
def yumusat(im,al,ayir=True):
    a=np.asarray(im.convert('RGB')).astype('f4');k=np.asarray(al).astype('f4')/255
    if ayir:
        kk=np.maximum(k,.25)[...,None];a=np.clip((a-(1-k[...,None])*255)/np.where(k[...,None]>.25,kk,1),0,255)
    return Image.fromarray(np.dstack([a,k*255]).astype('u1'),'RGBA')
def sel(im,esik=245,w=900,kapali=False,nesne=None):
    """beyaz zemini kenardan doldurarak siler"""
    im=im.convert('RGB');s=w/im.width;im=im.resize((w,round(im.height*s)),3)
    m=np.asarray(im).min(2);b=Image.fromarray(((m>=esik)*255).astype('u1'))
    if kapali: bg=b
    else:
        c=Image.new('L',(b.width+2,b.height+2),255);c.paste(b,(1,1));ImageDraw.floodfill(c,(0,0),128)
        bg=c.crop((1,1,b.width+1,b.height+1)).point(lambda v:255 if v==128 else 0)
    al=ImageChops.invert(bg).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9))
    return yumusat(im,al)
def kirp(r):
    b=r.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();return r.crop(b)
