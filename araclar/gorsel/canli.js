// node canli.js <ad,ad…> : ana sayfa kartlarında oynayan kısa kayıtlar. Örnek sayfa gerçek kullanımıyla kare kare çekilir → media/vitrin/v-<ad>.mp4 (640x400, sessiz, başa yumuşak döner)
// önce depo 8401'de açık olmalı. SENARYO: s sayfa, n kare (24/sn), b kare başına gerçek bekleme (ms), kare(p,i,t) her karede çalışır (t 0..1)
const {chromium}=require('playwright'),{execFileSync:X}=require('child_process'),fs=require('fs'),R=require('path').resolve(__dirname,'../..')+'/',G=(process.env.GEC||'/tmp/canli')+'/';
const yum=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)},ara=(t,a,b)=>yum((t-a)/(b-a));
const kay=(p,y)=>p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),y);
const yeri=(p,s,o=.5)=>p.evaluate(([s,o])=>{const r=document.querySelector(s).getBoundingClientRect();return Math.max(0,scrollY+r.top+r.height/2-innerHeight*o)},[s,o]);
const deger=(p,s,v)=>p.evaluate(([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},[s,v]);
const S={
 kurs:{s:'kurs',n:120,b:90,kur:async p=>{p.h=await p.evaluate(()=>{const f=document.getElementById('film'),s=document.getElementById('sahne');return f.offsetHeight-s.offsetHeight})},kare:(p,i,t)=>kay(p,p.h*1.0*ara(t,.05,.82))},
 inci:{s:'dis-klinigi',n:120,b:90,kur:async p=>{p.h=await p.evaluate(()=>{const f=document.getElementById('film');return f.offsetHeight-innerHeight})},kare:(p,i,t)=>kay(p,p.h*.62*ara(t,.03,.95))},
 kuyumcu:{s:'kuyumcu',n:96,b:420,kur:async p=>{await p.waitForTimeout(6000);p.h=await p.evaluate(()=>document.querySelector('#c3').offsetTop+document.querySelector('#story').offsetTop)},kare:(p,i,t)=>kay(p,p.h*ara(t,.04,.95))},
 burger:{s:'burger',n:120,b:80,kur:async p=>{p.y=await yeri(p,'#shn')},kare:async(p,i,t)=>{await kay(p,p.y*ara(t,.1,.32));if(i==46)await p.evaluate(()=>document.querySelector('#ayir').click());if(i==94)await p.evaluate(()=>document.querySelector('#ayir').click())}},
 mobilya:{s:'mobilya',n:120,b:110,kur:async p=>{p.y=await yeri(p,'#don')},kare:async(p,i,t)=>{const k=[12,30,48].indexOf(i);if(k>=0)await p.evaluate(k=>{const b=document.querySelectorAll('#s0 button,#s0 input,#s0 label');const c=b[(k*2+2)%b.length];c.click()},k);await kay(p,p.y*ara(t,.5,.66));if(t>.62)await deger(p,'#aci',Math.round(1+14*ara(t,.62,.95)))}},
 'is-hukuku':{s:'is-hukuku',n:120,b:120,kare:(p,i,t)=>deger(p,'#yl',Math.round(50-50*ara(t,.04,.18)+350*ara(t,.22,.74)-300*ara(t,.86,1)))},
 tabak:{s:'tabak',n:120,b:60,kur:async p=>{await p.waitForTimeout(1500);p.r=await p.locator('#tb').boundingBox()},kare:async(p,i,t)=>{const r=p.r,c=[r.x+r.width/2,r.y+r.height/2],o=a=>[c[0]+Math.cos(a)*r.width*.43,c[1]+Math.sin(a)*r.width*.43],a=Math.PI/2-1.05*ara(t,.08,.34)+1.05*ara(t,.72,.95);if(i==5){await p.mouse.move(...o(Math.PI/2));await p.mouse.down()}if(i>5&&i<119)await p.mouse.move(...o(a));if(i==44)await p.evaluate(()=>document.querySelector('input[value=roka]').click());if(i==58)await p.evaluate(()=>document.querySelector('input[value=et]').click());if(i==72)await p.evaluate(()=>document.querySelector('input[value=makarna]').click());if(i==84)await p.evaluate(()=>['salata','tavuk','pilav'].forEach(v=>document.querySelector('input[value='+v+']').click()))}},
 'cocuk-doktoru':{s:'cocuk-doktoru',n:110,b:90,kare:async(p,i,t)=>{await deger(p,'#boy',(95-28*ara(t,.05,.4)+42*ara(t,.42,.8)-14*ara(t,.84,1)).toFixed(1))}},
 otel:{s:'otel',n:120,b:90,kur:async p=>{p.y=await yeri(p,'#duv')},kare:async(p,i,t)=>{await kay(p,p.y*ara(t,.08,.34));const g=[48,72,94].indexOf(i);if(g>=0)await p.evaluate(g=>{const a=document.querySelector('#g'),c=document.querySelector('#c'),d=k=>new Date(Date.now()+k*864e5).toISOString().slice(0,10);a.value=d([9,23,40][g]);a.dispatchEvent(new Event('change',{bubbles:true}));c.value=d([12,26,42][g]);c.dispatchEvent(new Event('change',{bubbles:true}))},g)}},
 emlak:{s:'emlak',n:120,b:90,kur:async p=>{p.y=await yeri(p,'#gnS',.5)},kare:async(p,i,t)=>{await kay(p,p.y*ara(t,.06,.3));if(t>.28)await deger(p,'#gnI',Math.round(380+840*ara(t,.3,.97)))}},
 kuafor:{s:'kuafor',n:120,b:100,kur:async p=>{p.y=await yeri(p,'#tonePh',.5)},kare:async(p,i,t)=>{await kay(p,p.y*ara(t,.06,.3));if(i>40&&(i-41)%13==0)await p.evaluate(k=>{const b=document.querySelectorAll('#sw button,#sw [role=radio]');if(b.length)b[k%b.length].click()},(i-41)/13+1)}},
 avukat:{s:'avukat',n:110,b:80,kare:async(p,i,t)=>{await p.mouse.move(1080+260*Math.sin(t*Math.PI*4),380+120*Math.sin(t*Math.PI*2));await kay(p,0)}},
 galeri:{s:'galeri',n:96,b:80,kare:(p,i,t)=>kay(p,500*ara(t,.2,.9))},
 kule:{s:'kule',n:132,b:90,kur:async p=>{p.h=await p.evaluate(()=>{const f=document.getElementById('film'),s=document.getElementById('sahne');return f.offsetHeight-s.offsetHeight})},kare:(p,i,t)=>kay(p,p.h*ara(t,.03,.95))}
};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
await Promise.all(process.argv[2].split(',').map(async ad=>{const q=S[ad],K=G+ad+'/';fs.rmSync(K,{recursive:true,force:true});fs.mkdirSync(K,{recursive:true});const c=await b.newContext({viewport:{width:1440,height:900},serviceWorkers:'block',locale:'tr-TR',timezoneId:'Europe/Istanbul'}),p=await c.newPage();p.on('pageerror',e=>console.log(ad,e.message));
 await p.goto('http://localhost:8401/'+q.s,{waitUntil:'load'});await p.addStyleTag({content:'.demo-back,.demoback,.ey-geri{display:none!important}::-webkit-scrollbar{display:none}*{cursor:none!important}'});await p.evaluate(()=>document.querySelectorAll('a').forEach(a=>{if(/EY Studios örnek çalışma/.test(a.textContent)&&getComputedStyle(a).position==='fixed')a.style.setProperty('display','none','important')}));
 const d=await c.newCDPSession(p);await d.send('Animation.enable');await p.waitForTimeout(2500);if(q.kur)await q.kur(p);await d.send('Animation.setPlaybackRate',{playbackRate:Math.min(1,42/(q.b+70))});
 const t0=Date.now();for(let i=0;i<q.n;i++){await q.kare(p,i,i/(q.n-1));await p.waitForTimeout(q.b);await p.screenshot({path:K+String(i).padStart(3,'0')+'.jpg',type:'jpeg',quality:93})}
 await c.close();X('python3',['-I','-c',`
from PIL import Image
K='${K}';n=${q.n};a=Image.open(K+'000.jpg').convert('RGB')
for j in range(12):
    f=K+'%03d.jpg'%(n-12+j);Image.blend(Image.open(f).convert('RGB'),a,(j+1)/12).save(f,quality=94)
`]);X('ffmpeg',['-v','error','-y','-framerate','24','-i',K+'%03d.jpg','-vf','scale=640:400:flags=lanczos','-c:v','libx264','-preset','veryslow','-crf',String(q.crf||29),'-pix_fmt','yuv420p','-movflags','+faststart','-an',R+'media/vitrin/v-'+ad+'.mp4']);console.log(ad,((Date.now()-t0)/1000).toFixed(0)+'s',(fs.statSync(R+'media/vitrin/v-'+ad+'.mp4').size/1024).toFixed(0)+' KB')}));await b.close()})();
