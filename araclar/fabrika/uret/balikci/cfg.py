import json,sys
SG={'r':'salong.webp','z':'salongz.webp','yakin':.471,'uzak':2.465,'genis':2.6212,'oran':1.75,'a':0,'b':.42,'of':2.35,'ek':1,'kir':0}
SA={'r':'salon.webp','z':'salonz.webp','yakin':.66,'uzak':3.61,'a':0,'b':.72,'of':2.35,'kenar':.1,'kir':0}
TZ={'r':'tezgah.webp','z':'tezgahz.webp','yakin':.45,'uzak':1.15,'a':.58,'b':1,'of':3.72,'oy':.055,'gir':.09,'kenar':.14,'kir':0}
IS={'r':'iskele.webp','z':'iskelez.webp','yakin':.745,'uzak':20,'a':0,'b':.35,'of':0,'yak':1,'kir':0,'kapi':{'y':[.4464,.3252,.5776,.6738],'z':2.44,'acik':.6,'ac':[.07,.17]},'tab':{'y':[.4297,.2445,.5922,.3095],'z':2.4,'en':1024,'boy':234}}
d={'yol':[[0,0,0],[.09,.22,0],[.23,1.55,0],[.36,2.55,0],[.5,3.05,.01],[.62,3.56,.05],[.72,3.75,.055],[.86,3.82,.055],[1,3.95,.045]],'s':[IS,TZ,SA,SG]}

def kx(k):return [round((v-.5)*1.75/.7+.5,4) if i%2==0 else v for i,v in enumerate(k)]
def mob(d,has,yol=None):
    import copy
    m=copy.deepcopy(d)
    for s in m['s']:
        a=s['r'][:-5]
        if a in has:
            s['r']=a+'-m.webp';s['z']=(s['z'][:-6]+'-mz.webp')
        for t in('kapi','tab'):
            if t in s:s[t]=dict(s[t],y=kx(s[t]['y']))
    if yol:m['yol']=yol
    return m
m=mob(d,('iskele','salon','tezgah'),d['yol'][:-2]+[[.86,3.73,.005],[1,3.76,-.015]])
json.dump({'d':d,'m':m},open('g/sahne.json','w'))
