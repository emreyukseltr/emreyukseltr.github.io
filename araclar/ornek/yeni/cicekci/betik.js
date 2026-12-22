/* çiçekler: resim, ad, fiyat, boy, dolgu (kenarda durur), dik (az döner), mevsim [ilk ay, son ay], vazo ömrü */
var CC=[['gul','Pembe gül',110],['gulk','Fuşya gül',110,.96],['gulm','Mercan gül',120],['gulb','Beyaz gül',110,1.02],['guls','Sarı gül',110],['karanfil','Karanfil',50,.9],['papatya','Papatya',60,.86],['gerbera','Pembe gerbera',85],['gerberat','Turuncu gerbera',85],['aycicek','Ayçiçeği',130,1.1],['ortanca','Ortanca',220,1.16],['lale','Lale',90,.84,0,1,[12,5]],['sakayik','Şakayık',260,1.12,0,0,[4,6]],['sakayikm','Mercan şakayık',280,1.1,0,0,[4,6]],['dalya','Dalya',150,1,0,0,[7,10]],['lavanta','Lavanta demeti',90,1,1]].map(function(k){return{k:k[0],ad:k[1],f:k[2],g:k[3],d:k[4],dik:k[5],ay:k[6]}}),KI={},KAG=['Kraft','Beyaz','Lacivert','Pembe'],PAK=150,nt=$('#nt');
CC.forEach(function(c,i){KI[c.k]=i});
/* buket: gerçek çiçek fotoğrafları, kâğıt ve kurdele çizimle. Birim alan 1000 birim genişlikte */
var bc=$('#bk'),b2=bc.getContext('2d'),RS={},KL={},KG=[{k:['#cfa36c','#b98a52','#e6c394'],r:['#e0322f','#a81c1f','#f4655c']},{k:['#f7f4ef','#dcd5cc','#ffffff'],r:['#2f7d55','#1b573a','#5aa87e']},{k:['#2c2f4d','#1c1f38','#4b4f76'],r:['#ffd257','#d19d1d','#ffe697']},{k:['#f4b9c3','#de95a2','#fddbe1'],r:['#8f1f45','#620f2c','#b94a6e']}],kgt=0,BS=[],PZ=[],bKare=0,NOT='',GR={R:200,z:1,x:0,y:0},LV=[-114,-60,-88,-146,-34,-101,-74,-130,-47];
function yari(n){return n<2?128:98+205*Math.sqrt(Math.min(n,30)/30)}
function yer_(n,i){var R=yari(n),a=i*2.39996+.9,q=n<2?0:Math.sqrt((i+.1)/(n-.55)),s=Math.min(338,3.72*R/Math.sqrt(n))*(1-.13*q);var dy=q*Math.sin(a)*.9,dx=q*Math.cos(a)*1.06;if(dy>.22)dx*=1-(dy-.22)*.85;return{x:500+R*dx,y:440+R*dy,s:s,a:a,q:q}}
function yol(p){b2.beginPath();p.forEach(function(v,i){if(!i)b2.moveTo(v[0],v[1]);else if(v.length===2)b2.lineTo(v[0],v[1]);else if(v.length===4)b2.quadraticCurveTo(v[0],v[1],v[2],v[3]);else b2.bezierCurveTo(v[0],v[1],v[2],v[3],v[4],v[5])});b2.closePath()}
function golge(){b2.lineJoin='round';[44,32,21,11].forEach(function(w,i){b2.lineWidth=w;b2.strokeStyle='rgba(20,16,50,'+[.035,.05,.07,.09][i]+')';b2.stroke()})}
function boya(x0,y0,x1,y1,D){var g=b2.createLinearGradient(x0,y0,x1,y1);D.forEach(function(d){g.addColorStop(d[0],d[1])});return g}
/* resimler bir kez çözülüp tuvale alınır (RS açık, KL gölgeli hali); çizim sırasında takılma olmaz */
function hazirla(k,m){[RS,KL].forEach(function(o,i){var c=D.createElement('canvas'),x=c.getContext('2d');c.width=m.naturalWidth;c.height=m.naturalHeight;x.drawImage(m,0,0);if(i){x.globalCompositeOperation='source-atop';x.fillStyle='#1b1440';x.fillRect(0,0,c.width,c.height)}o[k]=c})}
function resim(k,x,y,s,r,sx,ko){var m=RS[k];if(!m)return;var b=Math.max(m.width,m.height),w=s*m.width/b,h=s*m.height/b;b2.save();b2.translate(x,y);if(sx){b2.rotate(sx[0]);b2.scale(sx[1],1);b2.rotate(-sx[0])}b2.rotate(r);b2.drawImage(m,-w/2,-h/2,w,h);if(ko>.02){b2.globalAlpha=ko;b2.drawImage(KL[k],-w/2,-h/2,w,h);b2.globalAlpha=1}b2.restore()}
function buketCiz(R){var g=KG[kgt],k=g.k,kr=g.r,W=bc.width,H=bc.height,n=PZ.length,cx=500,cy=440,ky=850,P=R+100,ust=cy-P*1.17-6,yr=Math.max(470,P*1.17+14),z=Math.min(W/(2*yr),H/(1108-ust)),i;GR={R:R,z:z,x:W/2-cx*z,y:(H-(1108-ust)*z)/2-ust*z};
 b2.setTransform(1,0,0,1,0,0);b2.clearRect(0,0,W,H);b2.setTransform(z,0,0,z,GR.x,GR.y);
 /* saplar */
 var sn=Math.max(3,Math.min(n,13));b2.lineCap='round';for(i=0;i<sn;i++){var u=(i/(sn-1)-.5)*2;b2.strokeStyle=i%3?'#4e8a4a':'#2f6a3b';b2.lineWidth=11;b2.beginPath();b2.moveTo(cx+u*26,ky);b2.quadraticCurveTo(cx+u*34,970,cx+u*80,1068+((i*37)%5)*7);b2.stroke()}
 /* arka kâğıtlar */
 [-168,-12,-140,-40,-112,-68,-90].forEach(function(d,j){var a=d*Math.PI/180,w=.42,r1=P*(.98+.05*((j*3)%4)/3),t=[cx+Math.cos(a)*r1*1.13,cy+Math.sin(a)*r1*1.1],s1=[cx+Math.cos(a-w)*r1*.96,cy+Math.sin(a-w)*r1*.94],s2=[cx+Math.cos(a+w)*r1*.96,cy+Math.sin(a+w)*r1*.94];yol([[cx-44,ky],[cx-44+(s1[0]-cx)*.3,ky-180,s1[0],s1[1]],[(s1[0]+t[0])/2-8,(s1[1]+t[1])/2+7,t[0],t[1]],[(s2[0]+t[0])/2+8,(s2[1]+t[1])/2+7,s2[0],s2[1]],[cx+44+(s2[0]-cx)*.3,ky-180,cx+44,ky]]);b2.fillStyle=boya(t[0],t[1],cx,ky,[[0,j%2?k[2]:k[0]],[.35,k[0]],[1,k[1]]]);b2.fill();b2.strokeStyle='rgba(255,255,255,.28)';b2.lineWidth=2.5;b2.stroke()});
 /* buketin içi gölge */
 var gl=b2.createRadialGradient(cx,cy,R*.2,cx,cy,R*1.06);gl.addColorStop(0,'rgba(18,26,20,.62)');gl.addColorStop(.62,'rgba(18,26,20,.4)');gl.addColorStop(1,'rgba(18,26,20,0)');b2.fillStyle=gl;b2.beginPath();b2.arc(cx,cy,R*1.06,0,7);b2.fill();
 /* yeşillik: dış yay, sonra çiçeklerin arasını dolduran iç halka */
 if(n){var yg=Math.min(11,4+Math.floor(n/2.4));for(i=0;i<yg;i++){var a=-Math.PI/2+(i-(yg-1)/2)*(3.9/yg),r=R*.84+30;resim('egrelti',cx+Math.cos(a)*r*1.04,cy+Math.sin(a)*r*.92,236+R*.36,a+Math.PI/2+(i%2?.12:-.1),0,i%2?.18:0)}
 for(i=0;i<9;i++){var c=i*.698+.3;resim('egrelti',cx+Math.cos(c)*R*.58,cy+Math.sin(c)*R*.52+8,R*1.12,c+Math.PI/2,0,.36)}}
 /* çiçekler: önce lavanta gibi dolgular, sonra dıştan içe */
 PZ.slice().sort(function(a,b){return(b.dolgu-a.dolgu)||b.q-a.q||a.y-b.y}).forEach(function(p){b2.globalAlpha=1;if(p.dolgu)resim(p.k,p.x,p.y,p.s,p.a+Math.PI/2,0,0);else resim(p.k,p.x,p.y,p.s*(p.g||1),p.r,[p.a,1-.16*p.q],.2*p.q*p.q)});
 /* ön kâğıt: sol, sonra sağ kanat */
 var e=R*1.02+66,uy=cy+R*.52+22;yol([[cx-e,uy-74],[cx-e*.42,uy+64,cx+e*.36,uy+116],[cx+56,ky-70,cx+48,ky+6],[cx-48,ky+6],[cx-70,ky-150,cx-e,uy-74]]);golge();b2.fillStyle=boya(cx-e,uy,cx+60,ky,[[0,k[2]],[.45,k[0]],[1,k[1]]]);b2.fill();
 yol([[cx+e,uy-86],[cx+e*.3,uy+40,cx-e*.4,uy+148],[cx-58,ky-60,cx-48,ky+6],[cx+48,ky+6],[cx+76,ky-150,cx+e,uy-86]]);golge();b2.fillStyle=boya(cx+e,uy,cx-60,ky,[[0,k[2]],[.4,k[0]],[1,k[1]]]);b2.fill();
 b2.strokeStyle='rgba(255,255,255,.4)';b2.lineWidth=3;b2.beginPath();b2.moveTo(cx+e,uy-86);b2.quadraticCurveTo(cx+e*.3,uy+40,cx-e*.4,uy+148);b2.stroke();
 [[.62,-20],[.36,30],[.12,70]].forEach(function(f){b2.strokeStyle='rgba(30,18,10,.13)';b2.lineWidth=3;b2.beginPath();b2.moveTo(cx+e*f[0],uy+f[1]);b2.quadraticCurveTo(cx+e*f[0]*.4,ky-130,cx+10+f[0]*30,ky);b2.stroke()});
 altCiz(z);b2.drawImage(AK_.c,300,770,680,350)}
