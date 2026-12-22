/* --- dil: Türkçe sayfanın içinde, öbür altı dil media/dil/ornek/pastane.js dosyasında --- */
var TR=%%TR%%,PD=window.eyPD||null,DL=window.eyD||'tr',TRAD={en:'İngilizce',de:'Almanca',nl:'Felemenkçe',fr:'Fransızca',it:'İtalyanca',es:'İspanyolca'},ADV=!!temiz(Q.get('m'),48);
function t(k){var o=DL!=='tr'&&PD&&PD[DL];return(o&&o[k])||TR[k]||k}
function f0(s,v){return s.replace('{0}',v)}
function para(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,DL==='en'?',':DL==='fr'?'\u202f':'.')+' TL'}
function gunAd(d){try{return new Intl.DateTimeFormat(DL,{weekday:'long',day:'numeric',month:'long'}).format(d)}catch(e){return d.getDate()+' '+AY[d.getMonth()]+' '+GUN[d.getDay()]}}
function gunTr(d){return d.getDate()+' '+AY[d.getMonth()]+' '+GUN[d.getDay()]}
var AZ=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* --- pasta: durum, fiyat, süre --- */
var RK={bey:[255,251,244],pud:[250,203,202],lim:[252,233,164],fis:[205,220,163],mav:[189,215,235],lil:[216,199,236],kak:[126,76,52]},
YR={cik:[74,30,18],vis:[176,14,44],bey:[255,250,243],alt:[205,146,52]},
AK={yok:0,cik:[62,27,16],kar:[190,112,38],ahu:[176,20,58]},KEK={van:[226,178,102],kak:[84,44,26],kad:[150,20,34]},DOL={cil:[238,120,120],cik:[70,34,22],fis:[164,184,84],fra:[196,26,82]},
FB=[0,1200,1900,2700,0],FK=[0,.8,1,1.4,0],EK={k:{kad:120},d:{fis:250,fra:150},a:{cik:120,kar:120,ahu:140},u:{mey:280,mak:320,gul:420}},MUM=60,
S={b:2,k:'van',d:'cil',r:'pud',a:'cik',u:'vis',y:'',yr:'vis',m:'7',o:1};
function rgb(c){return 'rgb('+c.join()+')'}
function ek(g,v){return Math.round((EK[g][v]||0)*FK[S.b]/10)*10}
function fiyat(){return S.b===4?0:FB[S.b]+ek('k',S.k)+ek('d',S.d)+ek('a',S.a)+ek('u',S.u)+S.m.length*MUM}
function sure(){return(S.b===4?4:S.b===3?2:1)+(S.u==='gul'?1:0)}
function gunEkle(n){var s=new Date();return new Date(s.getFullYear(),s.getMonth(),s.getDate()+n)}
function yazi(){return S.o?t('ilk'):S.y}
/* tasarım bağlantıda taşınır: ?t=2-van-cil-pud-cik-vis-vis-7&y=yazı */
function kod(){return[S.b,S.k,S.d,S.r,S.a,S.u,S.yr,S.m||'x'].join('-')}
function coz(k,y){var p=String(k||'').split('-');if(p.length!==8||!(+p[0]>=1&&+p[0]<=4)||!KEK[p[1]]||!DOL[p[2]]||!RK[p[3]]||!(p[4] in AK)||['vis','mey','mak','gul','yok'].indexOf(p[5])<0||!YR[p[6]])return 0;S.b=+p[0];S.k=p[1];S.d=p[2];S.r=p[3];S.a=p[4];S.u=p[5];S.yr=p[6];S.m=p[7].replace(/\D/g,'').slice(0,2);S.y=temiz(y,30);S.o=0;return 1}
function bag(){var u=new URL(location.origin+location.pathname);['m','c','w','ig'].forEach(function(k){if(Q.has(k))u.searchParams.set(k,Q.get(k))});u.searchParams.set('t',kod());if(yazi())u.searchParams.set('y',yazi());return u.href}
if(!coz(Q.get('t'),Q.get('y')))try{var es=JSON.parse(sessionStorage.getItem('ey-pasta')||'0');if(es&&coz(es.t,es.y))S.o=es.o?1:0}catch(e){}
/* --- çizim: katmanlar gerçek ışık hesabıyla önceden çizildi, burada üst üste konur --- */
var KN=%%KONUM%%,K=KN.k,FT=KN.f,YOL='media/pastane/kur/',I={},BC={},BS=[],Y={},V=null,V0=null,V1=null,vt=0,O=1,O0=1,ot=0,W=0,H=0,dpr=1,SEK=1,kare=0,ilk=1,sah=$('#sahne'),cv=$('#tuval'),X=cv.getContext('2d'),
SIRA=['ayak','golge','kA','aA','yz','kB','aB','kC','aC','sk','sv','mm','tabak','dl','dk','da'],SU={kA:620,kB:620,kC:620,aA:950,aB:850,aC:750,sk:560,sv:620,mm:560,yz:900};
function P(x,y,z){var s=.258819,c=.965926,a=y+c*16,b=z-1.46-s*16,d=a*c-b*s;return[660+(x-.5)/d*4800,660-(a*s+b*c)/d*4800]}
var DIP=P(0,0,.49),TZ={A:1.45,B:2.23,C:2.85};
function al(n){var o=I[n];if(o)return o.p;o=I[n]={};return o.p=new Promise(function(ok,no){var g=new Image();o.g=g;g.onload=function(){(g.decode?g.decode():Promise.resolve()).then(ok,ok)};g.onerror=function(){delete I[n];no(n)};g.src=YOL+n+'.webp'})}
function tuval(w,h){var c=D.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c}
function boya(n,r){var k=n+r;if(BC[k])return BC[k];var r0=I[n].g,gw=r0.naturalWidth,gh=r0.naturalHeight,c=tuval(gw,gh),g=c.getContext('2d',{willReadFrequently:true}),s=tuval(gw,gh);g.drawImage(r0,0,0,gw,gh);
 try{var d=g.getImageData(0,0,gw,gh),p=d.data,a=r[0]/255,b=r[1]/255,e=r[2]/255;for(var i=0,m=p.length;i<m;i+=4)if(p[i+3]){p[i]*=a;p[i+1]*=b;p[i+2]*=e}g.putImageData(d,0,0)}catch(z){}
 s.getContext('2d').drawImage(c,0,0);BC[k]=s;BS.push(k);if(BS.length>16)delete BC[BS.shift()];return s}
