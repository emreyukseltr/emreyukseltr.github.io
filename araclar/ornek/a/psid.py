# python3 psid.py <yol> <denetim,...> : canlı PageSpeed'de verilen denetimlerin ayrıntısı (mobil)
import re,sys,json,urllib.request,urllib.parse
K=re.search(r"PSI_KEY\s*=\s*'([^']+)'",open('/home/user/emreyukseltr.github.io/araclar/ana/kaynak.html',encoding='utf-8').read()).group(1)
y,ds=sys.argv[1],sys.argv[2].split(',')
u='https://www.googleapis.com/pagespeedonline/v5/runPagespeed?'+urllib.parse.urlencode([('url','https://eystudios.com.tr/'+y),('strategy','mobile'),('key',K)]+[('category',c) for c in('performance','accessibility')])
r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Referer':'https://eystudios.com.tr/'}),timeout=110))
A=r['lighthouseResult']['audits']
for d in ds:
    a=A.get(d,{})
    print('==',y,d,a.get('score'),a.get('displayValue',''))
    for i in (a.get('details',{}).get('items') or [])[:8]:
        n=i.get('node') or {}
        print('  ',n.get('selector','')[:140],'|',n.get('snippet','')[:140],'|',(n.get('explanation') or '')[:260].replace('\n',' '),'|',{k:v for k,v in i.items() if k not in('node','subItems')} if not n else '')
        for s in ((i.get('subItems') or {}).get('items') or [])[:4]:print('      ',json.dumps(s)[:240])