/* etek, kurdele ve kart ayrı bir tuvalde durur; yalnız renk, not ya da boy değişince yeniden çizilir */
var AK_={c:D.createElement('canvas'),i:''};
function altCiz(z){var q=Math.max(.3,Math.min(bc.width/940,bc.height/1010)),i=[kgt,NOT,nt.placeholder,q.toFixed(3),altCiz.y].join('|');if(AK_.i===i)return;AK_.i=i;var ana=b2,g=KG[kgt],k=g.k,kr=g.r,cx=500,ky=850;AK_.c.width=Math.ceil(680*q);AK_.c.height=Math.ceil(350*q);b2=AK_.c.getContext('2d');b2.setTransform(q,0,0,q,-300*q,-770*q);z=q;
 /* etek */
 yol([[cx-48,ky],[cx-58,ky+94,cx-124,ky+162],[cx-70,ky+190,cx-30,ky+168],[cx+16,ky+198,cx+58,ky+172],[cx+96,ky+190,cx+130,ky+156],[cx+58,ky+94,cx+48,ky]]);b2.fillStyle=boya(cx-130,ky+150,cx+130,ky+120,[[0,k[1]],[.3,k[0]],[.55,k[2]],[.7,k[0]],[1,k[1]]]);b2.fill();
 [-60,-16,26,70].forEach(function(f){b2.strokeStyle='rgba(30,18,10,.16)';b2.lineWidth=3;b2.beginPath();b2.moveTo(cx+f*.5,ky+20);b2.quadraticCurveTo(cx+f*.7,ky+94,cx+f*1.35,ky+162);b2.stroke()});
 /* kurdele */
 b2.save();b2.shadowColor='rgba(20,16,50,.35)';b2.shadowBlur=12*z;b2.shadowOffsetY=5*z;
 [[-1,150,96],[1,136,118]].forEach(function(q){yol([[cx,ky+4],[cx+q[0]*26,ky+70,cx+q[0]*q[2]*.7,ky+q[1]],[cx+q[0]*(q[2]*.7+22),ky+q[1]-20],[cx+q[0]*(q[2]*.7+44),ky+q[1]-2],[cx+q[0]*70,ky+50,cx+q[0]*18,ky-4]]);b2.fillStyle=boya(cx,ky,cx+q[0]*q[2],ky+q[1],[[0,kr[1]],[.5,kr[0]],[1,kr[2]]]);b2.fill()});
 yol([[cx-60,ky-18],[cx,ky-4,cx+60,ky-20],[cx+62,ky+20],[cx,ky+34,cx-62,ky+20]]);b2.fillStyle=boya(cx-60,0,cx+60,0,[[0,kr[1]],[.4,kr[2]],[1,kr[1]]]);b2.fill();
 [-1,1].forEach(function(q){yol([[cx,ky],[cx+q*40,ky-84,cx+q*150,ky-92,cx+q*142,ky-22],[cx+q*136,ky+44,cx+q*46,ky+32,cx,ky]]);b2.fillStyle=boya(cx,ky,cx+q*140,ky-40,[[0,kr[1]],[.35,kr[0]],[.75,kr[2]],[1,kr[0]]]);b2.fill()});
 b2.restore();[-1,1].forEach(function(q){yol([[cx+q*22,ky-4],[cx+q*56,ky-54,cx+q*116,ky-58,cx+q*114,ky-22],[cx+q*110,ky+10,cx+q*50,ky+12,cx+q*22,ky-4]]);b2.fillStyle=kr[1];b2.globalAlpha=.6;b2.fill();b2.globalAlpha=1});
 b2.fillStyle=boya(cx-26,ky-20,cx+26,ky+24,[[0,kr[2]],[1,kr[1]]]);b2.beginPath();if(b2.roundRect)b2.roundRect(cx-25,ky-24,50,48,15);else b2.rect(cx-25,ky-24,50,48);b2.fill();
 /* kart */
 b2.save();b2.strokeStyle='#fff';b2.lineWidth=3;b2.beginPath();b2.moveTo(cx+18,ky+10);b2.quadraticCurveTo(cx+110,ky+20,cx+168,ky+44);b2.stroke();b2.translate(cx+290,ky+108);b2.rotate(.09);b2.shadowColor='rgba(20,16,50,.35)';b2.shadowBlur=18*z;b2.shadowOffsetY=6*z;b2.fillStyle='#fff';b2.beginPath();b2.rect(-158,-84,316,186);b2.fill();b2.shadowColor='transparent';b2.fillStyle='#1c1f4d';b2.beginPath();b2.arc(-132,-60,7,0,7);b2.fill();
 b2.textAlign='center';b2.textBaseline='middle';var yz=NOT||nt.placeholder,f=54,L;b2.fillStyle=NOT?'#1c1f4d':'#8b90b8';do{b2.font=f+"px 'Marck Script',cursive";L=[''];yz.split(' ').forEach(function(w){var q=L[L.length-1]?L[L.length-1]+' '+w:w;if(b2.measureText(q).width>278)L.push(w);else L[L.length-1]=q});if(!L[0])L.shift();f-=3}while(L.length*f*1.05>146&&f>15);L.forEach(function(s,i){b2.fillText(s,4,12+(i-(L.length-1)/2)*(f+3)*1.05,290)});b2.restore()
 b2=ana}