function kar(a,b,q){return a.map(function(v,i){return Math.round(v+(b[i]-v)*q)})}
/* yazı: düz çizilir, kabartılır, sonra pastanın silindir yüzüne sarılır */
function yaziYap(m){if(!m)return 0;var U=450,R=1.008,ak=S.a!=='yok',z1=ak?.985:1.32,z0=.6,w=2.2*U,h=(z1-z0)*U,c=tuval(w,h),g=c.getContext('2d'),mw=1.9*U,bi="'Grand Hotel',cursive",col=YR[S.yr],ko=kar(col,[20,0,0],.5),L=[m];
 function en(s){g.font='100px '+bi;return Math.max(.4,g.measureText(s).width/100)}
 var f=Math.min(ak?h*.86:h*.62,mw/en(m)),bo=m.split(' ');
 if(bo.length>1){var iy=0;for(var i=1;i<bo.length;i++){var a=bo.slice(0,i).join(' '),b=bo.slice(i).join(' '),e=Math.max(en(a),en(b));if(!iy||e<iy[0])iy=[e,a,b]}var f2=Math.min(h/1.78,mw/iy[0]);if(f2>f*1.12){f=f2;L=[iy[1],iy[2]]}}
 function yz(q,dx,dy,kl,renk){q.font=f+'px '+bi;q.textAlign='center';q.textBaseline='alphabetic';q.lineJoin='round';q.lineWidth=f*kl;q.strokeStyle=q.fillStyle=renk;L.forEach(function(s,i){var y=h/2+f*.29+(L.length>1?(i-.5)*f*.86:0)+dy;q.strokeText(s,w/2+dx,y);q.fillText(s,w/2+dx,y)})}
 g.save();g.shadowColor='rgba(45,6,10,.5)';g.shadowBlur=8;g.shadowOffsetX=3;g.shadowOffsetY=5;yz(g,.8,1.8,.06,rgb(ko));g.restore();yz(g,0,-.6,.05,rgb(col));
 var p=tuval(w,h),u=p.getContext('2d');yz(u,-.4,-1.2,.035,'#fff');u.globalCompositeOperation='destination-out';yz(u,f*.02,f*.028,.05,'#000');g.globalCompositeOperation='source-atop';g.globalAlpha=S.yr==='bey'?.9:.5;g.drawImage(p,0,0);
 var o=tuval(960,660),x=o.getContext('2d'),q=1.5;for(var j=0;j<w;j+=3){var a1=(j/U-1.1)/R,a2=((j+3)/U-1.1)/R,A=P(R*Math.sin(a1),-R*Math.cos(a1),z1),B=P(R*Math.sin(a1),-R*Math.cos(a1),z0),C=P(R*Math.sin(a2),-R*Math.cos(a2),z1);x.drawImage(c,j,0,3,h,(A[0]-190)*q,(A[1]-590)*q,(C[0]-A[0])*q+.7,(B[1]-A[1])*q)}
 x.globalCompositeOperation='source-atop';var gr=x.createLinearGradient(0,0,960,0);gr.addColorStop(0,'rgba(20,0,0,.12)');gr.addColorStop(.35,'rgba(255,255,255,.06)');gr.addColorStop(1,'rgba(20,0,0,.34)');x.fillStyle=gr;x.fillRect(0,0,960,660);return o}
function ust(){return S.b===4?'C':S.b===3?'B':'A'}
function katmanlar(){var n=S.b===4?3:S.b===3?2:1,T='ABC',r=RK[S.r],L={ayak:['ayak'],golge:['golge_'+T.slice(0,n)]};
 for(var i=0;i<3;i++){var k=T[i],v=i<n-1?2:1;L['k'+k]=i<n?['kat_'+k+v,r]:0;L['a'+k]=i<n&&S.a!=='yok'?['akit_'+k+v+'_'+S.a]:0}
 L.sk=S.u==='vis'?['sus_'+T[n-1]+'_kre',kar(r,[255,255,255],.3)]:0;L.sv=S.u!=='yok'?['sus_'+T[n-1]+'_'+S.u]:0;L.tabak=['tabak'];L.dl=['dilim_'+S.k+'_'+S.d];L.dk=['dkrem',r];L.da=S.a!=='yok'?['dakit_'+S.a]:0;return L}
