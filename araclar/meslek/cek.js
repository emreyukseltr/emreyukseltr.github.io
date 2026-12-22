// Meslek sayfası görüntüleri: node cek.js <kaynak adres> <çıktı klasörü> <veri.json>   sonra: python3 resim.py <çıktı klasörü>
const {chromium}=require('playwright'),fs=require('fs');const [,,A,O,J]=process.argv;const L=JSON.parse(fs.readFileSync(J));fs.mkdirSync(O,{recursive:true});
const SEC={avukat:'#surec','dis-klinigi':'#tedaviler',doktor:'#checkup',psikolog:'#kim',diyetisyen:'#hizmetler',veteriner:'#karne',guzellik:'#bakimlar',kuafor:'.tone-card','restoran-ocakbasi':'#menu',masa:'#menu',otel:'#odalar',emlak:'#ilanlar','oto-servis':'#kilometre',nakliyat:'#hzr',kurs:'#plan','arac-kiralama':'#hesap',temizlik:'#hesap',tadilat:'#isler'};
(async()=>{const b=await chromium.launch({args:['--lang=tr-TR'],env:{...process.env,LANGUAGE:'tr',LANG:'tr_TR.UTF-8'}});let i=0;
async function cek(x,tip){const m=tip!='d';const c=await b.newContext({viewport:m?{width:390,height:780}:{width:1440,height:900},deviceScaleFactor:m?520/390:1100/1440,isMobile:m,hasTouch:m,serviceWorkers:'block',locale:'tr-TR',timezoneId:'Europe/Istanbul'}),g=await c.newPage();
 await g.goto(`${A}/${x.demo}.html?${x.dq?x.dq+'&':''}m=${encodeURIComponent(x.or_)}`,{waitUntil:'load'});await g.addStyleTag({content:'html{scroll-behavior:auto!important;scrollbar-width:none}::-webkit-scrollbar{display:none}'});
 await g.evaluate(()=>document.querySelectorAll('a').forEach(a=>{if(/EY Studios örnek çalışma/.test(a.textContent)&&getComputedStyle(a).position==='fixed')a.style.setProperty('display','none','important')}));
 if(tip=='k'){await g.waitForTimeout(1500);await g.evaluate(s=>{const e=document.querySelector(s);if(!e){console.log('yok');return}scrollTo(0,e.getBoundingClientRect().top+scrollY-64)},SEC[x.demo]);}
 await g.waitForTimeout(3800);await g.screenshot({path:`${O}/${x.slug}-${tip}.png`});await c.close()}
const W=[];for(const x of L)for(const t of 'dmk')W.push([x,t]);
await Promise.all([0,1,2].map(async()=>{while(i<W.length){const w=W[i++];try{await cek(...w)}catch(e){console.log(w[0].slug,w[1],e.message.slice(0,120))}}}));await b.close();process.exit(0)})();
