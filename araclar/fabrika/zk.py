# yerel görüntü araçları: kes() nesneyi arka plandan ayırır, maske() noktayla bölge seçer (SAM 2.1), derin() derinlik haritası
import numpy as np,onnxruntime as o,os,hashlib
from PIL import Image,ImageOps,ImageFilter
Z='/tmp/ey/zk/';_S={}
M=np.array([.485,.456,.406],'f4');SD=np.array([.229,.224,.225],'f4')
def S(f):
    if f not in _S:
        q=o.SessionOptions();q.intra_op_num_threads=4;_S[f]=o.InferenceSession(Z+f,q)
    return _S[f]
def ac(f):return ImageOps.exif_transpose(Image.open(f)).convert('RGB') if isinstance(f,str) else f.convert('RGB')
def X(im,w,h):return ((np.asarray(im.resize((w,h),Image.BICUBIC),'f4')/255-M)/SD).transpose(2,0,1)[None].astype('f4')
def kes(f,kenar=0):
    """RGBA döner; saydamlık BiRefNet'ten"""
    im=ac(f);y=S('kes/model.onnx').run(None,{'input_image':X(im,1024,1024)})[0][0,0];y=1/(1+np.exp(-y)) if y.min()<-.01 or y.max()>1.01 else y
    a=Image.fromarray((y*255).clip(0,255).astype('u1')).resize(im.size,Image.BICUBIC)
    rgb=np.asarray(im,'f4');al=np.asarray(a,'f4')/255
    # kenar rengi temizliği: yarı saydam piksellere içerideki rengi yay
    w=(al>.95).astype('f4');import cv2
    r=max(3,int(max(im.size)/300));k=(2*r+1,2*r+1);n=cv2.blur(rgb*w[...,None],k);d=cv2.blur(w,k)[...,None];ic=np.where(d>.02,n/np.maximum(d,1e-3),rgb);t=(al>.95)[...,None]
    out=np.where(t,rgb,ic*(1-al[...,None])+rgb*al[...,None]) if not kenar else np.where(t,rgb,ic)
    q=Image.fromarray(np.dstack([out.clip(0,255),al*255]).astype('u1'),'RGBA');return q.crop(a.point(lambda v:255 if v>12 else 0).getbbox())
_E={}
def _emb(im):
    h=hashlib.md5(im.resize((64,64)).tobytes()+str(im.size).encode()).hexdigest()
    if h not in _E:_E[h]=S('sam/vision_encoder.onnx').run(None,{'pixel_values':X(im,1024,1024)})
    return _E[h]
def maske(f,art,eksi=(),kutu=None,hangi=None,yum=1.2):
    """art/eksi: 0-1 arası (x,y) noktalar; 'L' maske döner"""
    im=ac(f);e=_emb(im);P=[(x*1024,y*1024) for x,y in list(art)+list(eksi)];L=[1]*len(art)+[0]*len(eksi)
    B=np.zeros((1,0,4),'f4') if kutu is None else np.array([[[v*1024 for v in kutu]]],'f4')
    r=S('sam/prompt_encoder_mask_decoder.onnx').run(None,{'input_points':np.array([[P]],'f4').reshape(1,1,-1,2),'input_labels':np.array([[L]],'i8').reshape(1,1,-1),'input_boxes':B,'image_embeddings.0':e[0],'image_embeddings.1':e[1],'image_embeddings.2':e[2]})
    i=int(np.argmax(r[0][0,0])) if hangi is None else hangi;m=r[1][0,0,i]
    import cv2
    m=cv2.resize(m,im.size,interpolation=cv2.INTER_CUBIC);k=1/(1+np.exp(-m*yum));return Image.fromarray((k*255).astype('u1'))
def derin(f,uzun=1036):
    """0-255: açık = yakın"""
    im=ac(f);s=uzun/max(im.size);w,h=[max(14,round(v*s/14)*14) for v in im.size];d=S('derin/model.onnx').run(None,{'pixel_values':X(im,w,h)})[0][0]
    d=(d-d.min())/(d.max()-d.min());return Image.fromarray((d*255).astype('u1')).resize(im.size,Image.BICUBIC)
def birles(*m):
    a=np.zeros_like(np.asarray(m[0]))
    for x in m:a=np.maximum(a,np.asarray(x))
    return Image.fromarray(a)
def cikar(a,*b):
    a=np.asarray(a,'f4')
    for x in b:a=a*(1-np.asarray(x,'f4')/255)
    return Image.fromarray(a.astype('u1'))
