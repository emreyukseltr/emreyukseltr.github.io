# python3 -I bul.py ad N "serbest sorgu | ikinci sorgu" : IDF ağırlıklı arama + önizleme
import sys,os,re,math,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import al
B=al.B;Z=al.Z
F=B+'kok.pkl'
def kok(w):
    for s in ('ings','ing','ies','es','ed','s'):
        if w.endswith(s) and len(w)-len(s)>=4:return w[:-len(s)]
    return w
if os.path.exists(F):ix,uz=pickle.load(open(F,'rb'))
else:
    C=pickle.load(open(B+'cap.pkl','rb'));ix={};uz={}
    for k,v in C.items():
        if k not in Z:continue
        T=[kok(x) for x in re.findall(r'[a-z]+',v)];uz[k]=len(T)
        for i,t in enumerate(T):
            if len(t)<3:continue
            d=ix.setdefault(t,{});d.setdefault(k,i)
    pickle.dump((ix,uz),open(F,'wb'))
def ara(q,n,yok=()):
    N=len(uz);S={}
    for w in q.split():
        g=1.0
        if w[0]=='-':
            for t in w[1:].split('/'):
                for k in ix.get(kok(t),{}):S[k]=S.get(k,0)-50
            continue
        if w[0]=='+':g=3.0;w=w[1:]
        for t in [w]:
            alt=t.split('/');H={}
            for a in alt:
                for k,i in ix.get(kok(a),{}).items():H[k]=min(i,H.get(k,9999))
            if not H:print('  (yok:',t,')');continue
            idf=math.log(N/len(H))
            for k,i in H.items():S[k]=S.get(k,0)+g*idf*(1+1.2/(1+i/12))
    R=sorted(S.items(),key=lambda x:-x[1])[:n];return [k for k,_ in R]
if __name__=='__main__':
    ad,n=sys.argv[1],int(sys.argv[2]);L=[]
    for q in ' '.join(sys.argv[3:]).split('|'):
        for k in ara(q.strip(),n):
            if k not in L:L.append(k)
    al.sheet(L,ad,kol=8,W=226,H=190)
