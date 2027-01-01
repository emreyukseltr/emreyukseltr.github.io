// kuyumcu.html yedek filmi: 3B hiç açılamayan cihazda yüzüğün kaydırma yolculuğu ve tasarım bölümü, aynı 3B yüzüğün önceden çekilmiş kareleriyle sürer.
//   node araclar/kuyumcu/film.js a b c d e f   → media/kuyumcu/film/<ad>.bin (yarım tur, 96 kare; yüzük yarım turda kendisiyle aynı görünür)
//   node araclar/kuyumcu/film.js t0 t1 t2      → media/kuyumcu/film/t/<metal><taş><yüzey>-<genişlik×2>.webp (tasarım seçenekleri, metal başına 78)
// Yüzük, taş, KD/KM ya da CF değişince yeniden çalıştır ve sayfadaki FV sayısını artır; duruşlar (SET) sayfadaki FK ile aynı olmalı.
const fs=require('fs'),path=require('path'),http=require('http'),os=require('os'),{execFileSync}=require('child_process'),{chromium}=require('playwright');
const R=path.join(__dirname,'../..'),N=96,ISCI=+process.env.ISCI||2,O=R+'/media/kuyumcu/film';
fs.mkdirSync(O+'/t',{recursive:true});
// ek: eğim, rz: yana yatış, f: taşa odak (sahne duraklarıyla aynı); kutu: yüzük çapı cinsinden sol, üst, kenar; boy: karenin pikseli; oran: yüzük çapı / ekran boyu (perspektif)
const SET={a:{rx:.30,rz:-.12,f:0,m:0},b:{rx:.66,rz:.02,f:1,m:0,kutu:[-.69,-.35,1.38],boy:1440,oran:.9,dp:1.25,q:56},c:{rx:-.08,rz:.45,f:.12,m:0,kutu:[-.66,-.64,1.32],boy:760,dp:2},d:{rx:1.12,rz:.12,f:0,m:0},e:{rx:.32,rz:-.06,f:0,m:1},f:{rx:.32,rz:-.06,f:0,m:2}};
let h=fs.readFileSync(R+'/kuyumcu.html','utf8');
const d=(a,b)=>{if(!h.includes(a))throw Error('bulunamadı: '+a);h=h.split(a).join(b)};
d("alpha: false","alpha: true");d("renderer.setClearColor(0x0b0a09, 1)","renderer.setClearColor(0x000000, 0)");d("scene.add(bg);","");
d("raf = requestAnimationFrame(frame);\n      var idle","window.__kare = function (r, st, kk, m, cfg) { W.__S = st; W.__k = kk; W.__m = m; if (cfg) for (var q in cfg) CFG[q] = cfg[q]; turn = r; update(20, 0); update(20, 0); turn = r; update(20, 0); renderer.render(scene, camera); };\n      if (window.__S) return;\n      var idle");
d("var a = 1 - Math.exp(-dt * 5.2)","if (W.__S) { for (var q in W.__S) tgt[q] = W.__S[q]; kk = W.__k; first = true; }\n      var a = 1 - Math.exp(-dt * 5.2)");
d("mT += (CFG.metal - mT) * kk;","mT += (CFG.metal - mT) * kk; if (W.__S && !kk) mT = W.__m;");
d("var tierName = (weak ||","var tierName = 'hi', eskiKat = (weak ||");d("hi: { dpr: 2, px: 2.6e6","hi: { dpr: 4, px: 16e6");d("var glc = null, AA = !mobile && (W.devicePixelRatio || 1) < 1.5;","var glc = null, AA = true;");d("avg > 24","false");
d("preserveDrawingBuffer: false","preserveDrawingBuffer: true");d("transparent: true, depthWrite: false, blending: THREE.AdditiveBlending","visible: false");
d("</head>","<style>html,body{background:none!important}body>*:not(#gl){visibility:hidden!important}#poster{display:none!important}#gl{transition:none!important}</style></head>");
const T={'.js':'text/javascript','.webp':'image/webp','.woff2':'font/woff2'};
const PY=(kod,...a)=>execFileSync('python3',['-c',kod,...a],{stdio:'inherit'});
const s=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u=='/k'){r.setHeader('content-type','text/html;charset=utf-8');return r.end(h)}try{r.setHeader('content-type',T[path.extname(u)]||'text/plain');r.end(fs.readFileSync(R+u))}catch(e){r.statusCode=404;r.end()}}).listen(0,async()=>{
const b=await chromium.launch(),P=s.address().port;
const cek=async(isler,V,dp,kutu,K)=>{await Promise.all([...Array(ISCI)].map(async(_,j)=>{const p=await b.newPage({viewport:{width:V,height:V},deviceScaleFactor:dp,locale:'tr-TR'});await p.goto(`http://127.0.0.1:${P}/k?3b=1`);await p.waitForFunction(()=>window.__kare,null,{timeout:60000});
  for(let i=j;i<isler.length;i+=ISCI){await p.evaluate(a=>window.__kare(...a),isler[i].a);await p.screenshot({path:`${K}/${isler[i].ad}.png`,omitBackground:true,clip:kutu})}await p.close()}))};
for(const ad of process.argv.slice(2)){const K=fs.mkdtempSync(path.join(os.tmpdir(),'film-')),t0=Date.now();
  if(ad[0]!='t'){const S=SET[ad],ku=S.kutu||[-.625,-.625,1.25],boy=S.boy||720,or=S.oran||.58,V=boy,sz=V/ku[2],VH=Math.max(V,Math.round(sz/or));
    const cx=(VH-V)/2-ku[0]*sz,cy=(VH-V)/2-ku[1]*sz,st={cx,cy,sz,rx:S.rx,rz:S.rz,ry:0,f:S.f,sp:0,sh:0,spot:1};
    await cek([...Array(N)].map((_,i)=>({ad:String(i).padStart(3,'0'),a:[Math.PI*i/N,st,0,S.m,null]})),VH,S.dp||2,{x:(VH-V)/2,y:(VH-V)/2,width:V,height:V},K);
    PY(`
import sys,glob,io,struct
from PIL import Image
K,o,boy,q=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
B=[]
for f in sorted(glob.glob(K+'/*.png')):
    i=Image.open(f).convert('RGBa').resize((boy,boy),Image.LANCZOS).convert('RGBA');b=io.BytesIO();i.save(b,'webp',quality=q,alpha_quality=70,method=6);B.append(b.getvalue())
open(o,'wb').write(struct.pack('<%dI'%(len(B)+1),len(B),*map(len,B))+b''.join(B))
print(o,len(B),sum(map(len,B))//1024,'KB')`,K,`${O}/${ad}.bin`,String(boy),String(S.q||64))}
  else{const m=+ad[1],V=440,sz=V/1.25,VH=Math.round(sz/.5),st={cx:VH/2,cy:VH/2,sz,rx:.5,rz:-.16,ry:0,f:0,sp:0,sh:0,spot:1},I=[];
    for(let t=0;t<3;t++)for(let y=0;y<2;y++)for(let g=4;g<=16;g++)I.push({ad:`${m}${t}${y}-${g}`,a:[.62,st,1,m,{metal:m,stone:t,fin:y,width:g/2}]});
    await cek(I,VH,2.5,{x:(VH-V)/2,y:(VH-V)/2,width:V,height:V},K);
    PY(`
import sys,glob,os
from PIL import Image
K,o=sys.argv[1:3];t=0
for f in sorted(glob.glob(K+'/*.png')):
    p=o+'/'+os.path.basename(f)[:-4]+'.webp';Image.open(f).convert('RGBa').resize((560,560),Image.LANCZOS).convert('RGBA').save(p,quality=70,alpha_quality=75,method=6);t+=os.path.getsize(p)
print(o,t//1024,'KB')`,K,O+'/t')}
  fs.rmSync(K,{recursive:true});console.log(ad,Math.round((Date.now()-t0)/1000)+' sn')}
await b.close();s.close()});
