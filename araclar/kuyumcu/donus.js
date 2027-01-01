// kuyumcu.html yedek dönüşü: 3B açılamayan cihazda görünen, kendi yüzüğümüzün dönen görüntüsü → media/kuyumcu/donus.webp
// Yüzük yarım turda kendisiyle aynı göründüğü için yarım tur yeter. Yüzüğün biçimi, taşı ya da KM ilk satırı değişince: node araclar/kuyumcu/donus.js
const fs=require('fs'),path=require('path'),http=require('http'),os=require('os'),{execFileSync}=require('child_process'),{chromium}=require('playwright');
const R=path.join(__dirname,'../..'),N=+process.env.KARE||96,ISCI=3,K=fs.mkdtempSync(path.join(os.tmpdir(),'donus-'));
let h=fs.readFileSync(R+'/kuyumcu.html','utf8');
const d=(a,b)=>{if(!h.includes(a))throw Error('bulunamadı: '+a);h=h.split(a).join(b)};
d("alpha: false","alpha: true");d("renderer.setClearColor(0x0b0a09, 1)","renderer.setClearColor(0x000000, 0)");d("scene.add(bg);","");
d("raf = requestAnimationFrame(frame);\n      var idle","window.__kare = function (r) { turn = r; update(0, 0); renderer.render(scene, camera); };\n      var idle");
d("update(dt, now);","update(0, 0);");d("var tierName = (weak ||","var tierName = 'hi', eskiKat = (weak ||");d("hi: { dpr: 2, px: 2.6e6","hi: { dpr: 4, px: 16e6");d("var glc = null, AA = !mobile && (W.devicePixelRatio || 1) < 1.5;","var glc = null, AA = true;");d("avg > 24","false");
d("failIfMajorPerformanceCaveat: true","failIfMajorPerformanceCaveat: false");d("preserveDrawingBuffer: false","preserveDrawingBuffer: true");d("transparent: true, depthWrite: false, blending: THREE.AdditiveBlending","visible: false");
d("</head>","<style>html,body{background:none!important}body>*:not(#gl){visibility:hidden!important}#poster{display:none}#gl{transition:none}</style></head>");
const T={'.js':'text/javascript','.webp':'image/webp','.woff2':'font/woff2'};
const s=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u=='/k'){r.setHeader('content-type','text/html;charset=utf-8');return r.end(h)}try{r.setHeader('content-type',T[path.extname(u)]||'text/plain');r.end(fs.readFileSync(R+u))}catch(e){r.statusCode=404;r.end()}}).listen(0,async()=>{
const b=await chromium.launch(),P=s.address().port,w=390,hh=844,S=.62*390/.8,x=.5*w-S/2,y=.285*hh-S/2;
await Promise.all([...Array(ISCI)].map(async(_,j)=>{const p=await b.newPage({viewport:{width:w,height:hh},deviceScaleFactor:3,locale:'tr-TR'});await p.goto(`http://127.0.0.1:${P}/k`);await p.waitForFunction(()=>window.__kare,null,{timeout:60000});
  for(let i=j;i<N;i+=ISCI){await p.evaluate(r=>window.__kare(r),Math.PI*i/N);await p.screenshot({path:`${K}/${String(i).padStart(3,'0')}.png`,omitBackground:true,clip:{x,y,width:S,height:S}})}}));
await b.close();s.close();
execFileSync('python3',['-c',`
from PIL import Image
import glob
F=[Image.open(f).convert('RGBa').resize((540,540),Image.LANCZOS).convert('RGBA') for f in sorted(glob.glob('${K}/*.png'))]
F[0].save('${R}/media/kuyumcu/donus.webp',save_all=True,append_images=F[1:],duration=62,loop=0,quality=46,alpha_quality=50,method=4)
print(len(F))`],{stdio:'inherit'});if(!process.env.SAKLA)fs.rmSync(K,{recursive:true});else console.log(K);console.log(Math.round(fs.statSync(R+'/media/kuyumcu/donus.webp').size/1024)+' KB')});
