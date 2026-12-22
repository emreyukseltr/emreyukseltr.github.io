from kes import *
O=lambda f:Image.open('nk/%s.jpg'%f).convert('RGB')
def kay(n,r,w=None):
    r=kirp(r);w=w or (360 if r.width>r.height*.8 else 220);r=r.resize((w,round(r.height*w/r.width)),3);r.save('nkc/%s.webp'%n,quality=82,method=6);print(n,r.size,round(r.width/r.height,3));return r
s2=O('set2');G=[]
for n,k,(W,H),L in(('ucl',(1292,300,3120,1200),(900,443),[(0,306),(65,314),(232,349),(860,296),(900,290)]),('iki',(3150,320,4480,1160),(900,568),[(0,386),(48,394),(520,460),(835,418),(900,408)]),('tek',(180,460,1366,1530),(560,505),[(0,362),(38,366),(330,408),(545,342),(560,338)])):
    im=s2.crop(k).resize((W,H),3)
    if n=='ucl':ImageDraw.Draw(im).rectangle((0,150,32,443),fill='white')
    a=np.asarray(im);m=a.min(2);yy,xx=np.mgrid[0:H,0:W];c=np.interp(np.arange(W),*zip(*L))
    im=Image.fromarray(np.where(((yy>c[None])&(m>62))[...,None],255,a).astype('u1'))
    G.append(kay(n,sel(im,180,W)))
def kap(im,w=900,a=205,b=250):
    im=im.resize((w,round(im.height*w/im.width)),3);m=np.asarray(im).min(2).astype('f4');return yumusat(im,Image.fromarray((np.clip((b-m)/(b-a),0,1)*255).astype('u1')))
G.append(kay('bit',kap(O('bit').crop((150,150,1210,1540)),600,215,247),300))
h=O('hal');k=3.822;P=[(1632,800),(1635,787),(1643,778),(1656,772),(1770,746),(1888,719.5),(1902,723),(1909,733),(1913,747),(1911,760),(1903,772),(1800,808),(1690,842),(1674,845),(1653,840),(1638,826)]
m=Image.new('L',h.size,0);ImageDraw.Draw(m).polygon([((x-1447)*k,(y-612)*k) for x,y in P],fill=255);m=m.filter(ImageFilter.GaussianBlur(1.6))
G.append(kay('hal',yumusat(h,m,False).rotate(-15.5,3,expand=True)))
t=Image.open('nkc/tv.webp').convert('RGBA');a=np.asarray(t).copy();H=t.height
bw=(a[...,:3].min(2)>200);bw[:int(H*.8)]=False;a[...,3]=np.where(bw,0,a[...,3]);t=Image.fromarray(a);t.save('nkc/tv.webp',quality=82,method=6);G.append(t)
# kamyonlar: ic duvar kontrplak
tah=O('tahta');tah=tah.rotate(90,expand=True)
def kasa(n,r,ic,w):
    s=w/r.width;r=r.resize((w,round(r.height*s)),3);x0,y0,x1,y1=[round(v*s) for v in ic];W,H=x1-x0,y1-y0
    pw=round(H*1.15);d=Image.new('RGB',(W,H));x=0;i=0
    while x<W:
        q=tah.resize((pw,round(tah.height*pw/tah.width)),3);q=q.crop((0,(q.height-H)//2 if q.height>H else 0,pw,(q.height-H)//2+H)) if q.height>=H else q.resize((pw,H))
        d.paste(q if i%2 else q.transpose(0),(x,0));x+=pw;i+=1
    f=np.asarray(d).astype('f4');yy,xx=np.mgrid[0:H,0:W];
    g=.80-.30*np.exp(-yy/(H*.13))-.28*np.exp(-(H-yy)/(H*.05))-.32*np.exp(-xx/(H*.12))-.32*np.exp(-(W-xx)/(H*.12))
    ek=np.minimum(xx%pw,pw-xx%pw);g=g-.22*(ek<1.6)
    # baglama raylari
    for ry in(.36,.70):
        z=np.abs(yy-H*ry);b=z<H*.016;f=np.where(b[...,None],[176,178,180],f);g=np.where(b,.78-.2*((xx%round(H*.09))<H*.03),g);g=np.where((yy-H*ry>=H*.016)&(yy-H*ry<H*.034),g*.7,g)
    d=Image.fromarray(np.clip(f*g[...,None],0,255).astype('u1'));r.paste(d.convert('RGBA'),(x0,y0));b=r.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();r=r.crop(b);r.save('nkc/%s.webp'%n,quality=80,method=6)
    print(n,r.size,'ic',(x0-b[0],y0-b[1],x1-b[0],y1-b[1]));return r
k1=O('k1');r=sel(k1,250,1600);s=1600/2564
K=[kasa('kamyon0',r,[(v)*s for v in(300+(592-570)*3.323,200+(750-720)*3.323,300+(964-570)*3.323,200+(924-720)*3.323)],1300)] if 0 else []
def ic1(L,ox,oy,dx,dy,k,s):return [((L[0]-dx)*k+ox)*s,((L[1]-dy)*k+oy)*s,((L[2]-dx)*k+ox)*s,((L[3]-dy)*k+oy)*s]
def tam(n,r,ic,w):kk=w/r.width;return kasa(n,r,ic,w)
K.append(kasa('kamyon0',r,ic1((592,750,964,924),300,200,570,720,3.323,s),1100))
r=sel(O('k2'),253,1600);s=1600/2421;i=ic1((1344,815,1774,978),120,300,1195,800,3.667,s);r=r.transpose(0);i=[1600-i[2],i[1],1600-i[0],i[3]];K.append(kasa('kamyon1',r,i,1300))
im=O('k3');z=2720/2576;a=np.asarray(im).copy();mn=a.min(2);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];X=xx/z;Y=yy/z
tk=np.zeros(mn.shape,bool)
for cx,cy,q in((400,1107,66),(873,1108,69),(1640,1113,69),(1817,1113,70),(1993,1113,69)):tk|=(X-cx)**2+(Y-cy)**2<q*q
sil=((mn>232)&(Y>1000))|(Y>1141)
sil&=~tk;sil|=(Y<700)&(mn>238)&(X<612)
a[sil]=255;r=sel(Image.fromarray(a),250,1700);al=np.asarray(r).copy();q=np.asarray(Image.fromarray((sil*255).astype('u1')).resize(r.size,3));al[...,3]=np.minimum(al[...,3],255-q);r=Image.fromarray(al).transpose(0)
s=1700/2720*z;i=[v*s for v in(626,673,2396,1004)];i=[1700-i[2],i[1],1700-i[0],i[3]];K.append(kasa('kamyon2',r,i,1600))
o=Image.new('RGB',(1500,1000),(210,169,116));x=0
for g in G:
    q=g.resize((g.width*2//3,g.height*2//3));o.paste(q,(x,0),q);x+=q.width+8
o.paste(K[0].resize((700,K[0].height*700//K[0].width)),(0,310),K[0].resize((700,K[0].height*700//K[0].width)));q=K[1].resize((780,K[1].height*780//K[1].width));o.paste(q,(715,310),q);q=K[2].resize((1200,K[2].height*1200//K[2].width));o.paste(q,(0,690),q);o.save('k3.png')
