/* Kare oynatıcı: kareleri büyüterek birbirine bağlar, bu yüzden az kareyle bile kaydırma akıcıdır. Ayrı iş parçacığında çalışır, olmazsa sayfada.
   K: {u:'/media/x/', n:kare sayısı, w,h, t:[[büyütme+dönme (a,b), kayma (x,y)] ...], ilk:[önce yüklenecekler]} ; at(kare,[ölçek,x,y]) */
function EYKARE(T,K,uyan,say){
var c=T.getContext('2d'),B={},Y={},bm={},sira=[],is=0,C=[[1,0,0,0]],pos=0,G=[1,0,0],yon=1,anah='',ilk=0,i,z,t,e;
if(!K.t){K.t=[];for(i=1;i<K.n;i++)K.t.push([1,0,0,0])}   /* dönüşüm yoksa kareler yalnızca birbirine geçer */
/* birikmiş dönüşüm: 0. kareden i. kareye  q = z·p + d  (karmaşık sayı) */
for(i=0;i<K.n-1;i++){z=C[i];t=K.t[i];C.push([z[0]*t[0]-z[1]*t[1],z[0]*t[1]+z[1]*t[0],t[0]*z[2]-t[1]*z[3]+t[2],t[1]*z[2]+t[0]*z[3]+t[3]])}
function ara(p){var i=Math.min(K.n-2,Math.floor(p)),f=p-i,t=K.t[i],r=Math.pow(Math.hypot(t[0],t[1]),f),a=Math.atan2(t[1],t[0])*f,x=r*Math.cos(a),y=r*Math.sin(a),ux=t[0]-1,uy=t[1],m=ux*ux+uy*uy,dx,dy,vx,vy,z=C[i];
 if(m<1e-7){dx=t[2]*f;dy=t[3]*f}else{vx=((x-1)*ux+y*uy)/m;vy=(y*ux-(x-1)*uy)/m;dx=vx*t[2]-vy*t[3];dy=vx*t[3]+vy*t[2]}
 return[x*z[0]-y*z[1],x*z[1]+y*z[0],x*z[2]-y*z[3]+dx,y*z[2]+x*z[3]+dy]}
/* j karesinin p anındaki görünüşü */
function yer(V,j){var z=C[j],m=z[0]*z[0]+z[1]*z[1],a=(V[0]*z[0]+V[1]*z[1])/m,b=(V[1]*z[0]-V[0]*z[1])/m;return[a,b,V[2]-(a*z[2]-b*z[3]),V[3]-(b*z[2]+a*z[3])]}
function koy(k,q,al){c.globalAlpha=al;c.setTransform(G[0]*q[0],G[0]*q[1],-G[0]*q[1],G[0]*q[0],G[1]+G[0]*q[2],G[2]+G[0]*q[3]);c.drawImage(bm[k],0,0,K.w,K.h)}
/* kare ekranı doldurmuyorsa boş kenarı, karenin o kenarındaki düz zeminin ayna görüntüsüyle uzat. K.ayna: [sol,sağ,üst,alt] düz zemin payı */
function kenar(q){var s=G[0]*q[0],w=s*K.w,h=s*K.h,X=Math.round(G[1]+G[0]*q[2]),Y=Math.round(G[2]+G[0]*q[3]),W=T.width,H=T.height,X1=Math.round(X+w),Y1=Math.round(Y+h),m=K.ayna,L,p,f;c.globalAlpha=1;
 function kopya(sx,sy,sw,sh,dx,dy,fx,fy){c.setTransform(fx?-1:1,0,0,fy?-1:1,fx?dx*2+sw:0,fy?dy*2+sh:0);c.drawImage(T,sx,sy,sw,sh,dx,dy,sw,sh)}
 if(X>0)for(L=Math.min(Math.ceil(m[0]*w),W-X),p=X,f=1;p>0&&L>0;p-=L,f^=1)kopya(X,0,L,H,p-L,0,f,0);
 if(X1<W)for(L=Math.min(Math.ceil(m[1]*w),X1),p=X1,f=1;p<W&&L>0;p+=L,f^=1)kopya(X1-L,0,L,H,p,0,f,0);
 if(Y>0)for(L=Math.min(Math.ceil(m[2]*h),H-Y),p=Y,f=1;p>0&&L>0;p-=L,f^=1)kopya(0,Y,W,L,0,p-L,0,f);
 if(Y1<H)for(L=Math.min(Math.ceil(m[3]*h),Y1),p=Y1,f=1;p<H&&L>0;p+=L,f^=1)kopya(0,Y1-L,W,L,0,p,0,f)}
function pompa(){while(is<5&&sira.length){(function(k){if(B[k])return;is++;B[k]=1;fetch(K.u+('00'+k).slice(-3)+'.webp').then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){B[k]=b;if(Math.abs(k-pos)<10)coz(k)}).catch(function(){B[k]=0;setTimeout(function(){sira.push(k);pompa()},2500)}).then(function(){is--;pompa()})})(sira.shift())}}
var bit=typeof createImageBitmap=='function'?function(b){return createImageBitmap(b)}:function(b){return new Promise(function(y,n){var m=new Image;m.onload=function(){y(m)};m.onerror=n;m.src=URL.createObjectURL(b)})};
function coz(k){if(bm[k]||Y[k]||!B[k])return;if(B[k]===1)return;Y[k]=1;bit(B[k]).then(function(m){Y[k]=0;bm[k]=m;anah='';at();uyan()},function(){Y[k]=0;B[k]=0;sira.unshift(k);pompa()})}
function at(){var L=Object.keys(bm);if(L.length<16)return;L.sort(function(a,b){return Math.abs(b-pos)-Math.abs(a-pos)}).slice(0,L.length-14).forEach(function(k){if(bm[k].close)bm[k].close();delete bm[k]})}
function ciz(){var i=Math.floor(pos),d,a=-1,b=-1,k=pos.toFixed(3)+G.join()+T.width;for(d=-3;d<9;d++){e=i+(yon>0?d:1-d);if(e>=0&&e<K.n)coz(e)}
 for(d in bm){d=+d;if(d<=pos&&d>a)a=d;if(d>pos&&(b<0||d<b))b=d}
 if(a<0&&b<0)return false;k+=a+'/'+b;if(k==anah)return true;anah=k;
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.clearRect(0,0,T.width,T.height);var V=ara(pos);
 if(a<0)koy(b,yer(V,b),1);else{koy(a,yer(V,a),1);if(b==a+1&&pos>a)koy(b,yer(V,b),pos-a);else if(b>0&&b-pos<pos-a&&pos-a>2)koy(b,yer(V,b),1)}
 if(K.ayna)kenar(yer(V,a<0?b:a));
 if(!ilk){ilk=1;say('ilk')}return true}
