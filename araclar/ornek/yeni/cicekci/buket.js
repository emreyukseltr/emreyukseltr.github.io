/* buket: gerçek çiçek fotoğrafları, kâğıt ve kurdele çizimle. Birim alan 1000 birim genişlikte */
var bc=$('#bk'),b2=bc.getContext('2d'),RS={},KL={},KG=[{k:['#cfa36c','#b98a52','#e6c394'],r:['#e0322f','#a81c1f','#f4655c']},{k:['#f7f4ef','#dcd5cc','#ffffff'],r:['#2f7d55','#1b573a','#5aa87e']},{k:['#2c2f4d','#1c1f38','#4b4f76'],r:['#ffd257','#d19d1d','#ffe697']},{k:['#f4b9c3','#de95a2','#fddbe1'],r:['#8f1f45','#620f2c','#b94a6e']}],kgt=0,BS=[],PZ=[],bKare=0,NOT='',GR={R:200,z:1,x:0,y:0},LV=[-114,-60,-88,-146,-34,-101,-74,-130,-47];
function yari(n){return n<2?128:98+205*Math.sqrt(Math.min(n,30)/30)}
function yer_(n,i){var R=yari(n),a=i*2.39996+.9,q=n<2?0:Math.sqrt((i+.1)/(n-.55)),s=Math.min(338,3.72*R/Math.sqrt(n))*(1-.13*q);var dy=q*Math.sin(a)*.9,dx=q*Math.cos(a)*1.06;if(dy>.22)dx*=1-(dy-.22)*.85;return{x:500+R*dx,y:440+R*dy,s:s,a:a,q:q}}
function yol(p){b2.beginPath();p.forEach(function(v,i){if(!i)b2.moveTo(v[0],v[1]);else if(v.length===2)b2.lineTo(v[0],v[1]);else if(v.length===4)b2.quadraticCurveTo(v[0],v[1],v[2],v[3]);else b2.bezierCurveTo(v[0],v[1],v[2],v[3],v[4],v[5])});b2.closePath()}
function boya(x0,y0,x1,y1,D){var g=b2.createLinearGradient(x0,y0,x1,y1);D.forEach(function(d){g.addColorStop(d[0],d[1])});return g}
function koyu(k){if(KL[k])return KL[k];var m=RS[k],c=D.createElement('canvas'),x=c.getContext('2d');c.width=m.naturalWidth;c.height=m.naturalHeight;x.drawImage(m,0,0);x.globalCompositeOperation='source-atop';x.fillStyle='#1b1440';x.fillRect(0,0,c.width,c.height);return KL[k]=c}
function resim(k,x,y,s,r,sx,ko){var m=RS[k];if(!m||!m.complete||!m.naturalWidth)return;var b=Math.max(m.naturalWidth,m.naturalHeight),w=s*m.naturalWidth/b,h=s*m.naturalHeight/b;b2.save();b2.translate(x,y);if(sx){b2.rotate(sx[0]);b2.scale(sx[1],1);b2.rotate(-sx[0])}b2.rotate(r);b2.drawImage(m,-w/2,-h/2,w,h);if(ko>.02){b2.globalAlpha=ko;b2.drawImage(koyu(k),-w/2,-h/2,w,h);b2.globalAlpha=1}b2.restore()}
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
 var e=R*1.02+66,uy=cy+R*.52+22;b2.save();b2.shadowColor='rgba(20,16,50,.34)';b2.shadowBlur=26*z;b2.shadowOffsetY=-3*z;
 yol([[cx-e,uy-74],[cx-e*.42,uy+64,cx+e*.36,uy+116],[cx+56,ky-70,cx+48,ky+6],[cx-48,ky+6],[cx-70,ky-150,cx-e,uy-74]]);b2.fillStyle=boya(cx-e,uy,cx+60,ky,[[0,k[2]],[.45,k[0]],[1,k[1]]]);b2.fill();
 yol([[cx+e,uy-86],[cx+e*.3,uy+40,cx-e*.4,uy+148],[cx-58,ky-60,cx-48,ky+6],[cx+48,ky+6],[cx+76,ky-150,cx+e,uy-86]]);b2.fillStyle=boya(cx+e,uy,cx-60,ky,[[0,k[2]],[.4,k[0]],[1,k[1]]]);b2.fill();b2.restore();
 b2.strokeStyle='rgba(255,255,255,.4)';b2.lineWidth=3;b2.beginPath();b2.moveTo(cx+e,uy-86);b2.quadraticCurveTo(cx+e*.3,uy+40,cx-e*.4,uy+148);b2.stroke();
 [[.62,-20],[.36,30],[.12,70]].forEach(function(f){b2.strokeStyle='rgba(30,18,10,.13)';b2.lineWidth=3;b2.beginPath();b2.moveTo(cx+e*f[0],uy+f[1]);b2.quadraticCurveTo(cx+e*f[0]*.4,ky-130,cx+10+f[0]*30,ky);b2.stroke()});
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
 b2.textAlign='center';b2.textBaseline='middle';var yz=NOT||nt.placeholder,f=54,L;b2.fillStyle=NOT?'#1c1f4d':'#8b90b8';do{b2.font=f+"px 'Marck Script',cursive";L=[''];yz.split(' ').forEach(function(w){var q=L[L.length-1]?L[L.length-1]+' '+w:w;if(b2.measureText(q).width>278)L.push(w);else L[L.length-1]=q});if(!L[0])L.shift();f-=3}while(L.length*f*1.05>146&&f>15);L.forEach(function(s,i){b2.fillText(s,4,12+(i-(L.length-1)/2)*(f+3)*1.05,290)});b2.restore()}
/* dizilişi hedefe yumuşakça taşır */
function diz_(ani){var C=BS.filter(function(k){return!CC[k.c].d}),V=BS.filter(function(k){return CC[k.c].d}),n=C.length,R1=yari(n),t=C.map(function(k,i){var y=yer_(n,i);y.id=k.id;y.c=k.c;return y}).concat(V.map(function(k,i){var a=(LV[i%LV.length]+(i>8?7:0))*Math.PI/180;return{id:k.id,c:k.c,x:500+Math.cos(a)*(R1*.92+26),y:440+Math.sin(a)*(R1*.84+26),s:250+R1*.42,a:a,q:1,dolgu:1}})),R0=diz_.R||R1,t0=0;
 t.forEach(function(y){var o=PZ.filter(function(p){return p.id===y.id})[0],c=CC[y.c];y.k=c.k;y.g=c.g||1;y.dolgu=y.dolgu||0;y.r=((y.id*57)%100/100-.5)*(c.dik?.5:1.6);y.o=o||{x:y.x,y:y.y-210,s:y.s*1.3,a:y.a,q:y.q}});cancelAnimationFrame(bKare);
 function koy(e){PZ=t.map(function(y){var o=y.o,p={id:y.id,c:y.c,k:y.k,g:y.g,dolgu:y.dolgu,r:y.r};['x','y','s','a','q'].forEach(function(j){p[j]=o[j]+(y[j]-o[j])*e});return p});diz_.R=R0+(R1-R0)*e;buketCiz(diz_.R)}
 if(ani||matchMedia('(prefers-reduced-motion:reduce)').matches){koy(1);return}bKare=requestAnimationFrame(function f(z){t0=t0||z;var q=Math.min(1,(z-t0)/520),e=1-Math.pow(1-q,3)+Math.sin(q*3.1416)*.035;koy(q<1?e:1);if(q<1)bKare=requestAnimationFrame(f)})}
