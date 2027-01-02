// node araclar/kuyumcu/boy.js 1366 768 [0|1]  : yüzüğü film kipinde yarım tur döndürür (1: yakın plan), taşın göze görünen enini ölçer.
// Pırlanta dönerken büyüyüp küçülüyor gibi görünmemeli: "görünen en" aralığı 3 puanı geçmesin (telefonda bir piksel 1,2 puandır, orada 4) (2 Ocak 2027 öncesi 11 puandı: tırnaklar taştan taşıyor, kenar fasetleri karanlıkta kayboluyordu).
const fs=require('fs'),http=require('http'),path=require('path'),{chromium}=require('playwright');
const R=path.join(__dirname,'../..'),[,,w=1366,h=768,bl=0]=process.argv;
let s=fs.readFileSync(R+'/kuyumcu.html','utf8');
const a='sonYer = bu; boyandi = false; zorla = false; son = o;';if(!s.includes(a))throw 1;s=s.replace(a,a+' W.__o = { o: o, px: px, B: kanon(o), sec: sec };');
const T={'.js':'text/javascript','.webp':'image/webp','.woff2':'font/woff2','.html':'text/html;charset=utf-8','.css':'text/css'};
const sv=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u=='/kuyumcu'){r.setHeader('content-type',T['.html']);return r.end(s)}const f=R+u;try{const v=fs.readFileSync(f);r.setHeader('content-type',T[path.extname(u)]||'application/octet-stream');r.end(v)}catch(e){r.statusCode=404;r.end()}}).listen(0,async()=>{
 const b=await chromium.launch(),p=await b.newPage({viewport:{width:+w,height:+h},locale:'tr-TR'});p.on('pageerror',e=>console.log('HATA',e.message));
 await p.addInitScript(()=>{const gec=performance.now.bind(performance);let vt=null,Q=[],no=0;const ra=window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame=f=>{if(vt===null)return ra(f);Q.push([++no+1e6,f]);return no+1e6};const ca=window.cancelAnimationFrame.bind(window);window.cancelAnimationFrame=i=>{if(i>1e6)Q=Q.filter(q=>q[0]!==i);else ca(i)};
  performance.now=()=>vt===null?gec():vt;window.__sanal=()=>{vt=gec()};window.__adim=dt=>{vt+=dt;const q=Q;Q=[];q.forEach(f=>f[1](vt))}});
 await p.goto(`http://127.0.0.1:${sv.address().port}/kuyumcu`);await p.waitForFunction(()=>document.documentElement.classList.contains('film'),null,{timeout:20000});await p.waitForTimeout(4000);
 if(+bl)await p.evaluate(()=>{const e=document.getElementById('c1');scrollTo({top:e.getBoundingClientRect().top+scrollY+e.offsetHeight/2-innerHeight/2,behavior:'instant'})});await p.waitForTimeout(2500);
 const r=await p.evaluate(async()=>{__sanal();await new Promise(r=>setTimeout(r,80));const c=document.getElementById('film'),g=c.getContext('2d'),O=[];
  for(let i=0;i<384;i++){__adim(16.667);await new Promise(r=>setTimeout(r,i%3?4:10));if(i%3)continue;const d=__o,o=d.o,S=o.sz/2.36*d.px,b=d.B,t=(1.25-1.25*o.f)*Math.cos(b.e)*S,X=o.cx*d.px-Math.sin(b.b)*t,Y=o.cy*d.px-Math.cos(b.b)*t,q=Math.round(.55*S),y0=Math.round(Y-.30*S),hh=Math.round(.34*S),im=g.getImageData(Math.round(X)-q,y0,2*q,hh).data,C=new Float64Array(2*q),D=new Float64Array(hh);
   for(let y=0;y<hh;y++)for(let x=0;x<2*q;x++){const n=4*(y*2*q+x),l=.3*im[n]+.59*im[n+1]+.11*im[n+2];if(l>75){C[x]+=Math.min(l,200)-75;D[y]+=Math.min(l,200)-75}}
   let T=0,m=0,v=0,e0=-1,e1=0;for(let x=0;x<2*q;x++){T+=C[x];m+=C[x]*x}m/=T;for(let x=0;x<2*q;x++){v+=C[x]*(x-m)**2;if(C[x]>250){if(e0<0)e0=x;e1=x}}O.push([(e1-e0)/(.78*S)*100,Math.sqrt(v/T)/S*100,T/S/S,d.sec,(Math.round(Y)-y0-D.findIndex(v=>v>250))/(.78*S)*100])}return O});
 const say=(k)=>{const V=r.map(q=>q[k]),m=V.reduce((a,b)=>a+b)/V.length;return `${m.toFixed(1)} (${Math.min(...V).toFixed(1)}–${Math.max(...V).toFixed(1)}, sapma %${(100*Math.sqrt(V.reduce((a,b)=>a+(b-m)**2,0)/V.length)/m).toFixed(1)})`};
 console.log(w,'bölüm',bl,'duruş',[...new Set(r.map(q=>q[3]))].join(''),'| görünen en (taş çapının %si)',say(0),'| üst kenar',say(4),'| ışığın yayılımı',say(1),'| ışık',say(2));await b.close();sv.close()});
