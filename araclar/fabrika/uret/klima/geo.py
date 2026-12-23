import numpy as np,json
W,H=2250,1502;c=np.array([W/2,H/2]);v1=np.array([-52,533.]);v2=np.array([3723,428.])
f=np.sqrt(-np.dot(v1-c,v2-c));n=lambda v:v/np.linalg.norm(v)
e1=n(np.array([*(v1-c)/f,1]));e2=n(np.array([*(v2-c)/f,1]));e2=n(e2-e1*e1.dot(e2));up=n(np.cross(e1,e2));up=up if up[1]<0 else -up
isin=lambda u,v:np.array([(u-c[0])/f,(v-c[1])/f,1.])
P=f/365*isin(1990,410);D=P@e2
def duvar(u,v):r=isin(u,v);return r*D/(r@e2)
q=duvar(1700,905);h=-(q@up)
def iz(p):return (f*p[0]/p[2]+c[0],f*p[1]/p[2]+c[1])
if __name__=='__main__':
    print('f',f,'mm',f/W*36,'D',D,'h',h);
    for ad,(u,v) in dict(raf=(2100,460),tavan=(1500,60),komodin=(1700,765)).items():print(ad,'yükseklik',duvar(u,v)@up+h)
    # pencere duvarı: P·e1 = E ; zemin köşesi
    for (u,v) in((1230,720),(200,840)):
        r=isin(u,v);p=r*(-h)/(r@up);print('pencere dibi e1',p@e1,'e2',p@e2,'Z',p[2])
