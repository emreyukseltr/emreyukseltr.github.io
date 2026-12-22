const fs=require('fs');const set=process.argv[2],[W,H,N]={d:[1920,1080,280],m:[900,1500,210]}[set];
(async()=>{const {g,end}=await require('./c')(set=='d'?8502:8503);const dir=__dirname+'/k_'+set;fs.mkdirSync(dir,{recursive:true});
const sw=set=='d'?256:120,sh=set=='d'?144:200;await g.evaluate(([W,H])=>__R.size(W,H,1),[sw,sh]);
const M=400;const D=await g.evaluate(([M,W,H])=>{let pr=null,o=[0];for(let i=0;i<=M;i++){const c=shot(i/M,W,H),d=c.getContext('2d').getImageData(0,0,W,H).data;if(pr){let s=0;for(let k=0;k<d.length;k+=4)s+=Math.abs(d[k]-pr[k])+Math.abs(d[k+1]-pr[k+1])+Math.abs(d[k+2]-pr[k+2]);o.push(s/(d.length/4*3))}pr=new Uint8ClampedArray(d)}return o},[M,sw,sh]);
const mean=D.reduce((a,b)=>a+b)/M,c=[0];for(let i=1;i<=M;i++)c.push(c[i-1]+1+.9*Math.min(3,D[i]/mean));const T=c[M];let ps=[];for(let k=0;k<N;k++){const t=T*k/(N-1);let i=1;while(i<M&&c[i]<t)i++;ps.push((i-1+(t-c[i-1])/(c[i]-c[i-1]))/M)}
const P=[0,.15,.2,.317,.442,.562,.696,.85,.965,1,.03,.37,.47,.6,.72,.97];for(const p of P){let b=0;ps.forEach((x,i)=>{if(Math.abs(x-p)<Math.abs(ps[b]-p))b=i});ps[b]=p}ps=[...new Set(ps.map(x=>+x.toFixed(5)))].sort((a,b)=>a-b);
fs.writeFileSync(dir+'/p.json',JSON.stringify(ps));console.log(set,ps.length,'toplam fark',T.toFixed(0));
const save=async(name,W,H,k,f)=>{const u=await g.evaluate(f.fn,f.a);fs.writeFileSync(dir+'/'+name+'.png',Buffer.from(u.split(',')[1],'base64'))};
const k=set=='d'?1.35:1.5;await g.evaluate(([W,H,k])=>__R.size(W,H,k),[W,H,k]);
for(let i=0;i<ps.length;i++)await save('f'+String(i).padStart(3,'0'),W,H,k,{fn:([p,W,H])=>shot(p,W,H).toDataURL('image/png'),a:[ps[i],W,H]});
// etkileşim dizileri
const seq=async(n,cnt,p,fn)=>{for(let i=0;i<cnt;i++)await save(n+String(i).padStart(2,'0'),W,H,k,{fn:([p,W,H,n,u])=>{const lt=__R.lt,now=1e6,S=v=>({from:v,to:v,t0:0,d:1,val:v}),e=1-Math.pow(1-u,4);lt.m=S(0);lt.al=S(0);lt.before=S(0);lt.sel='x';lt.impT=lt.whT=-1e9;window.__glow=0;
 if(n=='b')lt.before=S(e);if(n=='v')lt.m=S(e);if(n=='o')lt.al=S(.85*e);if(n=='w')lt.whT=now-1800*u;if(n=='i'){lt.sel='implant';lt.impT=now-1499*u;window.__glow=.75*Math.max(0,(u-.6)/.4)}
 return shot(p,W,H,now).toDataURL('image/png')},a:[p,W,H,n,(i+1)/cnt]})};
await seq('b',14,.317);await seq('v',8,.85);await seq('o',8,.85);await seq('w',20,.85);await seq('i',20,.85);
await end();console.log(set,'bitti')})().catch(e=>{console.log('HATA',e);process.exit(1)})
