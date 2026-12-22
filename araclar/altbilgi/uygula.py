# Örnek sayfaların altbilgisini ince bir şeride indirir: <!-- ey-alt --> bloğu, ey-geri bloğunun hemen önünde durur.
# Çalıştır: python3 araclar/altbilgi/uygula.py  (tekrar çalıştırılabilir; bloğu yeniler)
import re,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
F='footer.ey-son'
GIZ='{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap;margin:0!important}'
def c(s): return re.sub(r'\s*\n\s*','',s.replace('§',F))
ORTAK=c('''§{padding-top:20px!important;padding-bottom:10px!important;margin-top:0!important;min-height:0!important;font-size:14px}
''')
# marka adı + ilçe + not + imza tek satırda (yeni tip örnekler)
SON=c('''§ .kap{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 18px}
§ .kap>div:first-child{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 18px;border:0;padding:0}
§ b{font-size:1.2rem;line-height:1.25;margin:0}§ p{margin:0;font-size:14px}
§ .im,§ .kap>div.im{margin:0 0 0 auto;padding:0;border:0;font-size:14px;line-height:1.45;gap:2px 18px;justify-content:flex-start;align-items:baseline}
@media(max-width:900px){§ .im,§ .kap>div.im{flex-basis:100%;margin:0}}''')
# dev yazı yerine küçük marka adı (big: seçici, row: satır seçicisi, kap: ikisini tutan kutu)
def BUY(big,row,kap,ek=''): return c(f'''§{kap}{{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 28px}}
§ {big}{{font-size:22px!important;line-height:1.3;margin:0;padding:0;text-align:left;white-space:normal;color:inherit;-webkit-text-stroke:0;letter-spacing:normal;opacity:1}}
§ {row}{{flex:1 1 640px;flex-direction:row;flex-wrap:wrap;align-items:baseline;justify-content:flex-start;gap:2px 22px;border:0;padding:0;margin:0;min-width:0}}
@media(max-width:900px){{§ {row}{{flex-basis:100%}}}}'''+ek)
SUT=lambda grid,baslik: c(f'''§ {grid}{{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 34px;padding:0;margin:0;border:0}}
§ {baslik}{GIZ}§ ul{{display:flex;flex-wrap:wrap;gap:2px 18px;margin:0;padding:0}}§ p,§ li{{margin:0!important}}''')
ALT=lambda s: c(f'§ {s}{{margin:12px 0 0;padding:12px 0 0;gap:3px 24px;font-size:13px;line-height:1.5}}')
YAN=c('§ .kap>div.im{flex-basis:100%;margin:0}')
O={
 'veteriner':SON+YAN,
 'cekici':SON+YAN+c('§{padding-top:0!important}§::before{margin-bottom:18px}'),
 'davet':BUY('.fbig','.frow',' .wrap'),'hafriyat':BUY('.fbig','.frow',' .wrap'),
 'oto':BUY('.fbig','.frow',' .wrap',c('§ .fbig{font-size:18px!important}')),
 'kuafor':BUY('.ftr-big','.ftr-row','',c('§ .ftr-big i{-webkit-text-stroke:0}.has-bag §{padding-bottom:84px!important}')),
 'kuyumcu':BUY('.fbig','.frow',''),
 'avukat':SUT('.fgrid','h4')+c('§ .fgrid>div:first-child{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 18px;flex-basis:100%}§ .fbrand{font-size:21px}§ .legal .ad{font-size:13px}@media(max-width:640px){§ .fgrid>div:nth-child(2){display:none}}')+ALT('.legal'),
 'doktor':SUT('.ft','h4')+c('§ h3{font-size:21px;line-height:1.25;margin:0}§ .ft>div:first-child{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 16px}')+ALT('.legal'),
 'restoran-ocakbasi':SUT('.ft','h4')+c('§ h3{font-size:22px;line-height:1.25;margin:0}§ .ft>div:first-child{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 16px}')+ALT('.legal'),
 'emlak':SUT('.ft','h4')+c('§ .ft b{font-size:19px;margin:0}§ .ft>div{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 16px}')+ALT('.legal'),
 'galeri':SUT('.fcols','h3:not(.bn)')+c('''§ .wrap{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 28px}§ .fcols{flex:1 1 100%}
§ .fcols>div:last-child{display:flex;flex-wrap:wrap;gap:2px 16px;order:-1;flex-basis:100%}§ .fcols h3.bn{margin:0;color:#fff;line-height:1.4}§ .fcols a,§ .fcols button{padding:3px 0;font-size:14px}
§ .langs{margin:0;padding:0;border:0;gap:2px 16px}§ .fbot{flex:1 1 420px;font-size:13px;margin:8px 0 0;gap:2px 22px;justify-content:flex-start}'''),
 'kargo':SUT('.fgrid','.yok')+c('§ .fgrid>div{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 18px}§ .copy{padding-right:64px}')+ALT('.copy'),
 'dis-klinigi':c('§ .giant{display:none}')+SUT('.fcols','h3')+c('§ .fcols>div{display:flex;flex-wrap:wrap;gap:0 16px}§ .fcols a,§ .fcols p{font-size:14px;line-height:1.6}')+ALT('.fbot')+c('§ .fcols{padding:0}§ .fbot{border-top:1px solid var(--line);justify-content:flex-start}§ .fbot>.credit{order:-2}§ .fbot>p:last-child{order:-1}§{padding-bottom:22px!important}'),
 'diyetisyen':c('§ .foot-row{border:0;padding-top:0;gap:4px 24px;justify-content:flex-start}§ .foot-links{gap:18px}§{padding-bottom:26px!important}'),
 'taki':c('§ .wrap{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 24px}§ .credit{border:0;padding:0}§ #fBrand b{font-size:21px!important}@media(max-width:899px){.has-bar §{padding-bottom:84px!important}}'),
 'pide':c('.has-bar §{padding-bottom:84px!important}'),
 'masa':c('§ p{margin-block:0 4px}.cb §{padding-bottom:84px!important}'),
}
n=0
for f in sorted(glob.glob('*.html')):
    s=open(f,encoding='utf-8',newline='').read()
    if '<!-- ey-geri:' not in s: continue
    k=f[:-5]
    if k=='kartvizit': css=c('§{padding-bottom:0!important}')
    else:
        css=O.get(k) if k in O else (SON if 'class="son"' in s else '')
        css=ORTAK+css
    s=re.sub(r'<!-- ey-alt:[^\n]*\n?','',s)
    b='<!-- ey-alt: ince altbilgi (araclar/altbilgi/uygula.py) --><style>'+css+'</style>\n'
    s=s.replace('<!-- ey-geri:',b+'<!-- ey-geri:',1)
    s=s.replace('border-bottom:64px solid transparent','border-bottom:58px solid transparent')
    open(f,'w',encoding='utf-8',newline='').write(s);n+=1
print(n,'sayfa')
