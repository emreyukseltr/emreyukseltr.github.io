import json
Oy=-.15
SK={'r':'sokak.webp','z':'sokakz.webp','yakin':1.06,'uzak':4.87,'a':0,'b':.32,'of':0,'yak':1,'kir':0,'kapi':{'y':[.4068,.4043,.6105,.8145],'z':1.97,'ac':[.07,.17]},'tab':{'y':[.434,.288,.584,.386],'z':1.94,'en':1024,'boy':385}}
AV={'r':'avlu.webp','z':'avluz.webp','yakin':1.044,'uzak':5.5,'a':0,'b':.5,'of':1.2,'oy':Oy,'ek':1,'kir':.05}
OG={'r':'odag.webp','z':'odagz.webp','yakin':.378,'uzak':3.361,'genis':2.6212,'oran':1.75,'a':0,'b':.53,'of':3.93,'oy':Oy,'ek':1,'cik':.04,'kir':0}
OD={'r':'oda.webp','z':'odaz.webp','yakin':.467,'uzak':4.6,'a':.3,'b':.64,'of':3.93,'oy':Oy,'cik':.13,'kenar':.1,'kir':0}
O6={'r':'safak.webp','z':'odaz.webp','yakin':.467,'uzak':4.6,'a':.505,'b':.82,'of':3.93,'oy':Oy,'ek':1,'kir':0}
TE={'r':'teras.webp','z':'terasz.webp','yakin':1.2,'uzak':9,'a':.7,'b':1,'of':5.95,'oy':Oy,'gir':.08,'kir':0}
A1={'r':'arka.webp','z':'arkaz.webp','yakin':1.05,'uzak':12,'a':.46,'b':.64,'of':3.93,'oy':Oy,'cik':.13,'ek':1,'kir':0}
A2={'r':'arka2.webp','z':'arkaz.webp','yakin':1.05,'uzak':12,'a':.505,'b':.82,'of':3.93,'oy':Oy,'ek':1,'kir':0}
d={'yol':[[0,0,0],[.08,.12,-.015],[.21,1.2,Oy],[.42,3.35,Oy],[.5,4.02,Oy],[.64,4.3,Oy],[.78,5.8,Oy],[.86,6.05,Oy],[1,6.3,Oy]],'s':[SK,AV,OD,O6,TE,OG,A1,A2]}

def kx(k):return [round((v-.5)*1.75/.7+.5,4) if i%2==0 else v for i,v in enumerate(k)]
def mob(d,has,yol=None):
    import copy
    m=copy.deepcopy(d)
    for s in m['s']:
        a=s['r'][:-5]
        if a in has:
            s['r']=a+'-m.webp';s['z']=s['z'][:-6]+'-mz.webp'
        for t in('kapi','tab'):
            if t in s:s[t]=dict(s[t],y=kx(s[t]['y']))
    if yol:m['yol']=yol
    return m
m=mob(d,('sokak','avlu','oda','safak','teras'),d['yol'][:-2]+[[.86,5.95,Oy],[1,6.02,Oy-.21]])
for x in m['s']:
    if x['r']=='arka2.webp': x.update(b=.8,cik=.045)
json.dump({'d':d,'m':m},open('g/sahne.json','w'))
