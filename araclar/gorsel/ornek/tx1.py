from PIL import Image,ImageDraw,ImageFilter
from kes import kirp
im=Image.open('tx/ust.jpg').convert('RGB').crop((560,600,1360,1360))
P=[(552,66),(585,60),(622,68),(655,88),(688,122),(712,160),(730,200),(737,236),(730,266),(716,290),(690,316),(655,345),(610,378),(596,392),(560,426),(500,470),(440,524),(380,578),(330,618),(290,648),(255,670),(238,681),(215,674),(180,655),(140,622),(108,584),(84,545),(71,508),(74,486),(88,462),(100,438),(130,408),(180,374),(230,330),(290,282),(340,238),(390,196),(388,170),(400,170),(412,186),(440,150),(480,112),(520,82)]
m=Image.new('L',(im.width*2,im.height*2),0);ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in P],fill=255);m=m.resize(im.size,3).filter(ImageFilter.GaussianBlur(1.2))
im.putalpha(m);r=im.rotate(-38.5,3,expand=True);r=kirp(r);print(r.size)
g=Image.new('RGBA',(r.width+24,r.height+24),(0,0,0,0));s=Image.new('L',g.size,0);s.paste(r.getchannel('A'),(14,18));s=s.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.6));g.putalpha(s);g.alpha_composite(r,(10,6));g=g.resize((336,round(g.height*336/g.width)),3);g.save('tx/oto.webp',quality=86,method=6);print(g.size)
o=Image.new('RGB',(1500,900),(60,60,56));o.paste(g.resize((672,g.height*2)),(0,0),g.resize((672,g.height*2)))
o.paste(g.resize((112,g.height//3)),(20,320),g.resize((112,g.height//3)))
for i,f in enumerate(('levha','sari','vip')):
    a=Image.open('tx/%s.jpg'%f);print(f,a.size);a.thumbnail((495,480));o.paste(a,(i*500,420))
o.save('k8.png')
