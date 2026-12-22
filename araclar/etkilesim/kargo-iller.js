// İl sınırları: turkey-map-react (MIT, © 2020 Erdi Gökçe). node kargo-iller.js <node_modules/turkey-map-react> > kargo.json
const P=require('path').resolve(process.argv[2])+'/lib/data/';const {cities}=require(P+'index.js'),{geography:g}=require(P+'geography.js');
const S=cities.slice().sort((a,b)=>a.plateNumber-b.plateNumber),ids=S.map(c=>c.id);
const out=S.map(c=>{const t=c.path.match(/[a-zA-Z]|-?\d*\.?\d+/g);let d='',L=[],cmd='',buf=[];
 const kap=()=>{const q=[];for(const p of L)if(!q.length||Math.hypot(p[0]-q.at(-1)[0],p[1]-q.at(-1)[1])>=2.6)q.push(p);if(q.length>2)d+='M'+q[0].join(' ')+'l'+q.slice(1).map((p,i)=>{const a=p[0]-q[i][0],b=p[1]-q[i][1];return(a<0||!i?'':' ')+a+(b<0?'':' ')+b}).join('')+'z';L=[]};
 const say={M:2,L:2,C:6};
 for(const v of t){if(/[a-z]/i.test(v)){if(/z/i.test(v))kap();else{if(!say[v])throw c.id+v;if(v=='M')kap();cmd=v}buf=[];continue}
  buf.push(+v);if(buf.length==say[cmd]){L.push(buf.slice(-2).map(n=>Math.round(n*2)));if(cmd=='M')cmd='L';buf=[]}}
 kap();return[c.name,Math.round(g[c.id].centroid.x*2),Math.round(g[c.id].centroid.y*2),g[c.id].neighbors.map(k=>ids.indexOf(k)),d]});
process.stdout.write(JSON.stringify(out));
