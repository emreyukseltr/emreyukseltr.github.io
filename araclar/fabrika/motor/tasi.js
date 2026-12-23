/* parmakla ya da fareyle taşınan, iki parmakla büyüyen nesne: tasi(eleman, sahne, {olcek,enaz,encok,degisti}) ; konum yüzde olarak tutulur */
function tasi(e,s,o){o=o||{};var P={},z=o.olcek||1,x=o.x==null?50:o.x,y=o.y==null?50:o.y,b=null;
 function yaz(){e.style.left=x+'%';e.style.top=y+'%';e.style.setProperty('--z',z);o.degisti&&o.degisti(x,y,z)}
 function U(){var k=Object.keys(P);return k.length<2?0:Math.hypot(P[k[0]].x-P[k[1]].x,P[k[0]].y-P[k[1]].y)}
 e.style.touchAction='none';
 e.addEventListener('pointerdown',function(v){v.preventDefault();P[v.pointerId]={x:v.clientX,y:v.clientY};try{e.setPointerCapture(v.pointerId)}catch(_){}b={u:U(),z:z};e.classList.add('tut');o.sec&&o.sec(e)});
 e.addEventListener('pointermove',function(v){var p=P[v.pointerId];if(!p)return;var r=s.getBoundingClientRect(),n=Object.keys(P).length;x=Math.max(2,Math.min(98,x+(v.clientX-p.x)/r.width*100/n));y=Math.max(2,Math.min(98,y+(v.clientY-p.y)/r.height*100/n));p.x=v.clientX;p.y=v.clientY;if(n>1&&b.u)z=Math.max(o.enaz||.3,Math.min(o.encok||3,b.z*U()/b.u));yaz()});
 ['pointerup','pointercancel'].forEach(function(t){e.addEventListener(t,function(v){delete P[v.pointerId];b={u:U(),z:z};if(!Object.keys(P).length)e.classList.remove('tut')})});
 e.addEventListener('keydown',function(v){var k={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[v.key];if(k){v.preventDefault();x+=k[0];y+=k[1];yaz()}else if(v.key=='+'||v.key=='-'){boy(v.key=='+'?1.06:1/1.06)}});
 function boy(k){z=Math.max(o.enaz||.3,Math.min(o.encok||3,z*k));yaz()}
 yaz();return{boy:boy,koy:function(a,c){x=a;y=c;yaz()},al:function(){return{x:x,y:y,z:z}}}}
