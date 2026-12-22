const {chromium}=require('playwright');const P=+process.argv[2];require('./srv')(P);const U='http://localhost:'+P;(async()=>{const b=await chromium.launch();
const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,serviceWorkers:'block',locale:'tr-TR'}),g=await c.newPage();g.setDefaultTimeout(6000);g.on('pageerror',e=>console.log('HATA',e.message));
await g.goto(U+'/doktor-web-sitesi.html');await g.fill('#ad','Uzm. Dr. Şule Işık');console.log(await g.textContent('#adr'));await g.tap('fieldset label:nth-of-type(2)');console.log(decodeURIComponent(await g.getAttribute('#yol','href')));await g.tap('#ac .btn');await g.waitForURL(/m=/);console.log(g.url());
await g.goto(U+'/qr-menu.html');console.log('ad',await g.inputValue('#ad'));await g.tap('#ac .btn');await g.waitForURL(/m=/);console.log(g.url());
await g.goto(U+'/kuafor-web-sitesi.html');console.log(await g.getAttribute('.yan','href'));
for(const l of ['tr','de','tr']){await g.goto(U+'/index.html');await g.evaluate(l=>localStorage.setItem('ey-lang',l),l);await g.reload();await g.waitForTimeout(1200);console.log(l,await g.evaluate(()=>['avukat','masa','berber'].map(k=>[...document.querySelectorAll('.mgr a')].find(a=>(a.dataset.d||a.pathname).includes(k)).getAttribute('href')).join(' ')))}
await b.close();process.exit()})()
