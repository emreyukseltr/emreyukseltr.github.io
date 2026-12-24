/* pimli kilit: katmanlar gerçek çizim, hareket gerçek ölçü (mm). kilit({tuval,kok,kucuk,durum}) → {sec(k), degis(k), ses(b)} */
var LK={R:6.5,X:[7,12,17,22,27],B:[4.6,5.3,6,6.7,7.4],S:[[2,0,3,1,4],[0,3,1,4,2]],dip:-1.15,cek:33.5,n:13};
function kilitProfil(k){var H=LK.S[k].map(function(i){return LK.R-LK.B[i]}),W=.75,P=[[-60,2.35],[LK.X[0]-W-(2.35-H[0])*.85,2.35]];LK.X.forEach(function(x,i){var h=H[i];P.push([x-W,h],[x+W,h]);if(i<4){var n=H[i+1],s=1.15,t=Math.min(2.35,(h+n+3.5/s)/2),a=x+W+(t-h)*s,b=LK.X[i+1]-W-(t-n)*s;if(b>a)P.push([a,t],[b,t]);else P.push([(a+b)/2,t])}});P.push([28.65,Math.min(2.35,H[4]+.9)],[30,-2.6]);return function(x){if(x>30)return-9;for(var i=1;i<P.length;i++)if(x<=P[i][0]){var a=P[i-1],b=P[i];return a[1]+(b[1]-a[1])*(x-a[0])/((b[0]-a[0])||1)}return-9}}
function kilit(o){var c=o.tuval,x=c.getContext('2d'),R={},ek=(o.kucuk?'-m':'')+'.webp',I={},hz=0,kal=5,pr=[kilitProfil(0),kilitProfil(1)],an=0,kod=0,eski=0,ge=1,d=o.sabit?14:LK.cek,hd=d,Z=[0,0,0,0,0],T=[0,0,0,0,0],tn=0,th=0,F=[[],[]],kos=0,tut=null,tit=0,sese=0,A=null,son='',W,H,M,x0,zt;
 ['govde','on','anahtar0','anahtar1','parca'].forEach(function(n){var im=I[n]=new Image();im.onload=function(){if(!--kal){hz=1;boy();c.classList.add('a');if(!o.sabit)hd=13;iste()}};im.src=o.kok+n+ek});
 function boy(){var q=Math.min(2,window.devicePixelRatio||1);W=c.clientWidth;H=c.clientHeight;c.width=Math.round(W*q);c.height=Math.round(H*q);x.setTransform(q,0,0,q,0,0);x.imageSmoothingQuality='high';var pay=o.pay?o.pay():16;M=Math.min(H/36,(W-pay*1.2)/65);x0=36-(W-pay)/M;zt=23-(36-H/M)/2;iste()}
 function X(v){return(v-x0)*M}function Y(z){return(zt-z)*M}
 function kare(im,a,b,e,f){x.drawImage(im,X(a),Y(b),(e-a)*M,(b-f)*M)}
 function parca(i,px,z,h,al){var im=I.parca,w=im.width/7,s=w/4;if(al<1)x.globalAlpha=al;if(i==6)x.drawImage(im,i*w,im.height-7.6*s,w,7.2*s,X(px-2),Y(z+h),4*M,h*M);else x.drawImage(im,i*w,0,w,im.height,X(px-2),Y(z-.5+im.height/s),4*M,im.height/s*M);x.globalAlpha=1}
 function hedefler(){for(var i=0;i<5;i++){var m=LK.dip;for(var u=-1.45;u<1.46;u+=.145){var h=pr[an](LK.X[i]+d+u)-(Math.abs(u)<.55?0:(Math.abs(u)-.55)*1.055);if(h>m)m=h}if(m<T[i]-.02&&T[i]-m>.05&&Z[i]-m>.5)tik(.25);T[i]=m}}
 function hizada(){var n=0;for(var i=0;i<5;i++)if(Math.abs(T[i]+LK.B[LK.S[kod][i]]-LK.R)<.12)n++;return n}
 function tik(g){if(!sese||!A)return;var t=A.currentTime,b=A.createBuffer(1,A.sampleRate*.04,A.sampleRate),v=b.getChannelData(0);for(var i=0;i<v.length;i++)v[i]=(Math.random()*2-1)*Math.exp(-i/v.length*9);var s=A.createBufferSource(),f=A.createBiquadFilter(),q=A.createGain();s.buffer=b;f.type='bandpass';f.frequency.value=g>.5?900:3400;f.Q.value=g>.5?3:7;q.gain.value=g*2;s.connect(f);f.connect(q);q.connect(A.destination);s.start(t)}
 function yukle(k){if(F[k].length)return;for(var i=1;i<=LK.n;i++){var m=new Image();m.src=o.kok+'d'+k+'-'+i+ek;F[k].push(m)}}
 function hazir(k){return F[k].length&&F[k].every(function(m){return m.complete&&m.naturalWidth})}
 function de(s,n){if(s+n!=son){son=s+n;o.durum(s,n)}}
 function ciz(){kos=0;if(!hz)return;var sur=0,i;if(Math.abs(hd-d)>.02&&tn<.01){d+=tut?hd-d:(hd-d)*(o.sabit?1:.13);sur=1}else if(tn<.01)d=hd;
  if(d<14&&an==kod)yukle(kod);hedefler();if(ge<1){ge=Math.min(1,ge+(o.sabit?1:.022));sur=1}
  for(i=0;i<5;i++){var f=T[i]-Z[i];if(Math.abs(f)>.005){Z[i]+=f>0?f:f*(o.sabit?1:.5);sur=1}else Z[i]=T[i]}
  var n=hizada(),ic=d<.12&&hd<.1&&ge==1;if(ic&&n==5&&an==kod){if(hazir(kod)){if(!th){th=1;tik(.9)}de('acik',5)}else{de('hiza',5);sur=1}}else{if(ic){if(son!='yok'+(5-n)){tit=1;tik(.6)}de('yok',5-n)}else if(ge<1)de('degis',0);else de(d>31?'disari':'yolda',n)}
  if(Math.abs(th-tn)>.004){tn+=(th-tn)*(o.sabit?1:.12);sur=1}else tn=th;if(tit>.01){tit*=.9;sur=1}else tit=0;
  x.clearRect(0,0,W,H);
  if(tn>.02&&hazir(kod))kare(F[kod][Math.min(LK.n,Math.max(1,Math.round(tn*LK.n)))-1],-29,23,37,-13);
  else{kare(I.govde,-29,23,37,-13);var t=tit?Math.sin(tit*40)*tit*.35:0;kare(I['anahtar'+an],-29-d,11+t,31-d,-13+t);
   for(i=0;i<5;i++){var g=Math.min(1,Math.max(0,ge*2.2-i*.3)),b=LK.B[LK.S[kod][i]],b0=LK.B[LK.S[eski][i]],by=b0+(b-b0)*g,z=Z[i]+by;if(g<1)parca(LK.S[eski][i],LK.X[i],Z[i],0,1-g);if(g>0)parca(LK.S[kod][i],LK.X[i],Z[i],0,g);parca(5,LK.X[i],z,0,1);parca(6,LK.X[i],z+4.2,17.8-z-4.2,1)}
   kare(I.on,-29,23,37,-13)}
  x.fillStyle='#fff';x.globalAlpha=tn>.02?0:.95;x.fillRect(X(3.6),Y(LK.R)-1,27*M,2);x.globalAlpha=1;
  c.setAttribute('aria-valuenow',Math.round((1-d/LK.cek)*100));if(sur)iste()}
 function iste(){if(!kos){kos=1;requestAnimationFrame(ciz)}}
 function geri(){if(th){th=0;tik(.6)}}
 c.addEventListener('pointerdown',function(e){if(e.button)return;tut=[e.clientX,hd];try{c.setPointerCapture(e.pointerId)}catch(_){}});
 c.addEventListener('pointermove',function(e){if(!tut)return;var f=(e.clientX-tut[0])/M;if(Math.abs(f)<.3)return;if(th&&f<-1.5){geri();hd=2;tut=[e.clientX,2];iste();return}if(th||tn>.05){tut=[e.clientX,hd];return}hd=Math.max(0,Math.min(LK.cek,tut[1]-f));if(hd<.7)hd=0;iste()});
 ['pointerup','pointercancel'].forEach(function(t){c.addEventListener(t,function(){tut=null;iste()})});
 c.addEventListener('keydown',function(e){var k={ArrowRight:-3,ArrowUp:-3,ArrowLeft:3,ArrowDown:3,End:-99,Home:99}[e.key];if(!k)return;e.preventDefault();if(k>0)geri();else if(th)return;hd=Math.max(0,Math.min(LK.cek,hd+k));iste()});
 R.sec=function(k){geri();if(k==an){hd=hd<1?13:0;iste();return}hd=LK.cek+30;(function bek(){if(d<LK.cek+22&&!o.sabit)return setTimeout(bek,60);an=k;hd=13;iste()})();iste()};
 R.degis=function(){geri();hd=LK.cek;iste();var b=0;(function bek(){if((d<31||tn>.05)&&b++<80)return setTimeout(bek,50);eski=kod;kod=1-kod;ge=0;[0,1,2,3,4].forEach(function(i){setTimeout(function(){tik(.35)},120+i*140)});iste()})();return 1-kod};
 R.it=function(){if(th)return;hd=0;iste()};R.cek=function(){geri();hd=LK.cek;iste()};R.ses=function(b){sese=b;if(b&&!A)try{A=new(window.AudioContext||window.webkitAudioContext)()}catch(_){}if(A&&A.resume)A.resume()};R.boy=boy;R.bak=function(){return{an:an,kod:kod,d:+d.toFixed(2),tn:+tn.toFixed(2),h:hizada()}};return R}
