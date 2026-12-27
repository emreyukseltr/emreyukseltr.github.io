# buyut.py girdi çıktı [...]: Real-ESRGAN x2 (yerelde)
import sys,torch,time,numpy as np
import torch.nn as nn,torch.nn.functional as F
from PIL import Image
torch.set_grad_enabled(False);torch.set_num_threads(4)
class D(nn.Module):
    def __init__(s,n=64,g=32):
        super().__init__();s.conv1=nn.Conv2d(n,g,3,1,1);s.conv2=nn.Conv2d(n+g,g,3,1,1);s.conv3=nn.Conv2d(n+2*g,g,3,1,1);s.conv4=nn.Conv2d(n+3*g,g,3,1,1);s.conv5=nn.Conv2d(n+4*g,n,3,1,1)
    def forward(s,x):
        l=lambda v:F.leaky_relu(v,.2);a=l(s.conv1(x));b=l(s.conv2(torch.cat((x,a),1)));c=l(s.conv3(torch.cat((x,a,b),1)));d=l(s.conv4(torch.cat((x,a,b,c),1)));return s.conv5(torch.cat((x,a,b,c,d),1))*.2+x
class R(nn.Module):
    def __init__(s):super().__init__();s.rdb1=D();s.rdb2=D();s.rdb3=D()
    def forward(s,x):return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
class N(nn.Module):
    def __init__(s):
        super().__init__();c=lambda a,b:nn.Conv2d(a,b,3,1,1);s.conv_first=c(12,64);s.body=nn.Sequential(*[R() for _ in range(23)]);s.conv_body=c(64,64);s.conv_up1=c(64,64);s.conv_up2=c(64,64);s.conv_hr=c(64,64);s.conv_last=c(64,3)
    def forward(s,x):
        l=lambda v:F.leaky_relu(v,.2);f=s.conv_first(F.pixel_unshuffle(x,2));f=f+s.conv_body(s.body(f));f=l(s.conv_up1(F.interpolate(f,scale_factor=2)));f=l(s.conv_up2(F.interpolate(f,scale_factor=2)));return s.conv_last(l(s.conv_hr(f)))
n=N();w=torch.load('/tmp/ey/mm/esr/x2.pth',map_location='cpu',weights_only=True);n.load_state_dict(w.get('params_ema',w));n=n.eval().to(memory_format=torch.channels_last)
for a,b in zip(sys.argv[1::2],sys.argv[2::2]):
    t=time.time();x=torch.from_numpy(np.asarray(Image.open(a).convert('RGB')).copy()).permute(2,0,1)[None].float()/255
    with torch.autocast('cpu',dtype=torch.bfloat16):y=n(x.to(memory_format=torch.channels_last))
    Image.fromarray((y[0].float().clamp(0,1).permute(1,2,0).numpy()*255+.5).astype('u1')).save(b);print(b,round(time.time()-t),'sn',flush=True)