function mumlar(){var m=S.m.split(''),z=TZ[ust()],T=0,L=[];if(!S.m)return L;m.forEach(function(c){T+=FT[c][4]+10});var x=-(T-10)/2;m.forEach(function(c){var f=FT[c],g=f[4],p=P((x+g/2)/300,-.1,z);x+=g+10;L.push({c:c,dx:p[0]-f[2],dy:p[1]-f[3],fx:f[0]+p[0]-f[2],fy:f[1]+p[1]-f[3]})});return L}
var MM=[],YZ=0,YZi='',sayi=0;
function kurGuncelle(ani){var L=katmanlar(),n=++sayi,G=[];SIRA.forEach(function(s){if(L[s])G.push(L[s][0])});S.m.split('').forEach(function(c){if(c)G.push('rakam_'+c)});
 var fnt=D.fonts&&D.fonts.load?D.fonts.load("60px 'Grand Hotel'",'aığş').catch(function(){}):0;
 return Promise.all(G.map(al).concat(fnt)).then(function(){if(n!==sayi)return;yerlestir(L,ani)},function(){})}
function yerlestir(L,ani){var z=performance.now(),kd=ani==='boy'||ani==='hepsi',ge={kB:60,kC:170,aA:ani==='ilk'?150:120,aB:220,aC:300,sk:320,sv:400,mm:520,yz:ani==='ilk'?700:240};
 SIRA.forEach(function(s){if(s==='yz'||s==='mm')return;var y=Y[s]||(Y[s]={i:'',c:0,e:0,t:0}),q=L[s],i=q?q.join('|'):'';if(i===y.i)return;y.e=ani?y.c:0;y.ei=y.i;y.i=i;y.c=q?{g:q[1]?boya(q[0],q[1]):I[q[0]].g,k:K[q[0]],n:q[0]}:0;y.t=ani?z+((kd||ani==='ilk')&&ge[s]||0):0});
 var m=mumlar(),mi=S.m+ust(),yi=[yazi(),S.yr,S.a==='yok'].join('|');
 if(!Y.mm||Y.mm.i!==mi){Y.mm={i:mi,c:1,t:ani?z+(kd||ani==='ilk'?ge.mm:0):0};MM=m;alevKur()}else{MM=m}
 MM.forEach(function(q){q.g=boya('rakam_'+q.c,[255,250,240]);q.k=K['rakam_'+q.c]});
 if(YZi!==yi){YZi=yi;YZ=yaziYap(yazi());Y.yz={t:ani&&ani!=='yazi'?z+(kd||ani==='ilk'?ge.yz:0):0}}
 var o=S.b===1?.8:1;if(o!==O1){O0=O;O1=o;ot=ani?z:0;if(!ani)O=o}
 gor(!ani);sah.classList.add('hazir');cizdir()}
var O1=1;
/* görüş: dar ekranda dilim pastanın önüne yaklaşır; "İçi" ve "Yazı" sekmesinde kamera yaklaşır */
function kay(){return W<700?[-205,8]:[0,0]}
function tam(){var n=S.b===4?3:S.b===3?2:1,d=kay(),u=[0,S.b===1?470:372,150,-20][n]+(S.m?0:n===1?46:30);return W<700?[92,u,1112,1296]:[78,u-10,1306,1304]}
function gor(hemen){if(!W)return;var d=kay(),R=tam();if(SEK===2)R=[800+d[0],850+d[1],1300+d[0],1296+d[1]];else if(SEK===5){var o=O1,a=ust()==='A'?S.m||S.u!=='yok'?370:600:540,e=W<700?330:400;R=[DIP[0]-e*o,DIP[1]+(a-DIP[1])*o,DIP[0]+e*o,W<700?1010:1050]}
 var s=Math.min(W/(R[2]-R[0]),H/(R[3]-R[1])),n={x:(R[0]+R[2])/2,y:(R[1]+R[3])/2,s:s};if(!V||hemen){V=n;V1=n;vt=0}else if(!V1||Math.abs(V1.x-n.x)+Math.abs(V1.y-n.y)+Math.abs(V1.s-n.s)*900>1){V0={x:V.x,y:V.y,s:V.s};V1=n;vt=performance.now()}cizdir()}
