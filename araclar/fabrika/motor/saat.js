/* Saat motoru: hazır çizilmiş katmanları üst üste dizer, açar, seçilen parçayı öne çıkarır. Birim: kasa yarıçapı 2; bakış 34°.
   saatKur({tuval,kat,yol(ad),adi,zemin,yer()->[cx,cy,kapalı ölçek,açık ölçek],etiket(x,y,göster),az,hazir}) -> ac(0..1,hemen) sec(ad) dokun(x,y) hal() dur() */
function saatKur(o){
var c=o.tuval,g=c.getContext('2d'),T=o.kat,SN=Math.sin(34*Math.PI/180),CS=Math.cos(34*Math.PI/180),I={},GO={},W=0,H=0,O=1,PI=Math.PI,
 /* ad: [kapalı z, açık z, açılma sırası] üstten alta */
 Z={cam:[.38,3.1,0],saniye:[.27,2.42,.14],yelkovan:[.225,2.24,.2],akrep:[.18,2.08,.26],kadran:[.12,1.62,.36],levha:[0,.72,.5],cark:[-.1,-.12,.62],kopru:[-.2,-.72,.7],kasa:[0,-1.55,.8],conta:[-.27,-2.45,.92],kapak:[-.31,-3.06,1]},
 /* çark: x, y, ek z, kalınlık katı, hız */
 K={carkF:[-.28,-.96,-.03,3,0],carkA:[-.70,.62,-.1,4,.05],carkC:[.60,.50,-.06,2,.5],carkB:[0,0,.05,2,-.16],carkD:[.92,-.12,.04,2,-1.1],carkE:[.62,-.72,-.02,2,0]},KS=['carkF','carkA','carkC','carkD','carkB','carkE'],
 a=0,ta=null,od=null,fo=0,son=0,Tg=null,hz=1,bt=0,kc=0,cz=0,gor=true,ist=0,az=o.az,dn=0;
function sm(x){x=x<0?0:x>1?1:x;return x*x*(3-2*x)}
function z(n){var q=Z[n];return q[0]+(q[1]-q[0])*sm((a-q[2]*.36)/.64)}
function boy(){var r=c.getBoundingClientRect();O=Math.min(window.devicePixelRatio||1,2);W=r.width;H=r.height;c.width=Math.round(W*O);c.height=Math.round(H*O);iste()}
function golge(im,ton){var k=document.createElement('canvas');k.width=im.naturalWidth;k.height=im.naturalHeight;var q=k.getContext('2d');q.drawImage(im,0,0);q.globalCompositeOperation='source-atop';q.fillStyle=ton;q.fillRect(0,0,k.width,k.height);return k}
var X0,Y0,S,oy;
function Yz(v){return Y0-(v-oy)*CS*S}
function egik(n,v,im){var t=T[n];g.drawImage(im||I[n],X0+t[0]*S,Yz(v)+t[1]*S,t[2]*S,t[3]*S)}
function duz(n,x,y,v,r,im){var t=T[n];g.save();g.translate(X0+x*S,Yz(v)-y*SN*S);g.scale(1,SN);g.rotate(r);g.drawImage(im||I[n],t[0]*S,t[1]*S,t[2]*S,t[3]*S);g.restore()}
function vurus(t){var b=Math.floor(t);return b+sm((t-b)/.4)}/* mekanik adım */
function cark(n){var k=K[n],v=z('cark')+k[2],r=n=='carkF'?1.7*Math.sin(bt*PI/2):n=='carkE'?vurus(bt)*PI/15:k[4]*bt*.35;for(var i=k[3];i>0;i--)duz(n,k[0],k[1],v-i*.017,r,GO[n]);duz(n,k[0],k[1],v,r)}
function acilar(){var s=Tg/1000,d=new Date(Tg),sn=((d.getSeconds()+d.getMilliseconds()/1000)),dk=d.getMinutes()+sn/60,st=d.getHours()%12+dk/60;return{saniye:vurus(sn*6)/6*PI/30,yelkovan:dk*PI/30,akrep:st*PI/6}}
function ibre(n,r,zk){var v=z(n),h=v-zk;if(h<1){g.globalAlpha*=.36*(1-h);var t=T[n];g.save();g.translate(X0+(.02+h*.12)*S,Yz(zk+.004)+(.02+h*.2)*S);g.scale(1,SN);g.rotate(r);g.drawImage(GO[n],t[0]*S,t[1]*S,t[2]*S,t[3]*S);g.restore();g.globalAlpha=1}duz(n,0,0,v,r)}
function kasa(yakin){var v=z('kasa'),t=T.kasa,im=I.kasa,y=Yz(v),bx=2.035,k=im.naturalWidth/t[2],w=(bx-t[0]);
 if(yakin){var h=-t[1]*k;g.drawImage(im,0,h,w*k,im.naturalHeight-h,X0+t[0]*S,y,w*S,(t[3]+t[1])*S);return}
 g.drawImage(im,0,0,w*k,im.naturalHeight,X0+t[0]*S,y+t[1]*S,w*S,t[3]*S);
 /* kurma kolu ayrı kayar; arada mil görünür */
 var e=kc*.34;if(e>.002)g.drawImage(im,w*k,0,.05*k,im.naturalHeight,X0+bx*S,y+t[1]*S,(e+.02)*S,t[3]*S);
 g.drawImage(im,w*k,0,im.naturalWidth-w*k,im.naturalHeight,X0+(bx+e)*S,y+t[1]*S,(t[2]-w)*S,t[3]*S)}
function cizik(v){if(cz<.01)return;g.save();g.translate(X0,Yz(v+.34));g.scale(S,S*SN);g.lineCap='round';[[-.9,.5,-.1,.72,.55,.42],[-.62,-.2,.1,-.05,.98,-.34],[-.3,.95,.2,.7,.5,.2],[.1,-.9,.5,-.6,1.05,-.72],[-1.1,-.5,-.8,-.55,-.4,-.86],[-.2,.1,.2,.24,.62,.06]].forEach(function(q,i){for(var j=0;j<2;j++){g.beginPath();g.moveTo(q[0],-q[1]+j*.012);g.quadraticCurveTo(q[2],-q[3]+j*.012,q[4],-q[5]+j*.012);g.strokeStyle=j?'rgba(10,20,20,'+.45*cz+')':'rgba(255,255,255,'+(.92-i*.07)*cz+')';g.lineWidth=j?.007:.011;g.stroke()}});g.restore()}
function kadran(){var v=z('kadran');egik('kadran',v);if(o.adi){g.save();g.translate(X0,Yz(v+.005)-.66*SN*S);g.scale(S,S*SN);g.font='.2px "'+o.yazi+'",serif';g.textAlign='center';g.fillStyle='rgba(48,18,10,.86)';var w=g.measureText(o.adi).width,q=Math.min(1,1.15/w);g.scale(q,q);g.fillText(o.adi,0,0);g.restore()}}
function parca(n,A){var zk=z('kadran');if(n=='kadran')kadran();else if(n=='kasa'){kasa();kasa(1)}else if(K[n])cark(n);else if(n=='cam'){egik('cam',z('cam'));cizik(z('cam'))}else if(n=='ibre'){ibre('akrep',A.akrep,-9);ibre('yelkovan',A.yelkovan,-9);ibre('saniye',A.saniye,-9)}else egik(n,z(n))}
function odakZ(n){return K[n]?z('cark')+K[n][2]:n=='ibre'?z('yelkovan'):z(n)}
function ciz(){
 var y=o.yer(),A=acilar(),e=sm(a),q;S=y[2]+(y[3]-y[2])*e;X0=y[0];Y0=y[1];oy=e*.18;
 if(fo>.001&&od){q=sm(fo);var k=1+(K[od]?.62:.22)*q,x=K[od]?K[od][0]:0,yy=K[od]?K[od][1]:0;S*=k;X0-=x*S*q*.8;Y0+=((odakZ(od)-oy)*CS+yy*SN)*S*q*(K[od]?.8:.5)}
 g.setTransform(O,0,0,O,0,0);g.clearRect(0,0,W,H);g.imageSmoothingQuality='high';
 /* yere düşen yumuşak gölge */
 var gy=Yz(z('kapak')-.5);g.save();g.translate(X0,gy);g.scale(S*2.5,S*2.5*SN*.82);var gr=g.createRadialGradient(0,0,.1,0,0,1);gr.addColorStop(0,'rgba(2,14,13,.62)');gr.addColorStop(.6,'rgba(2,14,13,.34)');gr.addColorStop(1,'rgba(2,14,13,0)');g.fillStyle=gr;g.fillRect(-1,-1,2,2);g.restore();
 egik('kapak',z('kapak'));egik('conta',z('conta'));
 var zk=z('kasa')+.3,yk=0,kd=z('kadran'),L=[['kopru',z('kopru')],['cark',z('cark')],['levha',z('levha')],['kadran',kd],['akrep',z('akrep')],['yelkovan',z('yelkovan')],['saniye',z('saniye')],['cam',z('cam')]];
 kasa();L.forEach(function(l){if(!yk&&l[1]>=zk-.001){kasa(1);yk=1}var n=l[0];
  if(n=='cark'){if(a>.02){egik('mila',l[1]);KS.forEach(cark);egik('milu',l[1])}}
  else if(n=='kadran')kadran();else if(n=='cam'){egik('cam',l[1]);cizik(l[1])}else if(A[n]!=null)ibre(n,A[n],kd);else if(a>.02||n=='levha')egik(n,l[1])});if(!yk)kasa(1);
 if(fo>.001&&od){g.globalCompositeOperation='source-atop';g.globalAlpha=.74*sm(fo);g.fillStyle=o.zemin;g.fillRect(0,0,W,H);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.save();g.globalAlpha=1;parca(od,A);g.restore()}
 if(o.etiket){if(od&&fo>.5){var kk=K[od],r=kk?({carkA:.72,carkF:.58}[od]||.4):od=='kasa'?2.45:od=='ibre'?.5:od=='conta'||od=='kapak'?1.76:1.9;o.etiket(X0+((kk?kk[0]:0)+r)*S,Yz(odakZ(od))-(kk?kk[1]*SN*S:0),(fo-.5)*2,od)}else o.etiket(0,0,0)}
}
function kare(t){ist=0;if(!gor||document.hidden)return;var d=Math.min(.05,(t-son)/1000||0),ha=0;
 if(d<.03&&son&&!ta&&fo==hf()&&a>.02&&t-son<30){iste();return}/* açıkken 30 kare yeter */
 son=t;if(ta){var u=Math.min(1,(t-ta[0])/ta[3]);a=ta[1]+(ta[2]-ta[1])*(u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2);ha=1;if(u>=1)ta=null}
 var f=hf();if(fo!=f){fo+=(f>fo?1:-1)*d*1.7;if((f>fo)==(f<1)||fo<0||fo>1)fo=f;if(!fo&&!f)od=yo;ha=1}
 if(yo!=od&&fo<=0){od=yo;ha=1}
 kc+=((ke.kc||0)-kc)*Math.min(1,d*6);cz+=((ke.cz||0)-cz)*Math.min(1,d*(ke.cz?9:2.2));hz+=((ke.hz==null?1:ke.hz)-hz)*Math.min(1,d*5);
 var g0=Date.now();if(Tg==null)Tg=g0;if(hz>.97){var fk=g0-Tg;Tg=Math.abs(fk)<400?g0:Tg+fk*Math.min(1,d*3.5)}else Tg+=d*1000*hz;
 if(!az)bt+=d*6*hz;ciz();
 if(a<.02&&!ta&&!ha&&fo==0){clearTimeout(dn);dn=setTimeout(iste,az?1000:1000/12)}else iste()}
var yo=null,ke={};/* yeni odak, durum */
function hf(){return yo&&yo==od?1:0}
function iste(){if(!ist&&gor)ist=requestAnimationFrame(kare)}
var ad=Object.keys(T),kal=ad.length;ad.forEach(function(n){var i=new Image();i.decoding='async';i.onload=i.onerror=function(){I[n]=i;if(K[n])GO[n]=golge(i,'rgba(60,34,6,.78)');if(n=='akrep'||n=='yelkovan'||n=='saniye')GO[n]=golge(i,'#2A0E06');if(!--kal){boy();new IntersectionObserver(function(e){gor=e[0].isIntersecting;if(gor){son=0;iste()}}).observe(c);document.addEventListener('visibilitychange',function(){son=0;iste()});if(window.ResizeObserver)new ResizeObserver(boy).observe(c);else addEventListener('resize',boy);o.hazir&&o.hazir()}};i.src=o.yol(n)});
return{ac:function(v,hemen){if(hemen||az){a=v;ta=null}else if(!ta||ta[2]!=v)ta=[performance.now(),a,v,1500];iste()},
 sec:function(n,k){yo=n;ke=k||{};if(!od)od=n;if(az){od=n;fo=n?1:0}iste()},durum:function(k){ke=k;iste()},
 /* üstten başlayıp dokunulan parçayı bulur */
 dokun:function(x,y){if(a<.6||fo>.05)return null;var L=['cam','ibre','kadran','levha','cark','kopru','kasa','conta','kapak'];for(var i=0;i<L.length;i++){var n=L[i],v=n=='cark'?z('cark'):n=='ibre'?z('yelkovan'):z(n),r=(n=='cam'||n=='kasa'?2:n=='ibre'?1.2:1.7),dx=(x-X0)/(r*S),dy=(y-Yz(v))/(r*SN*S);if(dx*dx+dy*dy<1){if(n!='cark')return n;var e=null,b=9;KS.forEach(function(q){var u=Math.hypot((x-X0)/S-K[q][0],(Yz(v)-y)/S/SN-K[q][1]);if(u<b){b=u;e=q}});return e}}return null},
 hal:function(){return{a:a,fo:fo,od:od,hz:hz,S:S}},ilerle:function(s){for(var i=0;i<s*30;i++){}ciz()},dur:function(){gor=false}}}
