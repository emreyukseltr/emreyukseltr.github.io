import json
d={'yol':[[0,0],[.07,.12],[.2,1.35],[.32,2.3],[.42,2.6],[.5,3.25,.12],[.6,4.45,.23],[.7,4.8,.33],[.72,4.85,.33],[1,5.35,.33]],'s':[
{'r':'sokak.webp','z':'sokakz.webp','yakin':1.38,'uzak':4.3,'a':0,'b':.27,'of':0,'yak':1,'kapi':{'y':[.3683,.2129,.6473,.7988],'z':2.1,'ac':[.08,.17],'cam':[[.393,.258,.485,.727],[.53,.258,.621,.727]]},'tab':{'y':[.35,.032,.65,.118],'z':1.62,'en':1024,'boy':168}},
{'r':'salon.webp','z':'salonz.webp','yakin':1.0,'uzak':5.0,'a':0,'b':.41,'of':1.0,'ek':1,'ates':[.51,.53,.045,.08]},
{'r':'ic.webp','z':'icz.webp','yakin':.694,'uzak':3.87,'a':.33,'b':.64,'of':2.5,'gir':.07,'kenar':.16,'isik':[1.05,.62],'ates':[.51,.53,.06,.1]},
{'r':'ocak.webp','z':'ocakz.webp','yakin':.643,'uzak':3.6,'a':.545,'b':.74,'of':4.36,'oy':.23,'gir':.05,'kenar':.2,'ates':[.51,.7,.13,.24]},
{'r':'izgara.webp','z':'izgaraz.webp','yakin':2,'uzak':7,'a':.67,'b':1,'of':4.75,'oy':.33,'ol':1.4,'gir':.07,'pari':1,'ates':[.5,.5,.62,.62]},
]}
m={'yol':[[0,0],[.07,.12],[.2,2.3],[.32,4.4],[.42,5.0],[.5,6.3,.1],[.6,7.96,.22],[.7,8.4,.3],[.72,8.45,.3],[1,9.0,.3]],'s':[
{'r':'sokak-m.webp','z':'sokak-mz.webp','yakin':1.38,'uzak':3.58,'a':0,'b':.27,'of':0,'yak':1,'kapi':{'y':[.297,.405,.722,.738],'z':2.8,'ac':[.07,.16],'cam':[[.337,.431,.474,.695],[.547,.431,.682,.695]]},'tab':{'y':[.27,.318,.73,.371],'z':2.45,'en':1024,'boy':190}},
{'r':'salon-m.webp','z':'salon-mz.webp','yakin':1.35,'uzak':10.5,'a':0,'b':.34,'of':1.6,'ek':1,'ates':[.51,.52,.1,.045]},
{'r':'ic-m.webp','z':'ic-mz.webp','yakin':1.33,'uzak':6.8,'a':.27,'b':.64,'of':4.6,'gir':.07,'kenar':.16,'isik':[1.1,.42],'ates':[.52,.52,.13,.055]},
{'r':'ocak-m.webp','z':'ocak-mz.webp','yakin':1.09,'uzak':4.72,'a':.545,'b':.74,'of':7.96,'oy':.22,'gir':.05,'kenar':.2,'ates':[.51,.62,.2,.1]},
{'r':'izgara-m.webp','z':'izgara-mz.webp','yakin':2,'uzak':7,'a':.67,'b':1,'of':8.35,'oy':.3,'ol':1.3,'gir':.07,'pari':1,'ates':[.5,.5,.62,.62]},
]}
json.dump({'d':d,'m':m},open('/tmp/ey/stk/g/sahne.json','w'))

json.dump({'d':d,'m':m},open('/home/user/emreyukseltr.github.io/araclar/fabrika/s/steakhouse.sahne.json','w'),separators=(',',':'))
