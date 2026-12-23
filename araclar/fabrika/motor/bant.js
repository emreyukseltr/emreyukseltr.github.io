/* dönen bant: sağdan girer, solda döner, sağdan çıkar. bant({alt,hrk,ust,ic,dilim,resim(i)->src,sira()->i,hiz,al(i,yer),ustunde(i|-1,x,y)}) */
function bant(o){var A=o.alt,H=o.hrk,U=o.ust,X=H.getContext('2d'),W=0,G=0,d=1,bw=0,D=0,y1,y2,r,cx,a,L=1,n=1,m=0,p=1,kk=1,off=0,v=o.hiz,T=[],IM={},GL,DL,raf=0,once=0,gor=true,uz=-1,sur=null,ds=new Image(),HZ=o.hiz,TK=0;
 ds.src=o.dilim;ds.onload=function(){dilimle();uyan()};
 function yer(s){if(s<a)return[W+bw-s,y1,0];var q=(s-a)/r;if(q<Math.PI)return[cx-r*Math.sin(q),(y1+y2)/2-r*Math.cos(q),-q];return[cx+(s-a-Math.PI*r),y2,-Math.PI]}
 function yolu(c){c.beginPath();c.moveTo(W+bw,y1);c.lineTo(cx,y1);c.arc(cx,(y1+y2)/2,r,-Math.PI/2,Math.PI/2,true);c.lineTo(W+bw,y2)}
 function serit(c,b){var o_=(y1+y2)/2,R=r+b/2,q=r-b/2;c.beginPath();c.moveTo(W+bw,o_-R);c.lineTo(cx,o_-R);c.arc(cx,o_,R,-Math.PI/2,Math.PI/2,true);c.lineTo(W+bw,o_+R);c.lineTo(W+bw,o_+q);c.lineTo(cx,o_+q);c.arc(cx,o_,q,Math.PI/2,-Math.PI/2,false);c.lineTo(W+bw,o_-q);c.closePath()}
 function cz(c,w,h){var x=c.getContext('2d');if(c.width!=w||c.height!=h){c.width=w;c.height=h}x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,w,h);x.setTransform(d,0,0,d,0,0);return x}
 function tuval(w,h){var c=document.createElement('canvas');c.width=Math.max(1,Math.round(w*d));c.height=Math.max(1,Math.round(h*d));return c}
 function dilimle(){if(!bw||!ds.naturalWidth)return;var h=bw*1.04,w=h*ds.naturalWidth/ds.naturalHeight,c=tuval(w,h),x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(ds,0,0,c.width,c.height);DL={c:c,w:w,h:h}}
 function golgele(){var b=D*1.5;GL=tuval(b,b);var x=GL.getContext('2d'),R=GL.width/2,g=x.createRadialGradient(R,R,R*.5,R,R,R);g.addColorStop(0,'rgba(0,6,4,.72)');g.addColorStop(.32,'rgba(0,6,4,.6)');g.addColorStop(.62,'rgba(0,6,4,.2)');g.addColorStop(1,'rgba(0,6,4,0)');x.fillStyle=g;x.fillRect(0,0,2*R,2*R)}
 function res(i){var q=IM[i];if(!q){q=IM[i]={};var e=q.e=new Image();e.decoding='async';e.onload=function(){q.ok=1;q.c=null;uyan()};e.src=o.resim(i)}if(q.ok&&!q.c){q.c=tuval(D,D);var x=q.c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(q.e,0,0,q.c.width,q.c.height)}return q}
 function olc(){var k=H.getBoundingClientRect(),i=o.ic.getBoundingClientRect();if(!k.width)return;W=k.width;G=k.height;d=Math.min(devicePixelRatio||1,W*G>1300000?1.25:2);bw=o.bw();D=bw*.86;var ry=o.ray||9;y1=i.top-k.top-ry-bw/2;y2=i.bottom-k.top+ry+bw/2;r=(y2-y1)/2;cx=i.left-k.left-ry-bw/2+r;a=W+bw-cx;L=2*a+Math.PI*r;
  var ym=Math.max(4,Math.floor(L/(D*1.24))),f=off/ (p*n||1);kk=Math.max(2,Math.round(L/ym/(bw*.27)));n=ym*kk;p=L/n;off=(f%1)*L;if(ym!=m){while(T.length<ym)T.push({i:o.sira(),g:1,t:0});T.length=ym;m=ym}
  for(var q in IM)IM[q].c=null;dilimle();golgele();var w=Math.round(W*d),h=Math.round(G*d),x=cz(A,w,h);
  /* ray ve oluk */
  yolu(x);x.lineJoin='round';x.save();x.shadowColor='rgba(70,38,8,.55)';x.shadowBlur=22*d;x.shadowOffsetX=5*d;x.shadowOffsetY=9*d;x.lineWidth=bw+2*ry;x.strokeStyle='#8E9592';x.stroke();x.restore();
  [[2*ry,'#7E8683'],[2*ry-1.6,'#E9ECE9'],[2*ry-5,'#C3C9C6'],[2*ry-10,'#9AA19E'],[2*ry-14,'#59615E'],[1,'#0F1513']].forEach(function(s){if(s[0]>0){x.lineWidth=bw+s[0];x.strokeStyle=s[1];x.stroke()}});
  cz(H,w,h);x=cz(U,w,h);yolu(x);x.lineWidth=bw+1;x.strokeStyle='rgba(0,8,5,.6)';x.stroke();x.globalCompositeOperation='destination-out';x.strokeStyle='rgba(0,0,0,.2)';x.save();x.translate(1.5,2.5);yolu(x);for(var j=0;j<13;j++){x.lineWidth=bw-j*1.7-1;x.stroke()}x.restore();x.globalCompositeOperation='source-over';uyan()}
 function ciz(){X.setTransform(d,0,0,d,0,0);X.clearRect(0,0,W,G);var i,s,q,t,e;if(DL){X.save();serit(X,bw+1);X.clip();var o1=off%p,ek=DL.h*.355;for(i=n-1;i>=0;i--){s=i*p+o1;q=yer(s);if(q[0]>W+bw*.7)continue;X.save();X.translate(q[0],q[1]);X.rotate(q[2]+Math.PI);X.drawImage(DL.c,-DL.w+ek*.35,-DL.h/2,DL.w,DL.h);X.restore()}X.restore()}
  for(i=0;i<m;i++){t=T[i];if(t.i<0||t.g<=.01)continue;q=yer(konum(i));if(q[0]>W+D)continue;e=res(t.i);if(!e.ok)continue;s=t.g*(i==uz?1.07:1);t.b=t.b==null?0:Math.min(1,t.b+.08);X.globalAlpha=HZ?t.b:1;var gb=D*1.5*s;X.drawImage(GL,q[0]-gb/2+4,q[1]-gb/2+7,gb,gb);X.save();X.translate(q[0],q[1]);X.rotate(q[2]);X.scale(s*(t.t?Math.max(.04,Math.abs(Math.cos(Math.PI*t.t))):1),s);X.drawImage(e.c,-D/2,-D/2,D,D);X.restore();X.globalAlpha=1}}
 function konum(i){return(i*kk*p+off)%L}
 function ilerle(ds_){var e=[],i;for(i=0;i<m;i++)e.push(konum(i));off=((off+ds_)%L+L)%L;for(i=0;i<m;i++){var y=konum(i);if(Math.abs(y-e[i])>L/2){T[i].i=o.sira();T[i].g=1;T[i].t=0;T[i].b=null}}}
 function kare(z){raf=0;if(!gor||!W)return;var dt=Math.min(.05,(z-(once||z-16))/1000);once=z;TK=0;if(!sur){var h=uz>=0?HZ*.25:HZ;v+=(h-v)*Math.min(1,dt*(Math.abs(v)>Math.abs(h)*3?1.7:4));if(Math.abs(v)>.5)ilerle(v*dt);else v=0}
  T.forEach(function(t){if(t.t){t.t+=dt*3.2;TK=1;if(t.t>=.5&&t.y!=null){t.i=t.y;t.y=null}if(t.t>=1)t.t=0}if(t.b!=null&&t.b<1)TK=1});ciz();if(v||HZ||sur||TK)raf=requestAnimationFrame(kare);else once=0}
 function uyan(){if(!raf&&gor)raf=requestAnimationFrame(kare)}
 function bul(x,y){for(var i=0,b=-1,u=D*.56;i<m;i++){if(T[i].i<0)continue;var q=yer(konum(i)),h=Math.hypot(q[0]-x,q[1]-y);if(h<u){u=h;b=i}}return b}
 function yp(e){var k=H.getBoundingClientRect();return[e.clientX-k.left,e.clientY-k.top]}
 /* sürükleme: bandı parmakla çevir; kısa dokunuş: tabağı al */
 function teget(x,y){if(x>cx)return y<(y1+y2)/2?[-1,0]:[1,0];var q=Math.atan2(cx-x,(y1+y2)/2-y);return[-Math.cos(q),Math.sin(q)]}
 H.addEventListener('pointerdown',function(e){var k=yp(e);sur={x:k[0],y:k[1],s:0,h:0,z:e.timeStamp};try{H.setPointerCapture(e.pointerId)}catch(_){}uyan()});
 H.addEventListener('pointermove',function(e){var k=yp(e);if(sur){var dx=k[0]-sur.x,dy=k[1]-sur.y,g=teget(k[0],k[1]),q=dx*g[0]+dy*g[1];sur.s+=Math.abs(dx)+Math.abs(dy);if(sur.s>9){ilerle(q);var dz=Math.max(4,e.timeStamp-sur.z)/1000;sur.h=sur.h*.6+q/dz*.4}sur.x=k[0];sur.y=k[1];sur.z=e.timeStamp}else if(e.pointerType=='mouse'){var b=bul(k[0],k[1]);if(b!=uz){uz=b;H.style.cursor=b<0?'grab':'pointer'}o.ustunde&&o.ustunde(b<0?-1:T[b].i,b<0?0:yer(konum(b)),D);uyan()}});
 H.addEventListener('pointerup',function(e){if(!sur)return;var s=sur;sur=null;if(s.s<10){var k=yp(e),b=bul(k[0],k[1]);if(b>=0){var q=yer(konum(b)),i=T[b].i;T[b].i=-1;uz=-1;o.ustunde&&o.ustunde(-1);var h=H.getBoundingClientRect();o.al(i,{x:q[0]+h.left,y:q[1]+h.top,D:D,a:q[2]})}}else if(e.timeStamp-s.z<90)v=Math.max(-1700,Math.min(1700,s.h));uyan()});
 H.addEventListener('pointercancel',function(){sur=null;uyan()});H.addEventListener('pointerleave',function(){if(uz>=0){uz=-1;o.ustunde&&o.ustunde(-1)}});
 new IntersectionObserver(function(k){gor=k[0].isIntersecting&&!document.hidden;once=0;uyan()}).observe(H);document.addEventListener('visibilitychange',function(){gor=!document.hidden;once=0;uyan()});
 var bz=0;new ResizeObserver(function(){clearTimeout(bz);bz=setTimeout(olc,W?90:0)}).observe(H);olc();
 return{olc:olc,degis:function(uy){T.forEach(function(t){if(t.i>=0&&!uy(t.i)){t.y=o.sira();t.t=.01}});uyan()},it:function(q){v+=q;uyan()},tabak:function(){return T.map(function(t,i){var q=yer(konum(i));return[t.i,q[0],q[1]]})}}}
