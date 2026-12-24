/* kutu: düz oluklu karton tabakasını kargo kutusuna katlar, üstüne ad/logo/desen basar (WebGL2, çalışma anında).
   Gölge: alan ışığına ışın; köşe karartması: dikdörtgenlerin tam biçim çarpanı (parazitsiz).
   kutuKur({tuval,doku,zemin,yer(w,h)->[x0,y0,x1,y1] px,az,hazir,olmadi}) -> kat(t,hemen) olcu(en,boy,yuk) karton(ad) baski({...}) cevir(a,b) foto(w,h) hal() */
function kutuKur(o){
var c=o.tuval,g=c.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'});if(!g){o.olmadi&&o.olmadi();return null}
var T=.32,N=15,NS=o.kucuk?6:9,S={w:26,d:18,h:8},H={w:26,d:18,h:8},t=0,ht=0,yaw=.52,hy=.52,eg=0,he=0,goz=1,isl=0,son=0,dt=null,hazir=0,kal=o.kucuk?.72:1,sure=[],B={metin:'',font:'sans-serif',renk:'#1b1b1b',yaldiz:0,desen:'sade',ic:'',logo:null},K={dis:[.545,.345,.186],ic:[.545,.345,.186]};
var KR={kraft:[[.545,.345,.186],[.545,.345,.186]],beyaz:[[.86,.85,.84],[.545,.345,.186]],siyah:[[.024,.023,.026],[.545,.345,.186]]};
var L=nr([-.62,1,.50]);
function nr(a){var l=Math.hypot(a[0],a[1],a[2]);return[a[0]/l,a[1]/l,a[2]/l]}function ek(a,b,k){return[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k]}function dt3(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]}function cr(a,b){return[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]}
function lin(h){return[1,3,5].map(function(i){var v=parseInt(h.substr(i,2),16)/255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)})}
var ORT='precision highp float;uniform vec3 pc['+N+'],px['+N+'],py['+N+'];uniform float pw['+N+'];uniform vec3 Li,Bg,Ki;uniform vec4 Si;'+
'float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}'+
'vec3 kn(vec3 a,vec3 b){float x=dot(a,b),y=abs(x),v=(.8543985+(.4965155+.0145206*y)*y)/(3.4175940+(4.1616724+y)*y);return cross(a,b)*(x>0.?v:.5*inversesqrt(max(1.-x*x,1e-7))-v);}'+
'float ort(vec3 p,vec3 n,int ben){float s=0.;for(int i=0;i<'+N+';i++){if(i==ben||pw[i]<.02)continue;vec3 q=pc[i]-p,a=normalize(q-px[i]-py[i]),b=normalize(q+px[i]-py[i]),c=normalize(q+px[i]+py[i]),d=normalize(q-px[i]+py[i]);vec3 f=kn(a,b)+kn(b,c)+kn(c,d)+kn(d,a);f*=sign(dot(f,q));float l=length(f);s+=pw[i]*max(0.,(l*l+dot(f,n))/(l+1.));}return min(s,1.);}'+
'float isik(vec3 p,int ben){float r=ign(gl_FragCoord.xy)*6.2832,s=0.;vec3 A=normalize(cross(Li,vec3(0,1,.3))),C=cross(Li,A);for(int k=0;k<'+NS+';k++){float a=r+float(k)*2.39996,e=sqrt((float(k)+.5)/'+NS+'.)*.17;vec3 d=Li+A*cos(a)*e+C*sin(a)*e;float v=1.;for(int i=0;i<'+N+';i++){if(i==ben)continue;vec3 n=cross(px[i],py[i]);float y=dot(d,n);if(abs(y)<1e-5)continue;float t=dot(pc[i]-p,n)/y;if(t<.16)continue;vec3 q=p+d*t-pc[i];if(abs(dot(q,px[i]))<=dot(px[i],px[i])&&abs(dot(q,py[i]))<=dot(py[i],py[i])){v=0.;break;}}s+=v;}return s/'+NS+'.;}'+
'vec3 sr(vec3 v){v=clamp(v,0.,1.);return mix(v*12.92,1.055*pow(v,vec3(1./2.4))-.055,step(.0031308,v));}';
var P1=prog('#version 300 es\nin vec2 a;out vec2 u;void main(){u=a;gl_Position=vec4(a,.9999,1);}','#version 300 es\n'+ORT+'in vec2 u;out vec4 o;uniform vec3 E,R,U,Fw;uniform vec4 G;void main(){vec3 d=Fw+R*((u.x-G.z)*G.x)+U*((u.y-G.w)*G.y);float k=1.;vec3 b=vec3(0);if(d.y<-.001){vec3 p=E-d*(E.y/d.y);float m=length(p.xz-Si.xz),z=1.-smoothstep(Si.w*.75,Si.w,m);if(z>0.){float s=ort(p,vec3(0,1,0),-1),l=isik(p,-1);k=(.62*(1.-s)+.80*l*Li.y)/(.62+.80*Li.y);k=mix(1.,k,z);b=Bg*Ki*s*.55*z;}}o=vec4(sr(Bg*k+b+(ign(gl_FragCoord.xy)-.5)*.004),1);}'),
P2=prog('#version 300 es\nin vec3 p,n;in vec4 q;uniform vec3 E,R,U,Fw;uniform vec4 G;out vec3 P,M;out vec2 u;flat out vec2 k;void main(){P=p;M=n;u=q.xy;k=q.zw;vec3 v=p-E;float z=dot(v,Fw);gl_Position=vec4(dot(v,R)/G.x+G.z*z,dot(v,U)/G.y+G.w*z,z*1.002-2.,z);}','#version 300 es\n'+ORT+
'in vec3 P,M;in vec2 u;flat in vec2 k;out vec4 o;uniform vec3 E,Kd,Kc;uniform sampler2D kt,bk,ib;uniform vec4 At,Ic,Lg,Ce;uniform float yz,Cu;'+
'float kz(vec2 u){float x=abs(u.x),d=min(min(abs(x-Ce.x),abs(x-Ce.y)),min(abs(abs(u.y)-Ce.z),min(abs(u.y+Ce.w),abs(u.y+Cu)))),w=max(fwidth(u.x)+fwidth(u.y),.03)*.6;return .55*smoothstep(.13+w,.05,d)*min(1.,.16/w)-.12*smoothstep(.16,.24,d)*smoothstep(.42+w,.26,d);}'+
'vec3 cev(vec3 d){vec3 y=mix(Bg*.28+.24,vec3(.50),smoothstep(-.12,.25,d.y));return y+1.05*smoothstep(.80,.985,dot(d,normalize(vec3(-.52,.56,-.70))))+.62*smoothstep(.72,.97,dot(d,normalize(vec3(-.62,-.32,.72))))+.8*smoothstep(.75,.97,dot(d,normalize(vec3(.85,-.25,.2))));}'+
'void main(){vec3 n=normalize(M);int ben=int(k.y+.5);float f=texture(kt,u/8.).r-.5;vec3 al,sp=vec3(0);float met=0.;'+
'if(k.x<.5){al=Kd*(1.+f*(Kd.r<.1?5.:1.9));vec2 a=vec2((u.x-At.x)/At.z,(At.y-u.y)/At.w);vec4 b=texture(bk,a);float w=clamp(b.a,0.,1.);if(w>.003){vec3 r=b.rgb/w;r=mix(r/12.92,pow((r+.055)/1.055,vec3(2.4)),step(.04045,r));bool lo=a.x>Lg.x&&a.y>Lg.y&&a.x<Lg.z&&a.y<Lg.w;if(yz>.5&&!lo)met=w;else al=mix(al,r*(1.+f*1.2)+(Kd.r<.1?0.:.012),w*.965);}}'+
'else if(k.x<1.5){al=Kc*(1.+f*1.9);vec2 a=vec2((u.x-Ic.x)/Ic.z,(u.y-Ic.y)/Ic.w);if(a.x>0.&&a.x<1.&&a.y>0.&&a.y<1.){float w=texture(ib,a).a;al=mix(al,vec3(.045,.02,.02),w*.93);}}'+
'else{float v=u.y,y=fwidth(u.x);vec3 li=mix(Kd,Kc,step(.5,v));float z=smoothstep(.17,.13,min(v,1.-v)),m=k.x<2.5?1.-smoothstep(.09,.15,abs(v-.5-.30*sin(u.x*8.7266))):.30+.22*sin(u.x*23.)*sin(u.x*7.1);m=mix(m,.42,smoothstep(.12,.36,y));al=mix(Kc*mix(.16,.92,m),li*.95,z);}'+
'if(k.x<1.5)al*=1.-kz(u);float s=ort(P,n,ben),nl=dot(n,Li),l=nl>0.?isik(P+n*.02,ben)*nl:0.;vec3 am=mix(Bg*.75+.10,vec3(1.),.5+.5*n.y)*.60;vec3 c=al*(am*(1.-s)+Kc*s*.42+l*.86);'+
'if(met>0.){vec3 V=normalize(P-E),y=normalize(n+vec3(f,f*.7,-f)*.35);vec3 e=cev(reflect(V,y));vec3 au=vec3(.98,.60,.17);c=mix(c,au*e*(1.-s*.7)*(.7+.3*l),met);}c=mix(c,.6+.4*(1.-exp(-(c-.6)/.4)),step(.6,c));'+
'o=vec4(sr(c),1);}');
function sh(y,k){var s=g.createShader(y);g.shaderSource(s,k);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s));return s}
function prog(a,b){var p=g.createProgram();g.attachShader(p,sh(g.VERTEX_SHADER,a));g.attachShader(p,sh(g.FRAGMENT_SHADER,b));g.linkProgram(p);var u={};return{p:p,u:function(n){return n in u?u[n]:u[n]=g.getUniformLocation(p,n)}}}
var va=g.createVertexArray(),vb=g.createVertexArray(),ba=g.createBuffer(),bb=g.createBuffer();g.bindVertexArray(va);g.bindBuffer(g.ARRAY_BUFFER,ba);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);var A=g.getAttribLocation(P1.p,'a');g.enableVertexAttribArray(A);g.vertexAttribPointer(A,2,g.FLOAT,false,0,0);
g.bindVertexArray(vb);g.bindBuffer(g.ARRAY_BUFFER,bb);[['p',3,0],['n',3,12],['q',4,24]].forEach(function(k){var a=g.getAttribLocation(P2.p,k[0]);g.enableVertexAttribArray(a);g.vertexAttribPointer(a,k[1],g.FLOAT,false,40,k[2])});g.bindVertexArray(null);
/* katlama sırası */
function yu(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)}
function kur(t){var W=S.w,D=S.d,Y=S.h,p=Math.PI/2,f1=yu(0,.24,t),ft=yu(.20,.36,t),fy=yu(.32,.52,t),fr=yu(.48,.64,t),fk=yu(.56,.68,t),fl=yu(.64,1,t),X=[1,0,0],Yk=[0,1,0],Z=[0,0,1],F=[];
/* çerçeve: o (dış yüz, kat çizgisi ortası), a (çizgi boyunca), b (dışa), u (iç yüzün yönü) */
function kat(e,a,b,u,ac,hp){var P=ek(e,u,hp),c=Math.cos(ac),s=Math.sin(ac),b2=ek([b[0]*c,b[1]*c,b[2]*c],u,s),u2=ek([u[0]*c,u[1]*c,u[2]*c],b,-s);return{o:ek(P,u2,-hp),a:a,b:b2,u:u2,P:P,pu:u,pb:b,ac:ac,hp:hp}}
function uc(f,l){return ek(f.o,f.b,l)}
function ekle(f,w,l,k){f.w=w;f.l=l;f.kr=k.kr||0;f.kg=k.kg;f.gz=k.gz||'';f.ks=k.ks;F.push(f);return f}
var bs=ekle({o:[0,0,-D/2],a:X,b:Z,u:Yk},W,D,{kg:1,gz:'0123'});
var on=ekle(kat([0,0,D/2],X,Z,Yk,p*f1,T/2),W,Y,{kg:1,gz:'013'}),ar=ekle(kat([0,0,-D/2],[-1,0,0],[0,0,-1],Yk,p*f1,T/2),W,Y,{kg:1,gz:'0123'});
var kp=ekle(kat(uc(ar,Y),ar.a,ar.b,ar.u,p*fl,T/2),W-.2,D-1.6*T,{kg:1,gz:'02'}),di=ekle(kat(uc(kp,D-1.6*T),kp.a,kp.b,kp.u,p*fk,T/2),W-1.4,Math.min(Y-.7,D*.6),{kg:1,gz:'0',kr:1.6});
[1,-1].forEach(function(s){var a=[0,0,-s],y=ekle(kat([s*W/2,0,0],a,[s,0,0],Yk,p*fy,T/2),D-1.2*T,Y-.6*T,{kg:1,gz:'02'});ekle(kat(uc(y,Y-.6*T),y.a,y.b,y.u,2*p*fr,1.5*T),D-3.2*T,Y-1.4*T,{kg:1-fr,gz:'0',kr:.5})});
var tl=Math.min(Y*1.05,D*.40);[on,ar].forEach(function(q){[1,-1].forEach(function(s){var b=[q.a[0]*s,q.a[1]*s,q.a[2]*s],a=[-q.b[0]*s,-q.b[1]*s,-q.b[2]*s],e=ek(ek(q.o,q.a,s*(W/2-T*ft)),q.b,Y/2-.1);ekle(kat(e,a,b,q.u,p*ft,T/2),Y-1.2*T,tl,{kg:1-.93*Math.max(ft*fy,0),gz:'0',kr:1})})});
var kl=Math.min(Y*.8,D*.3);[1,-1].forEach(function(s){var b=[kp.a[0]*s,kp.a[1]*s,kp.a[2]*s],a=[-kp.b[0]*s,-kp.b[1]*s,-kp.b[2]*s],e=ek(ek(kp.o,kp.a,s*(W/2-.1-2.6*T*fk)),kp.b,D*.5);ekle(kat(e,a,b,kp.u,p*fk,T/2),D*.78,kl,{kg:1-.5*fk,gz:'0',kr:1.2,ks:fk>.02})});return F}
var V=new Float32Array(26000),vn=0;
function orgu(F,F0){var i=0;function v(p,n,x,y,k,j){V[i++]=p[0];V[i++]=p[1];V[i++]=p[2];V[i++]=n[0];V[i++]=n[1];V[i++]=n[2];V[i++]=x;V[i++]=y;V[i++]=k;V[i++]=j}
F.forEach(function(f,j){var z=F0[j],w=f.w/2,l=f.l,k=f.kr,Q=k?[[-w,0],[w,0],[w,l-k],[w-k,l],[-w+k,l],[-w,l-k]]:[[-w,0],[w,0],[w,l],[-w,l]],n=Q.length;
function yr(q,h){return ek(ek(ek(f.o,f.a,q[0]),f.b,q[1]),f.u,h)}function fz(q){return[z.o[0]+z.a[0]*q[0]+z.b[0]*q[1],z.o[2]+z.a[2]*q[0]+z.b[2]*q[1]]}
[[T,f.u,1],[0,[-f.u[0],-f.u[1],-f.u[2]],0]].forEach(function(y){for(var m=1;m<n-1;m++)[Q[0],Q[m],Q[m+1]].forEach(function(q){var a=fz(q);v(yr(q,y[0]),y[1],a[0],a[1],y[2],j)})});
for(var m=0;m<n;m++){var a=Q[m],b=Q[(m+1)%n],e=m==0?'0':m==1?'1':m==n-1?'3':'2';if(f.gz.indexOf(e)>=0)continue;var dx=b[0]-a[0],dy=b[1]-a[1],le=Math.hypot(dx,dy),nn=ek(ek([0,0,0],f.a,dy/le),f.b,-dx/le),nz=Math.abs((z.a[2]*dy-z.b[2]*dx)/le),kk=nz>.5?2:3,s0=nz>.5?fz(a)[0]:0,s1=nz>.5?fz(b)[0]:le;
[[a,0,s0],[b,0,s1],[b,1,s1],[a,0,s0],[b,1,s1],[a,1,s0]].forEach(function(q){v(yr(q[0],q[1]*T),nn,q[2],q[1],kk,j)})}
if(f.P&&f.ac>.01&&!f.ks){var se=f.ac>2?12:7,ww=f.w/2,fl=fz([0,0]),dik=Math.abs(z.a[0])>.5;for(m=0;m<se;m++){var y=[m,m+1].map(function(r){var x=f.ac*r/se,c=Math.cos(x),s=Math.sin(x);return ek([-f.pu[0]*c,-f.pu[1]*c,-f.pu[2]*c],f.pb,s)}),d=function(r,s){return ek(ek(f.P,y[r],f.hp),f.a,s*ww)},u=function(s){return dik?[z.o[0]+z.a[0]*s*ww,z.o[2]]:[z.o[0],z.o[2]+z.a[2]*s*ww]};
[[0,-1],[0,1],[1,1],[0,-1],[1,1],[1,-1]].forEach(function(q){var x=u(q[1]);v(d(q[0],q[1]),y[q[0]],x[0],x[1],0,j)});
[-1,1].forEach(function(s){var nn=[f.a[0]*s,f.a[1]*s,f.a[2]*s];[ek(f.P,f.a,s*ww),d(0,s),d(1,s)].forEach(function(q,r){v(q,nn,m*.1,r?0.02:.5,3,j)})})}}});vn=i/10;return i}
/* baskı: düz tabaka ölçüsünde tek resim, kapak ve yanlar boyunca kesintisiz */
var bc=document.createElement('canvas'),bi=document.createElement('canvas'),bt=g.createTexture(),it=g.createTexture(),At=[0,0,1,1],Ic=[0,0,1,1],Lg=[2,2,-1,-1],kirli=1;
function yazi(x,m,cx,cy,en,boy,ft){if(!m)return 0;x.font='600 100px '+ft;var a=x.measureText(m),k=Math.min(en/a.width,boy/92)*100;x.save();x.translate(cx,cy);x.scale(k/100,k/100);x.textAlign='center';var q=x.measureText(m);x.fillText(m,0,((q.actualBoundingBoxAscent||70)-(q.actualBoundingBoxDescent||0))/2);x.restore();return k}
function bas(){kirli=0;var W=H.w,D=H.d,Y=H.h,en=W+2*Y+1,z1=D/2+Y+.5,z0=-(D/2+Y+D+Y+.5),bo=z1-z0,mx=Math.min(o.kucuk?1536:2048,g.getParameter(g.MAX_TEXTURE_SIZE)),s=Math.min(mx/en,mx/bo),x;bc.width=Math.round(en*s);bc.height=Math.round(bo*s);x=bc.getContext('2d');x.setTransform(s,0,0,s,bc.width/2,z1*s);At=[-bc.width/s/2,z1,bc.width/s,bc.height/s];/* canvas y = -z */
var r=B.renk,ky=D/2+Y+D/2;x.fillStyle=x.strokeStyle=r;var X0=-en/2,Y0=-z1;
function bos(f){x.globalCompositeOperation='destination-out';f();x.globalCompositeOperation='source-over'}
if(B.desen=='cizgi'){x.lineWidth=1.1;x.beginPath();for(var i=-60;i<60;i++){x.moveTo(i*2.6-70,-70);x.lineTo(i*2.6+90,90)}x.stroke()}
if(B.desen=='yaprak'){var ad=4.3;for(var a=-9;a<10;a++)for(var b=-9;b<18;b++){x.save();x.translate(a*ad+(b&1?ad/2:0),b*ad*.86);x.rotate(((a*7+b*13)%8)*.785);x.lineWidth=.13;x.beginPath();x.moveTo(0,1.5);x.quadraticCurveTo(.12,0,0,-1.3);x.stroke();for(i=0;i<3;i++)[-1,1].forEach(function(e){x.save();x.translate(0,1-i*.85);x.rotate(e*(.95-i*.12));x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(.42,-.5,0,-1.15+i*.12);x.quadraticCurveTo(-.42,-.5,0,0);x.fill();x.restore()});x.restore()}}
if(B.desen=='kusak'){x.fillRect(X0,ky-D*.23,en,D*.46)}
var lw=W*.70,lh=D*.30,lo=B.logo;Lg=[2,2,-1,-1];
if(B.desen=='cizgi'||B.desen=='yaprak'){bos(function(){var q=Math.min(D*.27,6);x.beginPath();if(x.roundRect)x.roundRect(-W*.41,ky-q,W*.82,q*2,B.desen=='yaprak'?q:.01);else x.rect(-W*.41,ky-q,W*.82,q*2);x.fill()});lh=D*.27}
if(lo){var k=Math.min(W*.6/lo.width,D*(B.desen=='sade'?.62:.40)/lo.height),w=lo.width*k,h=lo.height*k;if(B.desen=='kusak')bos(function(){x.fillRect(-w/2-1.4,ky-D*.23,w+2.8,D*.46)});x.drawImage(lo,-w/2,ky-h/2,w,h);Lg=[(-w/2-At[0])/At[2],(At[1]+ky-h/2)/At[3],(w/2-At[0])/At[2],(At[1]+ky+h/2)/At[3]];B.lw=w}
else if(B.desen=='kusak')bos(function(){yazi(x,B.metin,0,ky,lw,lh,B.font)});else yazi(x,B.metin,0,ky,lw,lh,B.font);
/* ön yüz */
var oy=-(D/2+Y/2);if(B.desen=='cizgi'||B.desen=='yaprak')bos(function(){x.fillRect(-W*.24,oy-Y*.24,W*.48,Y*.48)});if(B.desen!='kusak')yazi(x,B.metin,0,oy,W*.40,Math.min(Y*.30,2.6),B.font);else{x.fillRect(-W/2-1,oy-Y*.23,W+2,Y*.46);bos(function(){yazi(x,B.metin,0,oy,W*.4,Math.min(Y*.28,2.6),B.font)})}
dokuyaz(bt,bc);bi.width=1024;bi.height=Math.round(1024*D/W);x=bi.getContext('2d');x.fillStyle='#000';var iy=bi.height*.5;yazi(x,B.ic,512,iy,640,bi.height*.2,B.font);Ic=[-W/2,-(D/2+Y+D),W,D];dokuyaz(it,bi)}
function dokuyaz(t,k){g.activeTexture(g.TEXTURE5);g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,k);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.generateMipmap(g.TEXTURE_2D);ayar(g.CLAMP_TO_EDGE)}
var an=g.getExtension('EXT_texture_filter_anisotropic');function ayar(w){g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);if(an)g.texParameterf(g.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,g.getParameter(an.MAX_TEXTURE_MAX_ANISOTROPY_EXT)))}
/* kamera: kutuyu boş alana sığdırır; çevirince uzaklık değişmez */
function kamera(F,w,h,yr){var tn=.21,as=w/h,ya=.52,pi=1.02-.50*yu(.05,.75,t)+eg,C=[0,S.h*.4,0],d=120,i,X0=2*yr[0]/w-1,X1=2*yr[2]/w-1,Y1=1-2*yr[1]/h,Y0=1-2*yr[3]/h,ks=[];F.forEach(function(f){[[-1,0],[1,0],[-1,1],[1,1]].forEach(function(q){ks.push(ek(ek(f.o,f.a,q[0]*f.w/2),f.b,q[1]*f.l))})});
function yon(y,p){var e=[Math.sin(y)*Math.cos(p),Math.sin(p),Math.cos(y)*Math.cos(p)],fw=[-e[0],-e[1],-e[2]],r=nr(cr(fw,[0,1,0]));return{e:e,f:fw,r:r,u:cr(r,fw)}}
var q=yon(ya,1.02-.50*yu(.05,.75,t));for(i=0;i<7;i++){var a=9,b=-9,m=9,n=-9;ks.forEach(function(k){var v=ek(k,ek(C,q.e,d),-1),z=dt3(v,q.f),x=dt3(v,q.r)/z/(tn*as),y=dt3(v,q.u)/z/tn;a=Math.min(a,x);b=Math.max(b,x);m=Math.min(m,y);n=Math.max(n,y)});C=ek(ek(C,q.r,(a+b)/2*d*tn*as),q.u,(m+n)/2*d*tn);d*=Math.max((b-a)/(X1-X0),(n-m)/(Y1-Y0))}
q=yon(yaw,pi);return{E:ek(C,q.e,d),q:q,G:[tn*as,tn,(X0+X1)/2,(Y0+Y1)/2],C:C}}
var bir,F0;function ciz(w,h,yr){if(kirli)bas();bir=kur(t);var tt=t,sv=[S.w,S.d,S.h];F0=kur(0);/* düz hâl: baskı yerleri */orgu2();var K1=kamera(bir,w,h,yr),pc=[],px=[],py=[],pw=[];bir.forEach(function(f){var kk=f.kr*.55,hw=f.w/2-kk*.5,hl=(f.l-kk)/2,m=ek(ek(f.o,f.b,hl),f.u,T/2);pc.push.apply(pc,m);px.push(f.a[0]*hw,f.a[1]*hw,f.a[2]*hw);py.push(f.b[0]*hl,f.b[1]*hl,f.b[2]*hl);pw.push(f.kg)});
g.viewport(0,0,w,h);g.clear(g.DEPTH_BUFFER_BIT);[P1,P2].forEach(function(P){g.useProgram(P.p);g.uniform3fv(P.u('pc'),pc);g.uniform3fv(P.u('px'),px);g.uniform3fv(P.u('py'),py);g.uniform1fv(P.u('pw'),pw);g.uniform3fv(P.u('Li'),L);g.uniform3fv(P.u('Bg'),o.zl);g.uniform3fv(P.u('Ki'),K.ic);g.uniform4f(P.u('Si'),0,0,-(S.d+S.h)*.5*(1-yu(.1,1,t)),S.w*1.2+S.d*1.4+S.h*3+14);g.uniform3fv(P.u('E'),K1.E);g.uniform3fv(P.u('R'),K1.q.r);g.uniform3fv(P.u('U'),K1.q.u);g.uniform3fv(P.u('Fw'),K1.q.f);g.uniform4fv(P.u('G'),K1.G);
if(P==P1){g.disable(g.DEPTH_TEST);g.bindVertexArray(va);g.drawArrays(g.TRIANGLE_STRIP,0,4)}else{g.enable(g.DEPTH_TEST);[dt,bt,it].forEach(function(x,i){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,x)});g.uniform1i(P.u('kt'),0);g.uniform1i(P.u('bk'),1);g.uniform1i(P.u('ib'),2);g.uniform3fv(P.u('Kd'),K.dis);g.uniform3fv(P.u('Kc'),K.ic);g.uniform4fv(P.u('At'),At);g.uniform4f(P.u('Ce'),S.w/2,S.w/2+S.h-.6*T,S.d/2,S.d/2+S.h);g.uniform1f(P.u('Cu'),S.d/2+S.h+S.d-1.6*T);g.uniform4fv(P.u('Ic'),Ic);g.uniform4fv(P.u('Lg'),Lg);g.uniform1f(P.u('yz'),B.yaldiz?1:0);g.bindVertexArray(vb);g.drawArrays(g.TRIANGLES,0,vn)}});g.bindVertexArray(null)}
function orgu2(){var n=orgu(bir,F0);g.bindBuffer(g.ARRAY_BUFFER,bb);g.bufferData(g.ARRAY_BUFFER,V.subarray(0,n),g.DYNAMIC_DRAW)}
function boyut(k){var w=c.clientWidth,h=c.clientHeight;if(!w||!h)return 0;var d=Math.min(devicePixelRatio||1,2)*(k||1),s=Math.min(1,Math.sqrt(24e5/(w*h*d*d)));w=Math.round(w*d*s);h=Math.round(h*d*s);if(c.width!=w||c.height!=h){c.width=w;c.height=h}return 1}
function yer2(){var w=c.clientWidth,h=c.clientHeight,k=c.width/w;return o.yer(w,h).map(function(v){return v*k})}
function uyan(){if(!isl&&goz&&hazir){isl=1;requestAnimationFrame(kare)}}
function kare(z){isl=0;if(!goz||!hazir)return;var fk=z-son,dt=Math.min(.05,fk/1000||.016),s=0;son=z;
if(fk>0&&fk<200){sure.push(fk);if(sure.length>14){sure.sort(function(a,b){return a-b});var m=sure[7];if(m>26&&kal>.5)kal*=.8;else if(m<14&&kal<1)kal=Math.min(1,kal*1.1);sure=[]}}
var u=ht-t;if(Math.abs(u)>1e-4){if(o.hiz){t+=Math.sign(u)*Math.min(Math.abs(u),dt*o.hiz)}else t+=u*(1-Math.exp(-dt*12));s=1}else t=ht;
['w','d','h'].forEach(function(k){var e=H[k]-S[k];if(Math.abs(e)>.01){S[k]+=e*(1-Math.exp(-dt*13));s=1}else S[k]=H[k]});
var e=hy-yaw;if(Math.abs(e)>5e-4){yaw+=e*(1-Math.exp(-dt*11));s=1}e=he-eg;if(Math.abs(e)>5e-4){eg+=e*(1-Math.exp(-dt*11));s=1}
if(!boyut(s?kal:1))return;ciz(c.width,c.height,yer2());o.degis&&o.degis(t);if(s)uyan();else o.durdu&&o.durdu()}
o.zl=lin(o.zemin);
if('IntersectionObserver' in window)new IntersectionObserver(function(e){goz=e[0].isIntersecting;if(goz)uyan()}).observe(c);if('ResizeObserver' in window)new ResizeObserver(uyan).observe(c);else addEventListener('resize',uyan);
c.addEventListener('webglcontextlost',function(e){e.preventDefault();hazir=0;o.olmadi&&o.olmadi()});
var im=new Image();im.onload=function(){dt=g.createTexture();g.activeTexture(g.TEXTURE5);g.bindTexture(g.TEXTURE_2D,dt);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);g.generateMipmap(g.TEXTURE_2D);ayar(g.REPEAT);hazir=1;uyan();requestAnimationFrame(function(){requestAnimationFrame(function(){o.hazir&&o.hazir()})})};im.onerror=function(){o.olmadi&&o.olmadi()};im.src=o.doku;
return{kat:function(v,hiz){ht=v;o.hiz=hiz||0;if(hiz<0){t=v;o.hiz=0}uyan()},olcu:function(w,d,h){H.w=w;H.d=d;H.h=h;kirli=1;uyan()},karton:function(a){K.dis=KR[a][0];K.ic=KR[a][1];uyan()},baski:function(b){for(var k in b)B[k]=b[k];kirli=1;uyan()},cevir:function(a,b){hy+=a;he=Math.max(-.42,Math.min(.62,he+b));uyan()},duz:function(){hy=.52;he=0;uyan()},
foto:function(w,h,t2){if(!hazir)return'';var e=[t,yaw,eg,S.w,S.d,S.h,c.width,c.height];t=t2==null?1:t2;yaw=.52;eg=0;S.w=H.w;S.d=H.d;S.h=H.h;c.width=w;c.height=h;ciz(w,h,[w*.07,h*.07,w*.93,h*.93]);var u=c.toDataURL('image/webp',.86);t=e[0];yaw=e[1];eg=e[2];S.w=e[3];S.d=e[4];S.h=e[5];c.width=e[6];c.height=e[7];ciz(e[6],e[7],yer2());return u},
hal:function(){return{t:+t.toFixed(3),ht:ht,yaw:+yaw.toFixed(2),eg:+eg.toFixed(2),o:[H.w,H.d,H.h],w:c.width,h:c.height,vn:vn,kal:kal,lw:B.lw||0,isl:isl}}}
}