return{yukle:function(hepsi){var s={},q=[],d,i;function ek(k){if(!s[k]&&k<K.n){s[k]=1;q.push(k)}}[0,1,2].forEach(ek);if(hepsi){for(d=8;d>=1;d>>=1)for(i=0;i<K.n;i+=d)ek(i);ek(K.n-1)}sira=q.filter(function(k){return!B[k]});pompa()},
 at:function(p,g,w,h){yon=p>=pos?1:-1;pos=Math.max(0,Math.min(K.n-1.0001,p));G=g;if(w&&(T.width!=w||T.height!=h)){T.width=w;T.height=h;anah=''}return ciz()},
 sira:function(){return ciz()}}}
/* sayfa tarafı: {yukle, at} ; ilk kare çizilince hazir() */
function eyFilm(T,K,hazir){var y=null,w=null,q=[],rf=0;
 function yerel(){if(y)return;if(w)w.terminate();w=null;y=EYKARE(T,K,function(){if(!rf)rf=requestAnimationFrame(function(){rf=0;y.sira()})},hazir);q.forEach(function(m){m.y?y.yukle(m.h):y.at(m.p,m.g,m.w,m.b)});q=[]}
 if(typeof Worker=='function'&&typeof OffscreenCanvas=='function'&&T.transferControlToOffscreen)try{
  var u=URL.createObjectURL(new Blob(['var EYKARE='+EYKARE+',e,s,r=0;function g(){if(!r)r=requestAnimationFrame(function(){r=0;if(s){e.at(s.p,s.g,s.w,s.b);s=null}else e.sira()})}onmessage=function(v){v=v.data;if(v.T)e=EYKARE(v.T,v.K,g,function(){postMessage("ilk")});else if(v.y)e.yukle(v.h);else{s=v;g()}};new OffscreenCanvas(1,1).getContext("2d").globalAlpha=1;typeof requestAnimationFrame=="function"&&typeof createImageBitmap=="function"&&postMessage("hazir")'],{type:'text/javascript'})),
  tm=setTimeout(yerel,2500);w=new Worker(u);w.onerror=function(){if(w&&!w.ok)yerel()};
  w.onmessage=function(v){if(v.data=='ilk')return hazir();if(y)return;clearTimeout(tm);URL.revokeObjectURL(u);var o=T.transferControlToOffscreen();w.ok=1;w.postMessage({T:o,K:K},[o]);q.forEach(function(m){w.postMessage(m)});q=[]};
 }catch(x){yerel()}else yerel();
 function yolla(m){if(y)m.y?y.yukle(m.h):y.at(m.p,m.g,m.w,m.b);else if(w&&w.ok)w.postMessage(m);else q.push(m)}
 return{yukle:function(h){yolla({y:1,h:h})},at:function(p,g,w,b){yolla({p:p,g:g,w:w,b:b})}}}
