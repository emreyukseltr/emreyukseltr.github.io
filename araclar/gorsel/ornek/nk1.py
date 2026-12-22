from kes import *
O=lambda f:Image.open('nk/%s.jpg'%f).convert('RGB')
s2=O('set2');R={}
R['ucl']=sel(s2.crop((1292,300,3120,1200)),180);R['iki']=sel(s2.crop((3150,320,4480,1160)),180);R['tek']=sel(s2.crop((180,460,1366,1530)),180)
R['yat']=sel(O('yat'),247);R['tky']=sel(O('tky'),247).transpose(0)
R['gar']=sel(O('gar'),238);R['buz']=sel(O('buz'),243)
def dik(im,k,r=10,w=500):
    c=im.crop(k);h=round(w*c.height/c.width);c=c.resize((w,h),3);m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).rounded_rectangle((1,1,w*2-2,h*2-2),r*2,fill=255);return yumusat(c,m.resize((w,h),3),False)
R['cam']=dik(O('cam'),(190,205,1037,1378),12);R['kit']=dik(O('kit'),(3612,245,4678,2068),2)
def kap(im,w=900,a=205,b=250):
    im=im.resize((w,round(im.height*w/im.width)),3);m=np.asarray(im).min(2).astype('f4');return yumusat(im,Image.fromarray((np.clip((b-m)/(b-a),0,1)*255).astype('u1')))
R['mas']=kap(O('mas'));R['bis']=kap(O('bis'))
u=sel(O('tv1'),247);t=O('tv2').resize((560,380),3)
ta=np.asarray(t).astype('f4');m=ta.min(2);al=np.clip((250-m)/45,0,1)
# ekran: koyu cam, hafif yansıma
x0,y0,x1,y1=[int(v*560/1673) for v in(62*3.79,48*3.79,392*3.79,235*3.79)]
yy,xx=np.mgrid[0:380,0:560];gl=18+30*np.clip((xx-yy*1.2-60)/260,0,1)*np.clip((420-xx+yy*.4)/200,0,1)
ic=(xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1)&(m>120)
for c,k in enumerate((1,1.06,1.18)):ta[...,c]=np.where(ic,gl*k,ta[...,c])
al=np.where(ic,1,al);tv=yumusat(Image.fromarray(ta.astype('u1')),Image.fromarray((al*255).astype('u1')))
u=kirp(u);tv=kirp(tv);T=Image.new('RGBA',(u.width,u.height+tv.height-30),(0,0,0,0));T.alpha_composite(u,(0,T.height-u.height));T.alpha_composite(tv,((u.width-tv.width)//2+40,0));R['tv']=T
h=O('hal');k=3.822;P=[(1631,800),(1634,786),(1642,776),(1656,770),(1770,744),(1888,717),(1903,720),(1913,731),(1918,747),(1916,763),(1906,776),(1800,811),(1690,845),(1674,848),(1652,843),(1637,828)]
m=Image.new('L',h.size,0);ImageDraw.Draw(m).polygon([((x-1447)*k,(y-612)*k) for x,y in P],fill=255);m=m.filter(ImageFilter.GaussianBlur(1.6))
R['hal']=yumusat(h,m,False).rotate(-15.5,3,expand=True)
R['bit']=sel(O('bit').crop((150,150,1210,1540)),243,500);R['kol']=sel(O('kol'),248,500)
o=Image.new('RGB',(1500,900),(210,169,116));x=y=0
for n,r in R.items():
    r=kirp(r);w=360 if r.width>r.height*.8 else 220;r=r.resize((w,round(r.height*w/r.width)),3);r.save('nkc/%s.webp'%n,quality=80,method=6);print(n,r.size,round(r.width/r.height,3))
    q=r.resize((r.width*2//3,r.height*2//3))
    if x+q.width>1500:x=0;y+=300
    o.paste(q,(x,y),q);x+=q.width+12
o.save('k3.png')
