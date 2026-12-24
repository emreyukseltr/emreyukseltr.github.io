"""Halı desenleri: her piksel bir düğüm. python3 uret/hali_desen.py <çıktı klasörü> -> usak.png kilim.png krem.png yun.png"""
import numpy as np,sys
from PIL import Image
R=dict(k=(134,33,27),K=(98,22,20),i=(27,45,82),I=(17,28,54),f=(232,218,186),o=(203,139,44),y=(58,104,92),s=(33,20,17),p=(196,96,66),g=(142,164,170))
KANCA=["XXXX..","X..X..","X.XX..","X.....","XXXXXX"]
YILDIZ=["...X.X...","..XX.XX..",".XXXXXXX.","XXX.o.XXX",".X.ooo.X.","XXX.o.XXX",".XXXXXXX.","..XX.XX..","...X.X..."]
ESSE=["XXXX.","X....","XXXX.","...X.","XXXX."]
TARAK=["X.X.X.X","XXXXXXX","..XXX..","XXXXXXX","X.X.X.X"]
class H:
    def __init__(s,w,h,z):s.w,s.h=w,h;s.a=np.zeros((h,w,3),'u1');s.a[:]=R[z];s.y,s.x=np.mgrid[0:h,0:w]
    def m(s,M,c):s.a[M]=R[c]
    def don(s,x,y,g,c,o=None):
        n=len(g);w=len(g[0])
        for j,l in enumerate(g):
            for i,ch in enumerate(l):
                X=x-w//2+i;Y=y-n//2+j
                if 0<=X<s.w and 0<=Y<s.h and ch!='.':s.a[Y,X]=R[o if ch=='o' and o else c]
def ters(g,a):
    g=[list(x) for x in g]
    if a&1:g=[x[::-1] for x in g]
    if a&2:g=g[::-1]
    if a&4:g=[list(x) for x in zip(*g)]
    return [''.join(x) for x in g]