/* dizilişi hedefe yumuşakça taşır */
function diz_(ani){var C=BS.filter(function(k){return!CC[k.c].d}),V=BS.filter(function(k){return CC[k.c].d}),n=C.length,R1=yari(n),t=C.map(function(k,i){var y=yer_(n,i);y.id=k.id;y.c=k.c;return y}).concat(V.map(function(k,i){var a=(LV[i%LV.length]+(i>8?7:0))*Math.PI/180;return{id:k.id,c:k.c,x:500+Math.cos(a)*(R1*.92+26),y:440+Math.sin(a)*(R1*.84+26),s:250+R1*.42,a:a,q:1,dolgu:1}})),R0=diz_.R||R1,t0=0;
 t.forEach(function(y){var o=PZ.filter(function(p){return p.id===y.id})[0],c=CC[y.c];y.k=c.k;y.g=c.g||1;y.dolgu=y.dolgu||0;y.r=((y.id*57)%100/100-.5)*(c.dik?.5:1.6);y.o=o||{x:y.x,y:y.y-210,s:y.s*1.3,a:y.a,q:y.q}});cancelAnimationFrame(bKare);
 function koy(e){PZ=t.map(function(y){var o=y.o,p={id:y.id,c:y.c,k:y.k,g:y.g,dolgu:y.dolgu,r:y.r};['x','y','s','a','q'].forEach(function(j){p[j]=o[j]+(y[j]-o[j])*e});return p});diz_.R=R0+(R1-R0)*e;buketCiz(diz_.R)}
 if(ani||matchMedia('(prefers-reduced-motion:reduce)').matches){koy(1);return}bKare=requestAnimationFrame(function f(z){t0=t0||z;var q=Math.min(1,(z-t0)/520),e=1-Math.pow(1-q,3)+Math.sin(q*3.1416)*.035;koy(q<1?e:1);if(q<1)bKare=requestAnimationFrame(f)})}
