/* park: sürücü kursu. Tepeden sokak; arabaların boya görüntüsü + yükseklik haritası var, güneş ve gölge canlı hesaplanır. Araba gerçek dönüş çemberiyle gider, "hoca" her durumdan park yolunu bulur */
var PV='attribute vec2 p;varying vec2 q;void main(){q=p*.5+.5;gl_Position=vec4(p,0.,1.);}',
PF='precision highp float;varying vec2 q;uniform sampler2D zem,gol,aga,boya,veri;uniform vec4 V,A;uniform vec4 car[4];uniform vec4 ciz[7];uniform vec4 bay;uniform vec4 hal;uniform vec4 isk;uniform float dl,yol;\n'+
'const vec3 S=vec3(.6188,.3593,.6986);\n'+
'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}\n'+
'float gr(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n'+
'vec2 yer(vec4 c,vec2 w){vec2 d=w-c.xy;float a=cos(c.z),b=sin(c.z);return vec2(a*d.x+b*d.y,-b*d.x+a*d.y);}\n'+
'vec2 uv(float t,vec2 l){return vec2(l.x/4.8+.5,(t+.5-l.y/2.4)/4.);}\n'+
/* güneşe doğru yürü: yükseklik haritasına çarpıyor mu */
'float gol1(vec4 c,vec2 w,float z){vec2 o=yer(c,w);if(abs(o.x)>4.2||abs(o.y)>3.2)return 0.;vec2 s=yer(vec4(0.,0.,c.z,0.),S.xy/S.z);float m=0.,dz=.03;for(int i=0;i<15;i++){vec2 l=o+s*dz;if(abs(l.x)<2.38&&abs(l.y)<1.18){float H=texture2D(veri,uv(c.w,l)).b*2.;m=max(m,clamp((H-z-dz)/(.035+dz*.03),0.,1.));}dz+=.112;if(z+dz>1.86)break;}return m;}\n'+
'float kut(vec2 p,vec4 r){vec2 d=abs(p-r.xy)-r.zw;return length(max(d,0.))+min(max(d.x,d.y),0.);}\n'+
'float iz(vec2 l,vec2 t,float R,float yn,float U){vec2 c=vec2(-1.27,R),a=l-c,b=t-c;float r=length(b),d=abs(length(a)-r);float k=atan(b.x*a.y-b.y*a.x,dot(a,b))*r*sign(R)*yn;return (1.-smoothstep(.022,.045,d))*step(0.,k)*(1.-smoothstep(U*.35,U,k));}\n'+
'float nok(vec2 l,vec2 p,float r){vec2 d=vec2(l.x-p.x,abs(l.y)-p.y);return exp(-dot(d,d)/(r*r));}\n'+
'void main(){vec2 w=V.xy+q*V.zw;vec2 zu=vec2((w.x-A.x)/A.y,(7.5-w.y)/15.);vec3 Z=texture2D(zem,zu).rgb;Z=pow(Z,vec3(2.2));float z=0.;vec3 N=vec3(0.,0.,1.),c;\n'+
/* çizgiler */
'float cz=0.;for(int i=0;i<7;i++)cz=max(cz,1.-smoothstep(0.,.018,kut(w,ciz[i])));float as=gr(w*31.)*.5+gr(w*83.)*.5;cz*=smoothstep(.16,.42,as+.16*gr(w*3.));Z=mix(Z,vec3(.80,.80,.77)*(.80+.25*as),cz*.93);\n'+
'float bi=1.-smoothstep(-.02,.02,kut(w,bay));Z=mix(Z,Z*.55+hal.rgb*.42,bi*hal.a);\n'+
/* araba altı: temas gölgesi ve ön teker */
'float ao=0.,st=0.;for(int i=0;i<4;i++){vec2 l=yer(car[i],w);if(abs(l.x)<2.38&&abs(l.y)<1.18)ao=max(ao,texture2D(boya,uv(car[i].w,l),4.6).a);}\n'+
'vec2 L=yer(car[0],w);float tk=0.;{vec2 t=vec2(L.x-1.28,abs(L.y)-.745);t=vec2(L.x-1.28,L.y-sign(L.y)*.745);float a=cos(dl),b=sin(dl);t=vec2(a*t.x+b*t.y,-b*t.x+a*t.y);tk=1.-smoothstep(-.01,.012,kut(t,vec4(0.,0.,.285,.088)));}\n'+
'vec4 K=vec4(0.);float T=0.;for(int i=0;i<4;i++){vec2 l=yer(car[i],w);if(abs(l.x)<2.39&&abs(l.y)<1.19){vec4 k=texture2D(boya,uv(car[i].w,l));if(k.a>K.a){K=k;vec3 v=texture2D(veri,uv(car[i].w,l)).rgb;vec2 n=v.rg*2.-1.;float a=cos(car[i].z),b=sin(car[i].z);N=vec3(a*n.x-b*n.y,b*n.x+a*n.y,0.);z=v.b*2.;T=float(i);}}}\n'+
'float al=smoothstep(.25,.85,K.a);if(al<.5){z=0.;}N.z=sqrt(max(.02,1.-dot(N.xy,N.xy)));\n'+
'vec2 pg=w-S.xy/S.z*z;float s=texture2D(gol,vec2((pg.x+21.5)/28.5,(7.5-pg.y)/15.)).r;for(int i=0;i<4;i++)s*=1.-gol1(car[i],w,z+.012*step(.5,al));\n'+
'vec3 gk=vec3(.215,.250,.325);c=Z*mix(gk,vec3(1.),s)*(1.-.62*smoothstep(.02,.9,ao));\n'+
'if(tk>0.&&al<.98)c=mix(c,vec3(.018)*(.6+.8*s),tk);\n'+
/* geri görüş çizgileri */
'if(yol!=0.){float R=2.55/tan(abs(dl)<.004?.004:dl),x=yol>0.?1.28:-1.27;float g=max(iz(L,vec2(x,.74),R,sign(yol),abs(yol)),iz(L,vec2(x,-.74),R,sign(yol),abs(yol)));c=mix(c,vec3(1.,.70,.045),g*.95);}\n'+
'if(al>0.){vec3 k=pow(K.rgb/max(K.a,.01),vec3(2.2));float nl=max(0.,dot(N,S));vec3 H=normalize(S+vec3(0.,0.,1.));float nh=max(0.,dot(N,H));float cm=smoothstep(.05,.012,dot(k,vec3(.33)));vec3 r=k*(.62+1.75*nl*s*vec3(1.,.95,.87))+vec3(1.,.96,.88)*s*(pow(nh,1400.)*2.6+pow(nh,90.)*.055*(1.-cm*.5));r*=1.-.10*(1.-s);\n'+
'if(T<.5){float kr=step(k.g*2.2,k.r)*step(L.x,-1.4)*step(.45,abs(L.y));r+=isk.x*kr*vec3(1.5,.10,.08)*(.4+k.r*2.);r+=isk.y*vec3(1.6,1.6,1.5)*nok(L,vec2(-1.93,.57),.05);vec3 am=vec3(1.9,.62,.04);float yn=isk.z;r+=isk.w*am*step(0.,L.y*yn)*(nok(L,vec2(1.83,.775),.055)+nok(L,vec2(-1.62,.845),.055)+nok(L,vec2(.735,1.02),.045));}\n'+
'c=mix(c,r,al);}\n'+
'if(al<.5){float b=0.;c+=isk.x*vec3(.20,.008,.006)*nok(L,vec2(-2.25,.55),.42);c+=isk.y*vec3(.16)*nok(L,vec2(-2.35,.5),.42);c+=isk.w*vec3(.22,.075,.004)*step(0.,L.y*isk.z)*(nok(L,vec2(1.95,1.0),.30)+nok(L,vec2(-1.7,1.05),.30));}\n'+
/* ağaçlar */
'vec2 au=vec2((w.x-.4)/6.6,(7.5-w.y)/15.);if(au.x>0.&&au.x<1.){vec4 a=texture2D(aga,au);c=c*(1.-a.a)+pow(a.rgb/max(a.a,.02),vec3(2.2))*a.a;}\n'+
'c=pow(1.-exp(-c*A.z),vec3(1./2.2));c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.10);gl_FragColor=vec4(c+(h(q*917.)-.5)/255.,1.);}';
function parkKur(o){var c=o.tuval,g=c.getContext('webgl',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!g)return null;
 var Q=g.createProgram(),L={},n=0,qx=1,kos=0,gor=1,son=0,DB=2.55,MX=.615,KR=DB/Math.tan(MX),PI=Math.PI,VW,A=null,se=0,sb=0;
 function der(t,s){var q=g.createShader(t);g.shaderSource(q,s);g.compileShader(q);if(!g.getShaderParameter(q,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(q));g.attachShader(Q,q)}
 der(g.VERTEX_SHADER,PV);der(g.FRAGMENT_SHADER,PF);g.linkProgram(Q);if(!g.getProgramParameter(Q,g.LINK_STATUS))throw Error(g.getProgramInfoLog(Q));g.useProgram(Q);
 function u(a){return a in L?L[a]:(L[a]=g.getUniformLocation(Q,a))}
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(Q,0,'p');g.vertexAttribPointer(g.getAttribLocation(Q,'p'),2,g.FLOAT,false,0,0);g.enableVertexAttribArray(g.getAttribLocation(Q,'p'));
 var ek=o.kucuk?'-t':'-g',GX=o.kucuk?[-14.5,18]:[-21.5,28.5];
 ['zem','gol','aga','boya','veri'].forEach(function(a,j){g.uniform1i(u(a),j);var m=new Image();m.decoding='async';m.onload=function(){g.activeTexture(g.TEXTURE0+j);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,j==2||j==3);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,m);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);if(j!=4)g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,j!=4?g.LINEAR_MIPMAP_LINEAR:g.LINEAR);
  if(++n==5){boy();ciz();requestAnimationFrame(function(){c.classList.add('hzr')})}};m.src=o.kok+['zemin'+ek,'golge','agac','araba'+ek,'veri'][j]+'.webp'});
 g.uniform4f(u('A'),GX[0],GX[1],1.55,0);
 function boy(tam){var w=c.clientWidth,h=c.clientHeight,d=Math.min(window.devicePixelRatio||1,2),b=innerWidth<761?620000:1300000,s=tam===9?1:Math.min(d,Math.sqrt(b*qx/(w*h)));if(!w||!h)return;c.width=Math.max(2,Math.round(w*s));c.height=Math.max(2,Math.round(h*s));g.viewport(0,0,c.width,c.height);
  var o1=o.kucuk?Math.max(h/12.3,w/17.6):Math.max(h/13.8,w/28.5),W=w/o1,H=h/o1,X=(o.kucuk?3.1:B?3.2:7)-W;if(X<GX[0])X=GX[0];VW=[X,7.5-H,W,H];g.uniform4f(u('V'),VW[0],VW[1],W,H);if(n==5)ciz()}
 /* --- sahneler: arabalar [x,y,yön,tip] (tip 1 hatchback, 2 sedan, 3 hafif ticari) */
 var UC={0:[2.08,-1.98,.88],1:[2.08,-1.98,.88],2:[2.16,-2.275,.885],3:[1.98,-2.295,.902]},SH=[
  {phi:PI/2,bas:[-3.62,3.86,PI/2],ob:[[-1.12,5.42,PI/2,2],[-1.10,-5.62,PI/2,3],[-1.1,-40,PI/2,1]],cz:[[-2.24,0,.055,7.6],[-1.12,2.86,1.12,.055],[-1.12,-3.40,1.12,.055],[-5.75,-6.2,.06,1.2],[-5.75,-1.8,.06,1.2],[-5.75,2.6,.06,1.2],[-5.75,7,.06,1.2]],bay:[-1.12,-.27,1.06,3.07],x:-1.12,y:[-2.7,-.75],yn:-1},
  {phi:PI,bas:[-7.35,1.75,PI/2],ob:[[-2.35,2.15,PI,1],[-2.75,-3.35,0,2],[-2.5,4.9,PI,3]],cz:[[-2.6,.78,2.5,.055],[-2.6,-1.98,2.5,.055],[-2.6,3.54,2.5,.055],[-2.6,-4.74,2.5,.055],[-2.6,6.3,2.5,.055],[-9.7,-3.4,.06,1.2],[-9.7,2.6,.06,1.2]],bay:[-2.6,-.60,2.44,1.32],y:-.60,x:[-1.13,-.86],yn:-1}],B=0;
 function hat(t){var a=UC[t],i=a[0],r=a[1],k=a[2];return[[i,.30],[i-.10,.62],[i-.38,k-.05],[i-.8,k],[.3,k],[-1.3,k],[r+.30,k-.05],[r+.07,.62],[r,.30],[r,-.30],[r+.07,-.62],[r+.30,.05-k],[-1.3,-k],[.3,-k],[i-.8,-k],[i-.38,.05-k],[i-.10,-.62],[i,-.30]]}
 function don(P,x,y,a){var k=Math.cos(a),s=Math.sin(a);return P.map(function(p){return[x+k*p[0]-s*p[1],y+s*p[0]+k*p[1]]})}
 var OH=hat(0).map(function(p){return[p[0]+1.27,p[1]]}),AY=[[1.99,1.05],[1.99,-1.05]],OB=[],s0,D,G=0,v=0,sr=0,bit=0,oto=0,plan=null,pi=0,kal=0,kl=0,sur=0,man=0,yo=0,bay=0,bas1=0,ses=0,hap=null,pz=0,carp=0;
 function icte(P,x,y){var r=0;for(var i=0,j=P.length-1;i<P.length;j=i++)if((P[i][1]>y)!=(P[j][1]>y)&&x<(P[j][0]-P[i][0])*(y-P[i][1])/(P[j][1]-P[i][1])+P[i][0])r=!r;return r}
 function uz(P,x,y){var m=1e9;for(var i=0,j=P.length-1;i<P.length;j=i++){var a=P[j],b=P[i],dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)));m=Math.min(m,Math.hypot(x-a[0]-dx*t,y-a[1]-dy*t))}return m}
 /* en yakın engele uzaklık; içine girerse eksi */
 function bosluk(s){var P=don(OH,s[0],s[1],s[2]),M=don(AY,s[0],s[1],s[2]),m=9,i,k;for(k=0;k<OB.length;k++){var O=OB[k];if(Math.hypot(O.x-s[0],O.y-s[1])>6)continue;for(i=0;i<P.length;i++){if(icte(O.P,P[i][0],P[i][1]))return -1;m=Math.min(m,uz(O.P,P[i][0],P[i][1]))}for(i=0;i<O.P.length;i++){if(icte(P,O.P[i][0],O.P[i][1]))return -1;m=Math.min(m,uz(P,O.P[i][0],O.P[i][1]))}for(i=0;i<2;i++){if(icte(O.P,M[i][0],M[i][1]))return -1;m=Math.min(m,uz(O.P,M[i][0],M[i][1]))}}return m}
 function bordur(s){var k=Math.cos(s[2]),z=Math.sin(s[2]),m=-9;[[0,.80],[0,-.80],[DB,.80],[DB,-.80],[-.28,.80],[-.28,-.80],[DB+.28,.80],[DB+.28,-.80]].forEach(function(p){m=Math.max(m,s[0]+k*p[0]-z*p[1])});return -m}
 function git(s,d,ds){var k=Math.tan(d)/DB,t=s[2];if(Math.abs(k)<1e-5)return[s[0]+Math.cos(t)*ds,s[1]+Math.sin(t)*ds,t];var e=t+ds*k;return[s[0]+(Math.sin(e)-Math.sin(t))/k,s[1]-(Math.cos(e)-Math.cos(t))/k,e]}
 function tamam(s){var h=SH[B];if(Math.abs(s[2]-h.phi)>.085)return 0;return B?Math.abs(s[1]-h.y)<.26&&s[0]>h.x[0]-.12&&s[0]<h.x[1]+.12:Math.abs(s[0]-h.x)<.24&&s[1]>h.y[0]&&s[1]<h.y[1]}
 function temiz_(s,P){for(var i=0;i<P.length;i++){var m=Math.max(1,Math.ceil(Math.abs(P[i][1])/.14));for(var j=1;j<=m;j++){var a=git(s,P[i][0]*MX,P[i][1]*j/m);if(bosluk(a)<.05||bordur(a)<.03||a[1]>9.5||a[1]<-9.5||a[0]<-13)return 0}s=git(s,P[i][0]*MX,P[i][1])}return 1}
 /* hoca: bir hazırlık hareketi + iki yay (paralel) ya da yay + düz (dik) */
 function ara(s){var h=SH[B],C=[],i,j,k,a,b,s1,s2,s3,e;[0,-1,1].forEach(function(d1){for(i=-14;i<=22;i++){var l=i*.25;if(d1&&!i)continue;s1=git(s,d1*MX,l);var pr=Math.abs(l)*.8+(i?1.4:0)+(d1?.7:0);if(tamam(s1)&&i)C.push([pr-3,[[d1,l]]]);
   if(!B){for(a=0;a<=5.6;a+=.14){s2=git(s1,-MX,-a);b=(s2[2]-h.phi)*KR;if(b<0||b>5.6)continue;s3=git(s2,MX,-b);if(Math.abs(s3[0]-h.x)>.13||s3[1]<h.y[0]+.1||s3[1]>h.y[1]-.1)continue;C.push([pr+a*.2+Math.abs(s3[0]-h.x)*5+Math.abs(s3[1]-(h.y[0]+h.y[1])/2)*.8,[[d1,l],[-1,-a],[1,-b]]])}}
   else for(k=-1;k<2;k+=2){b=(h.phi-s1[2])*KR*-k;if(b<0||b>8)continue;s2=git(s1,k*MX,-b);var ge=(h.x[0]+h.x[1])/2-s2[0];if(ge<0||Math.abs(s2[1]-h.y)>.14)continue;C.push([pr+Math.abs(s2[1]-h.y)*5,[[d1,l],[k,-b],[0,-ge]]])}}});
  C.sort(function(a,b){return a[0]-b[0]});for(i=0;i<C.length&&i<160;i++){var P=C[i][1].filter(function(p){return Math.abs(p[1])>.03});if(temiz_(s,P))return P}return null}
 function hesap(){plan=ara(s0);pi=0;kal=plan&&plan[0]?Math.abs(plan[0][1]):0;bay=0}
 function kur(i,sus){B=i;var h=SH[i];OB=h.ob.map(function(b){return{x:b[0],y:b[1],a:b[2],t:b[3],P:don(hat(b[3]),b[0],b[1],b[2])}});s0=h.bas.slice();D=0;sr=0;v=0;G=0;bit=0;oto=0;kl=0;sur=0;man=0;yo=0;bas1=0;carp=0;pz=0;g.uniform4fv(u('ciz[0]'),[].concat.apply([],h.cz));g.uniform4fv(u('bay'),h.bay);hesap();if(o.simit)o.simit(0);if(!sus)haber(1);ciz();iste()}
 function ist(){return plan&&plan[pi]?plan[pi]:null}
 /* sayfaya söyle: ne yapmalı */
 function haber(z){var p=ist(),k;if(bit)k='bitti';else if(carp==1)k='araba';else if(carp==2)k='bordur';else if(!p)k='cik';else if(Math.abs(D/MX-p[0])>(p[0]?.10:.05))k=p[0]>0?'sol':p[0]<0?'sag':'duz';else k=p[1]<0?'geri':'ileri';if(z||k!=hap){hap=k;o.durum(k,{kl:kl,oto:oto,sn:sur,man:man,kb:Math.round((bordur(s0)-.02)*100),bos:Math.round(bosluk(s0)*100)})}}
 function ciz(){if(n<5||!VW)return;var k=Math.cos(s0[2]),z=Math.sin(s0[2]),P=[s0[0]+k*1.27,s0[1]+z*1.27,s0[2],0];OB.forEach(function(b){P.push(b.x,b.y,b.a,b.t)});while(P.length<16)P.push(0,-90,0,1);g.uniform4fv(u('car[0]'),P);g.uniform1f(u('dl'),D);var p=ist(),yn=v<-.02||G<0?-1:v>.02||G>0?1:p?Math.sign(p[1]):0;g.uniform1f(u('yol'),bit||o.sade?0:yn*(yn<0?4.2:3));
  var fr=(!G||kl)&&bas1&&!bit?1:0,sn=!bit&&bas1&&(performance.now()/420|0)%2?1:0;g.uniform4f(u('isk'),fr,yn<0&&bas1&&!bit?1:0,SH[B].yn,sn);var t=bit?Math.min(1,(performance.now()-pz)/500):0;g.uniform4f(u('hal'),bit?.10:.9,bit?.62:.62,bit?.28:.10,bit?.75*t:.16);g.drawArrays(g.TRIANGLES,0,3)}
 function bitir(){bit=1;v=0;G=0;oto=0;pz=performance.now();haber(1);bip2()}
 function adim(dt){var p=ist();
  if(oto&&!bit){if(!p){hesap();p=ist();if(!p){oto=0;haber(1);return}}var hd=-p[0];if(Math.abs(sr-hd)>.002){var q=dt*1.05;sr+=Math.max(-q,Math.min(q,hd-sr));G=0;if(o.simit)o.simit(sr)}else{G=p[1]<0?-1:1;kl=0}}
  D+=Math.max(-dt*2.6,Math.min(dt*2.6,-sr*MX-D));
  var hv=kl||bit?0:G*(oto?1.75:1.05),iv=hv?(oto?2.4:1.7):5;v+=Math.max(-iv*dt,Math.min(iv*dt,hv-v));
  if(Math.abs(v)>.001&&!bit){var ds=v*dt,y=git(s0,D,ds),b=bosluk(y),r=bordur(y);if(yo&&Math.sign(ds)!=yo)man++;yo=Math.sign(ds);
   if(b<.03||r<.005){/* yaklaşırken dur, uzaklaşırken izin ver */if((b<.03&&b<=bosluk(s0))||(r<.005&&r<=bordur(s0))){v=0;kl=1;carp=b<.03?1:2;oto=0;hesap();haber(1);return}}carp=0;
   s0=y;if(!oto||1)sur+=dt;
   if(p&&Math.abs(D/MX-p[0])<.14&&Math.sign(ds)==Math.sign(p[1])){kal-=Math.abs(ds);if(kal<=0){pi++;v=0;if(plan[pi])kal=Math.abs(plan[pi][1]);if(!oto){kl=1}if(!plan[pi]){if(tamam(s0))return bitir();hesap()}haber(1)}}
   else bay=1;
   if(tamam(s0)&&Math.abs(D)<MX*1.01&&(!p||pi>=plan.length-1)&&(kal<.05||bay)){v=0;return bitir()}}
  if(bay&&(Math.abs(v)<.02||(sb+=dt)>.35)){sb=0;hesap()}
  haber()}
 function bip(){if(!A||!se||bit||!(v<-.05))return;var b=Math.min(bosluk(s0),B?bordur(s0)+.1:9);if(b>1.1)return;var t=A.currentTime;if(t<ses)return;ses=t+(b<.22?.10:.10+b*.42);var x=A.createOscillator(),y=A.createGain();x.frequency.value=1180;y.gain.setValueAtTime(0,t);y.gain.linearRampToValueAtTime(.09,t+.006);y.gain.setValueAtTime(.09,t+.06);y.gain.linearRampToValueAtTime(0,t+.075);x.connect(y).connect(A.destination);x.start(t);x.stop(t+.09)}
 function bip2(){if(!A||!se)return;[660,880].forEach(function(f,i){var t=A.currentTime+i*.13,x=A.createOscillator(),y=A.createGain();x.type='triangle';x.frequency.value=f;y.gain.setValueAtTime(0,t);y.gain.linearRampToValueAtTime(.12,t+.01);y.gain.exponentialRampToValueAtTime(.001,t+.35);x.connect(y).connect(A.destination);x.start(t);x.stop(t+.4)})}
 var yv=0,ya=0;function don_(t){kos=0;if(!gor||document.hidden)return;var dt=Math.min(.05,(t-(son||t))/1000);son=t;var a=performance.now(),i;for(i=0;i<2;i++)adim(dt/2);bip();ciz();
  /* yavaş telefonda çözünürlük kendiliğinden iner */if(dt>0){yv+=dt;ya++;if(ya==40){if(yv/ya>.030&&qx>.42){qx*=.78;boy()}yv=ya=0}}
  if(oto||G||Math.abs(v)>.001||Math.abs(-sr*MX-D)>.0005||(bit&&t-pz<700)||(bas1&&!bit))iste();else son=0}
 function iste(){if(!kos&&gor&&n==5){kos=1;requestAnimationFrame(don_)}}
 new IntersectionObserver(function(e){gor=e[0].isIntersecting;son=0;if(!gor){G=0}iste()}).observe(c);document.addEventListener('visibilitychange',function(){son=0;iste()});addEventListener('resize',function(){boy()});kur(0,1);
 return{boy:boy,sec:function(i){kur(i);if(!o.kucuk)boy()},bas:function(){kur(B)},dir:function(x){if(bit)return;oto=0;bas1=1;sr=Math.max(-1,Math.min(1,x));haber();iste()},gaz:function(x){if(bit)return;oto=0;if(!x||x!=G)kl=0;G=x;if(x){bas1=1;carp=0}haber(1);iste()},oto:function(b){if(b&&(bit||!ara(s0)))kur(B);oto=b?1:0;G=0;kl=0;bas1=1;if(b)hesap();haber(1);iste()},ses:function(b){se=b;if(b&&!A){try{A=new(window.AudioContext||window.webkitAudioContext)()}catch(e){}}if(A&&A.state=='suspended')A.resume();if(b)bip2()},bak:function(){return{s:s0.map(function(a){return+a.toFixed(3)}),D:+D.toFixed(3),v:+v.toFixed(2),bit:bit,oto:oto,plan:plan,pi:pi,kal:+kal.toFixed(2),bos:+bosluk(s0).toFixed(2),bor:+bordur(s0).toFixed(2),sr:+sr.toFixed(2),px:c.width+'x'+c.height,qx:qx,h:hap}},koy:function(a){s0=a;hesap();ciz()},ara:ara}}
