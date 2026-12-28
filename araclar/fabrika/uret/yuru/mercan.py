from PIL import Image,ImageDraw,ImageFilter,ImageChops
import os
M='/home/user/emreyukseltr.github.io/media/balikci/b-mercan.webp'
r=Image.open('/tmp/ey/yr/mercan0.png').convert('RGBA');w,h=r.size
P=[(395,270),(418,257),(467,238),(510,225),(547,216),(587,211),(667,209),(690,215),(717,203),(767,193),(827,182),(880,179),(905,178),(905,270)]
m=Image.new('L',(w*4,h*4),255);ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in P],fill=0);m=m.resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))
r.putalpha(ImageChops.multiply(r.getchannel('A'),m));r=r.crop(r.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox());r.save(M,quality=82,method=6);print(r.size,os.path.getsize(M)//1024)
z=Image.new('RGB',r.size,(198,214,220));z.paste(r,(0,0),r);z.resize((1500,round(1500*r.height/r.width))).save('/tmp/ey/yr/t4.png')