function yu(q){return q<.5?4*q*q*q:1-Math.pow(-2*q+2,3)/2}
function cik(q){return 1-Math.pow(1-q,3)}
function geri_(q){var c=1.4;return 1+(c+1)*Math.pow(q-1,3)+c*Math.pow(q-1,2)}
function cizdir(){if(!kare)kare=requestAnimationFrame(function(z){kare=0;if(boya_(X,cv.width,cv.height,V,z,dpr))cizdir()})}
function boya_(x,cw,ch,v,z,dp,sabit){var sur=false,d=sabit?sabit:kay();
 if(!sabit){if(vt){var q=Math.min(1,(z-vt)/(AZ?1:720)),e=yu(Math.max(0,q));V={x:V0.x+(V1.x-V0.x)*e,y:V0.y+(V1.y-V0.y)*e,s:V0.s+(V1.s-V0.s)*e};if(q<1)sur=true;else{vt=0;V=V1}v=V}if(ot){var p=Math.min(1,(z-ot)/500);O=O0+(O1-O0)*cik(Math.max(0,p));if(p<1)sur=true;else ot=0}}
 var k=v.s*dp;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cw,ch);x.imageSmoothingQuality='high';
 function tb(o,dx,dy){x.setTransform(k*o,0,0,k*o,cw/2+((1-o)*DIP[0]+dx-v.x)*k,ch/2+((1-o)*DIP[1]+dy-v.y)*k)}
 function res(c,a,dy,sx,sy){if(!c||a<=0)return;var q=c.k,g=c.g,gw=g.naturalWidth||g.width,gh=g.naturalHeight||g.height;x.globalAlpha=Math.min(1,a);x.drawImage(g,0,0,gw*(sx||1),gh*(sy||1),q[0],q[1]+(dy||0),q[2]*(sx||1),q[3]*(sy||1));x.globalAlpha=1}
 SIRA.forEach(function(s){var y=Y[s],n=SIRA.indexOf(s);if(!y)return;var gr=n>=12;if(gr)tb(1,d[0],d[1]);else if(s==='ayak')tb(1,0,0);else tb(O,0,0);
  var e=sabit||!y.t||AZ?1:Math.max(0,Math.min(1,(z-y.t)/(SU[s]||420)));if(e<1)sur=true;
  if(s==='yz'){if(YZ){var q=yu(e);if(q>0)x.drawImage(YZ,0,0,960*q,660,190,590,640*q,440)}return}
  if(s==='mm'){MM.forEach(function(m){tb(O,0,0);var dy=e<1?-(1-geri_(e))*130:0;x.globalAlpha=Math.min(1,e*3);x.drawImage(m.g,m.k[0]+m.dx,m.k[1]+m.dy+dy,m.k[2],m.k[3]);x.globalAlpha=1});return}
  if(s[0]==='k'){if(y.e&&y.c&&e<1){res(y.e,1);if(y.ei.split('|')[0]===y.c.n)res(y.c,1,0,Math.max(.002,yu(e)));else res(y.c,e)}else if(y.c)res(y.c,e<1?Math.min(1,e*3):1,e<1?-(1-geri_(e))*230:0);else if(y.e&&e<1)res(y.e,1-e*1.4,-e*90);return}
  if(s[0]==='a'&&s.length===2){if(y.e&&e<1)res(y.e,1-e*2.2);if(y.c)res(y.c,1,0,1,Math.max(.002,e<1?1-Math.pow(1-e,2.2):1));return}
  if(s==='sk'||s==='sv'){if(y.e&&e<1)res(y.e,1-e*3,-e*60);if(y.c)res(y.c,e<1?Math.min(1,e*2.6):1,e<1?-(1-geri_(e))*120:0);return}
  if(y.e&&e<1)res(y.e,y.c?1:1-e);if(y.c)res(y.c,e)});
 if(!sabit)alevYer(v,z);return sur}
