/* Sıcak hava balonu (WebGL2): alev basılı tutulunca zarf ısınır, balon gecikmeyle yükselir; yükseldikçe vadi derinlik haritasıyla ayrışır, gün doğar.
 balonKur({tuval,doku:{vadi,derin,balon},en,boy,ufuk,duzen(W,H)->{bx,by,bh,ux,uy,z0,z1,ax,gx},diger:[[x,yük,boy,renk,evre]…],olc(h,q,g,v),hazir,olmadi}) -> {bas(1|0),git(h),hal()}
 duzen: bx,by sepetin altı; bh balon resmi boyu; ux,uy ufuk noktası; z0,z1 yerin ölçeği (yerde/tepede); ax vadinin ortalanan yeri 0..1; gx güneşin yeri */
function balonKur(o){
var cv=o.tuval,gl=cv.getContext('webgl2',{alpha:false,antialias:false,preserveDrawingBuffer:!!window.EYTAM});if(!gl){o.olmadi&&o.olmadi();return null}
var ORT=`#version 300 es
precision highp float;uniform vec2 C,U,A,E;uniform float Z,H,G,Q,T,GX;uniform sampler2D D;out vec4 O;in vec2 p;
float hs(vec2 q){q=fract(q*vec2(123.34,456.21));q+=dot(q,q+45.32);return fract(q.x*q.y);}
float gu(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 q){return gu(q)*.55+gu(q*2.1+7.)*.28+gu(q*4.3+3.)*.17;}
float de(vec2 u){return max(0.,texture(D,u).r-.07)*1.075;}
vec2 yer(vec2 s,out float d){vec2 u0=(s-U)/(E*Z)+A;float k=.25*(1.-H),e=1.,x=sin(T*.07)*.005;d=0.;
for(int i=1;i<=18;i++){float n=1.-float(i)/18.;d=de(u0+vec2(x*n,k*n));if(d>=n){float a=n,b=n+1./18.;for(int j=0;j<4;j++){float m=(a+b)*.5;if(de(u0+vec2(x*m,k*m))>=m)a=m;else b=m;}e=a;break;}e=n;}
vec2 u=u0+vec2(x*e,k*e);d=de(u);return u;}
vec3 puslu(){return mix(vec3(.40,.31,.47),vec3(1.,.83,.69),G);}
vec3 gok(vec2 s){float e=(U.y-s.y)/C.y;float k=clamp(e/.62,0.,1.);
vec3 a=mix(vec3(.90,.52,.40),vec3(1.,.80,.58),G),b=mix(vec3(.44,.32,.50),vec3(.80,.66,.62),G),c=mix(vec3(.20,.20,.42),vec3(.36,.50,.70),G),d=mix(vec3(.075,.085,.23),vec3(.13,.29,.54),G);
vec3 r=k<.16?mix(a,b,smoothstep(0.,.16,k)):k<.48?mix(b,c,smoothstep(.16,.48,k)):mix(c,d,smoothstep(.48,1.,k));
float bl=fb(vec2(s.x/C.y*2.2+T*.004,e*13.+2.));bl=smoothstep(.52,.86,bl)*smoothstep(.02,.2,e)*(1.-smoothstep(.3,.62,e));r=mix(r,mix(vec3(.86,.46,.46),vec3(1.,.86,.70),G),bl*.38);
vec2 g=vec2(GX,U.y+C.y*mix(.05,-.055,G))-s;float m=length(g)/C.y;r+=vec3(1.,.62,.30)*(exp(-m*5.5)*.40*G+exp(-m*18.)*.42*G);r=mix(r,vec3(1.,.97,.86),smoothstep(.034,.031,m)*smoothstep(.2,.5,G));return r;}`;
var YF=ORT+`uniform sampler2D R;uniform vec2 B;uniform float I;
void main(){vec2 s=p*C;float d;vec2 u=yer(s,d);vec4 k=texture(D,u);float al=u.y<0.?0.:k.g;vec3 c=gok(s);
if(al>.003){vec3 f=texture(R,u).rgb;float l=dot(f,vec3(.3,.58,.12));
vec3 gun=f*f*vec3(1.13,.90,.80);gun=mix(vec3(dot(gun,vec3(.33))),gun,1.18);
vec3 gec=mix(f,vec3(l),.5);gec=gec*gec*vec3(.115,.115,.235)*1.25;
float is=smoothstep(.15,1.,G);vec3 y=mix(gec,gun,is);
float me=length((s-B)/vec2(I*.62,I*.34));y+=f*f*vec3(1.,.44,.13)*Q*exp(-me*me*1.4)*(1.-H*.9)*.85;
y=sqrt(max(y,0.));vec3 pu=puslu();
float uz=smoothstep(.17,.0,d);y=mix(y,mix(pu,c,.35),uz*mix(.62,.45,G));
float n=fb(vec2(u.x*7.-T*.012,u.y*16.+T*.006)+d*3.);float ms=smoothstep(.03,.16,d)*smoothstep(.62,.30,d)*smoothstep(.30,.72,n)*smoothstep(.05,.3,u.y);y=mix(y,pu*mix(.95,1.04,G),ms*mix(.62,.34,G));
c=mix(c,y,al);}
c+=vec3(1.,.62,.36)*G*.09*exp(-length((s-vec2(GX,U.y))/C.y)*2.6);
c+=(hs(s+fract(T))-.5)/170.;O=vec4(c,1.);}`;
var BF=ORT.replace('in vec2 p;','in vec2 p;in vec2 v;')+`uniform highp sampler2DArray K;uniform float M,ZC,AL,PZ;uniform int REN;
void main(){float a=texture(K,vec3(v,3.)).r;
if(M<.5&&a>.01){float d;vec2 u=yer(p*C,d);float g=texture(D,u).g;if(u.y>0.&&g>.5&&d>ZC)a=0.;}
vec3 s=texture(K,vec3(v,0.)).rgb,g=texture(K,vec3(v,1.)).rgb,f=texture(K,vec3(v,2.)).rgb;s*=s;g*=g;f*=f;
mat3 m=REN==1?mat3(.16,.25,.62,.22,.62,.24,.70,.20,.10):REN==2?mat3(.86,.10,.10,.10,.30,.30,.05,.40,.45):REN==3?mat3(.45,.46,.10,.62,.52,.12,.0,.05,.62):mat3(1.);
s=m*s;g=m*g;f=mix(f,m*f,.4);
vec3 c=s*mix(vec3(.17,.17,.36),vec3(.62,.66,.78),G)+g*vec3(1.12,.92,.66)*G*G+f*Q*vec3(1.35,1.18,1.);
c=sqrt(max(c,0.));c=mix(c,puslu(),PZ);
if(Q>.01){float x=(v.x-.5)/.74*1.;vec2 e=vec2((v.x-.5)*.74,.807-v.y);float n=gu(vec2(e.x*160.,v.y*90.+T*11.));float w=0.;for(int i=0;i<2;i++){float bx=float(i)*2.-1.;float q=(e.x-bx*.0110)/(.0062*(1.-e.y/.085)+.0004);w+=exp(-q*q*1.6)*smoothstep(-.002,.004,e.y)*smoothstep(.078*(.72+.4*n),.0,e.y);}
w*=Q;float hl=exp(-dot(e*vec2(1.,.7),e*vec2(1.,.7))*900.)*Q*.5;c+=vec3(1.,.52,.16)*hl*a;c=mix(c,vec3(1.,.93,.70),clamp(w*1.3,0.,1.));a=max(a,clamp(w,0.,1.));
float dh=exp(-length(e)*22.)*Q*.34;O=vec4(c*a+vec3(1.,.46,.14)*dh*(1.-a),a)*AL;return;}
O=vec4(c*a,a)*AL;}`;
var YV='#version 300 es\nin vec2 q;out vec2 p;void main(){p=vec2(q.x,1.-q.y);gl_Position=vec4(q*2.-1.,0.,1.);}';
var BV='#version 300 es\nin vec2 q;uniform vec2 C;uniform vec4 X;uniform float W;out vec2 p,v;void main(){v=vec2(q.x,1.-q.y);vec2 k=vec2((v.x-.5)*W,(v.y-.948)*X.z);float c=cos(X.w),s=sin(X.w);k=vec2(c*k.x-s*k.y,s*k.x+c*k.y)+X.xy;p=k/C;gl_Position=vec4(p.x*2.-1.,1.-p.y*2.,0.,1.);}';
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}
function pr(v,f){var x=gl.createProgram();gl.attachShader(x,sh(gl.VERTEX_SHADER,v));gl.attachShader(x,sh(gl.FRAGMENT_SHADER,f));gl.bindAttribLocation(x,0,'q');gl.linkProgram(x);x.u={};return x}
var Y=pr(YV,YF),B=pr(BV,BF);
function un(P,a){return a in P.u?P.u[a]:(P.u[a]=gl.getUniformLocation(P,a))}
var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
var tx={},kal=3,W=0,H=0,DP=1,D=null,h=0,v=0,q=0,qh=0,is=.36,bas=0,t=3,son=0,gor=true,hz=0,ol=0,oto=0,hed=null;
function res(ad,src){var im=new Image();im.decoding='async';im.onload=function(){(im.decode?im.decode():Promise.resolve()).catch(function(){}).then(function(){
var x=tx[ad]=gl.createTexture();
if(ad=='balon'){var w=im.width>>1,e=im.height>>1,c=document.createElement('canvas');c.width=w;c.height=e;var g=c.getContext('2d',{willReadFrequently:false}),n=Math.floor(Math.log2(Math.max(w,e)))+1;gl.bindTexture(gl.TEXTURE_2D_ARRAY,x);gl.texStorage3D(gl.TEXTURE_2D_ARRAY,n,gl.RGBA8,w,e,4);
for(var i=0;i<4;i++){g.drawImage(im,(i%2)*w,(i>>1)*e,w,e,0,0,w,e);gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,w,e,1,gl.RGBA,gl.UNSIGNED_BYTE,c)}
gl.generateMipmap(gl.TEXTURE_2D_ARRAY);gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)}
else{gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,ad=='vadi'?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.MIRRORED_REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)}
if(!--kal){if(!gl.getProgramParameter(Y,gl.LINK_STATUS)||!gl.getProgramParameter(B,gl.LINK_STATUS)){ol=1;o.olmadi&&o.olmadi(gl.getProgramInfoLog(Y)+gl.getProgramInfoLog(B));return}hz=1;boyut();ciz();o.hazir&&o.hazir();bas0()}
})};im.onerror=function(){ol=1;o.olmadi&&o.olmadi('resim')};im.src=src}
for(var a in o.doku)res(a,o.doku[a]);
function boyut(){var r=cv.getBoundingClientRect();if(!r.width||!r.height)return;W=r.width;H=r.height;var bt=o.butce||1.5e6;DP=Math.min(devicePixelRatio||1,Math.sqrt(bt/(W*H)));if(DP<.6)DP=.6;var a=Math.round(W*DP),b=Math.round(H*DP);if(cv.width!=a||cv.height!=b){cv.width=a;cv.height=b}D=o.duzen(W,H)}
function yum(a,b,x){x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)}
function gg(){return yum(.18,.86,h)}
function ortak(P){gl.useProgram(P);var z=D.z0*Math.pow(D.z1/D.z0,yum(0,1,h)),uy=D.uy+(D.uy1-D.uy)*yum(0,1,h);gl.uniform2f(un(P,'C'),W,H);gl.uniform2f(un(P,'U'),D.ux,uy);gl.uniform2f(un(P,'A'),D.ax,o.ufuk);gl.uniform2f(un(P,'E'),o.en,o.boy);gl.uniform1f(un(P,'Z'),z);gl.uniform1f(un(P,'H'),h);gl.uniform1f(un(P,'G'),gg());gl.uniform1f(un(P,'T'),t);gl.uniform1f(un(P,'GX'),D.gx);gl.uniform1i(un(P,'R'),0);gl.uniform1i(un(P,'D'),1);gl.uniform1i(un(P,'K'),2);return uy}
function ciz(){if(!hz||!D)return;gl.viewport(0,0,cv.width,cv.height);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx.vadi);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tx.derin);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D_ARRAY,tx.balon);
var e=yum(0,1,h),kb=1-.16*e,bx=D.bx+Math.sin(t*.23)*W*.012*Math.min(1,h*4),by=D.by-e*D.bh*.035+Math.sin(t*.5)*3*Math.min(1,h*6),tit=(.86+.14*Math.sin(t*23)*Math.sin(t*7.3))*q;
gl.disable(gl.BLEND);var uy=ortak(Y);gl.uniform1f(un(Y,'Q'),tit);gl.uniform2f(un(Y,'B'),bx,by);gl.uniform1f(un(Y,'I'),D.bh);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);ortak(B);
function bal(x,y,b,ro,Q,m,zc,r,pz,al){gl.uniform4f(un(B,'X'),x,y,b,ro);gl.uniform1f(un(B,'W'),b*.74);gl.uniform1f(un(B,'Q'),Q);gl.uniform1f(un(B,'M'),m);gl.uniform1f(un(B,'ZC'),zc);gl.uniform1i(un(B,'REN'),r);gl.uniform1f(un(B,'PZ'),pz);gl.uniform1f(un(B,'AL'),al);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
var L=o.diger||[];for(var i=0;i<L.length;i++){var k=L[i],s=k[2],yk=k[1]+Math.sin(t*.05+k[4])*.05,ev=(t*.11+k[4])%1,al=ev<.16?yum(0,.03,ev)*(1-yum(.12,.16,ev)):0,bb=Math.min(H*.8,900)*s,x=D.ux+(k[0]-.5)*Math.max(W,H*.62)+Math.sin(t*.021+k[4]*6)*W*.02,y=uy+bb*.55-(yk-h*.92)*H*(.42+s*1.5);bal(x,y,bb,0,al*(1-.6*gg()),0,.10+s*1.5,k[3],Math.max(0,.34-s*1.3),1)}
bal(bx,by,D.bh*kb,Math.sin(t*.31)*.012*Math.min(1,h*5),tit,1,1,0,0,1)}
function adim(z){if(!son)son=z;var dt=Math.min(.05,(z-son)/1000);if(!bas&&q<.02&&z-son<26){raf=requestAnimationFrame(adim);return}son=z;t+=dt;
var b=bas||(oto>0);if(oto>0)oto-=dt;q+=((b?1:0)-q)*Math.min(1,dt*(b?14:7));
if(hed!=null){h+=(hed-h)*Math.min(1,dt*2.2);v=0;is=.45;if(Math.abs(hed-h)<.002)hed=null}
else{is=Math.min(.95,Math.max(.36,is+(b?.40:-.055)*dt));var vh=(is-.45)*(is>.45?.36:.62);if(h>.8&&vh>0)vh*=Math.max(0,(1-h)/.2);v+=(vh-v)*Math.min(1,dt*1.6);h=Math.min(1,Math.max(0,h+v*dt));if(h==0&&v<0)v=0;if(h>.995&&!b)is=Math.min(is,.5)}
ciz();o.olc&&o.olc(h,q,gg(),v);raf=gor&&!document.hidden?requestAnimationFrame(adim):0}
var raf=0;function bas0(){if(!raf&&hz&&gor&&!document.hidden){son=0;raf=requestAnimationFrame(adim)}}
if('IntersectionObserver'in window)new IntersectionObserver(function(e){gor=e[e.length-1].isIntersecting;if(gor)bas0();else bas=0}).observe(cv);
document.addEventListener('visibilitychange',function(){if(document.hidden){bas=0}else bas0()});
if('ResizeObserver'in window)new ResizeObserver(function(){if(hz){boyut();ciz()}}).observe(cv);else addEventListener('resize',function(){boyut();ciz()});
cv.addEventListener('webglcontextlost',function(e){e.preventDefault();hz=0;o.olmadi&&o.olmadi('kayıp')});
return{bas:function(b){bas=b?1:0;hed=null;if(b)oto=0;bas0()},it:function(s){oto=s;bas0()},git:function(x){hed=x;bas0()},kur:function(x,qq,tt){h=x;q=qq||0;v=0;is=.45;if(tt!=null)t=tt;boyut();ciz();o.olc&&o.olc(h,q,gg(),0)},dur:function(){gor=false},hal:function(){return{h:h,q:q,v:v,g:gg(),is:is,W:W,H:H,DP:DP}}}
}
