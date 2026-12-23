/* Gerçek zamanlı havuz (WebGL2): dalga benzetimi -> yüzey eğimi -> taban ışıkları (kostik) -> kırılmalı görüntü. Birim metre, havuz ortası 0, yer y=0 */
function havuzMotor(cv,S,dok){
var g=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,powerPreference:'high-performance'});if(!g||!(g.getExtension('EXT_color_buffer_float')||g.getExtension('EXT_color_buffer_half_float')))return null;
var an=g.getExtension('EXT_texture_filter_anisotropic'),VS='#version 300 es\nin vec2 q;out vec2 u;void main(){u=q*.5+.5;gl_Position=vec4(q,0,1);}',BAS='#version 300 es\nprecision highp float;precision highp sampler2D;in vec2 u;out vec4 O;\n';
function pr(v,f){var p=g.createProgram();[[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]].forEach(function(x){var s=g.createShader(x[0]);g.shaderSource(s,x[1]);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s));g.attachShader(p,s)});g.bindAttribLocation(p,0,'q');g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));
 var U={},n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS);for(var i=0;i<n;i++){var a=g.getActiveUniform(p,i),k=a.name.replace('[0]','');U[k]=[g.getUniformLocation(p,a.name),a.type]}
 p.kur=function(o){g.useProgram(p);var t=0;for(var k in o){var u=U[k];if(!u)continue;var v=o[k];if(u[1]==g.SAMPLER_2D){g.activeTexture(g.TEXTURE0+t);g.bindTexture(g.TEXTURE_2D,v);g.uniform1i(u[0],t++)}else if(u[1]==g.FLOAT)g.uniform1f(u[0],v);else if(u[1]==g.FLOAT_VEC2)g.uniform2fv(u[0],v);else if(u[1]==g.FLOAT_VEC3)g.uniform3fv(u[0],v);else if(u[1]==g.FLOAT_VEC4)g.uniform4fv(u[0],v);else if(u[1]==g.FLOAT_MAT3)g.uniformMatrix3fv(u[0],false,v)}};return p}