/* alev: sayfa öğesi; dokununca söner */
var AL=$('#alev');
function alevKur(){AL.innerHTML='';MM.forEach(function(m){var b=D.createElement('button');b.type='button';b.className='alv';b.setAttribute('aria-label',t('ufle'));b.innerHTML='<i></i>';b.style.opacity=0;AL.appendChild(b)})}
AL.addEventListener('click',function(e){if(e.target.closest('.alv'))$$('.alv',AL).forEach(function(b){b.classList.add('son');b.disabled=true})});
function alevYer(v,z){var b=AL.children;MM.forEach(function(m,i){if(!b[i])return;var px=DIP[0]+(m.fx-DIP[0])*O,py=DIP[1]+(m.fy-DIP[1])*O,o=v.s*O*1.72;b[i].style.transform='translate('+(W/2+(px-v.x)*v.s).toFixed(1)+'px,'+(H/2+(py-v.y)*v.s).toFixed(1)+'px) scale('+o.toFixed(3)+')';b[i].style.transformOrigin='22px 50px';var g=Y.mm&&Y.mm.t&&!AZ?(z-Y.mm.t-500)/300:1;b[i].style.opacity=Math.max(0,Math.min(1,g))})}
function boyut(){var w=sah.clientWidth,h=sah.clientHeight;if(!w||(w===W&&h===H))return;W=w;H=h;dpr=Math.min(2,window.devicePixelRatio||1);cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);gor(1)}
if('ResizeObserver' in window)new ResizeObserver(boyut).observe(sah);else addEventListener('resize',boyut);boyut();
new IntersectionObserver(function(e){sah.classList.toggle('dur',!e[0].isIntersecting)}).observe(sah);
/* --- seçenekler --- */
function sec(kap,ad,L,ic){$(kap).innerHTML=L.map(function(v){return '<label><input type="radio" name="'+ad+'" value="'+v+'"><span>'+ic(v)+'</span></label>'}).join('');$(kap).addEventListener('change',function(e){degis(ad,e.target.value)})}
function nk(c){return c?'<i style="background:'+rgb(c)+'"></i>':''}
function kb(n){var r=[0,[[10,24,14,15]],[[4,20,26,19]],[[3,23,28,16],[9,10,16,13]],[[2,27,30,12],[7,16,20,11],[12,6,10,10]]][n];return '<svg viewBox="0 0 34 44" aria-hidden="true">'+r.map(function(q){return '<rect x="'+q[0]+'" y="'+q[1]+'" width="'+q[2]+'" height="'+q[3]+'" rx="2.6"/>'}).join('')+'<path d="M0.500 41h33" fill="none"/></svg>'}
sec('#ob','b',[1,2,3,4],function(v){return kb(v)+'<b data-i="b'+v+'"></b><small data-i="d'+v+'"></small><em data-f="'+v+'"></em>'});
sec('#ok','k',['van','kak','kad'],function(v){return nk(KEK[v])+'<span><span data-i="'+v+'"></span> <small data-e="k.'+v+'"></small></span>'});
sec('#od','d',['cil','cik','fis','fra'],function(v){return nk(DOL[v])+'<span><span data-i="'+v+'"></span> <small data-e="d.'+v+'"></small></span>'});
sec('#or','r',['bey','pud','lim','fis','mav','lil','kak'],function(v){return nk(RK[v])+'<span data-i="k'+v+'"></span>'});
sec('#oa','a',['yok','cik','kar','ahu'],function(v){return nk(AK[v])+'<span><span data-i="a'+v+'"></span> <small data-e="a.'+v+'"></small></span>'});
sec('#ou','u',['vis','mey','mak','gul','yok'],function(v){return(v==='yok'?'<img src="'+YOL+'m-yok.webp" width="124" height="100" alt="" loading="lazy">':'<img src="'+YOL+'m-'+v+'.webp" width="124" height="100" alt="" loading="lazy">')+'<span><span data-i="u'+v+'"></span><small data-e="u.'+v+'"></small></span>'});
sec('#oy','yr',['cik','vis','bey','alt'],function(v){return nk(YR[v])+'<span data-i="y'+v+'"></span>'});
var yaz=$('#yaz'),yas=$('#yas');
function sak(){try{sessionStorage.setItem('ey-pasta',JSON.stringify({t:kod(),y:S.y,o:S.o}))}catch(e){}}
function ozetTr(){var L=[['Boy',TR['b'+S.b]+' ('+TR['d'+S.b]+')'],['İçi',TR[S.k].toLocaleLowerCase('tr')+' kek, '+TR[S.d].toLocaleLowerCase('tr')+(S.d==='cil'||S.d==='cik'?'':' dolgu')],['Krema',TR['k'+S.r].toLocaleLowerCase('tr')+(S.a==='yok'?'':', üstten '+TR['a'+S.a].toLocaleLowerCase('tr')+' akıtma')],['Süs',TR['u'+S.u].toLocaleLowerCase('tr')]];if(yazi())L.push(['Yazı','"'+yazi()+'" ('+TR['y'+S.yr].toLocaleLowerCase('tr')+' rengi)']);if(S.m)L.push(['Mum',S.m]);return L}
function ozetDil(){var L=[['s1','b'+S.b],['kek',S.k],['dolgu',S.d],['renk','k'+S.r],['akit','a'+S.a],['sus','u'+S.u]].map(function(x){return[t(x[0]),t(x[1])]});if(yazi())L.push([t('yazi'),'“'+yazi()+'”']);if(S.m)L.push([t('mum'),S.m]);return L}
function arayuz(){['b','k','d','r','a','u','yr'].forEach(function(a){$$('input[name='+a+']').forEach(function(i){i.checked=i.value===String(S[a])})});
 $$('[data-e]').forEach(function(e){var p=e.getAttribute('data-e').split('.'),v=S.b===4?0:ek(p[0],p[1]);e.textContent=v?'+'+para(v):''});$$('em[data-f]').forEach(function(e){var n=+e.getAttribute('data-f');e.textContent=n===4?t('kon'):para(FB[n])});
 if(D.activeElement!==yaz)yaz.value=yazi();if(D.activeElement!==yas)yas.value=S.m;
 var f=$('#fiyat'),p=fiyat();f.textContent=p?para(p):t('konU');f.classList.toggle('uz',!p);$('#fiyat2').textContent=p?para(p):t('kon');$('#erken').textContent=f0(t('erken'),gunAd(gunEkle(sure())));
 cv.setAttribute('aria-label',t('gor')+': '+ozetDil().map(function(x){return x.join(': ')}).join('; '))}
function degis(a,v,ani){if(a==='b')v=+v;if(S[a]===v)return;S[a]=v;arayuz();sak();kurGuncelle(ani||(a==='b'?'boy':a==='yr'?'yazi':'tek'))}
yaz.addEventListener('input',function(){S.y=temiz(yaz.value,30);S.o=0;arayuz();sak();kurGuncelle('yazi')});
yaz.addEventListener('keydown',function(e){if(e.key==='Enter')yaz.blur()});
yas.addEventListener('input',function(){var v=yas.value.replace(/\D/g,'').slice(0,2);if(v!==yas.value)yas.value=v;degis('m',v)});
/* sekmeler */
var TB=$$('.sek [role=tab]');
function sekme(n,odak){SEK=n;TB.forEach(function(b,i){var o=i===n-1;b.setAttribute('aria-selected',o);b.tabIndex=o?0:-1;$('#p'+(i+1)).hidden=!o;if(o&&odak)b.focus()});gor();
 var L=n===2?['cil','cik','fis','fra'].map(function(d){return 'dilim_'+S.k+'_'+d}).concat(['van','kak','kad'].map(function(k){return 'dilim_'+k+'_'+S.d})):n===4?['kre','vis','mey','mak','gul'].map(function(u){return 'sus_'+ust()+'_'+u}):[];setTimeout(function(){L.forEach(function(a){al(a).catch(function(){})})},500)}
