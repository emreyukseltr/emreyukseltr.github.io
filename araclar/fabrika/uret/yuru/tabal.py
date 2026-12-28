# kaynaktaki tabela() işlevini deneme sayfasına aktarır
import re,sys
for n,p,ad in (('otl','butik-otel','Revak'),('bal','balikci','Otuz Adım')):
    s=open(f'/home/user/emreyukseltr.github.io/araclar/fabrika/s/{p}.txt').read();i=s.index('function tabela(');j=s.index('\nvar F=',i)
    open(f'/tmp/ey/{n}/g/tab.js','w').write("var BIZ={ad:new URLSearchParams(location.search).get('m')||'"+ad+"'};"+s[i:j]+'\n')
    f=open(f'/tmp/ey/{n}/g/f.html').read()
    f=re.sub(r"@font-face\{font-family:Imbue;src:url\(imbue.woff2\);font-weight:400 600\}@font-face\{[^}]*\}",'',f).replace("'600 60px Imbue','Mühür'","'60px Kurale','Mühür'").replace("tabela(s.tab.en,s.tab.boy,q.get('m')||'Mühür')","tabela(s.tab.en,s.tab.boy)")
    if 'googleapis' not in f:f=f.replace('<style>','<link href="https://fonts.googleapis.com/css2?family=Kurale&family=Calistoga&display=block" rel="stylesheet"><style>',1)
    if n=='bal':f=f.replace('60px Kurale','60px Calistoga')
    f=f.replace("tabela(s.tab.en","window.tabela(s.tab.en");open(f'/tmp/ey/{n}/g/f.html','w').write(f)
