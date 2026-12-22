// node paylas.js <port> <is,…>   is = sayfa[?sorgu][~genişlik][~kaydır][~bekle]  → pay/h/<sayfa>.png (2400x1260)
const {chromium}=require('playwright');const [,,P,S]=process.argv;require('./srv')(+P);const O=process.env.KLS||'../pay/h/';require('fs').mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--lang=tr-TR'],env:{...process.env,LANGUAGE:'tr',LANG:'tr_TR.UTF-8'}});const L=S.split(',');
async function cek(w){const [s,gen,kay,bek]=w.split('~');const W=+(gen||1440),H=Math.round(W*(+process.env.OY||.525)),ad=s.split('?')[0]||'index';
 const c=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:(+process.env.GN||2400)/W,serviceWorkers:'block',locale:'tr-TR',timezoneId:'Europe/Istanbul'});const g=await c.newPage();
 await g.goto(`http://localhost:${P}/${s}`,{waitUntil:'load'}).catch(e=>console.log(s,e.message));
 await g.addStyleTag({content:'.demo-back,.demoback,.ey-geri{display:none!important}html{scrollbar-width:none}::-webkit-scrollbar{display:none}'});
 await g.evaluate(()=>document.querySelectorAll('a').forEach(a=>{if(/EY Studios örnek çalışma/.test(a.textContent)&&getComputedStyle(a).position==='fixed')a.style.setProperty('display','none','important')}));
 await g.evaluate(()=>{const f=()=>document.querySelectorAll('a,button,div,span,p').forEach(e=>{const t=(e.textContent||'').trim();if(t.length<22&&/^(kaydırın|kaydır|filmi atla|filmi geç|aşağı kaydırın)\W*$/i.test(t.toLocaleLowerCase('tr')))e.style.setProperty('visibility','hidden','important')});f();setInterval(f,300)});
 if(+kay)await g.evaluate(y=>scrollTo({top:y,behavior:'instant'}),+kay);
 await g.waitForTimeout(+(bek||4200));await g.screenshot({path:O+ad+'.png'});await c.close()}
let i=0;await Promise.all([0,1,2].map(async()=>{while(i<L.length){const w=L[i++];try{await cek(w)}catch(e){console.log(w,e.message.slice(0,120))}}}));await b.close();process.exit(0)})();