/* telefonda sekmeye dokununca pasta, seçenekler ve fiyat aynı ekrana gelir */
function goster(){if(W>=700)return;var u=sah.getBoundingClientRect().top-6,a=$('.ozet').getBoundingClientRect().bottom+70-innerHeight,y=Math.min(u,a);if(y>8)scrollBy({top:y,behavior:AZ?'auto':'smooth'})}
TB.forEach(function(b,i){b.addEventListener('click',function(){sekme(i+1);goster()});b.addEventListener('keydown',function(e){var y={ArrowRight:1,ArrowLeft:-1}[e.key];if(e.key==='Home')sekme(1,1);else if(e.key==='End')sekme(5,1);else if(y)sekme((i+y+5)%5+1,1);else return;e.preventDefault()})});
/* hazır başlangıçlar ve galeri */
var HZ=[{b:2,k:'kak',d:'cik',r:'bey',a:'cik',u:'vis',yr:'cik',m:'7',o:1},{b:3,k:'van',d:'fra',r:'bey',a:'yok',u:'gul',yr:'alt',m:'',y:'Elif & Kaan'},{b:2,k:'van',d:'cil',r:'mav',a:'yok',u:'mak',yr:'bey',m:'',h:'hos'},{b:4,k:'van',d:'fis',r:'bey',a:'yok',u:'gul',yr:'alt',m:'',y:''}],
GA=[['1606983340126-99ab4feaa64a','d',{b:2,k:'kak',d:'cik',r:'kak',a:'cik',u:'vis',yr:'bey',m:'',o:1}],['1764380746142-b35392fe7428','u',{b:4,k:'van',d:'cil',r:'bey',a:'yok',u:'vis',yr:'vis',m:'',y:''}],['1604413191066-4dd20bedf486','d',{b:2,k:'van',d:'fis',r:'fis',a:'yok',u:'vis',yr:'vis',m:'5',o:1}],['1559553156-2e97137af16f','o',{b:2,k:'kak',d:'fra',r:'kak',a:'yok',u:'mey',yr:'bey',m:'2',o:1}],['1617922784605-041e1e1a5d8e','d',{b:2,k:'van',d:'cil',r:'lim',a:'yok',u:'mak',yr:'vis',m:'6',o:1}],['1577998474517-7eeeed4e448a','d',{b:2,k:'van',d:'cik',r:'bey',a:'kar',u:'mak',yr:'cik',m:'1',o:1}],['1628509633348-a39defbc44c4','d',{b:2,k:'kak',d:'cik',r:'kak',a:'cik',u:'mak',yr:'bey',m:'',o:1}],['1764269710986-0b69be00d7ca','u',{b:4,k:'van',d:'fis',r:'bey',a:'yok',u:'gul',yr:'alt',m:'',y:''}],['1621434632683-6156a81cafcf','o',{b:2,k:'kad',d:'cil',r:'bey',a:'yok',u:'mey',yr:'vis',m:'',y:'2027'}],['1733515371242-2c7f8255fde6','u',{b:3,k:'van',d:'fra',r:'bey',a:'yok',u:'vis',yr:'alt',m:'50',y:'Elif & Kaan'}]],GN=['g1','g6','g10','g4','g2','g5','g7','g3','g9','g8'];
function uygula(h){['b','k','d','r','a','u','yr','m'].forEach(function(a){S[a]=h[a]});S.o=h.o?1:0;S.y=h.h?t(h.h):h.y||'';arayuz();sak();if(SEK!==1&&SEK!==4)sekme(1);kurGuncelle('hepsi')}
$('#hz').addEventListener('click',function(e){var b=e.target.closest('button');if(b)uygula(HZ[+b.getAttribute('data-h')])});
var OL={0:[1200,960],1:[1200,1800],2:[1200,968],3:[1200,1610],4:[1200,1800],5:[1200,1800],6:[1200,675],7:[1200,801],8:[1200,1500],9:[1200,800]},duv=$('#duv'),acik=0,buy=$('#buy'),sip=$('#sip');
duv.innerHTML=GA.map(function(g,i){return '<button type="button" data-g="'+i+'"><img loading="lazy" src="media/pastane/'+g[0]+'-s.webp" width="'+OL[i][0]+'" height="'+OL[i][1]+'" alt=""><span data-i="'+GN[i]+'"></span><span class="sr">, <span data-i="buyut"></span></span></button>'}).join('');
$('.fil').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var f=b.getAttribute('data-f');$$('.fil button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});$$('button',duv).forEach(function(x,i){x.hidden=!!f&&GA[i][1]!==f})});
function ac(d){if(d.showModal){if(!d.open)d.showModal()}else d.setAttribute('open','')}function kapat(d){if(d.close)d.close();else d.removeAttribute('open')}
[buy,sip].forEach(function(d){d.addEventListener('click',function(e){if(e.target===d||e.target.closest('.kp'))kapat(d)})});
duv.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;acik=+b.getAttribute('data-g');var r=$('#bi');r.width=OL[acik][0];r.height=OL[acik][1];r.src='media/pastane/'+GA[acik][0]+'.webp';r.alt=t(GN[acik]);$('#ba').textContent=t(GN[acik]);ac(buy)});
function not_(){return DL!=='tr'?'\n(Müşteri dili: '+TRAD[DL]+')':''}
$('#bw').addEventListener('click',function(){yolla('Merhaba '+BIZ.ad+', sitenizdeki "'+TR[GN[acik]]+'" gibi bir pasta istiyorum.\nKaç kişilik: \nİstediğim tarih: '+not_())});
$('#bk').addEventListener('click',function(){kapat(buy);$('#kurucu').scrollIntoView({behavior:AZ?'auto':'smooth'});uygula(GA[acik][2])});
$$('[data-wa]').forEach(function(b){b.addEventListener('click',function(){yolla((b.getAttribute('data-wa')==='foto'?'Merhaba '+BIZ.ad+', bir pastanın benzerini yaptırmak istiyorum. Fotoğrafını şimdi gönderiyorum.\nKaç kişilik: \nİstediğim tarih: ':'Merhaba '+BIZ.ad+', pasta siparişi hakkında bilgi almak istiyorum.')+not_())})});
/* --- kaç kişisiniz: boy önerisi ve yukarıdan dilimleme --- */
var ks=$('#ks'),fyb=$('#fy tbody');fyb.innerHTML=[1,2,3,4].map(function(n){return '<tr data-n="'+n+'"><th scope="row"><b data-i="b'+n+'"></b><small data-i="d'+n+'"></small></th><td data-p="'+n+'"></td></tr>'}).join('');
function oneri(n){return n<=4?1:n<=8?2:n<=12?3:4}
function daire(r,n,ad){var s=2*r+4,h='<svg width="'+s+'" height="'+s+'" viewBox="'+[-r-2,-r-2,s,s].join(' ')+'">';for(var i=0;i<n;i++){var a=i/n*6.28318-1.5708,b=(i+1)/n*6.28318-1.5708,o=(a+b)/2,g=n>1?1.6:0,x=Math.cos(o)*g,y=Math.sin(o)*g,m=r*.74;h+='<path d="M'+x.toFixed(1)+' '+y.toFixed(1)+'L'+(x+r*Math.cos(a)).toFixed(1)+' '+(y+r*Math.sin(a)).toFixed(1)+'A'+r+' '+r+' 0 '+(b-a>3.1416?1:0)+' 1 '+(x+r*Math.cos(b)).toFixed(1)+' '+(y+r*Math.sin(b)).toFixed(1)+'z" fill="#fff" stroke="#a5122e" stroke-width="1.6" stroke-linejoin="round"/><circle cx="'+(x+m*Math.cos(o)).toFixed(1)+'" cy="'+(y+m*Math.sin(o)).toFixed(1)+'" r="'+Math.min(7,r*Math.sin((b-a)/2)*.42+1).toFixed(1)+'" fill="#a5122e"/>'}return '<figure>'+h+'</svg>'+(ad?t(ad)+'<small>'+f0(t('kes1'),n)+'</small>':f0(t('kes1'),n))+'</figure>'}
function kisi(){var n=+ks.value,o=oneri(n),q=innerWidth>=1000?1.42:Math.min(1,innerWidth/420),h='';$('#kn').textContent=f0(t('kisi'),n);ks.setAttribute('aria-valuetext',f0(t('kisi'),n)+', '+t('b'+o));$$('tr',fyb).forEach(function(r){r.className=+r.getAttribute('data-n')===o?'on':''});$$('[data-p]',fyb).forEach(function(e){var i=+e.getAttribute('data-p');e.textContent=i===4?t('kon'):para(FB[i])});
 if(o===1)h=daire(76*q,n);else if(o===2)h=daire(102*q,n);else if(o===3)h=daire(72*q,4,'kat1')+daire(116*q,n-4,'kat3');else{var u=Math.min(4,n-9),m=Math.min(10,Math.round((n-u)*.38));h=daire(54*q,u,'kat1')+daire(84*q,m,'kat2')+daire(122*q,n-u-m,'kat3')}$('#usttn').innerHTML=h}
