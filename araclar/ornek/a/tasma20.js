// node tasma20.js <port> <gen> <yuk> : ana sayfada 20 dilde kırpılan/taşan düğme, bağlantı ve başlıklar
const {chromium}=require('playwright');const [,,P,W,H]=process.argv;require('./srv')(+P);
const DL='tr,en,de,nl,fr,it,es,pt,sv,pl,ro,bg,el,ru,uk,az,ar,fa,zh,ja'.split(',');
(async()=>{const b=await chromium.launch();const S={};let i=0;
await Promise.all(Array.from({length:5},async()=>{while(i<DL.length){const l=DL[i++];const c=await b.newContext({viewport:{width:+W,height:+H},serviceWorkers:'block',isMobile:+W<700,hasTouch:+W<700});await c.addInitScript(l=>{try{localStorage.setItem('ey-lang',l)}catch(e){}},l);const g=await c.newPage();
await g.goto(`http://localhost:${P}/`,{waitUntil:'load'});await g.waitForTimeout(1200);
S[l]=await g.evaluate(()=>{const o=[];document.querySelectorAll('.mbar').forEach(m=>{m.style.transform='none'});
for(const e of document.querySelectorAll('.btn,.mbar a,.tbar a,.dfilt button,.picker-btns button,.mgr button,.mgr a,h1,h2,h3,.dlab,label,.pbtn,.chip span,.lgo,.mson a')){if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')continue;const r=e.getBoundingClientRect();if(!r.width)continue;
if(e.scrollWidth>Math.ceil(e.clientWidth)+1&&e.clientWidth)o.push((e.className||e.tagName)+' "'+e.textContent.trim().slice(0,30)+'" '+e.scrollWidth+'>'+e.clientWidth);
const kayan=e.closest('.dfilt,.picker-btns,.mnav');if(!kayan&&(r.right>innerWidth+1||r.left<-1)&&!e.closest('.story-pin,.tbar'))o.push('dışarıda '+e.textContent.trim().slice(0,30))}
return o.slice(0,8).join(' ; ')||'temiz'});await c.close()}}));
DL.forEach(l=>console.log(l.padEnd(3),S[l]));await b.close();process.exit(0)})();