/* kurma */
var HZ=[['Pastel',0,'gulm gul papatya gulk gul karanfil gul papatya gulm gul karanfil papatya gulk gulm lavanta lavanta'],['Güneşli',1,'aycicek gerberat papatya guls guls gerberat aycicek papatya guls papatya gerberat lavanta lavanta'],['Beyaz',2,'gulb papatya ortanca gulb gulb papatya gulb ortanca papatya gulb papatya lavanta'],['Laleler',3,'lale lale lale lale lale lale lale lale lale'],['Tek dal',0,'gulk']],kid=1,bay=(new Date()).getMonth()+1,SAY=[];
function mev(c){var a=c.ay;return!a||(a[0]<=a[1]?bay>=a[0]&&bay<=a[1]:bay>=a[0]||bay<=a[1])}
function say(){SAY=CC.map(function(){return 0});BS.forEach(function(b){SAY[b.c]++});return SAY}
function tutar(L){return L.reduce(function(t,x){return t+x[1]*CC[x[0]].f},PAK)}
function liste(){say();return SAY.map(function(n,i){return[i,n]}).filter(function(x){return x[1]})}
function yaz(){var L=liste(),n=BS.length;$('#tl').textContent=n?tl(tutar(L)):tl(0);$('#oz').innerHTML=n?'<span>'+n+' dal.</span> <span>Kâğıt, kurdele ve yeşillik dahil.</span>':'<span>Kovadan bir çiçek seçin.</span>';$('#ekle').disabled=!n;
 $$('.kv').forEach(function(e,i){var s=SAY[i];$('.sy',e).hidden=$('.az',e).hidden=!s;$('.sy',e).textContent=s});
 try{sessionStorage.setItem('ey-cicek-kur',JSON.stringify([kgt,BS.map(function(b){return b.c}),nt.value]))}catch(e){}}