ks.addEventListener('input',kisi);$('#bb').addEventListener('click',function(){$('#kurucu').scrollIntoView({behavior:AZ?'auto':'smooth'});sekme(1);degis('b',oneri(+ks.value))});
/* --- sipariş --- */
var tar=$('#tar'),SA=['10.00–13.00','13.00–16.00','16.00–19.00'],G=null,ss=1,GL=[];
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function hata(k,m){var e=$(k);e.textContent=m||'';e.hidden=!m}
function gunCiz(){var s=sure();GL=[];for(var i=0;i<5;i++)GL.push(gunEkle(s+i));if(G&&G<GL[0])G=null;if(!G)G=GL[0];$('#gn').innerHTML=GL.map(function(d,i){return '<label><input type="radio" name="gn" value="'+i+'"'+(+d===+G?' checked':'')+'><span>'+gunAd(d)+'</span></label>'}).join('');tar.min=iso(GL[0]);tar.max=iso(gunEkle(365));var ic=GL.some(function(d){return+d===+G});tar.value=ic?'':iso(G);$('#nd').textContent=t(S.b===4?'r3':S.b===3?'r2':'r1')+(S.u==='gul'?' '+t('rg'):'');saatCiz()}
function saatCiz(){var ge=G&&+G===+gunEkle(1)&&new Date().getHours()>=17;if(ge&&ss===0)ss=1;$('#sa').innerHTML=SA.map(function(x,i){return '<label><input type="radio" name="sa" value="'+i+'"'+(i===ss?' checked':'')+(ge&&!i?' disabled':'')+'><span>'+x+'</span></label>'}).join('')}
$('#gn').addEventListener('change',function(e){G=GL[+e.target.value];tar.value='';hata('#h1x');saatCiz()});$('#sa').addEventListener('change',function(e){ss=+e.target.value});
tar.addEventListener('change',function(){if(!tar.value)return;var p=tar.value.split('-'),d=new Date(+p[0],p[1]-1,+p[2]);if(d<GL[0]){hata('#h1x',f0(t('e4'),gunAd(GL[0])));tar.value='';return}hata('#h1x');G=d;$$('#gn input').forEach(function(i){i.checked=+GL[+i.value]===+d});saatCiz()});
$('#frm').addEventListener('change',function(e){if(e.target.name==='ts')$('#adk').hidden=e.target.value!=='1'});
$('#ver').addEventListener('click',function(){var m=$('#mini'),R=tam(),s;m.width=220;m.height=190;R=[92,R[1],1112,1296];s=Math.min(220/(R[2]-R[0]),190/(R[3]-R[1]));boya_(m.getContext('2d'),220,190,{x:(R[0]+R[2])/2,y:(R[1]+R[3])/2,s:s},performance.now(),1,[-205,8]);$('#oz').innerHTML='';ozetDil().forEach(function(x){var l=D.createElement('li'),s=D.createElement('span');s.textContent=x[0]+': ';l.appendChild(s);l.appendChild(D.createTextNode(x[1]));$('#oz').appendChild(l)});gunCiz();ac(sip)});
$('#frm').addEventListener('submit',function(e){e.preventDefault();var a=temiz($('#isim').value,50),ad=$('input[name=ts]:checked').value==='1',dr=temiz($('#adr').value,140),n=temiz($('#not').value,220);hata('#h1x',G?'':t('e1'));hata('#h2x',a?'':t('e2'));hata('#h3x',ad&&!dr?t('e3'):'');if(!G){$('#gn input').focus();return}if(ad&&!dr){$('#adr').focus();return}if(!a){$('#isim').focus();return}
 var p=fiyat();yolla('Merhaba '+BIZ.ad+', sitenizde kurduğum pastayı sipariş etmek istiyorum.\n'+ozetTr().map(function(x){return '• '+x[0]+': '+x[1]}).join('\n')+'\nFiyat: '+(p?tl(p)+' (sitedeki hesap)':'konuşarak')+'\nTeslim: '+gunTr(G)+', '+SA[ss]+', '+(ad?'adrese\nAdres: '+dr:'atölyeden alacağım')+'\nAd: '+a+(n?'\nNot: '+n:'')+'\nPastanın görünümü: '+bag()+not_())});