/* taban: üç basamak, sonra sığdan derine eğim */
var ORT='uniform vec4 P;uniform float yl;const float BG=.34;float taban(float x){float e=x+P.x;if(e<BG)return -.32*P.w;if(e<BG*2.)return -.62*P.w;if(e<BG*3.)return -.92*P.w;return -mix(P.z,P.z+S2,clamp(e/(2.*P.x),0.,1.))*P.w;}\n'.replace('uniform float yl;','uniform float yl,S2;');
var pD=pr(VS,BAS+'uniform sampler2D s;uniform vec2 d;uniform vec4 v;uniform float gu,r,as,son;void main(){vec4 t=texture(s,u);if(son<.5){float o=.25*(texture(s,u+vec2(d.x,0)).r+texture(s,u-vec2(d.x,0)).r+texture(s,u+vec2(0,d.y)).r+texture(s,u-vec2(0,d.y)).r);t.g+=(o-t.r)*2.;t.g*=.9935;t.r+=t.g;t.r*=.9995;}else{vec2 k=vec2(as,1),a=v.xy*k,b=v.zw*k,x=u*k,e=b-a;float h=clamp(dot(x-a,e)/max(dot(e,e),1e-6),0.,1.),m=length(x-a-e*h)/r;t.r-=gu*(1.-m*m*.55)*exp(-m*m*1.6);}O=t;}');
var DAL='uniform float T,dg;vec2 dalga(vec2 x){vec2 e=vec2(0);float l=.3;for(int i=0;i<12;i++){float a=float(i)*2.4+.7,k=6.2832/l,w=sqrt(9.8*k)*.6;vec2 d=vec2(cos(a),sin(a));e+=d*cos(dot(d,x)*k-w*T+float(i*i)*1.7+sin(dot(d.yx,x)*k*.31+T*.3)*1.1)*(.05*exp(-pow(log(l/.62)/.62,2.)))*(.8+.2*float(i%3));l*=1.13;}return e*dg;}\n';
var pN=pr(VS,BAS+ORT+DAL+'uniform sampler2D s;uniform vec2 d;void main(){vec2 x=(u*2.-1.)*P.xy;float a=texture(s,u+vec2(d.x,0)).r-texture(s,u-vec2(d.x,0)).r,b=texture(s,u+vec2(0,d.y)).r-texture(s,u-vec2(0,d.y)).r;O=vec4(clamp(vec2(a,b)*2.4,-.7,.7)+dalga(x),0,1);}');
var pK=pr('#version 300 es\nprecision highp float;precision highp sampler2D;in vec2 q;uniform sampler2D N;uniform vec3 Lr,Ls;'+ORT+'out vec2 a,b;void main(){vec2 s=q*P.xy*1.06;vec2 h=texture(N,clamp(q*1.06*.5+.5,0.,1.)).xy;vec3 r=refract(-Ls,normalize(vec3(-h.x,1,-h.y)),.75);float D=max(yl-taban(clamp(s.x,-P.x,P.x)),0.);a=s;b=s+(r.xz/-r.y-Lr.xz/-Lr.y)*D;gl_Position=vec4(b/P.xy,0,1);}','#version 300 es\nprecision highp float;in vec2 a,b;out vec4 O;void main(){vec2 p=dFdx(a),q=dFdy(a),r=dFdx(b),s=dFdy(b);float o=abs(p.x*q.y-p.y*q.x),n=abs(r.x*s.y-r.y*s.x);O=vec4(vec3(min(o/max(n,1e-9),14.)),1);}');
var pS=pr(VS,BAS+ORT+`
uniform vec2 R,sh,PL;uniform float PB;uniform vec3 ro,Ls,Lr,m0,m1,m2,mg;uniform mat3 C;uniform float f,T,gece,yos,wp,dw,yer,MA,MB,ayd;uniform vec4 si;uniform sampler2D N,K,M,tT,tE,tB,tC,tP;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float gr(vec2 p){vec2 i=floor(p),k=fract(p);k=k*k*(3.-2.*k);return mix(mix(h1(i),h1(i+vec2(1,0)),k.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),k.x),k.y);}
vec3 lin(vec3 c){return c*c*(c*.305+.682)+c*.0125;}
float sil(vec2 p,float w){float e=(p.x+p.y*.35)+(gr(p*2.3)-.5)*.5+(gr(p*9.)-.5)*.16;float a=P.x+P.y+2.2;return smoothstep(-.05,.05,mix(-a,a,w)-e);}
vec3 gok(vec3 d){vec3 g=mix(vec3(.62,.78,.92),vec3(.16,.38,.74),clamp(d.y*1.05,0.,1.));return mix(g,vec3(.012,.022,.05)+.05*vec3(.3,.45,.8)*(1.-d.y),gece);}
/* palmiye gölgesi: 1 güneş, 0 gölge */
float pal(vec2 p){vec2 y=normalize(vec2(-.62,.78));vec2 q=p-PL;q=vec2(dot(q,vec2(y.y,-y.x)),dot(q,y));float u1=q.y/PB;q.x+=sin(T*.6+q.y*.5)*.05*u1;q.y+=sin(T*.47+q.x*1.3)*.04*u1;vec2 w=vec2(q.x/PB*1.02+.5,1.-u1);if(w.x<0.||w.x>1.||w.y<0.)return 1.;float a=texture(tP,vec2(w.x,min(w.y,.995)),PB*.25).r;return mix(1.,a,dw*.86*(1.-gece));}
/* simit */
float tor(vec3 p){vec3 q=p-si.xyz;float r=si.w;return length(vec2(length(q.xz)-r,q.y))-r*.36;}
float siGol(vec2 s){if(si.w<.01)return 1.;float d=abs(length(s-si.xz)-si.w)/(si.w*.36);return mix(.3,1.,smoothstep(.72,1.25,d));}
vec3 lambaL(vec3 Q,vec3 n){vec3 e=vec3(0);for(int i=0;i<3;i++){vec3 l=vec3((float(i)-1.)*P.x*.66,-.62,-P.y+.02)-Q;float d=length(l);e+=(.3+.7*max(dot(n,l/d),0.))*exp(-d*.34)/(.22+d*d*.5);}return e*vec3(.62,.98,1.);}
float kos(vec2 s){vec2 w=s/P.xy*.5+.5;return .5*texture(K,w).r+.25*(texture(K,w+vec2(.0016,.0011)).r+texture(K,w-vec2(.0016,.0011)).r);}
vec3 moz(vec2 v,vec2 b){vec4 t=texture(M,v/2.048,.7);float uz=clamp(max(fwidth(b.x),fwidth(b.y))/.043*1.6-.25,0.,1.);t.g=mix(t.g,.9,uz*.75);vec3 c=mix(m0,m1,.25+.6*smoothstep(.2,.8,t.r));c=mix(c,m2,.75*smoothstep(.84,.92,t.b));c*=.86+.28*gr(b*1.7);return lin(mix(mix(mg,c,.66),c,t.g));}
/* iç yüzey: 0 çim 1 toprak 2 demir 3 beton 4 yalıtım 5 mozaik */
vec3 icy(float m,vec2 v,vec3 n,vec3 Q){
 if(m>4.5){vec3 c=moz(v,v);return c;}
 vec3 e=lin(texture(tE,v*.42).rgb)*vec3(.8,.76,.72);
 if(m<.5)return lin(texture(tC,v*.35).rgb)*vec3(.95,.8,.7);
 if(m<1.5)return e*(.7+.5*gr(v*3.));
 vec3 b=lin(texture(tB,v*.5).rgb)*vec3(.82,.83,.85);
 if(m<2.5){vec3 z=n.y>.5?b*.8*(.8+.35*gr(v*2.)):e*.75;vec2 w=v/.2,k=abs(fract(w)-.5)*.2,k2=abs(fract(w+vec2(.13,.1))-.5)*.2;float q=max(fwidth(v.x),fwidth(v.y));z*=1.-.5*max(smoothstep(.016+q,.006,k2.x),smoothstep(.016+q,.006,k2.y));float a=max(smoothstep(.009+q,.009-q,k.x),smoothstep(.009+q,.009-q,k.y));return mix(z,vec3(.21,.105,.06)*(.8+.6*gr(v*30.)),a);}
 if(m<3.5)return b;
 float s=gr(v*vec2(3.,22.))*.5+gr(v.yx*vec2(4.,26.))*.5;return vec3(.42,.5,.55)*(.82+.3*s);}
vec3 zem(vec2 p,out float isl){ /* havuz çevresi */
 isl=0.;vec2 k=abs(p)-P.xy;float d=length(max(k,0.))+min(max(k.x,k.y),0.);
 vec3 ci=lin(texture(tC,p*.34).rgb);ci=mix(vec3(dot(ci,vec3(.3,.6,.1))),ci,.62)*vec3(1.05,.92,.8)*(.78+.5*gr(p*.9));
  ci=mix(ci,vec3(.86),smoothstep(.04,.022,abs(d))*.9*(.6+.4*gr(p*14.))*(1.-smoothstep(.0,.2,yer)));if(yer<.002)return ci;
 vec3 to=lin(texture(tE,p*.4).rgb)*vec3(.95,.9,.85)*(.8+.4*gr(p*1.7));{float e=mix(-P.y-1.,1.5,yer);to=mix(to,ci,smoothstep(e-.4,e+.4,d+(gr(p*2.1)-.5)*1.1));}if(dw<=0.)return to;
 vec2 c=p/vec2(.9,.6);c.x+=floor(c.y)*.5;vec2 id=floor(c),q=abs(fract(c)-.5);float fw=max(fwidth(p.x),fwidth(p.y));
 float dz=max(smoothstep(.5-.0045/.9-fw,.5-.001,q.x),smoothstep(.5-.0045/.6-fw,.5-.001,q.y));
 vec3 ta=lin(texture(tT,p*.55+vec2(h1(id),h1(id+7.))).rgb)*(.68+.18*h1(id+3.))*mix(vec3(1.,.96,.88),vec3(1.,.985,.95),h1(id+5.));
 if(d<.36){vec2 a=abs(p);float u2=k.x>k.y?p.y:p.x,j=abs(fract(u2/.9)-.5);ta=lin(texture(tT,p*.62+.3).rgb)*vec3(1.,.955,.88)*(.97-.12*smoothstep(.02,.0,d)+.06*smoothstep(.05,.02,d)*smoothstep(.0,.02,d));dz=smoothstep(.5-.0045/.9-fw,.5-.001,j);if(k.x>0.&&k.y>0.)dz=max(0.,smoothstep(.006+fw,.001,abs(k.x-k.y)));dz=max(dz,1.5*smoothstep(.007+fw,.002,abs(d-.355)));}
 ta*=1.-.42*dz;float s=dw>=1.?1.:sil(p,dw);isl=s;return mix(to,ta,s);}
void main(){
 vec2 n2=(u*2.-1.-sh)*vec2(R.x/R.y,1.);vec3 rd=normalize(C*vec3(n2,f));
 float tz=-ro.y/rd.y;vec3 p=ro+rd*tz;vec3 c;vec3 am=mix(vec3(.36,.45,.58),vec3(.014,.022,.042),gece),su=mix(vec3(1.34,1.24,1.06),vec3(.02,.03,.055),gece);
 vec2 kk=abs(p.xz)-P.xy;float sd=max(kk.x,kk.y),ic=P.w<.004?0.:clamp(.5-sd/max(fwidth(sd),1e-4),0.,1.);vec3 cg=vec3(0);c=vec3(0);float od=length(max(kk,0.));float suy=step(-3.,yl)*step(taban(P.x)+.02,yl);
 if(ic<1.){float is;vec3 al=zem(p.xz,is);float go=pal(p.xz-Ls.xz/Ls.y*0.);
  /* kenar kalınlığı ve simidin yere düşmeyen gölgesi */
  c=al*(su*go*Ls.y*1.02+am);c+=al*gece*(vec3(.1,.34,.4)*suy*exp(-od*1.5)*1.3+vec3(.9,.55,.25)*.0);
  if(P.w>.004)c*=mix(1.,.72,smoothstep(.03,0.,od)*.6);
  float ys=exp(-od*od*30.)*suy*is;c=mix(c,c*.72,ys*.55*(.4+.6*gr(p.xz*7.)));cg=c;
 }
 if(ic>0.){p.xz=clamp(p.xz,-P.xy+.002,P.xy-.002);
  /* havuzun içi */
  vec3 ir=1./rd;float tw=min((sign(rd.x)*P.x-p.x)*ir.x,(sign(rd.z)*P.y-p.z)*ir.z);
  float ty=(yl-p.y)*ir.y;bool sulu=suy>.5&&ty<tw;vec3 o=p,d=rd,sn=vec3(0,1,0);vec3 S0=p;vec2 hh=vec2(0);float fr=0.;vec3 yan=vec3(0);
  if(sulu){S0=p+rd*ty;hh=texture(N,S0.xz/P.xy*.5+.5).xy;sn=normalize(vec3(-hh.x,1,-hh.y));d=refract(rd,sn,.75);o=S0;float c0=1.-max(dot(-rd,sn),0.);fr=.02+.98*pow(c0,5.);vec3 rf=reflect(rd,sn);yan=gok(rf);float dr=max(dot(rf,Ls),0.),sp=pow(dr,700.);yan+=vec3(1.,.97,.9)*(pow(dr,24.)*2.6+pow(dr,7.)*.5)*(1.-gece);fr=min(fr*1.7,1.);yan+=vec3(1.,.95,.85)*sp*60.*(1.-gece)+vec3(.5,.6,.8)*sp*5.*gece;}
  /* duvar, taban, basamak kesişimi */
  vec3 id=1./d;float t=1e5;vec3 n=vec3(0,1,0);vec2 v=vec2(0);
  float tx=(sign(d.x)*P.x-o.x)*id.x,tq=(sign(d.z)*P.y-o.z)*id.z;if(tx<tq){t=tx;n=vec3(-sign(d.x),0,0);}else{t=tq;n=vec3(0,0,-sign(d.z));}
  float eg=S2/(2.*P.x)*P.w,y0=-P.z*P.w-eg*P.x;/* y = y0 - eg*x */ float tf=(y0-eg*o.x-o.y)/(d.y+eg*d.x);if(tf>0.&&tf<t){t=tf;n=normalize(vec3(eg,1,0));}
  for(int i=0;i<3;i++){float ys=-(.32+.3*float(i))*P.w,xe=-P.x+BG*float(i+1);float ta=(ys-o.y)*id.y;if(ta>0.&&ta<t&&o.x+d.x*ta<xe){t=ta;n=vec3(0,1,0);}float tb=(xe-o.x)*id.x;if(tb>0.&&tb<t&&o.y+d.y*tb<ys){t=tb;n=vec3(1,0,0);}}
  vec3 Q=o+d*t;v=n.y>.5?Q.xz:abs(n.x)>.5?Q.zy:Q.xy;
  float s=sil(Q.xz+Q.y*.4,wp);vec3 al=wp>=1.?icy(MB,v,n,Q):wp<=0.?icy(MA,v,n,Q):s>.5?icy(MB,v,n,Q):icy(MA,v,n,Q);
  if(MB>4.5&&n.y>.5&&Q.x<-P.x+BG*3.){float e=mod(Q.x+P.x,BG);al*=1.-.5*smoothstep(BG-.05,BG-.045,e);}
  /* güneş: su altında kırılmış yön, kenar gölgesi */
  bool alt=suy>.5&&Q.y<yl;vec3 L=alt?-Lr:Ls;vec2 s1=alt?Q.xz-Lr.xz*((Q.y-yl)/Lr.y):Q.xz;float ta2=alt?-yl:-Q.y;vec2 s2=s1+Ls.xz/Ls.y*ta2;
  vec2 ke=P.xy-abs(s2);float go=smoothstep(-.02,.05,min(ke.x,ke.y))*pal(s2);float ks=1.,yo=alt?length(Q-vec3(s1.x,yl,s1.y)):0.;
  if(alt){ks=kos(s1);ks=mix(ks,1.,yos*.85);go*=siGol(s1);}
  /* köşe koyuluğu */
  float ao=1.;{float du=min(P.x-abs(Q.x),P.y-abs(Q.z)),yt=Q.y-taban(Q.x);ao=n.y>.5?mix(.62,1.,smoothstep(0.,.55,du)):mix(.7,1.,smoothstep(0.,.5,yt));if(!alt)ao*=mix(1.,.55,smoothstep(0.,1.6,-Q.y));}
  vec3 E=su*max(dot(n,L),0.)*go*ks+am*ao*1.15+(alt?vec3(.05,.12,.14)*ao*(1.-gece):vec3(0));
  if(gece>.01&&suy>.5)E+=lambaL(Q,n)*gece*(.62+.38*min(kos(Q.xz+n.xz*.2),2.2))*1.9;
  c=al*E;
  if(alt){vec3 kb=vec3(.42,.075,.035)+yos*vec3(1.25,.5,1.5);float vy=length(Q-o)*(sulu?1.:0.);c*=exp(-kb*(vy+yo*(1.-gece)*.8));
   vec3 sc=mix(vec3(.0,.105,.15),vec3(.075,.12,.018),min(yos*1.6,1.))*mix(1.,.05,gece);c+=sc*(1.-exp(-vy*(.22+yos*2.2)));
   if(gece>.01){vec3 vg=vec3(0);for(int i=0;i<3;i++){vec3 l=vec3((float(i)-1.)*P.x*.66,-.62,-P.y+.04)-o;float a=clamp(dot(l,d),0.,vy);float m2=dot(l-d*a,l-d*a);vg+=.022/(.012+m2)*exp(-a*.3);}c+=vg*vec3(.55,.95,1.)*gece*.5*(1.-yos*.5);}
   /* yosun tutan yüzey */
   }
  if(yos>.01&&MB>4.5)c=mix(c,c*vec3(.55,.62,.3),yos*smoothstep(.35,.75,gr(v*3.)+yos*.25)*.8);
  if(sulu){c=mix(c,yan,fr);float cz=smoothstep(.028,.0,min(P.x-abs(S0.x),P.y-abs(S0.z)));c*=1.-.4*cz;}
  else if(dw>.5&&!sulu)c*=mix(1.,.45,smoothstep(-.075,-.01,Q.y));
  if(yos>.02&&sulu){float kp=gr(S0.xz*2.2+T*.03)*.6+gr(S0.xz*7.)*.4;c=mix(c,vec3(.10,.15,.035)*(su*.55+am),smoothstep(1.02-yos*.42,1.12-yos*.42,kp)*.75);}
 }
 c=mix(cg,c,ic);
 /* simit */
 if(si.w>.01){vec3 q=ro-si.xyz;float b=dot(q,rd),rr=si.w*1.4,D=b*b-dot(q,q)+rr*rr;if(D>0.){float t=-b-sqrt(D),e=-b+sqrt(D);bool v=false;for(int i=0;i<26;i++){float s=tor(ro+rd*t);if(s<.0025){v=true;break;}t+=s*.92;if(t>e)break;}
  vec3 h=ro+rd*t;if(v&&h.y>yl-.012){vec3 z=h-si.xyz;vec2 w=normalize(z.xz)*si.w;vec3 n=normalize(z-vec3(w.x,0,w.y));float a=atan(z.z,z.x)+T*.05,bn=fract(a/6.2832*4.);float px=.012;float kr=smoothstep(.0,px,bn)*smoothstep(.5+px,.5,bn);
   vec3 al=mix(vec3(.78,.77,.74),vec3(.8,.055,.02),kr);al*=1.-.18*smoothstep(.02,.0,abs(abs(bn-.25)-.25));float di=max(dot(n,Ls),0.),so=smoothstep(-.02,.25,h.y-yl);
   vec3 rf=reflect(rd,n);float fr=.04+.96*pow(1.-max(dot(-rd,n),0.),5.);vec3 al2=al*(su*di*pal(h.xz)+am*(.55+.45*n.y)*mix(.6,1.,so)+vec3(.06,.2,.24)*(1.-n.y)*.5*(1.-gece)+vec3(.1,.5,.6)*gece*(1.-n.y)*.4);al2+=al*vec3(.3,.05,.02)*(1.-gece)*.25;c=mix(al2*.82,gok(vec3(rf.x,abs(rf.y),rf.z)),fr*.42);c+=pow(max(dot(rf,Ls),0.),180.)*2.2*(1.-gece);}}}
 c*=ayd;c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));c+=(h1(gl_FragCoord.xy+fract(T))-.5)/255.;O=vec4(c,1);}`);