function kagit(i){kgt=i;var r=$$('#kg input')[i];if(r)r.checked=true}
function basli(i){$$('#hz button').forEach(function(b,j){b.setAttribute('aria-pressed',j===i)})}
function hazir(i,yv){var h=HZ[i];kagit(h[1]);basli(i);var K=h[2].split(' ').map(function(k){return KI[k]});clearTimeout(hazir.t);if(!yv||matchMedia('(prefers-reduced-motion:reduce)').matches){var e=BS.slice();BS=K.map(function(c){for(var j=0;j<e.length;j++)if(e[j].c===c)return e.splice(j,1)[0];return{id:kid++,c:c}});yaz();diz_(yv);return}
 BS=[];(function s(){BS.push({id:kid++,c:K[BS.length]});yaz();diz_();if(BS.length<K.length)hazir.t=setTimeout(s,95)})()}
function ekle(c){if(BS.length>=40){return}clearTimeout(hazir.t);BS.push({id:kid++,c:c});basli(-1);yaz();diz_()}
function cikar(id){clearTimeout(hazir.t);BS=BS.filter(function(b){return b.id!==id});basli(-1);yaz();diz_()}
$('#hz').innerHTML=HZ.map(function(h,i){return '<button type="button" aria-pressed="false" data-i="'+i+'">'+h[0]+'</button>'}).join('');
$('#hz').addEventListener('click',function(e){var b=e.target.closest('button');if(b)hazir(+b.getAttribute('data-i'))});
$('#kg').insertAdjacentHTML('beforeend',KAG.map(function(k,i){return '<label><input type="radio" name="kg" value="'+i+'" aria-label="'+k+'"'+(i?'':' checked')+'><span style="--r:'+KG[i].k[0]+'"></span></label>'}).join(''));
$('#kg').addEventListener('change',function(e){kgt=+e.target.value;yaz();if(!diz_.a)buketCiz(diz_.R||200)});
$('#tz').innerHTML=CC.map(function(c,i){var g='<img src="media/cicekci/dal/'+c.k+'.webp" alt="" width="56" height="56" decoding="async">';return '<div class="kv'+(c.d?' dg':'')+'" style="--e:'+[-3,2,-1.5,3][i%4]+'deg"><button type="button" class="az" data-a="'+i+'" aria-label="Bir dal çıkar" hidden><i></i></button><button type="button" class="ek" data-e="'+i+'">'+g+g+g+'<span class="ko"></span><span class="et"><span>'+c.ad+'</span><b>'+tl(c.f)+'</b></span></button><span class="sy" hidden></span></div>'}).join('');
$('#tz').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if(b.hasAttribute('data-e'))ekle(+b.getAttribute('data-e'));else{var c=+b.getAttribute('data-a'),k=BS.filter(function(x){return x.c===c}).pop();if(k)cikar(k.id);if(b.hidden)b.nextSibling.focus({preventScroll:true})}});
$('#bos').addEventListener('click',function(){clearTimeout(hazir.t);BS=[];basli(-1);yaz();diz_()});
$('#krs').addEventListener('click',function(){for(var i=BS.length-1;i>0;i--){var j=Math.random()*(i+1)|0,t=BS[i];BS[i]=BS[j];BS[j]=t}diz_()});
nt.addEventListener('input',function(){NOT=temiz(nt.value,70);$('#nt2').value=nt.value;buketCiz(diz_.R||200)});nt.addEventListener('change',yaz);
/* buketteki çiçeğe dokununca çıkar */
function altta(e){var r=bc.getBoundingClientRect(),k=bc.width/r.width,x=((e.clientX-r.left)*k-GR.x)/GR.z,y=((e.clientY-r.top)*k-GR.y)/GR.z;if(y>440+GR.R*1.02)return;var v=PZ.slice().sort(function(a,b){return a.dolgu-b.dolgu||a.q-b.q});for(var i=0;i<v.length;i++){var p=v[i],s=p.s*(p.g||1)*.4;if(Math.hypot(p.x-x,p.y-y)<s)return p}}
bc.addEventListener('click',function(e){var p=altta(e);if(p)cikar(p.id)});
bc.addEventListener('mousemove',function(e){bc.style.cursor=altta(e)?'pointer':''});
function olc(){var o=Math.min(2,devicePixelRatio||1),w=Math.round(bc.clientWidth*o),h=Math.round(bc.clientHeight*o);if(w&&(w!==bc.width||h!==bc.height)){bc.width=w;bc.height=h;buketCiz(diz_.R||200)}}
olc();addEventListener('resize',olc);
/* resimler gelince ilk buket dal dal dizilir */
(function(){var ks=CC.map(function(c){return c.k}).concat('egrelti'),bek=HZ[0][2].split(' ').concat('egrelti').filter(function(k,i,a){return a.indexOf(k)===i}),basla=false,es=null;try{es=JSON.parse(sessionStorage.getItem('ey-cicek-kur')||'null')}catch(e){}
 function bas(){if(basla)return;basla=true;if(es&&es[1]&&es[1].length){kagit(es[0]||0);nt.value=es[2]||'';NOT=temiz(nt.value,70);BS=es[1].filter(function(c){return CC[c]}).map(function(c){return{id:kid++,c:c}});yaz();diz_(true)}else hazir(0,true)}
 function geldi(k,m){hazirla(k,m);if(basla)BS.some(function(b){return CC[b.c].k===k})&&buketCiz(diz_.R||200);else{bek=bek.filter(function(x){return x!==k});if(!bek.length)bas()}}
 ks.forEach(function(k,i){var m=new Image(),acil=bek.indexOf(k)>=0;m.onload=function(){setTimeout(function(){geldi(k,m)},acil?0:900+i*60)};m.src='media/cicekci/dal/'+k+'.webp'});setTimeout(bas,2600);
 if(D.fonts&&D.fonts.load)D.fonts.load("40px 'Marck Script'",'Kart notunuz ğşı').then(function(){altCiz.y=1;buketCiz(diz_.R||200)})})();
