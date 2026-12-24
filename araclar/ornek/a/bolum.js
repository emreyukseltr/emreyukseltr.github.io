// node bolum.js <port> <gen> <yuk> [diller] : her dilde bölümlerin ekrana sığması (zf), süzgeç satırının taşması, yatay taşma
const {chromium}=require('playwright');const [,,P,W,H,L]=process.argv;require('./srv')(+P);
const DL=(L||'tr,en,de,nl,fr,it,es,pt,sv,pl,ro,bg,el,ru,uk,az,ar,fa,zh,ja').split(',');
(async()=>{const b=await chromium.launch();const S={};let i=0;
await Promise.all(Array.from({length:5},async()=>{while(i<DL.length){const l=DL[i++];const c=await b.newContext({viewport:{width:+W,height:+H},serviceWorkers:'block',isMobile:+W<700,hasTouch:+W<700});await c.addInitScript(l=>{try{localStorage.setItem('ey-lang',l)}catch(e){}},l);const g=await c.newPage();const er=[];g.on('pageerror',e=>er.push(e.message));
await g.goto(`http://localhost:${P}/`,{waitUntil:'load'});await g.waitForTimeout(1500);
S[l]=await g.evaluate(async()=>{document.documentElement.style.scrollBehavior='auto';const H=innerHeight,o=[];for(const s of document.querySelectorAll('.hero-shell,main > section,.closing')){s.scrollIntoView();await new Promise(r=>setTimeout(r,140));const w=s.querySelector('.wrap');const zf=w?getComputedStyle(w).getPropertyValue('--zf').trim():'';const h=s.getBoundingClientRect().height;if(s.id==='story'||s.id==='surec')continue;o.push((s.id||s.className.split(' ')[0]).slice(0,10)+' '+(h/H).toFixed(2)+(zf&&zf!=='1'?' zf'+zf:''))}
const f=document.querySelector('.dfilt');if(f)o.push('süzgeç '+(f.scrollWidth-f.clientWidth));o.push('yatay '+(document.documentElement.scrollWidth-innerWidth));return o.join(' | ')});if(er.length)S[l]+=' HATA '+er[0];await c.close()}}));
DL.forEach(l=>console.log(l.padEnd(3),S[l]));await b.close();process.exit(0)})();
