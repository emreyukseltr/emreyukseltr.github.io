// kuyumcu.html yedek filmi: 3B hiç açılamayan cihazda yüzüğün kaydırma yolculuğu ve tasarım bölümü, aynı 3B yüzüğün önceden çekilmiş kareleriyle sürer.
//   node araclar/kuyumcu/film.js a b c d e f   → media/kuyumcu/film/<ad>.bin (yarım tur, 96 kare; yüzük yarım turda kendisiyle aynı görünür)
//   node araclar/kuyumcu/film.js va vb vc … vz → media/kuyumcu/film/v/<ad>.bin (asıl kullanılan akıcı döngüler: yarım tur 384 kare, 24 döngü; üstteki a…f yalnız WebCodecs'i olmayan eski tarayıcı için)
//   node araclar/kuyumcu/film.js t0 t1 t2      → media/kuyumcu/film/t/<metal><taş><yüzey>-<genişlik×2>.webp (tasarım seçenekleri, metal başına 78)
//   va…vz değişince ardından python3 araclar/kuyumcu/hafif.py a b … z (zayıf cihaz için küçük kopyalar, film/h) ve hizli.py a b … z (hızlı kaydırma kareleri, film/q)
// Yüzük, taş, KD/KM ya da CF değişince yeniden çalıştır ve sayfadaki FV sayısını artır; duruşlar (SET) sayfadaki FK ile aynı olmalı.
const fs=require('fs'),path=require('path'),http=require('http'),os=require('os'),{execFileSync}=require('child_process'),{chromium}=require('playwright');
const R=path.join(__dirname,'../..'),N=96,ISCI=+process.env.ISCI||2,O=R+'/media/kuyumcu/film';
fs.mkdirSync(O+'/t',{recursive:true});
// ek: eğim, rz: yana yatış, f: taşa odak (sahne duraklarıyla aynı); kutu: yüzük çapı cinsinden sol, üst, kenar; boy: karenin pikseli; oran: yüzük çapı / ekran boyu (perspektif)
const SET={a:{rx:.30,rz:-.12,f:0,m:0},b:{rx:.66,rz:.02,f:1,m:0,kutu:[-.69,-.35,1.38],boy:1440,oran:.9,dp:1.25,q:56},c:{rx:-.08,rz:.45,f:.12,m:0,kutu:[-.66,-.64,1.32],boy:760,dp:2},d:{rx:1.12,rz:.12,f:0,m:0},e:{rx:.32,rz:-.06,f:0,m:1},f:{rx:.32,rz:-.06,f:0,m:2}};
// akıcı döngüler (va, vb … vz): yarım tur 384 kare, VP9. Eğimler, kare yeri ve kamera (VK, KU, iz) sayfadan okunur; burada yalnız boy (16'nın katı) ve kalite durur.
// İki katman: halka (omuz taşlarıyla) ve taş başlığı (taş, tırnaklar; halkanın önünde kalan yerleri kesilmiş). Kare düzeni, halkanın boyu B iken:
//   üst B×B halka (siyah zemin) · altta solda halkanın yarı boy silueti (beyaz zemin, iki yanından kırpık) · ortada taş (siyah zemin) · sağında taşın yarı boy silueti. Ölçüler sayfadaki duzen() ile aynı.
const VN=384,VG=24,G0={boy:896,q:42},VSET={va:{boy:960,g:8},vb:{boy:1344,q:40},vc:{boy:896},vd:{boy:896},vk:{boy:960,q:42},vl:{boy:1008,q:42},vm:{boy:1104,q:40},vy:{boy:1152,q:42},vn:{boy:1200,q:42},vz:{boy:1280,q:41},vg:G0,vh:G0,vi:G0,vj:G0,vo:G0,vs:G0,vu:G0,vv:G0,vw:G0,vx:G0,ve:{boy:800},vf:{boy:800},vp:{boy:640},vr:{boy:640}};
let h=fs.readFileSync(process.env.SAYFA||R+'/kuyumcu.html','utf8');   // SAYFA: henüz yayında olmayan deneme kopyasından çekmek için
const VK=eval('('+h.match(/var VK = (\{[\s\S]*?\n  \})/)[1]+')'),KU=eval(h.match(/KU = (\[[^\]]+\])/)[1]),iz=eval('(()=>{'+h.match(/var UZ = .*\n\s*function iz\(.*/)[0]+';return iz})()');
const d=(a,b)=>{if(!h.includes(a))throw Error('bulunamadı: '+a);h=h.split(a).join(b)};
d("alpha: false","alpha: true");d("renderer.setClearColor(0x0b0a09, 1)","renderer.setClearColor(0x000000, 0)");d("scene.add(bg);","");
d("raf = requestAnimationFrame(frame);\n      var idle","window.__kare = function (r, st, kk, m, cfg) { W.__S = st; W.__k = kk; W.__m = m; if (cfg) for (var q in cfg) CFG[q] = cfg[q]; turn = r; update(20, 0); update(20, 0); turn = r; update(20, 0); renderer.render(scene, camera); };\n      var HO = new THREE.MeshBasicMaterial({ colorWrite: false, morphTargets: true }), HO2 = new THREE.MeshBasicMaterial({ colorWrite: false }), ovc = D.createElement('canvas'), ovq = ovc.getContext('2d');\n      window.__ikili = function (r, st, m, B, kb, nb, VH) { W.__VH = VH; var E = renderer.domElement, M; W.__S = st; W.__k = 0; W.__m = m; turn = r; update(20, 0); update(20, 0); turn = r; update(20, 0);\n        ovc.width = B; ovc.height = B + nb[3]; var h0 = head.visible, d0 = diamond.visible; head.visible = diamond.visible = false; renderer.render(scene, camera); ovq.drawImage(E, 0, 0);\n        head.visible = h0; diamond.visible = d0; M = [band.material, pave.material, beads.material]; band.material = HO; pave.material = beads.material = HO2; renderer.setScissorTest(true); renderer.setScissor(nb[4][0], nb[4][1], nb[4][2], nb[4][3]); renderer.render(scene, camera); renderer.setScissorTest(false); ovq.drawImage(E, nb[0], nb[1], nb[2], nb[3], 0, B, nb[2], nb[3]);\n        band.material = M[0]; pave.material = M[1]; beads.material = M[2]; return ovc.toDataURL('image/png'); };\n      if (window.__S) return;\n      var idle");
d("var a = 1 - Math.exp(-dt * 5.2)","if (W.__S) { for (var q in W.__S) tgt[q] = W.__S[q]; kk = W.__k; first = true; }\n      var a = 1 - Math.exp(-dt * 5.2)");
d("mT += (CFG.metal - mT) * kk;","mT += (CFG.metal - mT) * kk; if (W.__S && !kk) mT = W.__m;");
d("var s = cur.sz / CH * VIS / 2.36","var s = cur.sz / (W.__VH || CH) * VIS / 2.36");d("camera.setViewOffset(CW, CH, CW / 2 - cur.cx, CH / 2 - cur.cy, CW, CH)","camera.setViewOffset(W.__VH || CW, W.__VH || CH, (W.__VH || CW) / 2 - cur.cx, (W.__VH || CH) / 2 - cur.cy, CW, CH)");
d("var tierName = (weak ||","var tierName = 'hi', eskiKat = (weak ||");d("hi: { dpr: 2, px: 2.6e6","hi: { dpr: 4, px: 16e6");d("var glc = null, AA = !mobile && (W.devicePixelRatio || 1) < 1.5;","var glc = null, AA = true;");
d("preserveDrawingBuffer: false","preserveDrawingBuffer: true");d("transparent: true, depthWrite: false, blending: THREE.AdditiveBlending","visible: false");
d("</head>","<style>html,body{background:none!important}body>*:not(#gl){visibility:hidden!important}#poster{display:none!important}#gl{transition:none!important}</style></head>");
const T={'.js':'text/javascript','.webp':'image/webp','.woff2':'font/woff2'};
const PY=(kod,...a)=>execFileSync('python3',['-c',kod,...a],{stdio:'inherit'});
const s=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u=='/k'){r.setHeader('content-type','text/html;charset=utf-8');return r.end(h)}try{r.setHeader('content-type',T[path.extname(u)]||'text/plain');r.end(fs.readFileSync(R+u))}catch(e){r.statusCode=404;r.end()}}).listen(0,async()=>{
const b=await chromium.launch(),P=s.address().port;
const cek=async(isler,V,dp,kutu,K)=>{await Promise.all([...Array(ISCI)].map(async(_,j)=>{const p=await b.newPage({viewport:{width:V,height:V},deviceScaleFactor:dp,locale:'tr-TR'});await p.goto(`http://127.0.0.1:${P}/k?3b=1`);await p.waitForFunction(()=>window.__kare,null,{timeout:60000});
  for(let i=j;i<isler.length;i+=ISCI){await p.evaluate(a=>window.__kare(...a),isler[i].a);await p.screenshot({path:`${K}/${isler[i].ad}.png`,omitBackground:true,clip:kutu})}await p.close()}))};
for(const ad of process.argv.slice(2)){const K=fs.mkdtempSync(path.join(os.tmpdir(),'film-')),t0=Date.now();
  if(ad[0]=='v'){const S=VSET[ad],K0=VK[ad[1]],ku=K0.k||KU,B=S.boy,q=2.36*ku[2]/B,SS=+process.env.SS||1.5,sz=B/ku[2],st={cx:-ku[0]*sz,cy:-ku[1]*sz,sz,rx:K0.rx,rz:0,ry:0,f:0,sp:0,sh:0,spot:1};
    // taş katmanının yeri: görünen uçların kutusu, dışa doğru 8 piksele yuvarlanır
    const s1=Math.sin(K0.rx),c1=Math.cos(K0.rx),N=[];for(let t=0;t<360;t+=5)for(const[r,y]of[[.43,1.46],[.43,1.56],[.37,1.625],[.28,1.33],[.07,1.07],[.24,1.64]])N.push(iz(r*Math.sin(t*Math.PI/180),y,r*Math.cos(t*Math.PI/180),s1,c1));
    const u=(f,k)=>f(...N.map(p=>p[k])),aw=8*Math.ceil((u(Math.max,0)-u(Math.min,0)+.05)/q/8),ah=8*Math.ceil((u(Math.max,1)-u(Math.min,1)+.05)/q/8),hx=Math.round(-ku[0]*2.36/q-aw/2),hy=Math.round(((u(Math.max,1)+u(Math.min,1))/2-ku[1]*2.36)/q-ah/2),bs=[hx*q+ku[0]*2.36,hy*q+ku[1]*2.36,aw*q,ah*q];
    const mx=8*Math.floor(B*.0375/8+.5),ax=B/2-2*mx+8,ax2=ax+aw+8;if(ax2+aw/2>B||ah>B/2||hy<0)throw Error('kare dar '+[ad,aw,ah,ax2+aw/2,B,hy]);
    const kare=process.env.KARE?process.env.KARE.split(',').map(Number):[...Array(VN).keys()];
    await Promise.all([...Array(ISCI)].map(async(_,j)=>{const bj=await chromium.launch(),p=await bj.newPage({viewport:{width:B,height:B},deviceScaleFactor:SS,locale:'tr-TR'});p.on('pageerror',e=>{console.error('sayfa hatası:',e.message);process.exit(1)});await p.goto(`http://127.0.0.1:${P}/k?3b=1`);await p.waitForFunction(()=>window.__ikili,null,{timeout:45000});
      for(let i=j;i<kare.length;i+=ISCI){const r=await p.evaluate(a=>window.__ikili(...a),[Math.PI*kare[i]/VN,st,K0.m,B*SS,0,[hx*SS,hy*SS,aw*SS,ah*SS,[hx,B-hy-ah,aw,ah]],sz/.58]);fs.writeFileSync(`${K}/${String(i).padStart(3,'0')}.png`,Buffer.from(r.slice(22),'base64'))}await bj.close()}));   // her işçi kendi tarayıcısında: çizim tek çekirdekte sıkışmaz
    if(process.env.KARE){fs.cpSync(K,process.env.KCIK,{recursive:true});console.log(ad,JSON.stringify({B,SS,hx,hy,aw,ah,mx,ax,ax2,bs,ku}));fs.rmSync(K,{recursive:true});continue}
    PY(`
import sys,struct,subprocess,os,json
K,o,A=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])
B,SS,aw,ah,mx,ax,ax2,q,G=[A[k] for k in 'B SS aw ah mx ax ax2 q G'.split()];y=B//2;V=int(B*SS);U=lambda a:int(a*SS)
R='format=gbrp,scale=%d:%d:flags=lanczos+accurate_rnd+full_chroma_int:out_color_matrix=bt709:out_range=tv,format=yuv420p';M='alphaextract,negate,scale=%d:%d:flags=area,format=gray,scale=%d:%d:in_range=pc:out_range=tv,format=yuv420p'
F=f'[0]split[h][t];[h]crop={V}:{V}:0:0,split[x][y];[t]crop={U(aw)}:{U(ah)}:0:{V},split[z][w];[x]premultiply=inplace=1,{R%(B,B)},pad={B}:{B+y}:0:0:black[r];[y]{M%(y,y,y,y)},crop={y-2*mx}:{y}:{mx}:0[m];[z]premultiply=inplace=1,{R%(aw,ah)}[zr];[w]{M%(aw//2,ah//2,aw//2,ah//2)}[wm];[r][m]overlay=0:{B}:format=yuv420[a];[a][zr]overlay={ax}:{B}:format=yuv420[b];[b][wm]overlay={ax2}:{B}:format=yuv420'
subprocess.run(['ffmpeg','-v','error','-y','-framerate','60','-i',K+'/%03d.png','-filter_complex',F,'-c:v','libvpx-vp9','-crf',str(q),'-b:v','0','-g',str(G),'-keyint_min',str(G),'-lag-in-frames','16','-auto-alt-ref','1','-row-mt','1','-threads','4','-deadline','good','-cpu-used','2','-f','ivf',K+'/o.ivf'],check=True)
b=open(K+'/o.ivf','rb').read();p=32;C=[]
while p<len(b):
    z=struct.unpack_from('<I',b,p)[0];C.append(b[p+12:p+12+z]);p+=12+z
n=len(C);os.makedirs(os.path.dirname(o),exist_ok=True)
open(o,'wb').write(struct.pack('<%dI'%(n+3),n,G,B,*map(len,C))+bytes(8*n)+struct.pack('<4f',*A['bs'])+bytes(48*n)+b''.join(C));print(o,n,'kare',sum(map(len,C))//1024,'KB')`,K,`${O}/v/${ad[1]}.bin`,JSON.stringify({B,SS,aw,ah,mx,ax,ax2,bs,q:S.q||38,G:S.g||VG}));execFileSync('python3',[__dirname+'/kutu.py',`${O}/v/${ad[1]}.bin`],{stdio:'inherit'});}
  else if(ad[0]!='t'){const S=SET[ad],ku=S.kutu||[-.625,-.625,1.25],boy=S.boy||720,or=S.oran||.58,V=boy,sz=V/ku[2],VH=Math.max(V,Math.round(sz/or));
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