addEventListener('load',function(){setTimeout(function(){buketCiz(diz_.R||200)},400)});
/* hazır buketler */
var HB=[['1589095181425-c038b3871b6a','Kırmızı gül buketi','11 kırmızı gül, okaliptüs','s',1450],['1523693916903-027d144a2b7d','Pembe ve beyaz güller','Yuvarlak, pastel, sıkı sarım','sd',1250],['1582794543139-8ac9cb0f7b11','Bir kucak pembe gül','Tek renk, gösterişli','s',1100],['1782647862359-9feecdd97933','Mevsim buketi','O sabah halden ne geldiyse','d',950],['1778101410311-6cca527142d6','Ayçiçekli buket','Ayçiçeği, gül ve ortanca','dg',1150],['1572454591674-2739f30d8c40','Cam vazoda aranjman','Pembe ve bej, vazosuyla','da',1350],['1763073064881-9bf81eadd3e2','Testide kır çiçekleri','Toprak testisi sizde kalır','g',1050],['1622658641558-235f26dd270b','Kuru çiçek buketi','Aylarca durur, su istemez','gd',850],['1548014251-6c4f4b6055d3','Beyaz orkide','İki dal, seramik saksıda','a',1600],['1611850916723-9a5f14e9e20e','Pembe orkide','Çift dal, hediye paketli','ag',1700]],SZ=[['Hepsi',''],['Sevgiliye','s'],['Doğum günü','d'],['Geçmiş olsun','g'],['Açılış ve yeni iş','a']];
$('#sz').innerHTML=SZ.map(function(s,i){return '<button type="button" aria-pressed="'+!i+'" data-s="'+s[1]+'">'+s[0]+'</button>'}).join('');
$('#vt').innerHTML=HB.map(function(h,i){return '<li data-s="'+h[3]+'"><div class="fo"><img src="media/cicekci/'+h[0]+'-s.webp" width="600" height="750" alt="" loading="lazy"><span class="fi">'+tl(h[4])+'</span></div><h3>'+h[1]+'</h3><p>'+h[2]+'</p><button type="button" data-h="'+i+'">Siparişe ekle</button></li>'}).join('');
$('#sz').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var s=b.getAttribute('data-s');$$('#sz button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});$$('#vt li').forEach(function(l){l.style.display=!s||l.getAttribute('data-s').indexOf(s)>=0?'':'none'})});
/* vazo ömrü */
var VO=[['karanfil','Karanfil','14–21 gün',84,'Hepsinden uzun yaşar. Sapı boğumun hemen altından kesin.'],['papatya','Papatya','7–14 gün',56,'Suda kalan yaprakları temizleyin, su bulanmaz.'],['gerberat','Gerbera','7–12 gün',48,'Az su ister, vazoda üç parmak yeter.'],['gulk','Gül','7–10 gün',42,'Boynu bükülürse gazeteye sarıp bir saat derin suda bekletin.'],['aycicek','Ayçiçeği','6–10 gün',36,'Çok su içer, vazoyu her gün tamamlayın.'],['ortanca','Ortanca','5–8 gün',30,'Solarsa başını yarım saat suya yatırın, toparlanır.'],['lale','Lale','5–7 gün',25,'Vazoda uzamaya devam eder, soğuk suyu sever.'],['sakayik','Şakayık','5–7 gün',21,'Tomurcukken alın, iki günde açar.'],['dalya','Dalya','4–6 gün',14,'Sıcaktan kaçırın, gece serin bir yere alın.'],['lavanta','Lavanta','Aylarca',120,'Suya koymayın. Ters asıp kurutun, kokusu kalır.']];
$('#sl').innerHTML=VO.map(function(v){return '<li><div class="ad"><b>'+v[1]+'</b><span>'+v[2]+'</span></div><div class="yo'+(v[3]>100?' uz':'')+'" style="--g:'+v[3]+'"><img src="media/cicekci/dal/'+v[0]+'.webp" width="66" height="66" alt="" loading="lazy"></div><p>'+v[4]+'</p></li>'}).join('');
/* fotoğrafla sipariş */
var BUT=['1.000 TL','1.500 TL','2.500 TL','Fark etmez'];
$('#bt').innerHTML=BUT.map(function(b,i){return '<label><input type="radio" name="bt" value="'+i+'"'+(i===1?' checked':'')+'><span>'+b+'</span></label>'}).join('');
$('#fot').addEventListener('click',function(){var i=+$('#bt input:checked').value;yolla('Merhaba '+BIZ.ad+', beğendiğim bir buketin fotoğrafını gönderiyorum, benzerini yaptırmak istiyorum.\nBütçem: '+(i<3?BUT[i]+' civarı':'fark etmez'))});
$('#yol').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(BIZ.ad+' '+BIZ.il);$('#yaz').href=wa('Merhaba '+BIZ.ad+', çiçek siparişi hakkında bilgi almak istiyorum.');
/* sipariş */
var SP=[],GN=[],gs=0,ss=1,sip=$('#sip'),SA=['Öğleden önce','Öğleden sonra','Akşam'];
try{SP=JSON.parse(sessionStorage.getItem('ey-cicek2')||'[]')||[]}catch(e){SP=[]}
function yk(){try{sessionStorage.setItem('ey-cicek2',JSON.stringify(SP))}catch(e){}}
function fiyat(s){return s.t==='h'?HB[s.i][4]:tutar(s.L)}
function top_(){return SP.reduce(function(t,s){return t+s.n*fiyat(s)},0)}
function gec(){var L=[];SP.forEach(function(s){if(s.t==='o')s.L.forEach(function(x){if(!mev(CC[x[0]])&&L.indexOf(CC[x[0]].ad)<0)L.push(CC[x[0]].ad)})});return L}
function gunler(){var s=new Date(),g=gec(),b=g.length?2:s.getHours()>=16?1:0,eski=GN[gs]&&GN[gs].getTime();GN=[];for(var i=b;i<b+5;i++){var d=new Date(s.getFullYear(),s.getMonth(),s.getDate()+i);GN.push(d)}gs=0;GN.forEach(function(d,i){if(d.getTime()===eski)gs=i});
 $('#gn').innerHTML=GN.map(function(d,i){var f=Math.round((d-new Date(s.getFullYear(),s.getMonth(),s.getDate()))/864e5);return '<label><input type="radio" name="gn" value="'+i+'"'+(i===gs?' checked':'')+'><span>'+(f===0?'Bugün':f===1?'Yarın':'<i style="font-style:normal">'+d.getDate()+'</i>&nbsp;<i style="font-style:normal">'+GUN[d.getDay()]+'</i>')+'</span></label>'}).join('');
 var u=$('#uy');u.hidden=!g.length;u.innerHTML=g.length?'<span>'+g[0]+'</span> <span>şu an mevsiminde değil, halden iki günde gelir.</span>':'';saatler()}
function saatler(){var s=new Date(),bg=GN[gs]&&GN[gs].toDateString()===s.toDateString(),h=s.getHours();if(bg&&ss===0)ss=1;if(bg&&h>=13&&ss===1)ss=2;$('#sa').innerHTML=SA.map(function(x,i){var y=bg&&(i===0||(i===1&&h>=13));return '<label><input type="radio" name="sa" value="'+i+'"'+(i===ss?' checked':'')+(y?' disabled':'')+'><span>'+x+'</span></label>'}).join('')}
function ciz(){$('#sn').textContent=SP.reduce(function(t,s){return t+s.n},0);$('#tl2').textContent=tl(top_());$('#bsm').hidden=!!SP.length;$('#gon').disabled=!SP.length;
 $('#kal').innerHTML=SP.map(function(s,i){var h=s.t==='h'?HB[s.i]:0;return '<li>'+(h?'<img src="media/cicekci/'+h[0]+'-s.webp" alt="">':'<img class="oz" src="'+s.r+'" alt="">')+'<div><b>'+(h?h[1]:'Kendi kurduğum buket')+'</b><small>'+(h?'<span>'+tl(h[4])+'</span>':'<span>'+s.L.reduce(function(t,x){return t+x[1]},0)+' dal</span> <span>'+tl(tutar(s.L))+'</span>')+'</small></div><div class="ad2"><button type="button" data-z="'+i+'" aria-label="Azalt">−</button><em>'+s.n+'</em><button type="button" data-x="'+i+'" aria-label="Artır">+</button></div></li>'}).join('');gunler();yk()}
function ac(){ciz();$('#nt2').value=nt.value;if(sip.showModal){if(!sip.open)sip.showModal()}else sip.setAttribute('open','')}
function kapat(){if(sip.close)sip.close();else sip.removeAttribute('open')}
$$('[data-ac]').forEach(function(b){b.addEventListener('click',ac)});$('#kpt').addEventListener('click',kapat);sip.addEventListener('click',function(e){if(e.target===sip)kapat()});
$('#kal').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var z=b.hasAttribute('data-z'),i=+b.getAttribute(z?'data-z':'data-x');SP[i].n+=z?-1:1;if(SP[i].n<1)SP.splice(i,1);ciz()});
$('#gn').addEventListener('change',function(e){gs=+e.target.value;saatler()});$('#sa').addEventListener('change',function(e){ss=+e.target.value});
$('#nt2').addEventListener('input',function(){nt.value=this.value.slice(0,70);NOT=temiz(this.value,70);buketCiz(diz_.R||200)});
$('#ekle').addEventListener('click',function(){var L=liste();if(!L.length)return;var c=D.createElement('canvas'),k=.5;c.width=160;c.height=190;var x=c.getContext('2d'),o=Math.min(160/bc.width,190/bc.height);k=Math.max(o,190/bc.height*.98);x.drawImage(bc,80-bc.width*k/2,95-bc.height*k/2,bc.width*k,bc.height*k);SP=SP.filter(function(s){return s.t!=='o'||JSON.stringify([s.L,s.k])!==JSON.stringify([L,kgt])});var r='';try{r=c.toDataURL('image/webp',.7)}catch(e){}SP.push({t:'o',L:L,k:kgt,n:1,r:r});ac()});
$('#vt').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var i=+b.getAttribute('data-h'),v=SP.filter(function(s){return s.t==='h'&&s.i===i})[0];if(v)v.n++;else SP.push({t:'h',i:i,n:1});ciz();b.classList.add('ok');b.textContent='Eklendi';clearTimeout(b.z);b.z=setTimeout(function(){b.classList.remove('ok');b.textContent='Siparişe ekle'},1500)});
$('#gon').addEventListener('click',function(){if(!SP.length)return;var d=GN[gs],k=temiz($('#kim').value,60),a=temiz($('#adr').value,160),n=temiz($('#nt2').value,160);yolla('Merhaba '+BIZ.ad+', sipariş vermek istiyorum.\n'+SP.map(function(s){return '• '+(s.t==='h'?s.n+' x '+HB[s.i][1]+' ('+tl(HB[s.i][4])+')':s.n+' x kendi kurduğum buket, '+KAG[s.k].toLocaleLowerCase('tr')+' kâğıt ('+tl(tutar(s.L))+'): '+s.L.map(function(x){return x[1]+' '+CC[x[0]].ad.toLocaleLowerCase('tr')}).join(', '))}).join('\n')+'\nToplam: '+tl(top_())+'\nTeslim: '+d.getDate()+' '+AY[d.getMonth()]+' '+GUN[d.getDay()]+', '+SA[ss].toLocaleLowerCase('tr')+(k?'\nKime: '+k:'')+'\nAdres: '+(a||'yazışırken bildireceğim')+(n?'\nKart notu: '+n:'')+($('#giz').checked?'\nKartta adım yazmasın.':''))});
ciz();
