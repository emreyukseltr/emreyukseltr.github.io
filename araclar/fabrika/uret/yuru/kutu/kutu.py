# kutu(D, sol, sag, zemin, tavan): fotoğraftaki köşe çizgilerinden düzlemler (1/z = a+bx+cy) · tasi(Y,dz,dy): aynı mekân, ileri/yukarı taşınmış kamera · dik(Y): dikey kesit
F=.46630766;IA=1.75
def kutu(D,sol=None,sag=None,zemin=None,tavan=None,vx=.5,vy=.5):
    k=1/D;Y=[[k,0,0]]
    if sol is not None:Y.append([k*vx/(vx-sol),-k/(vx-sol),0])
    if sag is not None:Y.append([-k*vx/(sag-vx),k/(sag-vx),0])
    if zemin is not None:Y.append([-k*vy/(zemin-vy),0,k/(zemin-vy)])
    if tavan is not None:Y.append([k*vy/(vy-tavan),0,-k/(vy-tavan)])
    return Y
def tasi(Y,dz,dy=0):
    o=[]
    for a,b,c in Y:
        nx=b/2/(F*IA);ny=-c/2/F;nz=a+b/2+c/2;q=1/(1-ny*dy-nz*dz);nx*=q;ny*=q;nz*=q
        B=nx*2*F*IA;C=-ny*2*F;o.append([nz-B/2-C/2,B,C])
    return o
def dik(Y):return [[a+b*.3,b*.4,c] for a,b,c in Y]
def genis(Y,g):return [[a+b*(1-g)/2+c*(1-g)/2,b*g,c*g] for a,b,c in Y]
def yuv(Y):return [[round(v,4) for v in y] for y in Y]
SOKAK=kutu(1.97,.226,.787,.86);AVLU=kutu(2.87,.335,.68,.675);ODA=kutu(2.95,.265,.755,.74,.13);ISK=kutu(2.44,zemin=.69);SALON=kutu(1.97,.33,.68,.74,.2)
def egik(D,p,q,vx,vy):
    """arka duvardaki p ve q noktalarından, kaçış noktasına uzanan düzlem"""
    k=1/D;a1,b1=p[0]-vx,p[1]-vy;a2,b2=q[0]-vx,q[1]-vy;d=a1*b2-a2*b1;b=k*(b2-b1)/d;c=k*(a1-a2)/d;return [-b*vx-c*vy,b,c]
_v=(.51,.455);SALON=[[1/1.97,0,0]]+[kutu(1.97,sol=.322,vx=_v[0])[1],kutu(1.97,sag=.688,vx=_v[0])[1],kutu(1.97,zemin=.775,vy=_v[1])[1],egik(1.97,(.322,.28),(.503,.04),*_v),egik(1.97,(.503,.04),(.688,.28),*_v)]
_r=(.5,.517);_x=lambda x,y:((x-.13)/.87,(y-.07)/.87);_P=[_x(*p) for p in((.326,.29),(.42,.13),(.565,.07),(.70,.13),(.775,.30))]
ODA2=[[1/2.8,0,0],kutu(2.8,sol=_P[0][0],vx=.5)[1],kutu(2.8,sag=_P[4][0],vx=.5)[1],kutu(2.8,zemin=.776,vy=_r[1])[1]]+[egik(2.8,_P[i],_P[i+1],*_r) for i in range(4)]
TERAS=[[1/9,0,0],[-1.355*.385,0,1.355]];PARAPET=(.58,.615,1/1.78)
