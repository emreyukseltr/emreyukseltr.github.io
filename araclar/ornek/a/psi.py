# python3 psi.py yol,yol [mobile|desktop|ikisi] : canlı sitede Google PageSpeed puanları (site kodundaki, yalnız bu siteye açık anahtarla)
import sys,json,re,urllib.request,urllib.parse,concurrent.futures as cf
s=open('/home/user/emreyukseltr.github.io/araclar/ana/kaynak.html',encoding='utf-8').read()
K=re.search(r"PSI_KEY = '([^']+)'",s).group(1)
yol=sys.argv[1].split(',');st=sys.argv[2] if len(sys.argv)>2 else 'ikisi'
def ol(y,t):
    u='https://www.googleapis.com/pagespeedonline/v5/runPagespeed?'+urllib.parse.urlencode({'url':'https://eystudios.com.tr/'+y,'strategy':t,'key':K,'locale':'tr'})+''.join('&category='+c for c in ['PERFORMANCE','ACCESSIBILITY','BEST_PRACTICES','SEO'])
    for d in range(2):
        try:
            r=urllib.request.Request(u,headers={'Referer':'https://eystudios.com.tr/'})
            j=json.load(urllib.request.urlopen(r,timeout=100))['lighthouseResult'];break
        except Exception as e:
            h=str(e)
            if d:return y,t,'HATA '+h
    c=j['categories'];a=j['audits']
    p={k:round((c[k]['score'] or 0)*100) for k in c}
    d=' '.join(f"{n}={a[k]['displayValue']}" for n,k in [('FCP','first-contentful-paint'),('LCP','largest-contentful-paint'),('TBT','total-blocking-time'),('CLS','cumulative-layout-shift'),('SI','speed-index')])
    dus=[k for k in ['performance','accessibility','best-practices','seo'] for r in c[k]['auditRefs'] if r['weight'] and a[r['id']]['score'] not in (None,1) and k!='performance' for k in [k+':'+r['id']]]
    if '-v' in sys.argv:
        for r in c['performance']['auditRefs']:
            x=a[r['id']]
            if x.get('score') not in (None,1) :d+='\n      '+r['id']+' '+str(x.get('score'))+' '+str(x.get('displayValue',''))
    return y or '/',t,f"hız {p['performance']} eriş {p['accessibility']} uyg {p['best-practices']} seo {p['seo']} | {d}"+(' | '+', '.join(dus) if dus else '')
T=['mobile','desktop'] if st=='ikisi' else [st]
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(lambda x:ol(*x),[(y,t) for y in yol for t in T]):print(*r,sep='  ',flush=True)
