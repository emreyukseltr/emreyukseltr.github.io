// kuyumcu.html açılış görüntüsü: 3B yüzüğün ilk karesini saydam zeminle çeker → media/kuyumcu/yuzuk-{d,m}.webp
// Yüzüğün biçimi, taşı ya da KD/KM ilk satırı değişince yeniden çalıştır: node araclar/kuyumcu/ilk-kare.js
const fs=require('fs'),path=require('path'),http=require('http'),{execFileSync}=require('child_process'),{chromium}=require('playwright');
const R=path.join(__dirname,'../..');
let h=fs.readFileSync(R+'/kuyumcu.html','utf8');
const d=(a,b)=>{if(!h.includes(a))throw Error('bulunamadı: '+a);h=h.split(a).join(b)};
d("alpha: false","alpha: true");d("renderer.setClearColor(0x0b0a09, 1)","renderer.setClearColor(0x000000, 0)");d("scene.add(bg);","");
d("update(dt, now);","update(0, 0);");d("var tierName = (weak ||","var tierName = 'hi', eskiKat = (weak ||");d("hi: { dpr: 2, px: 2.6e6","hi: { dpr: 4, px: 16e6");d("var glc = null, AA = !mobile && (W.devicePixelRatio || 1) < 1.5;","var glc = null, AA = true;");d("avg > 24","false");
d("failIfMajorPerformanceCaveat: true","failIfMajorPerformanceCaveat: false");d("transparent: true, depthWrite: false, blending: THREE.AdditiveBlending","visible: false");
d("</head>","<style>html,body{background:none!important}body>*:not(#gl){visibility:hidden!important}#poster{display:none}#gl{transition:none}</style></head>");
const T={'.js':'text/javascript','.webp':'image/webp','.woff2':'font/woff2'};
const s=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u=='/k'){r.setHeader('content-type','text/html;charset=utf-8');return r.end(h)}try{r.setHeader('content-type',T[path.extname(u)]||'text/plain');r.end(fs.readFileSync(R+u))}catch(e){r.statusCode=404;r.end()}}).listen(0,async()=>{
const b=await chromium.launch(),P=s.address().port;
await Promise.all([['d',1366,768,.58,.70,.50,768,3],['m',390,844,.62,.5,.285,390,4]].map(async([ad,w,hh,k,cx,cy,mn,dp])=>{
  const p=await b.newPage({viewport:{width:w,height:hh},deviceScaleFactor:dp,locale:'tr-TR'});await p.goto(`http://127.0.0.1:${P}/k?3b=1`);await p.waitForSelector('html.gl',{timeout:90000});await p.waitForTimeout(2500);
  const S=k*mn/.8,x=cx*w-S/2,y=cy*hh-S/2,o=`/tmp/yuzuk-${ad}.png`;await p.screenshot({path:o,omitBackground:true,clip:{x,y,width:S,height:S},timeout:60000});
  execFileSync('python3',['-c',`from PIL import Image;i=Image.open('${o}').convert('RGBA');print(i.size);i=i.convert('RGBa').resize((960,960),Image.LANCZOS).convert('RGBA');i.save('${R}/media/kuyumcu/yuzuk-${ad}.webp',quality=88,method=6)`],{stdio:'inherit'})}));
await b.close();s.close()});