/* geometri */
var qb=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,qb);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
var GX=230,GZ=120,kv=new Float32Array((GX+1)*(GZ+1)*2),ki=new Uint32Array(GX*GZ*6),i,j,n=0;for(j=0;j<=GZ;j++)for(i=0;i<=GX;i++){kv[n++]=i/GX*2-1;kv[n++]=j/GZ*2-1}n=0;for(j=0;j<GZ;j++)for(i=0;i<GX;i++){var a=j*(GX+1)+i,b=a+GX+1;ki[n++]=a;ki[n++]=a+1;ki[n++]=b;ki[n++]=a+1;ki[n++]=b+1;ki[n++]=b}
var kb=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,kb);g.bufferData(g.ARRAY_BUFFER,kv,g.STATIC_DRAW);var ib=g.createBuffer();g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,ib);g.bufferData(g.ELEMENT_ARRAY_BUFFER,ki,g.STATIC_DRAW);g.enableVertexAttribArray(0);
function hed(w,h){var t=g.createTexture(),b=g.createFramebuffer();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA16F,w,h,0,g.RGBA,g.HALF_FLOAT,null);[g.TEXTURE_MIN_FILTER,g.TEXTURE_MAG_FILTER].forEach(function(k){g.texParameteri(g.TEXTURE_2D,k,g.LINEAR)});[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T].forEach(function(k){g.texParameteri(g.TEXTURE_2D,k,g.CLAMP_TO_EDGE)});g.bindFramebuffer(g.FRAMEBUFFER,b);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);g.clearColor(0,0,0,1);g.clear(g.COLOR_BUFFER_BIT);return{t:t,b:b,w:w,h:h}}
function sil(h){if(h){g.deleteTexture(h.t);g.deleteFramebuffer(h.b)}}
function dokuT(im,rgb){var t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);if(im)g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);else g.texImage2D(g.TEXTURE_2D,0,g.RGBA,1,1,0,g.RGBA,g.UNSIGNED_BYTE,new Uint8Array(rgb));if(im){g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);if(an)g.texParameterf(g.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,g.getParameter(an.MAX_TEXTURE_MAX_ANISOTROPY_EXT)))}else g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.NEAREST);return t}
function mozDoku(){var c=document.createElement('canvas'),n=48,b=1024;c.width=c.height=b;var x=c.getContext('2d'),q=b/n,s=9;function r(){s=(s*16807)%2147483647;return s/2147483647}x.fillStyle='rgb(128,0,0)';x.fillRect(0,0,b,b);for(var i=0;i<n;i++)for(var j=0;j<n;j++){x.fillStyle='rgb('+(r()*255|0)+',255,'+(r()*255|0)+')';x.beginPath();var o=q*.07;x.roundRect?x.roundRect(i*q+o,j*q+o,q-2*o,q-2*o,q*.14):x.rect(i*q+o,j*q+o,q-2*o,q-2*o);x.fill()}return dokuT(c)}
var TX={M:mozDoku(),tT:dokuT(0,[222,216,204,255]),tE:dokuT(0,[132,110,87,255]),tB:dokuT(0,[170,170,166,255]),tC:dokuT(0,[60,120,40,255]),tP:dokuT(0,[255,255,255,255])},bek={};
function yuk(k){if(bek[k]||!dok[k])return;bek[k]=1;var m=new Image();m.onload=function(){(m.decode?m.decode():Promise.resolve()).then(function(){if(g.isContextLost())return;g.deleteTexture(TX[k]);TX[k]=dokuT(m);if(k=='tP'){g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE)}bek[k]=2;mot.yeni=1}).catch(function(){})};m.src=dok[k]}
var A=null,B=null,Nn=null,Kk=null,bo='';
function boy(){var nx=Math.min(330,Math.round(S.L*27)),nz=Math.min(230,Math.round(S.W*27)),k=nx+'x'+nz;if(k==bo)return;bo=k;[A,B,Nn,Kk].forEach(sil);A=hed(nx,nz);B=hed(nx,nz);Nn=hed(Math.min(512,nx*2),Math.min(384,nz*2));Kk=hed(Math.min(720,nx*3),Math.min(512,nz*3))}
function tam(h){g.bindFramebuffer(g.FRAMEBUFFER,h?h.b:null);g.viewport(0,0,h?h.w:cv.width,h?h.h:cv.height);g.bindBuffer(g.ARRAY_BUFFER,qb);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0)}
function ucgen(){g.drawArrays(g.TRIANGLES,0,3)}
var Ls=[.42,1,.34],l=Math.hypot(.42,1,.34);Ls=Ls.map(function(x){return x/l});var se=.75,co=Ls[1],k2=Math.sqrt(1-se*se*(1-co*co)),Lr=[-Ls[0]*se,-k2,-Ls[2]*se];
var mot={g:g,yuk:yuk,geldi:function(k){return bek[k]==2},Ls:Ls,
 damla:function(x0,z0,x1,z1,r,gu){if(!A)return;var a=S.L/2,b=S.W/2;tam(B);pD.kur({s:A.t,d:[1/A.w,1/A.h],v:[x0/a*.5+.5,z0/b*.5+.5,x1/a*.5+.5,z1/b*.5+.5],gu:gu,r:r/S.W,as:S.L/S.W,son:1});ucgen();var t=A;A=B;B=t},
 adim:function(){boy();tam(B);pD.kur({s:A.t,d:[1/A.w,1/A.h],son:0});ucgen();var t=A;A=B;B=t},
 ciz:function(){boy();var a=S.L/2,b=S.W/2,P=[a,b,S.d1,S.kaz],o={P:P,S2:S.d2-S.d1,yl:S.yl,T:S.T,dg:S.dg,Ls:Ls,Lr:Lr};
  if(S.yl>-S.d2){tam(Nn);pN.kur(Object.assign({s:A.t,d:[1/A.w,1/A.h]},o));ucgen();
   if(S.gece<.999||S.yl>-9){g.bindFramebuffer(g.FRAMEBUFFER,Kk.b);g.viewport(0,0,Kk.w,Kk.h);g.clearColor(0,0,0,1);g.clear(g.COLOR_BUFFER_BIT);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE);g.bindBuffer(g.ARRAY_BUFFER,kb);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);pK.kur(Object.assign({N:Nn.t},o));g.drawElements(g.TRIANGLES,ki.length,g.UNSIGNED_INT,0);g.disable(g.BLEND)}}
  tam(null);pS.kur(Object.assign({},o,{R:[cv.width,cv.height],N:Nn.t,K:Kk.t},TX,S.u));ucgen()}};
return mot}
