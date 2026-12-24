/* yika: halı yıkama. Halı fotoğraf gibi çizilmiş bir görüntü; kir, köpük, ıslaklık ve tüy yönü bir ızgarada hesaplanır, çekçek köpüğü önüne katıp götürür */
var YV='attribute vec2 p;varying vec2 q;void main(){q=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}',
YF='precision highp float;varying vec2 q;uniform sampler2D hal,mas,kir,kop,dur,yon,alet;uniform vec4 kes,cek;uniform float G,AR,L,kuruk,kal;\n'+
'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}\n'+
'float gr(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n'+
'vec4 al(vec2 w,vec2 o){vec2 r=w-cek.xy-o;float c=cos(cek.z),s=sin(cek.z);r=vec2(c*r.x+s*r.y,-s*r.x+c*r.y)/1.2;vec2 u=vec2(r.x-.13,r.y)/.56+.5;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)return vec4(0.);return texture2D(alet,u);}\n'+
'void main(){vec2 u=kes.xy+q*kes.zw,w=u*vec2(G,G*AR);u.y=u.y<0.?-u.y:u.y>1.?2.-u.y:u.y;vec2 b=vec2(gr(w*26.)-.5,gr(w*26.+7.)-.5)*.030+vec2(gr(w*70.)-.5,gr(w*70.+3.)-.5)*.012;vec4 S=texture2D(dur,(w+b)/vec2(G,G*AR));float m=texture2D(mas,u).r;vec3 A=texture2D(hal,u).rgb;float T=S.r*2.;T*=.52+.95*gr(w*11.)*.62+.62*gr(w*27.+5.)*.62;float D=S.g*m,W=S.b;vec2 N=texture2D(yon,(w+b*.4)/vec2(G,G*AR)).rg*2.-1.;\n'+
/* halı */
'float l=dot(A,vec3(.3,.59,.11));vec3 te=mix(vec3(l),A,1.32)*1.10;te*=1.+dot(N,vec2(.55,.83))*.13*m;vec3 is=mix(vec3(l),A,1.5)*.80+pow(l,3.)*.30;vec3 c=mix(te,is,W*.75*m);\n'+
'float k=texture2D(kir,u).r;vec3 ki=mix(vec3(l),A,.34);ki=mix(ki,vec3(.47,.43,.37),.36)*.92;ki=mix(ki,vec3(.20,.145,.095)*(.55+l),smoothstep(.45,.95,k)*.86);ki*=1.08-.45*smoothstep(.2,.62,k)*.6;c=mix(c,ki,smoothstep(.02,.75,D));\n'+
/* zemin */
'float yz=(1.-m);float su=yz*smoothstep(.12,.85,W*.75+gr(w*6.)*.5-.22+(gr(w*19.)-.5)*.3);vec3 zi=A*mix(1.02,.62,su)+su*.10*smoothstep(.3,.75,gr(w*3.+2.))*vec3(.8,.9,1.);zi*=1.+(h(floor(w*330.))-.5)*.10+(gr(w*150.)-.5)*.08;c=mix(c,zi,yz);\n'+
/* köpük gölgesi ve gövdesi */
'vec2 e=vec2(.028,0.)/vec2(G,G*AR).xx,px=1./vec2(G,G*AR);float Tg=texture2D(dur,(w+b+vec2(-.045,-.05))*px).r*2.;c*=1.-.42*smoothstep(.12,1.,Tg);\n'+
'vec3 k1=texture2D(kop,w*2.1).rgb,k2=texture2D(kop,w*5.3+.37).rgb;float hg=mix(k1.b,k2.b,.45);float ke=T-(1.-hg)*.50-.05;float a=smoothstep(.0,.10,ke);\n'+
'float gx=texture2D(dur,(w+b+vec2(.03,0.))*px).r-texture2D(dur,(w+b-vec2(.03,0.))*px).r,gy=texture2D(dur,(w+b+vec2(0.,.03))*px).r-texture2D(dur,(w+b-vec2(0.,.03))*px).r;vec2 kb=((k1.rg-.5)*1.1+(k2.rg-.5)*.9);vec3 n=normalize(vec3(-kb*1.5-vec2(gx,gy)*2.6,1.));float is2=max(0.,dot(n,normalize(vec3(-.55,-.62,.72))));\n'+
'vec3 kr=mix(vec3(.965,.975,.985),vec3(.69,.635,.565),S.a*.74);vec3 kp=kr*(.46+.66*is2)+pow(is2,22.)*.16;kp*=.72+.28*smoothstep(0.,.45,ke);kp*=.90+.20*hg;c=mix(c,kr*.86,smoothstep(.04,.34,T)*.42);c=mix(c,kp,a*.985);\n'+
/* çekçek */
'if(cek.w>.001){float g=0.;vec2 y=vec2(.030,.036)*(1.+kal*2.);for(int i=0;i<5;i++){vec2 o=y+vec2(h(vec2(float(i),1.))-.5,h(vec2(float(i),4.))-.5)*.026*(1.+kal*2.);g+=al(w,o).a;}c*=1.-.5*g*.2*cek.w;vec4 q2=al(w,vec2(0.,-.02*kal));c=mix(c,c*(1.-q2.a)+q2.rgb*1.06,cek.w);}\n'+
'c*=mix(1.,1.05,L);gl_FragColor=vec4(c,1.);}';
function yikaKur(o){var c=o.tuval,g=c.getContext('webgl',{alpha:false,antialias:false,powerPreference:'high-performance'}),Y=o.kucuk?{G:2.72,AR:1.19,x:.36,y:.1185,X:2,Y:3,ek:'-t',sx:5}:{G:5.6,AR:.53,x:2.42,y:.484,X:3,Y:2,ek:'-g',sx:4},H=Y.G*Y.AR,c0=.02,NX=Math.round(Y.G/c0),NY=Math.round(H/c0),M=NX*NY,
 F=new Float32Array(M),D=new Float32Array(M),W=new Float32Array(M),K=new Float32Array(M),NA=new Uint8Array(M*4),B=new Uint8Array(M*4),R={},n=0,Q,L={},kos=0,gor=1,son=0,E,P={x:0,y:0,a:Math.PI,g:1,k:1},tut=null,hed=null,oto=null,bit=0,isk=0,qx=1,gec=0,t0=0,toplam=0,A=null,se=0,hiz=0,YL=.30;
 if(!g)return null;
 function der(t,s){var q=g.createShader(t);g.shaderSource(q,s);g.compileShader(q);if(!g.getShaderParameter(q,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(q));g.attachShader(Q,q)}
 Q=g.createProgram();der(g.VERTEX_SHADER,YV);der(g.FRAGMENT_SHADER,YF);g.linkProgram(Q);if(!g.getProgramParameter(Q,g.LINK_STATUS))throw Error(g.getProgramInfoLog(Q));g.useProgram(Q);
 function u(a){return a in L?L[a]:(L[a]=g.getUniformLocation(Q,a))}
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);var pl=g.getAttribLocation(Q,'p');g.enableVertexAttribArray(pl);g.vertexAttribPointer(pl,2,g.FLOAT,false,0,0);
 var TA=['hal','mas','kir','kop','alet','dur','yon'],TT=[];TA.forEach(function(a,j){TT[j]=g.createTexture();g.uniform1i(u(a),j)});
 function tek(j,tkr){[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T].forEach(function(w){g.texParameteri(g.TEXTURE_2D,w,tkr?g.REPEAT:g.CLAMP_TO_EDGE)});g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,tkr?g.LINEAR_MIPMAP_LINEAR:g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR)}
 [Y.ek.length?'hal'+Y.ek:'','mas'+Y.ek,'kir'+Y.ek,'kopuk','cek'].forEach(function(a,j){var m=new Image();m.decoding='async';m.onload=function(){g.activeTexture(g.TEXTURE0+j);g.bindTexture(g.TEXTURE_2D,TT[j]);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,j==4);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,m);if(j==3)g.generateMipmap(g.TEXTURE_2D);tek(j,j==3);if(++n==5){boy();iste();requestAnimationFrame(function(){requestAnimationFrame(function(){c.classList.add('a')})})}};m.src=o.kok+a+'.webp'});
 g.uniform1f(u('G'),Y.G);g.uniform1f(u('AR'),Y.AR);
 function boy(tam){var w=c.clientWidth,h=c.clientHeight,d=Math.min(window.devicePixelRatio||1,2),b=innerWidth<761?620000:1500000,s=tam===9?1:Math.min(d,Math.sqrt(b*qx/(w*h)));c.width=Math.max(2,Math.round(w*s));c.height=Math.max(2,Math.round(h*s));g.viewport(0,0,c.width,c.height);var r=w/h,e=1/Y.AR,kw=r>e?1:r/e,kh=r>e?e/r:1;if(!o.kucuk&&r<e){kh=Math.min(1.3,e/r);kw=kh*r/e}/* yatayda halı hep tam görünür, fazla yükseklik zeminle dolar */E=[(1-kw)*(o.kucuk?.5:.9),(1-kh)*.5,kw,kh];g.uniform4f(u('kes'),E[0],E[1],E[2],E[3]);iste()}
 /* deterministik gürültü */
 function hs(i,j){var x=Math.sin(i*127.1+j*311.7)*43758.5453;return x-Math.floor(x)}function gr(x,y){var i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return(hs(i,j)*(1-a)+hs(i+1,j)*a)*(1-b)+(hs(i,j+1)*(1-a)+hs(i+1,j+1)*a)*b}
 function hali(x,y){return x>Y.x-.07&&x<Y.x+Y.X+.07&&y>Y.y-.07&&y<Y.y+Y.Y+.07}
 function kirlet(){var i,j,x,y,k;for(j=0;j<NY;j++)for(i=0;i<NX;i++){k=j*NX+i;x=(i+.5)*c0;y=(j+.5)*c0;var ic=Math.min(x-Y.x,Y.x+Y.X-x,y-Y.y,Y.y+Y.Y-y);D[k]=ic>-.12?1:0;var f=gr(x*3.1,y*3.1)*.6+gr(x*7.7+3,y*7.7)*.3+gr(x*17,y*17+5)*.14;f=Math.max(0,f-.475)*3.2;F[k]=ic>-.02?Math.min(.95,f)*Math.min(1,(ic+.02)/.06):0;K[k]=.12+.25*gr(x*5,y*5+9);W[k]=ic>-.05?.25:.1*gr(x*2,y*2);NA[4*k]=NA[4*k+1]=128;NA[4*k+3]=255}toplam=0;for(k=0;k<M;k++)toplam+=D[k];bit=0;isk=0}
 function ek(x,y,m,d){var i=Math.floor(x/c0),j=Math.floor(y/c0);if(i<0||j<0||i>=NX||j>=NY)return;var k=j*NX+i,t=F[k]+m;if(t>1e-4)K[k]=(K[k]*F[k]+d*m)/t;F[k]=t;if(W[k]<.5)W[k]=.5}
 /* çekçeği bir noktadan ötekine sürükle: köpük öne yığılır, kir gider */
 function surt(x0,y0,x1,y1){var dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy);if(L<1e-5)return;var a=Math.atan2(dy,dx),s=Math.ceil(L/(c0*.6)),ds;for(var z=1;z<=s;z++){var t=z/s,x=x0+dx*t,y=y0+dy*t;ds=Math.atan2(Math.sin(a-P.a),Math.cos(a-P.a));P.a+=ds*Math.min(1,.10+.10*Math.abs(ds));var ca=Math.cos(P.a),sa=Math.sin(P.a),NXb=Math.round(ca*100+128),NYb=Math.round(sa*100+128);
   for(var v=-YL;v<=YL;v+=c0*.7)for(var b=-1.6;b<=.9;b+=.7){var X=x-sa*v+ca*b*c0,Yy=y+ca*v+sa*b*c0,i=Math.floor(X/c0),j=Math.floor(Yy/c0);if(i<0||j<0||i>=NX||j>=NY)continue;var k=j*NX+i,f=F[k],d=D[k];if(f>.012||d>.02){var ka=.02+.05*hs(i,j)*(f>.8?1:0),m=f*(1-ka),kk=Math.min(1,K[k]+d*.42);F[k]=f*ka;D[k]=d*.10;if(m+d>.01){var il=c0*(2.4+1.8*hs(z,v*50|0)+Math.min(3,f*1.4)),yn=(Math.abs(v)/YL>.8?Math.sign(v)*c0*1.2:0);ek(X+ca*il-sa*yn,Yy+sa*il+ca*yn,m+d*.05,kk)}}W[k]=1;NA[4*k]=NXb;NA[4*k+1]=NYb}}P.x=x1;P.y=y1}
 function yay(dt){/* yığılan köpük yanlara akar, yerdeki köpük gidere süzülür */
  var i,j,k,f,q,s=0;for(j=1;j<NY-1;j++)for(i=1;i<NX-1;i++){k=j*NX+i;f=F[k];s+=D[k];if(f>1.25){q=(f-1.25)*.07;F[k]-=q*4;var kq=K[k];[k-1,k+1,k-NX,k+NX].forEach(function(z){var t=F[z]+q;K[z]=(K[z]*F[z]+kq*q)/t;F[z]=t})}
   if(f>.002){var hl=hali((i+.5)*c0,(j+.5)*c0);if(!hl)F[k]*=1-dt*(bit?1.6:.42);else if(K[k]>.4&&!bit)F[k]*=1-dt*.07*Math.min(1,f);else if(bit)F[k]*=1-dt*2.6}if(W[k]>0)W[k]-=dt*(bit?.22:.012)*W[k];if(bit&&D[k])D[k]=D[k]<.01?0:D[k]*(1-dt*2.8)}return s}
 function yukle(){for(var k=0;k<M;k++){var a=4*k;B[a]=Math.min(255,F[k]*127.5);B[a+1]=D[k]*255;B[a+2]=W[k]*255;B[a+3]=K[k]*255}g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);[[5,B],[6,NA]].forEach(function(q){g.activeTexture(g.TEXTURE0+q[0]);g.bindTexture(g.TEXTURE_2D,TT[q[0]]);if(R['v'+q[0]])g.texSubImage2D(g.TEXTURE_2D,0,0,0,NX,NY,g.RGBA,g.UNSIGNED_BYTE,q[1]);else{R['v'+q[0]]=1;g.texImage2D(g.TEXTURE_2D,0,g.RGBA,NX,NY,0,g.RGBA,g.UNSIGNED_BYTE,q[1]);tek(q[0])}})}
 function serit(m){/* m. şeridin ortası */return Y.y+Y.Y*(m+.5)/Y.sx}
 function yol(x0,m0){/* kendi yıkarken izlenen yol: şeritler, hep soldan sağa */var a=[],m;for(m=m0;m<Y.sx;m++){a.push([m==m0&&x0!=null?x0:Y.x-.10,serit(m),0],[Y.x+Y.X+(o.kucuk?.12:.10),serit(m),1])}return a}
 function bas(){kirlet();var m,x;for(m=0;m<Y.sx;m++){if(o.kucuk&&m>1)break;x=o.kucuk?(m?Y.x+Y.X*.52:Y.x+Y.X+.1):Y.x+Y.X*[.30,.40,.35,.24][m];if(!o.kucuk&&m==1)continue;P.a=0;P.x=Y.x-.1;P.y=serit(m);surt(P.x,P.y,x,serit(m))}if(!o.kucuk){P.a=0;P.x=Y.x-.1;P.y=serit(1);surt(P.x,P.y,Y.x+Y.X*.42,serit(1))}for(m=0;m<9;m++)yay(0);P.g=1;P.k=0;tut=hed=oto=null}
 function ciz(z){kos=0;if(n<5||!gor&&!o.sabit)return;var dt=Math.min(.05,(z-son)/1000||.016),kir;son=z;t0+=dt;var ex=P.x,ey=P.y,kalk=1;
  if(oto){kalk=0;var h=oto[0];if(!h){oto=null;hed=null}else{var dx=h[0]-P.x,dy=h[1]-P.y,q=Math.hypot(dx,dy),v=(o.sabit?99:h[2]?(o.kucuk?1.9:2.5):4.6)*dt;if(q<=v){if(h[2])surt(P.x,P.y,h[0],h[1]);else{P.x=h[0];P.y=h[1];P.a=0}oto.shift()}else if(h[2])surt(P.x,P.y,P.x+dx/q*v,P.y+dy/q*v);else{P.x+=dx/q*v;P.y+=dy/q*v;P.a+=Math.atan2(Math.sin(-P.a),Math.cos(-P.a))*Math.min(1,dt*12);kalk=1}}}
  else if(tut&&hed){kalk=0;var a=Math.min(1,dt*22),nx=P.x+(hed[0]-P.x)*a,ny=P.y+(hed[1]-P.y)*a,uz=Math.hypot(nx-P.x,ny-P.y);if(uz>.0008)surt(P.x,P.y,nx,ny)}
  P.k+=((kalk&&!o.sabit&&t0>.1&&(tut||oto)?1:0)-P.k)*Math.min(1,dt*10);hiz+=((Math.hypot(P.x-ex,P.y-ey)/Math.max(dt,.008))-hiz)*Math.min(1,dt*9);
  kir=yay(dt);var te=1-kir/toplam;if(te>.90&&!bit){bit=1;oto=null}if(bit){isk=Math.min(1,isk+dt*.6);P.g=Math.max(0,P.g-dt*1.6)}
  yukle();g.uniform4f(u('cek'),P.x,P.y,P.a,P.g);g.uniform1f(u('kal'),P.k);g.uniform1f(u('L'),isk);g.drawArrays(g.TRIANGLES,0,3);
  if(A&&se){var s=A.currentTime;A.v.gain.setTargetAtTime(Math.min(.5,hiz*.16)*(kalk?0:1),s,.04);A.f.frequency.setTargetAtTime(500+hiz*900,s,.05)}
  o.durum(Math.min(1,te/.90),!!oto,bit);
  gec=gec*.93+dt*.07;if(!o.sabit&&gec>.032&&qx>.42&&t0>1.5){qx*=.8;gec=.016;boy()}
  if(tut||oto||bit&&(isk<1||P.g>0)||hiz>.02||t0<.6)iste();else if(bit||t0<9)iste()}
 function iste(){if(!kos){kos=1;requestAnimationFrame(ciz)}}
 function yer(e){var r=c.getBoundingClientRect();return[(E[0]+(e.clientX-r.left)/r.width*E[2])*Y.G,(E[1]+(e.clientY-r.top)/r.height*E[3])*H]}
 var bk=null;function tutun(p,id){oto=null;t0=1;if(Math.hypot(p[0]-P.x,p[1]-P.y)>.34){P.x=p[0];P.y=p[1];P.k=1}tut=[p[0]-P.x,p[1]-P.y];hed=[P.x,P.y];try{c.setPointerCapture(id)}catch(_){}iste()}
 c.addEventListener('pointerdown',function(e){if(e.button||bit)return;if(e.pointerType=='touch')bk=[e.clientX,e.clientY,yer(e)];else tutun(yer(e),e.pointerId)});
 c.addEventListener('pointermove',function(e){if(bk){/* parmak: önce yana gitsin, dikey hareket sayfayı kaydırır */if(Math.abs(e.clientX-bk[0])<5||Math.abs(e.clientX-bk[0])<Math.abs(e.clientY-bk[1]))return;tutun(bk[2],e.pointerId);bk=null}if(!tut)return;var p=yer(e);hed=[Math.max(.02,Math.min(Y.G-.02,p[0]-tut[0]*.6)),Math.max(.02,Math.min(H-.02,p[1]-tut[1]*.6))];iste()});
 function birak(){bk=null;tut=null;hed=null;iste()}c.addEventListener('pointerup',birak);c.addEventListener('pointercancel',birak);
 c.addEventListener('keydown',function(e){var d={ArrowRight:[.22,0],ArrowLeft:[-.22,0],ArrowUp:[0,-.22],ArrowDown:[0,.22]}[e.key];if(!d||bit)return;e.preventDefault();oto=null;t0=1;surt(P.x,P.y,Math.max(Y.x-.1,Math.min(Y.x+Y.X+.1,P.x+d[0])),Math.max(Y.y,Math.min(Y.y+Y.Y,P.y+d[1])));hiz=.5;iste()});
 if('IntersectionObserver'in window)new IntersectionObserver(function(l){gor=l[0].isIntersecting;if(A)A[gor&&se?'resume':'suspend']();if(gor){son=performance.now();iste()}}).observe(c);
 document.addEventListener('visibilitychange',function(){if(A&&document.hidden)A.suspend();else if(A&&se&&gor)A.resume()});
 bas();R.boy=boy;R.bas=function(){t0=.2;P.g=1;bas();iste()};R.oto=function(b){t0=1;oto=b?(o.sabit?null:yol(P.x>Y.x&&P.y<serit(1)+.2&&o.kucuk?P.x:null,o.kucuk?(D[Math.floor(serit(1)/c0)*NX+Math.floor((Y.x+Y.X*.9)/c0)]>.5?1:0):0)):null;if(b&&o.sabit){yol(null,0).forEach(function(h){if(h[2])surt(Y.x-.1,h[1],h[0],h[1]);else P.a=0});}iste()};
 R.bak=function(){return{x:+P.x.toFixed(2),y:+P.y.toFixed(2),a:+P.a.toFixed(2),te:+(1-D.reduce(function(a,b){return a+b},0)/toplam).toFixed(3),bit:bit,px:c.width+'x'+c.height,n:n,kop:+(F.reduce(function(a,b){return a+b},0)).toFixed(0),qx:qx}};
 R.yer=function(x,y){/* metre -> ekran */var r=c.getBoundingClientRect();return[r.left+((x/Y.G)-E[0])/E[2]*r.width,r.top+((y/H)-E[1])/E[3]*r.height]};R.Y=Y;
 R.ses=function(b){se=b;if(b&&!A)try{A=new(window.AudioContext||window.webkitAudioContext)();var m=A.createBuffer(1,A.sampleRate*2,A.sampleRate),d=m.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*(.7+.3*Math.sin(i*.013)*Math.sin(i*.0021));var s=A.createBufferSource();s.buffer=m;s.loop=true;A.f=A.createBiquadFilter();A.f.type='bandpass';A.f.Q.value=.8;A.v=A.createGain();A.v.gain.value=0;s.connect(A.f);A.f.connect(A.v);A.v.connect(A.destination);s.start()}catch(_){}if(A)A[b?'resume':'suspend']();iste()};
 return R}
