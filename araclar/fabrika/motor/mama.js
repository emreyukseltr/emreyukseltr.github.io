/* ölçü kabına dökülen mama: her tane bir daire, konum tabanlı iki boyutlu fizik.
   mama({tuval, resim (4x3 tane), ic()->[sol,sağ,taban,ağız] tuval pikseli, oran: yarıçap/iç genişlik, agiz()->[x,y], seviye(y|null)}) → {adet(n,oran), olc()} */
function mama(o){var C=o.tuval,X=C.getContext('2d'),d=1,W=0,H=0,r=5,sol=0,sag=0,tab=0,ust=0,G=[],U=[],hdf=0,raf=0,son=0,sak=0,gor=1,P=null,oran=o.oran,AC=[],KO=[],T=12,rs=new Image(),hz=0,az=matchMedia('(prefers-reduced-motion:reduce)').matches,krs=0;
 rs.src=o.resim;rs.onload=function(){pul();ciz();az||uyan()};
 function tv(n){var c=document.createElement('canvas');c.width=c.height=n;return c}
 function pul(){if(!rs.naturalWidth||!W)return;var n=Math.max(8,Math.ceil(r*2.5*d)),q=rs.naturalWidth/4,i,c,x;AC=[];KO=[];for(i=0;i<T;i++){c=tv(n);x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(rs,i%4*q,(i>>2)*q,q,q,0,0,n,n);AC.push(c);var k=tv(n);x=k.getContext('2d');x.drawImage(c,0,0);x.globalCompositeOperation='source-in';x.fillStyle='rgba(46,20,8,.96)';x.fillRect(0,0,n,n);KO.push(k)}}
 function olc(){var b=C.getBoundingClientRect(),e=[sol,sag,tab];if(!b.width)return;W=b.width;H=b.height;d=Math.min(devicePixelRatio||1,W*H>700000?1.25:2);C.width=Math.round(W*d);C.height=Math.round(H*d);var i=o.ic(b);sol=i[0];sag=i[1];tab=i[2];ust=i[3];r=(sag-sol)*oran;
  if(e[1]>e[0]){var k=(sag-sol)/(e[1]-e[0]);G.forEach(function(g){g.x=g.ox=sol+(g.x-e[0])*k;g.y=g.oy=tab+(g.y-e[2])*k})}pul();U=[];if(az&&G.length)ciz();else uyan()}
 function zemin(x){var k=Math.abs(x-(sol+sag)/2)/((sag-sol)/2);return tab-r*1.1*k*k*k*k}
 function ekle(){var a=G.length*2.399,x=(sol+sag)/2+Math.sin(a)*(sag-sol)*.2,y=Math.min(ust,H*.2)-r*4-Math.random()*r*8;G.push({x:x,y:y,ox:x-Math.sin(a*3)*r*.12,oy:y-r*.7,a:a*3,t:G.length*7%T,k:.84+(G.length*29%33)/100})}
 function cikar(){var i,m=-1,y=1e9;for(i=0;i<G.length;i++)if(G[i].y<y&&G[i].y>ust-r*2){y=G[i].y;m=i}if(m<0)m=G.length-1;var g=G.splice(m,1)[0],a=o.agiz();if(!az)U.push({x:g.x,y:g.y,X:a[0]+(Math.random()-.5)*r*4,Y:a[1],h:Math.max(0,Math.min(g.y,a[1])-ust*.55)+r*6,z:0,s:.34+Math.random()*.16,t:g.t,a:g.a})}
 /* bir adım: yer çekimi, çarpışma, duvarlar */
 function adim(){var n=G.length,i,j,k,g,q,dx,dy,l,f,c=r*2.34,GY=r*.055,NX=Math.ceil((sag-sol)/c)+3,E={},cx,cy,h=0;
  for(i=0;i<n;i++){g=G[i];dx=(g.x-g.ox)*.985;dy=(g.y-g.oy)*.985;l=Math.hypot(dx,dy);if(l>r*1.1){dx*=r*1.1/l;dy*=r*1.1/l}g.ox=g.x;g.oy=g.y;g.x+=dx;g.y+=dy+GY}
  if(P&&P.v){for(i=0;i<n;i++){g=G[i];dx=g.x-P.x;dy=g.y-P.y;l=Math.hypot(dx,dy);f=Math.max(r*3.4,(sag-sol)*.12);if(l<f&&l>.01){g.x+=dx/l*(f-l)*.3;g.y+=dy/l*(f-l)*.3}}}
  for(k=0;k<3;k++){E={};for(i=0;i<n;i++){g=G[i];cx=Math.floor((g.x-sol)/c)+1;cy=Math.floor(g.y/c);g.c=cx+cy*NX;(E[g.c]||(E[g.c]=[])).push(i)}
   for(i=0;i<n;i++){g=G[i];for(var v=-1;v<2;v++)for(var u=-1;u<2;u++){q=E[g.c+u+v*NX];if(!q)continue;for(j=0;j<q.length;j++){if(q[j]<=i)continue;var b=G[q[j]];dx=b.x-g.x;dy=b.y-g.y;l=dx*dx+dy*dy;var R=r*1.01*(g.k+b.k);if(l<R*R&&l>1e-6){l=Math.sqrt(l);f=(R-l)/l*.5;dx*=f;dy*=f;g.x-=dx;g.y-=dy;b.x+=dx;b.y+=dy}}}}
   for(i=0;i<n;i++){g=G[i];if(g.y>ust-r*3){if(g.x<sol+r*g.k)g.x=sol+r*g.k;if(g.x>sag-r*g.k)g.x=sag-r*g.k}f=zemin(g.x)-r*g.k;if(g.y>f){g.y=f;g.ox+=(g.x-g.ox)*.4}}}
  for(i=0;i<n;i++){g=G[i];dx=g.x-g.ox;l=Math.abs(dx)+Math.abs(g.y-g.oy);if(l<r*.035){g.ox=g.x-dx*.5;g.oy=g.y-(g.y-g.oy)*.5}else g.a+=dx/r*.7;h=Math.max(h,l)}hz=h/r}
 function sev(){var Q=G.filter(function(g){return g.y>ust+r&&Math.abs(g.y-g.oy)<r*.3});if(!Q.length)return null;var Y=Q.map(function(g){return g.y}).sort(function(a,b){return a-b}),m=Math.min(Y.length,Math.ceil((sag-sol)/(r*2)*.8)),t=0,i;for(i=0;i<m;i++)t+=Y[i];return t/m-r}
 function ciz(){if(!AC.length)return;var i,g,s=r*2.5*d,h=s/2,c,z;X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,C.width,C.height);
  for(i=0;i<G.length;i++){g=G[i];if(g.y<ust-r)continue;c=1.42*g.k;X.setTransform(c,0,0,c,g.x*d,g.y*d+r*.12*d);X.drawImage(KO[g.t],-h,-h,s,s)}
  for(i=0;i<G.length;i++){g=G[i];var k=Math.cos(g.a)*g.k*1.09,l=Math.sin(g.a)*g.k*1.09;X.setTransform(k,l,-l,k,g.x*d,g.y*d);X.drawImage(AC[g.t],-h,-h,s,s)}
  for(i=0;i<U.length;i++){g=U[i];if(g.z<0)continue;z=g.z;var x=g.x+(g.X-g.x)*z,y=g.y+(g.Y-g.y)*z-g.h*4*z*(1-z)*.5;c=z>.86?(1-z)/.14:1;X.setTransform(c,0,0,c,x*d,y*d);X.rotate(g.a+z*5);X.drawImage(AC[g.t],-h,-h,s,s)}}
 function kare(t){raf=0;var dt=Math.min(50,t-(son||t-16));son=t;krs+=dt;var A=0;while(krs>=8.3&&A<4){krs-=8.3;A++;var f=hdf-G.length,q=Math.min(3,Math.ceil(Math.abs(f)/70));if(f>0)for(;q--;)ekle();else if(f<0&&A%2)for(;q--;)cikar();adim()}if(A==4)krs=0;
  for(var i=U.length;i--;){U[i].z+=dt/1000/U[i].s;if(U[i].z>=1){U.splice(i,1);if(o.yedi)o.yedi()}}ciz();o.seviye(sev());
  sak=hz<.03&&hdf==G.length&&!U.length&&!(P&&P.v)?sak+1:0;if(sak<40&&gor&&!document.hidden)raf=requestAnimationFrame(kare);else son=0}
 function uyan(){sak=0;if(!raf&&gor&&W){son=0;raf=requestAnimationFrame(kare)}}
 /* hareketi azaltan cihazda döküm izlenmez, son hâli gelir */
 function hemen(){var i;while(G.length>hdf)G.pop();while(G.length<hdf)ekle();for(i=0;i<G.length;i++){var g=G[i];g.x=g.ox=sol+r+(i*2.399*r*3)%(sag-sol-2*r);g.y=g.oy=tab-r-(i*r*r*3.6/(sag-sol))}for(i=0;i<260;i++)adim();G.forEach(function(g){g.ox=g.x;g.oy=g.y});ciz();o.seviye(sev())}
 var pz=0;function pt(e){var b=C.getBoundingClientRect(),q=e.touches?e.touches[0]:e;P={x:q.clientX-b.left,y:q.clientY-b.top,v:1};clearTimeout(pz);pz=setTimeout(function(){P=null},400);if(P.x>sol-r*4&&P.x<sag+r*4)uyan()}
 var K=o.kap||C;K.addEventListener('touchstart',pt,{passive:true});K.addEventListener('touchmove',pt,{passive:true});K.addEventListener('touchend',function(){P=null});K.addEventListener('touchcancel',function(){P=null});
 K.addEventListener('pointermove',function(e){if(e.pointerType=='mouse')pt(e)});K.addEventListener('pointerleave',function(){P=null});
 new IntersectionObserver(function(E){gor=E[E.length-1].isIntersecting;if(gor)uyan()}).observe(C);document.addEventListener('visibilitychange',function(){if(!document.hidden)uyan()});
 var gn=0;addEventListener('resize',function(){var b=C.getBoundingClientRect();if(Math.abs(b.width-W)>1||Math.abs(b.height-H)>1)olc()});
 return{olc:olc,adet:function(n,q){hdf=Math.max(0,Math.min(700,Math.round(n)));if(q&&q!=oran){var e=r;oran=q;r=(sag-sol)*oran;pul();G.length=Math.min(G.length,Math.round(G.length*e*e/(r*r)))}if(az&&W)hemen();else uyan()},say:function(){return G.length},sev:sev}}
