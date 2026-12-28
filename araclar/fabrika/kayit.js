// node kayit.js <sayfa,…> : /ornekler kartlarında oynayan telefon kayıtları → media/ornekler/<sayfa>.mp4 (300x650, sessiz, ~4 sn, başa yumuşak döner). Önce site 8401'de açık olmalı.
// Sayfanın saati durdurulup her karede 1/24 sn ilerletilir; kayıt bu yüzden bilgisayar yavaş olsa da akıcıdır.
// S[sayfa]=[hedef (seçici | sayı | 0), işler, ek]; iş: [t0,t1,tür,…] t 0..1
//  r seçici değerler…  : kaydırıcı   |  t seçici[@sıra] : basma (t0 anında)   |  s seçici nokta… (0..1 x,y çiftleri) : parmakla sürükleme
//  k y0 y1 : sayfayı kaydırma        |  y seçici metin : harf harf yazma
const {chromium}=require('playwright'),{execFileSync:X}=require('child_process'),fs=require('fs'),R=require('path').resolve(__dirname,'../..')+'/',G='/tmp/ey/fab/ky/';
const S={
 kuyumcu:[0,[[.04,.96,'k',0,3000]],{n:120,gercek:1,bek:5000}],
 'butik-otel':[0,[[.02,.97,'k',0,4600]],{n:150,bek:4500}],
 balikci:[0,[[.02,.97,'k',0,4000]],{n:144,bek:4500}],
 steakhouse:[0,[[.02,.97,'k',0,3800]],{n:144,bek:4500}],
 kule:[0,[[.03,.94,'k',0,5560]],{n:132}],
 asansor:[0,[[.02,.022,'t','#lv button@5']],{n:262,bek:3000}],
 'oto-cam':[0,[[.16,.42,'r','#gn',0,14],[.50,.502,'t','#do'],[.58,.582,'t','#do']],{n:250,bek:300}],
 'mali-musavir':[0,[[0.02,0.0201,'t','#nx'],[0.22,0.2201,'t','#nx'],[0.36,0.3601,'t','#nx'],[0.5,0.5001,'t','#nx'],[0.63,0.6301,'t','#nx'],[0.76,0.7601,'t','#nx'],[0.88,0.8801,'t','#nx']],{n:250,bek:2500}],
 'balon-turu':[0,[[0.02,0.80,'b','#al']],{n:240,bek:500}],
 'dalis-okulu':[0,[[.45,.58,'s',null,.892,.51,.892,.70],[.63,.95,'s',null,.22,.42,.66,.42,.50,.60,.36,.74]],{n:220,bek:500}],
 zeytinyagi:[0,[[.52,.93,'r','#ks',30,71]],{n:200,bek:700}],
 tesisatci:[0,[[.30,.48,'s',null,.205,.435,.225,.50,.30,.565,.40,.595,.50,.60]],{n:136,bek:900}],
 yatak:[0,[[.03,.034,'t','#br'],[.52,.524,'t','#tr input@1']],{n:156,bek:3000}],
 nakis:[0,[[.01,.13,'y','#mt','Nar Usta'],[.76,.764,'t','#km input@1'],[.86,.864,'t','#km input@3'],[.866,.87,'t','#ip input@1']],{n:215,bek:300}],
 seramik:[0,[[.01,.011,'t','#frm button@0'],[.16,.25,'s','#cv',.68,.62,.55,.63],[.28,.281,'t','#adm button@1'],[.36,.361,'t','#srl label@1'],[.45,.451,'t','#adm button@2']],{n:240,bek:2500}],
 tabela:[0,[[.03,.24,'r','#gn',0,100],[.36,.361,'t','#sek button@1'],[.42,.421,'t','#tp label@2'],[.47,.471,'t','#sek button@2'],[.52,.521,'t','#rn label@5'],[.66,.661,'t','#rn label@4'],[.76,.761,'t','#sek button@1'],[.82,.821,'t','#tp label@1'],[.86,.861,'t','#sek button@2'],[.9,.901,'t','#rn label@2']],{n:150,bek:2500}],
 matbaa:[0,[[.03,.50,'r','#kt',0,100],[.55,.551,'t','#sek button@2'],[.60,.601,'t','#kr label@2'],[.68,.681,'t','#sek button@3'],[.73,.731,'t','#rn label@5'],[.82,.821,'t','#ds label@3']],{n:150,bek:2500}],
 mermer:[0,[[.08,.22,'s','#shn',.62,.62,.28,.68],[.28,.29,'t','#sec label@3'],[.54,.55,'t','#sec label@2'],[.74,.741,'t','#dv']],{n:140,bek:1800}],
 saatci:[0,[[.42,.43,'t','#sec button@2'],[.64,.65,'t','#sec button@3'],[.87,.88,'t','#ac']],{n:200,bek:1200}],
 bal:[0,[[.60,.61,'t','#sec label@2'],[.80,.81,'t','#sec label@0']],{n:170,bek:900}],
 'anaokulu':[0,[[.04,.043,'t','#dev'],[.36,.52,'y','#ad','Zeynep']],{n:190,bek:1500}],
 'surucu-kursu':[0,[[.03,.04,'t','#oto']],{n:195,bek:1500}],
 'hali-yikama':[0,[[.05,.16,'s','#cm',.56,.31,.93,.31],[.20,.39,'s','#cm',.10,.50,.93,.50],[.43,.62,'s','#cm',.10,.685,.93,.685],[.66,.85,'s','#cm',.10,.87,.93,.87]],{n:140,bek:1500}],
 'cam-balkon':[0,[[.10,.52,'s','#cm',.12,.5,.92,.5],[.86,.98,'s','#cm',.9,.5,.3,.5]],{n:132,bek:1500}],
 'cilingir':[0,[[.04,.26,'s','#kl',.2,.62,.5,.62],[.54,.55,'t','#ank button:nth-child(2)'],[.72,.86,'s','#kl',.2,.62,.5,.62]],{n:132,bek:900}],
 'guvenlik-kamerasi':[0,[[.03,.24,'s','#pl',.5,.93,.7,.6,.95,.1],[.34,.35,'t','#ekle'],[.42,.43,'t','#oner'],[.56,.57,'t','#ekle'],[.64,.65,'t','#oner'],[.82,.83,'t','#gec']],{n:132,bek:900}],
 'kahve-kavurma':[0,[[.02,.62,'r','#dk',0,10.8],[.7,.93,'r','#dk',10.8,13.6]],{n:132,bek:300}],
 parke:[0,[[.03,.031,'c','#sah',.55,.85],[.5,.501,'c','#sah',.35,.8]],{n:132,bek:4500}],
 'dugun-fotografcisi':[0,[[.02,.3,'s','#hlk',.62,.4,.3,.4],[.36,.37,'c','#sah',.85,.72],[.56,.57,'c','#sah',.5,.55],[.66,.9,'s','#hlk',.4,.4,.62,.4]],{n:112}],
 petshop:[0,[[.05,.3,'r','#kilo',18,45],[.52,.7,'r','#kilo',45,9],[.76,.77,'t','#tur label@1']]],
 susi:[0,[[.06,.2,'d'],[.3,.45,'d'],[.54,.68,'d'],[.76,.94,'k',0,170]]],
 havuz:[0,[[.03,.3,'s','#gl',.3,.35,.7,.5,.4,.62,.7,.42],[.34,.6,'r','#iL',8,13,9],[.62,.9,'r','#iW',4,6,4]]],
 dondurma:[0,[[.06,.07,'t','#tat button@2'],[.22,.23,'t','#tat button@0'],[.38,.39,'t','#tat button@3'],[.54,.55,'t','#tat button@1'],[.7,.71,'t','#tat button@4']]],
 klima:[0,[[.05,.62,'r','#sr',26,18],[.72,.95,'r','#sr',18,24]]],
 'muzik-okulu':[0,[.06,.15,.24,.33,.42,.51,.6,.69,.78].map((t,i)=>[t,t+.05,'b','#tus .b@'+[0,0,4,4,5,5,4,3,2][i]])],
 bungalov:[0,[[.04,.95,'r','#sa',150,990]]],
 aydinlatma:[0,[[.04,.55,'s','#gl',.5,.4,.2,.55,.8,.6,.5,.35],[.6,.92,'r','#ke',2700,5000,2300]]],
 dusakabin:[0,[[.04,.8,'s','#gl',.15,.2,.85,.24,.15,.36,.85,.42,.2,.56,.8,.62]]],
 'gunes-enerjisi':[0,[[.04,.92,'s','',.51,.36,.2,.44,.1,.5,.5,.35,.85,.45,.93,.52,.6,.37]]],
 perde:[0,[[.05,.3,'s','',.27,.48,.27,.68],[.32,.55,'s','',.54,.44,.54,.68],[.57,.8,'s','',.8,.4,.8,.66]]],
 pizza:[90,[[.1,.5,'s','#pz',.85,.5,.75,.8,.45,.88,.2,.7],[.56,.57,'t','#kf'],[.66,.67,'t','#kf'],[.76,.77,'t','.yr button@4']]],
 boyaci:[0,[[.05,.06,'t','#ser button@1'],[.12,.13,'c','#gl',.5,.35],[.48,.49,'t','#ser button@7'],[.55,.56,'c','#gl',.2,.4]]],
 'spor-salonu':[0,[[.08,.09,'t','.hal button@1'],[.24,.25,'t','.hal button@2'],[.4,.41,'t','.hal button@1'],[.56,.57,'t','.hal button@3']]],
 burger:['#shn',[[.36,.37,'T','#ayir'],[.62,.63,'t','.say .ar@1'],[.74,.75,'t','.say .ar@3']]],
 'telefon-tamiri':[0,[[.12,.13,'t','#kld'],[.45,.46,'t','.tez label@2'],[.65,.66,'t','.tez label@5']]],
 'dis-klinigi':[0,[[.05,.96,'k',0,3300]],{n:130,gercek:1,bek:6500}],
 mobilya:['#cevir',[[.38,.95,'r','#aci',2,14]]],
 tabak:[0,[[.05,.9,'s','canvas',.5,.92,.8,.8,.9,.62,.7,.86,.5,.92,.3,.86,.2,.78]]],
 'is-hukuku':[0,[[.05,.9,'r','#yl',20,340]]],
 emlak:['#gunes',[[.4,.97,'r','#gnI',380,1200]]],
 'cocuk-doktoru':[0,[[.05,.5,'r','#boy',80,112],[.52,.92,'r','#boy',112,92]]],
 avukat:[0,[[.15,.95,'k',0,1500]],{gercek:1}],
 otel:['#duv',[[.42,.43,'t','#duv button@1'],[.6,.61,'t','#duv button@3'],[.78,.79,'t','#duv button@4']]],
 kurs:[0,[[.03,.95,'k',0,2850]],{n:120}],
 kuafor:['#sw',[[.4,.41,'t','#sw button@1'],[.52,.53,'t','#sw button@6'],[.64,.65,'t','#sw button@4'],[.78,.79,'t','#sw button@7']],{o:.18}],
 'restoran-ocakbasi':['#koz',[[.4,.95,'s','#koz canvas',.2,.6,.8,.5,.2,.4,.8,.6,.3,.5,.7,.5]],{gercek:1}],
 galeri:[0,[[.1,.11,'t','.gk'],[.55,.95,'k',0,1350]],{gercek:1,bek:4500}],
 'masa?masa=7':[0,[[.08,.09,'t','.tb input@0'],[.22,.52,'k',0,470],[.56,.57,'t','#b0 button@1'],[.7,.71,'t','#b0 button@3']]],
 optik:['#numara',[[.4,.95,'r','#nS',-3,4,-3]]],
 guzellik:[0,[.08,.24,.4,.56,.72].map((t,i)=>[t,t+.01,'t','#yuz button@'+i])],
 psikolog:[0,[[.08,.09,'t','.cp button@0'],[.5,.51,'t','.cp button@1']]],
 kafe:[0,[[.05,.32,'r','#sut',0,3],[.36,.62,'r','#sert',0,3],[.66,.92,'r','#tat',0,3]]],
 pastane:[80,[[.1,.11,'t','.sek+* label@2|#kurucu label@2'],[.3,.31,'t','#kurucu label@0'],[.48,.49,'t','#t3'],[.66,.67,'t','#alev']]],
 berber:['#mkS',[[.38,.96,'s','#mkS',.2,.8,.2,.15,.42,.8,.42,.12,.64,.8,.64,.15,.84,.7]],{o:.42}],
 mimar:['#cmpR',[[.38,.95,'r','#cmpR',50,96,6,60]]],
 doktor:['#nabiz',[.33,.461,.592,.723,.854].map(t=>[t,t+.03,'b','#nbB']),{n:130}],
 tekne:[0,[[.05,.95,'r','#sgt',10,440]]],
 cicekci:[90,[.1,.2,.3,.4,.5,.6,.7,.8].map((t,i)=>[t,t+.01,'t','.kv .ek@'+[0,1,4,6,2,8,5,10][i]])],
 taksi:[60,[[.1,.9,'r','#km',60,460,200]]],
 'arac-kiralama':[60,[[.1,.11,'t','.ank@2'],[.35,.36,'t','.ank@5'],[.5,.95,'k',60,760]]],
 veteriner:[0,[[.12,.92,'k',0,1050]]],
 diyetisyen:[0,[[.12,.95,'k',0,1700]]],
 oto:['#su',[[.36,.95,'s','#su canvas',.15,.3,.85,.35,.15,.5,.85,.55,.15,.7,.85,.75]]],
 nakliyat:[80,[[.1,.11,'t','#hzr button@1'],[.32,.33,'t','#hzr button@2'],[.52,.53,'t','#lst .ek@1'],[.66,.67,'t','#lst .ek@3'],[.78,.79,'t','#lst .ek@5']]],
 peyzaj:[230,[[.12,.13,'t','#mvs button@2'],[.3,.31,'t','#mvs button@3'],[.48,.49,'t','#mvs button@0'],[.64,.65,'t','#mvs button@1']]],
 spor:[90,[[.1,.11,'t','#yrl button@4'],[.3,.31,'t','#yrl button@6'],[.5,.51,'t','#stl button@2'],[.7,.71,'t','#yrl button@9']]],
 pide:['#karis',[[.4,.95,'r','#krR',3,10,6]]],
 temizlik:[0,[[.05,.88,'s','#toz',.15,.25,.85,.28,.15,.4,.85,.44,.15,.56,.85,.6,.2,.7]]],
 davet:['#dzS',[[.38,.7,'r','#dzN',40,240],[.72,.95,'r','#dzZ',17,23.5]]],
 fotografci:[200,[[.15,.16,'t','.kr@0'],[.3,.31,'t','.kr@1'],[.42,.72,'k',200,800],[.76,.77,'t','.kr@6'],[.86,.87,'t','.kr@7']]],
 tirnak:['#fan',[[.4,.41,'t','#sw button@3'],[.54,.55,'t','#sw button@6'],[.68,.69,'t','#sw button@9'],[.82,.83,'t','#fins button@2']],{o:.32}],
 cekici:[0,[[.12,.45,'k',0,640],[.5,.51,'t','#vs button@1'],[.64,.65,'t','#vs button@2'],[.78,.79,'t','#srn button@1']]],
 taki:['#isS',[[.38,.75,'y','#isI','Zeynep'],[.82,.83,'t','#isM button@2']]],
 'oto-servis':[0,[[.08,.09,'t','#isk .is@0'],[.24,.25,'t','#isk .is@4'],[.4,.41,'t','#isk .is@7'],[.56,.57,'t','#isk .is@2'],[.72,.73,'t','#isk .is@9']]],
 incir:[90,[[.1,.11,'t','#rf button@1'],[.24,.25,'t','#rf button@3'],[.38,.39,'t','#rf button@4'],[.52,.53,'t','#rf button@7'],[.76,.77,'t','#kb']]],
 hafriyat:[0,[[.1,.95,'k',0,1700]],{gercek:1}],
 tadilat:[0,[[.05,.95,'r','#ba input|.ba input|input[type=range]',50,95,4,60]]],
 kargo:['#harita',[[.45,.46,'t','#hrT'],[.7,.71,'t','#hrT']]],
 kartvizit:[0,[[.1,.5,'k',0,900],[.55,.95,'k',900,2600]]]
};
const yum=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)},ara=(t,a,b)=>yum((t-a)/(b-a)),yol=(L,u)=>{const m=L.length-1,j=Math.min(m-1,Math.floor(u*m)),f=yum(u*m-j);return L[j]+(L[j+1]-L[j])*f};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--lang=tr-TR'],env:{...process.env,LANGUAGE:'tr',LC_ALL:'tr_TR.UTF-8',LANG:'tr_TR.UTF-8'}}),L=process.argv[2].split(',');let ix=0;
await Promise.all(Array.from({length:+process.env.PAR||3}).map(async()=>{while(ix<L.length){const ad=L[ix++],q=S[ad],o=q[2]||{},n=o.n||100,s=ad.split('?')[0],K=G+s+'/';fs.rmSync(K,{recursive:true,force:true});fs.mkdirSync(K,{recursive:true});const T0=Date.now();
 try{const c=await b.newContext({viewport:{width:390,height:845},isMobile:true,hasTouch:true,serviceWorkers:'block',locale:'tr-TR',timezoneId:'Europe/Istanbul'}),p=await c.newPage();await p.addInitScript('window.EYTAM=2');if(!o.gercek)await p.clock.install();
 await p.goto('http://localhost:8401/'+ad,{waitUntil:'load',timeout:20000});await p.addStyleTag({content:'.demo-back,.demoback,.ey-geri{display:none!important}::-webkit-scrollbar{display:none}html{scroll-behavior:auto!important}'});await p.evaluate(()=>document.querySelectorAll('a').forEach(a=>{if(/EY Studios örnek çalışma/.test(a.textContent)&&getComputedStyle(a).position==='fixed')a.style.setProperty('display','none','important')}));
 await p.waitForTimeout(o.bek||2600);const d=await c.newCDPSession(p);let y=0;
 await p.evaluate(()=>{window.kyE=s=>{for(const w of s.split('|')){const [q,i]=w.split('@'),e=document.querySelectorAll(q)[+(i||0)];if(e)return e}throw Error('yok: '+s)}});
 if(q[0])y=typeof q[0]=='number'?q[0]:await p.evaluate(([s,o])=>{const r=kyE(s).getBoundingClientRect();return Math.max(0,Math.round(scrollY+(r.height>innerHeight*.8?r.top-70:r.top+r.height*.5-innerHeight*o)))},[q[0],o.o||.45]);
 /* kaydırma: önce uzaktaki görseller insin */if(y||q[1].some(i=>i[2]=='k')){const m=Math.max(y,...q[1].filter(i=>i[2]=='k').map(i=>Math.max(i[3],i[4])));for(let v=0;v<=m;v+=500){await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),v);await p.waitForTimeout(60)}await p.waitForTimeout(500);await p.evaluate(()=>scrollTo({top:0,behavior:'instant'}));await p.waitForTimeout(500)}
 await d.send('Animation.enable');if(!o.gercek)await p.clock.pauseAt(await p.evaluate(()=>Date.now()+60)).catch(()=>{});let don=0;const uz=q[0]&&typeof q[0]!='number'?.32:.09;
 const ani=async()=>{await p.evaluate(()=>{(window.kyA=window.kyA||new Map);document.getAnimations().forEach(a=>{if(!kyA.has(a)){a.pause();kyA.set(a,1)}else{try{const e=a.effect.getComputedTiming().endTime;a.currentTime=(+a.currentTime||0)+41.7;if(a.currentTime>=e)a.finish()}catch(x){}}})})};
 const yer=async(s,x,yy)=>p.evaluate(([s,x,y])=>{const r=s?kyE(s).getBoundingClientRect():{left:0,top:0,width:innerWidth,height:innerHeight};return[r.left+r.width*x,r.top+r.height*y]},[s,x,yy]);const dok=(t,P)=>d.send('Input.dispatchTouchEvent',{type:t,touchPoints:P?[{x:P[0],y:P[1],id:1}]:[]});
 if(o.gercek)await d.send('Animation.setPlaybackRate',{playbackRate:.35});
 for(let i=0;i<n;i++){const t=i/(n-1);if(y&&!q[1].some(w=>w[2]=='k'&&t>=w[0]))await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),y*ara(t,.03,uz));
  for(const w of q[1]){const [a,z,h,...v]=w,ilk=!w.on&&t>=a;if(t<a||w.bit)continue;const u=Math.min(1,(t-a)/(z-a));w.on=1;
   if(h=='k')await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),v[0]+(v[1]-v[0])*yum(u));
   else if(h=='r')await p.evaluate(([s,v])=>{const e=kyE(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},[v[0],yol(v.slice(1),u)]);
   else if(h=='T')await p.evaluate(s=>{const e=kyE(s);if(e.getAttribute('aria-pressed')!='true')e.click()},v[0]);
   else if(h=='t')await p.evaluate(s=>kyE(s).click(),v[0]);
   else if(h=='b'){if(ilk){const P=await yer(v[0],.5,.7);await dok('touchStart',P)}if(u>=1)await dok('touchEnd')}
   else if(h=='c'){await dok('touchStart',await yer(v[0],v[1],v[2]));await dok('touchEnd')}
   /* suşi bandı: üst şeritte tabağa denk gelene kadar dokunur */else if(h=='d'){const tp=()=>p.evaluate(()=>document.querySelectorAll('.uc').length+document.querySelector('#tp').textContent);if(ilk)w.x=.82;const o=await tp();for(let k=0;k<6&&w.x>.3&&(await tp())==o;k++,w.x-=.035){await dok('touchStart',await yer('#hrk',w.x,.13));await dok('touchEnd')}if((await tp())!=o)w.bit=1}
   else if(h=='s'){const s=v[0],xs=v.slice(1).filter((_,k)=>k%2==0),ys=v.slice(1).filter((_,k)=>k%2),P=await yer(s,yol(xs,u),yol(ys,u));if(!w.r0){w.r0=1;await dok('touchStart',P)}else await dok('touchMove',P);if(u>=1)await dok('touchEnd')}
   else if(h=='y'){const m=v[1].slice(0,Math.ceil(v[1].length*u));if(m!=w.m){w.m=m;await p.evaluate(([s,m])=>{const e=kyE(s);e.value=m;e.dispatchEvent(new Event('input',{bubbles:true}))},[v[0],m])}}
   if(u>=1)w.bit=1}
  if(!o.gercek){await p.clock.runFor(42);await ani()}else await p.waitForTimeout(60);
  await p.screenshot({path:K+String(i).padStart(3,'0')+'.jpg',type:'jpeg',quality:92})}
 await c.close();X('python3',['-I','-c',`
from PIL import Image
K='${K}';n=${n};a=Image.open(K+'000.jpg').convert('RGB')
for j in range(10):
    f=K+'%03d.jpg'%(n-10+j);Image.blend(Image.open(f).convert('RGB'),a,(j+1)/10).save(f,quality=93)
im=[Image.open(K+'%03d.jpg'%int(i)).convert('RGB').resize((180,390)) for i in (0,n*.2,n*.38,n*.55,n*.72,n*.86)];w=Image.new('RGB',(180*6+30,390),'#700')
for i,x in enumerate(im):w.paste(x,(i*186,0))
w.save('/tmp/ey/fab/g/ky-${s}.jpg',quality=80)
`]);const cik=R+'media/ornekler/'+s+'.mp4';X('ffmpeg',['-v','error','-y','-framerate','24','-i',K+'%03d.jpg','-vf','scale=300:650:flags=lanczos','-c:v','libx264','-preset','veryslow','-crf',String(o.crf||30),'-pix_fmt','yuv420p','-movflags','+faststart','-an',cik]);fs.rmSync(K,{recursive:true,force:true});console.log(s,Math.round(fs.statSync(cik).size/1024)+' KB',Math.round((Date.now()-T0)/1000)+' sn')}catch(e){console.log(ad,'HATA',e.message.split('\n')[0].slice(0,160))}}}));await b.close()})();