def usak(w=196,h=300):
    t=H(w,h,'k');x,y=t.x,t.y;d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))# kenara uzaklık
    kos=np.where((np.minimum(x,w-1-x)<np.minimum(y,h-1-y)),y,x)# kenar boyunca
    t.m(d<2,'s');t.m((d>=2)&(d<7),'f');t.m((d>=2)&(d<7)&(((kos+d)//4)%2==0),'k');t.m(d==7,'s')
    t.m((d>7)&(d<34),'f');t.m((d>7)&(d<34),'i')
    t.m((d>=34)&(d<36),'s');t.m((d>=36)&(d<43),'o');e=np.abs(((kos-2)%8)-4)+np.abs(d-39);t.m((d>=36)&(d<43)&(e<3),'k');t.m((d>=36)&(d<43)&(e<1),'f');t.m((d>=43)&(d<45),'s')
    # ana bordür: sekizgenler ve yıldızlar
    def sek(cx,cy,r,c):
        q=np.maximum(np.maximum(abs(x-cx),abs(y-cy)),(abs(x-cx)+abs(y-cy))*.72);t.m(q<=r,c)
    def bord(cx,cy,n):
        a,b=[('f','k'),('p','f'),('f','y'),('o','i')][n%4];sek(cx,cy,10.5,'s');sek(cx,cy,9.5,a);sek(cx,cy,6.6,b);t.don(cx,cy,YILDIZ,'f' if b!='f' else 'k','o')
    yo=21;nX=6;nY=10;xs=[round(yo+(w-1-2*yo)*k/nX) for k in range(nX+1)];ys=[round(yo+(h-1-2*yo)*k/nY) for k in range(nY+1)]
    for k,X in enumerate(xs):bord(X,yo,k);bord(X,h-1-yo,k)
    for k,Y in enumerate(ys):bord(yo,Y,k);bord(w-1-yo,Y,k)
    for k in range(nX):
        X=(xs[k]+xs[k+1])//2
        for Y in(yo,h-1-yo):
            for s in(-7,0,7):t.don(X,Y+s,["..X..",".XXX.","XX.XX",".XXX.","..X.."],'g' if s else 'o')
    for k in range(nY):
        Y=(ys[k]+ys[k+1])//2
        for X in(yo,w-1-yo):
            for s in(-7,0,7):t.don(X+s,Y,["..X..",".XXX.","XX.XX",".XXX.","..X.."],'g' if s else 'o')
    ic=d>=45;cx=(w-1)/2
    # köşe üçgenleri
    c=np.abs(x-cx)*1.05+np.abs(y-(h-1)/2);T=c.max()
    ko=ic&((np.minimum(x,w-1-x)-45)+(np.minimum(y,h-1-y)-45)<34);t.m(ko,'y');ko2=ic&((np.minimum(x,w-1-x)-45)+(np.minimum(y,h-1-y)-45)<30);t.m(ko2,'f');ko3=ic&((np.minimum(x,w-1-x)-45)+(np.minimum(y,h-1-y)-45)<26);t.m(ko3,'i')
    for sx in(0,1):
        for sy in(0,1):
            X=54 if not sx else w-1-54;Y=54 if not sy else h-1-54;t.don(X,Y,YILDIZ,'o','f')
    # üç göbek
    def gob(cy,r,z):
        q=np.abs(x-cx)+np.abs(y-cy);q=np.floor(q/3)*3
        for a,c in((r+6,'s'),(r+3,'f'),(r,z),(r-9,'f'),(r-12,'k'),(r-24,'s'),(r-27,'o'),(r-33,'i')):t.m(ic&(q<=a),c)
        t.don(int(round(cx)),int(cy),YILDIZ,'f','k')
        n=int((r+6)//9)
        for k in range(n+1):# kancalar
            for sx in(-1,1):
                for sy in(-1,1):
                    X=cx+sx*(r+9-k*9+3);Y=cy+sy*(k*9+1)
                    if abs(X-cx)>2 and 48<X<w-49 and abs(Y-(h-1)/2)<92 and not(abs(X-cx)<16 and abs(cy-(h-1)/2)<70 and abs(Y-cy)>22) and not(abs(X-cx)<16 and abs(Y-(h-1)/2)<52 and abs(cy-(h-1)/2)>10):t.don(int(round(X)),int(round(Y)),ters(KANCA,(1 if sx>0 else 0)^1|(0 if sy>0 else 2)),'f')
        for k in range(1,4):
            for sx in(-1,1):
                for sy in(-1,1):t.don(int(round(cx+sx*(r-5-k*7))),int(cy+sy*(k*7)),["X.X",".X.","X.X"],'f' if z!='f' else 'k')
    H2=(h-1)/2;gob(H2-71,26,'y');gob(H2+71,26,'y');gob(H2,33,'i')
    for sx in(-1,1):# boşluk dolguları
        for sy in(-1,1):
            t.don(int(cx+sx*41),int(H2+sy*36),YILDIZ,'o','f');t.don(int(cx+sx*46),int(H2+sy*50),TARAK,'f');t.don(int(cx+sx*30),int(H2+sy*32),['..X..','.XXX.','XXXXX','.XXX.','..X..'],'g')
            t.don(int(cx+sx*45),int(H2+sy*24),["..X..",".XXX.","XX.XX",".XXX.","..X.."],'f')
    return t.a
def kilim(w=120,h=180):
    t=H(w,h,'f');x,y=t.x,t.y;B=[('f','s'),('p','f'),('i','o'),('f','k'),('o','s'),('y','f'),('k','f')]
    b=0;yy=0
    while yy<h:
        z,c=B[b%7];n=[18,6,24,10,18,6,26][b%7];M=(y>=yy)&(y<yy+n);t.m(M,z);q=np.abs((x%20)-9.5)+np.abs(y-yy-n/2+.5)
        q=np.floor(q/2)*2
        if n>12:t.m(M&(q<n*.46),c);t.m(M&(q<n*.24),z)
        else:t.m(M&(((x//5)+(y-yy)//3)%2==0),c)
        t.m((y==yy),'s');yy+=n;b+=1
    return t.a
def cubuk(w=150,h=225,z='f',c='s'):
    t=H(w,h,z);x,y=t.x,t.y;q=np.abs(((x+y)%26)-13);q2=np.abs(((x-y)%26)-13);t.m((q<1.2)|(q2<1.2),c);return t.a
def yay(w=150,h=225):
    t=H(w,h,'f');x,y=t.x,t.y;C=[(0,h,'y',118),(0,h,'f',100),(0,h,'o',94),(0,h,'f',62),(0,h,'i',56),(w,0,'p',104),(w,0,'f',84),(w,0,'i',78),(w,0,'g',52),(w,0,'f',30),(w,0,'k',24)]
    for cx,cy,c,r in C:t.m(np.hypot(x-cx,y-cy)<r,c)
    return t.a
if __name__=='__main__':
    o=sys.argv[1].rstrip('/')+'/'
    for ad,a in(('usak',usak()),('kilim',kilim()),('krem',cubuk()),('yay',yay())):Image.fromarray(a).save(o+ad+'.png')
