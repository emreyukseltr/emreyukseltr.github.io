/* Oto cam: taş çarpar, çatlak günler içinde yürür, reçine merkezden çatlağa dolar (WebGL2, tek geçiş).
 catlakKur({tuval,az,resim(genişlik,yükseklik)->{u,x,y} (adres, odak 0..1),bolge(px,py)->iç mi,olcek()->px/cm,hazir,olmadi,degis}) ->
 {vur(x,y),gun(g),doldur(bitti),sil(),hal(),boya()} ; x,y tuvale göre CSS pikseli */
function catlakKur(o){
var cv=o.tuval,gl=cv.getContext('webgl2',{antialias:false,alpha:false,preserveDrawingBuffer:!!window.EYTAM});if(!gl){o.olmadi&&o.olmadi();return null}
var W=0,H=0,D=1,ca=document.createElement('canvas'),cb=document.createElement('canvas'),A=ca.getContext('2d'),B=cb.getContext('2d'),SM=1400,h=null,gn=0,on=-20,dol=0,uv=0,tas=0,sar=0,raf=0,gor=1,mx=.3,my=.2,hm=.3,hy=.2,im=null,G=null,son=0,isle=null;
var V='#version 300 es\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}',F=`#version 300 es
precision highp float;out vec4 O;uniform sampler2D R,A,B;uniform vec2 C,I,F0;uniform vec4 M,Q;uniform vec3 Z;uniform float D,E;
float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 foto(vec2 q){float k=max(C.x/I.x,C.y/I.y);vec2 b=I*k;vec2 u=(q+(b-C)*F0)/b;return texture(R,clamp(u,.001,.999)).rgb;}
void main(){vec2 q=vec2(gl_FragCoord.x,C.y-gl_FragCoord.y);q+=Z.xy*D;vec2 t=q/C;
vec4 b=texture(B,t);vec2 n=(b.rg*2.-1.)*b.b;float d=length(q-M.xy)/D;
float bn=0.;for(int i=1;i<7;i++){vec4 k=texture(A,(q-vec2(.95,.62)*D*float(i))/C);float ks=k.r>.02?k.b/k.r*${SM}.:9999.;bn=max(bn,k.r*(1.-float(i)/8.5)*smoothstep(Q.x-7.,Q.x+7.,ks)*(.55+.45*sin(ks*.11+1.)*sin(ks*.037)));}
float fb=b.b>.01?smoothstep(Q.x+8.,Q.x-8.,d):0.;n*=mix(1.,.05,fb);
vec3 c=foto(q+n*15.*D);c=mix(c,foto(q+vec2(26.,-19.)*D)*.86+vec3(.10,.115,.125),bn*.62);
if(b.b>.01){float k=mix(1.,.05,fb);vec3 r=foto(q-n*90.*D);c=mix(c,c*.72+r*.18+vec3(.20,.22,.24)*max(0.,dot(n,Q.zw)+.25),k*.75*b.b);}
vec2 e=vec2(1.15,1.35)*D;vec4 a=texture(A,t),a2=texture(A,(q-e)/C),a3=texture(A,(q+e*.9)/C);
float s=a.r>.02?a.b/a.r*${SM}.:9999.,y=a.r>.02?a.g/a.r*2.-1.:0.;
float s2=a2.r>.02?a2.b/a2.r*${SM}.:9999.;
float v=mix(1.,.07,smoothstep(Q.x+7.,Q.x-7.,s)),v2=mix(1.,.05,smoothstep(Q.x+7.,Q.x-7.,s2));
float gl=.30+.70*pow(.5+.5*y*cos(2.*atan(Q.w,Q.z)),2.5);float s0=s<900.?s:0.;gl*=.35+1.25*hs(vec2(floor(s0/5.+y*2.),floor(y*9.)))*(.6+.4*sin(s0*.21));
float L=dot(c,vec3(.3,.6,.1));
c*=1.-.46*a2.r*v2*smoothstep(.1,.5,d/max(1.,E/D));c*=1.-.25*a3.r*v2;
c=mix(c,vec3(.80,.86,.90)*(.46+.72*L)+gl*vec3(.62,.65,.67),a.r*v*clamp(.5+.8*gl,0.,1.));
if(E>0.){vec2 w=q-M.xy;float th=atan(w.y,w.x),wr=1.+.09*sin(th*3.+M.x)+.05*sin(th*7.+M.y),br=length(w)/(E*.40*wr),dl=dot(normalize(w+.001),Q.zw),kk=mix(1.,.05,smoothstep(Q.x+8.,Q.x-8.,d));
float ic=smoothstep(1.03,.96,br);c=mix(c,foto(q-w*.55*(1.-br))*.94+.05,ic*.6*kk);
c+=kk*ic*(smoothstep(.55,1.,br)*pow(max(0.,dl),2.)*.80-smoothstep(.45,1.,br)*pow(max(0.,-dl),2.)*.20);
c-=kk*.11*exp(-pow((br-1.04)*9.,2.))*(1.-.7*max(0.,dl));
float pt=length(w)/(E*.105*(1.+.22*sin(th*3.+M.y)+.16*sin(th*8.+M.x)+.12*sin(th*13.))),nn=hs(floor(q/D/1.4));c=mix(c,vec3(.55+.5*nn),kk*smoothstep(1.05,.55,pt)*.92);c-=kk*.16*exp(-pow((pt-1.25)*3.2,2.));}
float on=exp(-pow((s-Q.x)/5.,2.))*a.r*step(.5,Q.x);c+=on*vec3(.30,.36,.40);
float vg=exp(-d*d/5200.);c+=Q.y*vec3(.26,.10,.95)*vg+Q.y*vec3(.35,.2,.9)*a.r*(.4+vg);
if(M.w>.001){float r=M.z*D,z=length((q-M.xy)*vec2(1.,1.15))-r;c=mix(c,vec3(.055,.05,.048),M.w*smoothstep(r*.35+2.,-r*.2,z));}
O=vec4(c+(hs(gl_FragCoord.xy)-.5)/255.,1);}`;
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x}
var P,U={};try{P=gl.createProgram();gl.attachShader(P,sh(gl.VERTEX_SHADER,V));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,F));gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(P))}catch(e){window.EYHATA=e.message;o.olmadi&&o.olmadi();return null}
gl.useProgram(P);['R','A','B','C','I','F0','M','Q','Z','D','E'].forEach(function(k){U[k]=gl.getUniformLocation(P,k)});gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(P,0,'p');gl.vertexAttribPointer(gl.getAttribLocation(P,'p'),2,gl.FLOAT,false,0,0);
var T=[0,1,2].map(function(i){var t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]].forEach(function(a){gl.texParameteri(gl.TEXTURE_2D,a[0],a[1])});gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([0,0,0,255]));return t});gl.uniform1i(U.R,0);gl.uniform1i(U.A,1);gl.uniform1i(U.B,2);
function yuk(i,k){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,T[i]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,k)}
function rs(s){return function(){s=s+0x6D2B79F5|0;var t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
/* çatlağın yolu: merkezden çıkan kollar; iki üçü uzun yürür */
function kur(x,y,tohum){var r=rs(tohum),e=o.olcek(),n=9+(r()*4|0),K=[],a0=r()*6.28,uz=[0,Math.round(n*.42),Math.round(n*.72)];
for(var i=0;i<n;i++){var a=a0+(i+(r()-.5)*.55)/n*6.283,ana=uz.indexOf(i),kisa=(i%3?.52+r()*.34:.85+r()*.4)*e,L=ana>=0?[46,30,17][ana]*(.85+r()*.3)*e:kisa,p=[[x,y,0,a]],s=0,X=x,Y=y,b=a,hed=a+(r()-.5)*.34,kv=0;
while(s<L){var ad=s<kisa*1.2?2.6:5;if(s<kisa*1.2)b=a+(r()-.5)*.36;else{kv=kv*.9+(r()-.5)*.02;b+=kv+(hed-b)*.045+(r()<.05?(r()-.5)*.3:0)}X+=Math.cos(b)*ad;Y+=Math.sin(b)*ad;s+=ad;if(o.bolge&&!o.bolge(X,Y)&&s>kisa)break;p.push([X,Y,s,b])}
K.push({p:p,L0:kisa,L:s,ana:ana,g:.6+r()*.5});if(r()<.75&&ana<0){var q=p[Math.min(p.length-1,3+(r()*4|0))],a2=q[3]+(r()<.5?-1:1)*(.35+r()*.5),m=[[q[0],q[1],q[2],a2]],X2=q[0],Y2=q[1];for(var j=1;j<5+r()*5;j++){a2+=(r()-.5)*.16;X2+=Math.cos(a2)*2.4;Y2+=Math.sin(a2)*2.4;m.push([X2,Y2,q[2]+j*2.4,a2])}K.push({p:m,L0:99,L:99,ana:-2,g:1})}}
/* halkalar ve pul pul kırıklar */
var Y0=[],ha=[];for(i=0;i<n;i++){var c=K.filter(function(k){return k.ana>-2}),k1=c[i].p,k2=c[(i+1)%n].p;[2,4].forEach(function(m,j){if(k1[m]&&k2[m]&&r()<(j?.55:.95))ha.push([k1[m],k2[m]])});var u=Math.min(k1.length,k2.length)-1,m=Math.min(u,2+(r()*4|0)),z=r()*6.28;Y0.push([[x,y],k1[m],k2[m],Math.cos(z),Math.sin(z),.55+r()*.45])}
return{x:x,y:y,K:K,ha:ha,Y:Y0,e:e,t:tohum}}
function boy(k,g){if(k.ana<0)return k.L;var u=Math.min(1,Math.max(0,g/30)),b=Math.floor(u*14)/14,f=u*14-Math.floor(u*14);u=b+Math.min(1,f*2.2)/14;return Math.min(k.L,k.L0+(k.L-k.L0)*Math.pow(u,1.15)*k.g/.85)}
function ciz(){A.setTransform(1,0,0,1,0,0);A.globalCompositeOperation='source-over';A.fillStyle='#000';A.fillRect(0,0,ca.width,ca.height);B.setTransform(1,0,0,1,0,0);B.fillStyle='#000';B.fillRect(0,0,cb.width,cb.height);if(h){A.setTransform(D,0,0,D,0,0);A.globalCompositeOperation='lighten';A.lineCap='round';
var cz=function(a,b,w,i){var t=b[3],q=Math.round(255*i);A.strokeStyle='rgb('+q+','+Math.round(q*(.5+.5*Math.cos(2*t)))+','+Math.round(q*Math.min(1,b[2]/SM))+')';A.lineWidth=w;A.beginPath();A.moveTo(a[0],a[1]);A.lineTo(b[0],b[1]);A.stroke()};
h.K.forEach(function(k){var L=boy(k,gn);for(var i=1;i<k.p.length;i++){var s=k.p[i][2]-(k.ana==-2?k.p[0][2]:0);if(s>L)break;var u=Math.min(1,s/(h.e*2)),uc=k.ana==-2?1:Math.min(1,(L-s)/14+.35);cz(k.p[i-1],k.p[i],(k.ana<0?2.7*Math.max(.18,1-s/(k.ana==-2?14:k.L)):1.5-.62*u)*(k.ana<0?1:uc),(.92-.05*u)*(.5+.5*uc))}});
h.ha.forEach(function(a){var x=(a[0][0]+a[1][0])/2,y=(a[0][1]+a[1][1])/2,s=(a[0][2]+a[1][2])/2,t=Math.atan2(a[1][1]-a[0][1],a[1][0]-a[0][0]),x2=x+(x-h.x)*.22,y2=y+(y-h.y)*.22;cz(a[0],[x2,y2,s,t],1.3,.85);cz([x2,y2,s,t],[a[1][0],a[1][1],s,t],1.3,.85)});
B.setTransform(D,0,0,D,0,0);h.Y.forEach(function(p){B.fillStyle='rgb('+Math.round(127+127*p[3]*.8)+','+Math.round(127+127*p[4]*.8)+','+Math.round(255*p[5])+')';B.beginPath();B.moveTo(p[0][0],p[0][1]);B.lineTo(p[1][0],p[1][1]);B.lineTo(p[2][0],p[2][1]);B.fill()});
}
yuk(1,ca);yuk(2,cb)}
function boyut(){var r=cv.getBoundingClientRect(),w=r.width,q=r.height;if(!w||!q)return;var d=Math.min(devicePixelRatio||1,2);d=Math.min(d,Math.sqrt(2.6e6/(w*q)));var a=Math.round(w*d),b=Math.round(q*d);if(a==cv.width&&b==cv.height&&W)return;var ow=W,oh=H;W=w;H=q;D=d;cv.width=ca.width=cb.width=a;cv.height=ca.height=cb.height=b;var y=o.resim(w,q);G=y;if(!im||im.u!=y.u){var m=new Image;m.u=y.u;m.onload=function(){if(G.u!=m.u)return;var ilk=!im;im=m;gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);yuk(0,m);uyan();if(ilk)o.hazir&&o.hazir()};m.onerror=function(){o.olmadi&&o.olmadi()};m.src=y.u}
if(h&&ow){var z=h.t;h=kur(h.x/ow*w,h.y/oh*q,z)}ciz();uyan()}
function kare(z){raf=0;if(!gor||!im||!W)return;var dt=Math.min(.05,(z-son)/1000||.016);son=z;if(isle)isle(dt);hm+=(mx-hm)*Math.min(1,dt*6);hy+=(my-hy)*Math.min(1,dt*6);sar*=Math.exp(-dt*9);
gl.viewport(0,0,cv.width,cv.height);gl.uniform2f(U.C,cv.width,cv.height);gl.uniform2f(U.I,im.naturalWidth,im.naturalHeight);gl.uniform2f(U.F0,G.x,G.y);gl.uniform1f(U.D,D);gl.uniform1f(U.E,h?h.e*D:0);gl.uniform4f(U.M,h?h.x*D:tasX*D||0,h?h.y*D:tasY*D||0,tas*26+3,tas>0?Math.min(1,(1-tas)*1.6):0);var a=(hm-.5)*2.6-.9+hy;gl.uniform4f(U.Q,on,uv,Math.cos(a),Math.sin(a));gl.uniform3f(U.Z,Math.sin(z*.09)*sar*7,Math.cos(z*.077)*sar*7,0);gl.drawArrays(gl.TRIANGLES,0,3);
if(isle||sar>.01||Math.abs(mx-hm)>.002||Math.abs(my-hy)>.002)uyan()}
var tasX=0,tasY=0;function uyan(){if(!raf&&gor)raf=requestAnimationFrame(kare)}
var X={vur:function(x,y,t){on=-20;uv=0;dol=0;gn=0;h=null;ciz();tasX=x;tasY=y;var s=t||(Math.random()*1e9|0),c=function(){tas=0;h=kur(x,y,s);sar=1;isle=null;ciz();o.degis&&o.degis(X.hal());uyan()};if(o.az||window.EYTAM==1){c();sar=0;return X}tas=1;isle=function(dt){tas-=dt/.2;if(tas<=0)c()};son=performance.now();uyan();return X},
gun:function(g){if(!h||dol)return X;gn=g;ciz();uyan();o.degis&&o.degis(X.hal());return X},
doldur:function(b){if(!h||dol)return X;dol=1;var m=0;h.K.forEach(function(k){m=Math.max(m,Math.min(k.L,boy(k,gn)))});m=Math.max(m,h.e*1.6)+16;var bt=function(){on=m+20;uv=0;dol=2;isle=null;o.degis&&o.degis(X.hal());b&&b();uyan()};if(o.az){bt();return X}var t=0;isle=function(dt){t+=dt;on=-10+(m+30)*Math.min(1,t/2.3)*(2-Math.min(1,t/2.3));uv=t>2.2?Math.sin(Math.min(1,(t-2.2)/1.3)*3.1416):0;if(t>3.5)bt()};o.degis&&o.degis(X.hal());son=performance.now();uyan();return X},
sil:function(){h=null;on=-20;dol=0;gn=0;ciz();uyan();return X},isik:function(x,y){mx=x;my=y;uyan()},boya:uyan,
hal:function(){var a=0,b=0;if(h)h.K.forEach(function(k){if(k.ana>-2){var l=boy(k,gn)/h.e;if(l>a){b=a;a=l}else if(l>b)b=l}});return{var:!!h,cm:h?Math.max(1.2,a+b*.8):0,gun:gn,dolu:dol,x:h&&h.x,y:h&&h.y}}};
if('IntersectionObserver' in window)new IntersectionObserver(function(e){gor=e[e.length-1].isIntersecting;son=performance.now();uyan()}).observe(cv);if(window.ResizeObserver)new ResizeObserver(boyut).observe(cv);else addEventListener('resize',boyut);cv.addEventListener('webglcontextlost',function(e){e.preventDefault();gor=0;o.olmadi&&o.olmadi()});boyut();return X}