/* paylaş */
function tost(m){var e=$('#tost');e.textContent=m;e.classList.add('on');clearTimeout(e.z);e.z=setTimeout(function(){e.classList.remove('on')},2200)}
$('#pay').addEventListener('click',function(){var u=bag();if(navigator.share){navigator.share({title:t('payT'),url:u}).catch(function(){});return}if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(function(){tost(t('payK'))},function(){prompt(t('payT'),u)});else prompt(t('payT'),u)});
/* --- dil uygula --- */
function dilUygula(){D.documentElement.lang=DL;$$('[data-i]').forEach(function(e){e.textContent=t(e.getAttribute('data-i'))});$$('[data-ia]').forEach(function(e){e.getAttribute('data-ia').split(';').forEach(function(p){p=p.split(':');e.setAttribute(p[0],t(p[1]))})});
 var ad=ADV?BIZ.ad:t('ad');$$('[data-ad]').forEach(function(e){e.textContent=ad});D.title=ad+' | '+t('h1');$('#dil').value=DL;$('.demo-back').textContent=t('geri');$$('.alv').forEach(function(b){b.setAttribute('aria-label',t('ufle'))});arayuz();kisi();if(S.o)kurGuncelle(ilk?'ilk':'yazi');D.documentElement.classList.remove('ey-wait')}
function dilSec(l,kay){function son(){DL=l;if(kay)try{localStorage.setItem('ey-lang',l)}catch(e){}dilUygula()}if(l==='tr'||PD)son();else{window.eyPU=function(){PD=window.eyPD;son()};if(!window.eyPD&&!$('#eypd')){var s=D.createElement('script');s.id='eypd';s.src=window.eyPJ;s.onerror=function(){s.remove();$('#dil').value=DL};D.head.appendChild(s)}else if(window.eyPD)window.eyPU()}}
$('#dil').addEventListener('change',function(){dilSec(this.value,1)});
if(Q.has('c')&&!temiz(Q.get('c'),40))$$('[data-il]').forEach(function(e){e.remove()});
$('#yolt').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(BIZ.ad+' '+(Q.has('c')?temiz(Q.get('c'),40):BIZ.il));
var hd=DL;if(DL!=='tr'&&!PD){DL='tr';dilUygula();dilSec(hd)}else dilUygula();
/* açılış: önce sade pasta, sonra çikolata akar, vişneler iner, yazı yazılır */
(function(){var L=katmanlar(),A=['ayak','golge','kA','kB','kC','tabak','dl','dk'];Promise.all(A.filter(function(s){return L[s]}).map(function(s){return al(L[s][0])})).then(function(){if(Y.kA)return;A.forEach(function(s){if(L[s])Y[s]={i:L[s].join('|'),c:{g:L[s][1]?boya(L[s][0],L[s][1]):I[L[s][0]].g,k:K[L[s][0]],n:L[s][0]},e:0,t:0}});O=O1=S.b===1?.8:1;gor(1);sah.classList.add('hazir')}).catch(function(){}).then(function(){return kurGuncelle('ilk')}).then(function(){ilk=0})})();
