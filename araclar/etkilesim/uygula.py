"""Eski örneklere eklenen imza etkileşimler. Kaynak: araclar/etkilesim/<sayfa>.html, İngilizcesi <sayfa>.en.json
(yalnız ey-dil kullanan sayfalarda). Çalıştır: python3 araclar/etkilesim/uygula.py [sayfa ...]
Blok, sayfada <!-- ey-oyun --> … <!-- /ey-oyun --> arasındadır; yeniden çalıştırınca yerinde yenilenir."""
import json,re,sys,pathlib
K=pathlib.Path(__file__).resolve().parents[2]; B=K/'araclar/etkilesim'
YER={ # sayfa: bloğun önüne konacağı metin (sayfada bir kez geçer)
 'taki':'<section class="sec" id="koleksiyon">',
 'tirnak':'<section class="sec" id="kartela"','emlak':'<section class="sec" id="sat"','oto':'<section id="once-sonra"','galeri':'  <section class="intro">','mimar':'<section class="sec" id="hizmet">','kargo':'<section id="fiyat"','davet':'<section class="dark" id="paketler"',
 'restoran-ocakbasi':'<section class="sec" id="menu"','pide':'<section style="padding-top:0">\n  <div class="wrap">\n    <h2 class="rv">Usulüyle, sabırla.','berber':'<section class="sec" id="koltuk"','avukat':'<section class="sec req" id="gorusme"','doktor':'<section class="sec" id="checkup"'}
def isle(s):
    f=K/f'{s}.html'; t=f.read_bytes().decode('utf-8'); b='<!-- ey-oyun -->\n'+(B/f'{s}.html').read_text('utf-8').strip()+'\n<!-- /ey-oyun -->\n'
    v=B/f'{s}.json'
    if v.exists(): b=b.replace('/*VERI*/{}',v.read_text('utf-8').strip())
    r=re.compile(r'<!-- ey-oyun -->[\s\S]*?<!-- /ey-oyun -->\n')
    if r.search(t): t=r.sub(lambda m:b,t,1)
    else:
        a=YER[s]; assert a and t.count(a)==1,(s,'yer',a and t.count(a)); t=t.replace(a,b+a)
    e=B/f'{s}.en.json'; d=K/f'media/dil/ornek/{s}.js'
    if e.exists() and d.exists():
        x=d.read_text('utf-8'); j=json.loads(e.read_text('utf-8')); n=0
        for k,v in j.items():
            ks=json.dumps(k,ensure_ascii=False)
            if ks+':' in x: x=re.sub(re.escape(ks)+r':"(?:[^"\\]|\\.)*"',lambda m:ks+':'+json.dumps(v,ensure_ascii=False),x,count=1)
            else: x=x.replace('eyOrnek({','eyOrnek({'+ks+':'+json.dumps(v,ensure_ascii=False)+',\n',1)
            n+=1
        if x!=d.read_text('utf-8'): d.write_text(x,'utf-8')
        import hashlib; t=re.sub(r"'\.js\?v=[^']*'","'.js?v="+hashlib.md5(d.read_bytes()).hexdigest()[:6]+"'",t,count=1)
    f.write_bytes(t.encode('utf-8')); print(s,'tamam')
for s in (sys.argv[1:] or [x for x in YER if (B/f'{x}.html').exists()]): isle(s)
