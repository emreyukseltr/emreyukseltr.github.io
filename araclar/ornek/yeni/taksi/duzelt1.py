import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def deg(ad, L):
    s = open(ad, encoding='utf-8').read()
    for a, b in L:
        assert s.count(a) == 1, (ad, s.count(a), a[:70])
        s = s.replace(a, b)
    open(ad, 'w', encoding='utf-8').write(s)


deg('govde.html', [
    ('<svg viewBox="72 22 316 142" aria-hidden="true"><use id="aS" href="#sd"/></svg>',
     '<svg viewBox="0 0 316 142" aria-hidden="true"><use id="aS" href="#sd"/></svg>'),
    ('<label class="dl"><span class="sr" data-i="dil">{{dil}}</span>',
     '<label class="dl"><span class="sr" data-i="dil">{{dil}}</span><b id="dlk" aria-hidden="true">TR</b>'),
    ('value="164"></div></div>',
     'value="164"></div><p class="tlf"><span data-i="tlf">{{tlf}}</span><a href="tel:+905306284284">0530 628 42 84</a></p></div>'),
])
deg('betik.js', [
    ("D.documentElement.lang=DL;$$('[data-i]')",
     "D.documentElement.lang=DL;$('#dlk').textContent=DL.toUpperCase();$$('[data-i]')"),
    ("""var u=m+x+not_();if(w){w.location.href=wa(u)}else location.href=wa(u)}""",
     """var u=wa(m+x+not_()),w=window.open(u,'_blank');if(w)try{w.opener=null}catch(e){}else location.href=u}"""),
    (""" var w=window.open('','_blank');b.disabled=true;""",
     """ /* izin sorusu bu sekmede çıksın diye WhatsApp, konum alındıktan sonra açılır */
 b.disabled=true;"""),
    ("/* --- fiş --- */",
     "/* --- fiş --- */\n$('.yuva').addEventListener('scroll',function(){this.scrollTop=0});"),
])
deg('stil.css', [
    (".yuva{margin:-7px 15px 0;overflow:hidden;", ".yuva{margin:-7px 15px 0;overflow:hidden;overflow:clip;"),
    ('.yuva::before{content:"";position:absolute;inset:0 0 auto;',
     '.yuva::before{content:"";position:absolute;inset:0 6px auto;'),
    (".dl select{appearance:none;",
     ".dl{position:relative}.dl b{position:absolute;left:13px;top:50%;transform:translateY(-50%);pointer-events:none}\n.dl select{appearance:none;"),
    ("min-height:46px;width:66px;padding:6px 24px 6px 11px;",
     "min-height:46px;width:66px;padding:6px 24px 6px 11px;color:transparent;"),
    (".dl select{width:auto;padding-right:32px}",
     ".dl b{display:none}.dl select{width:auto;padding-right:32px;color:inherit}"),
    (".dl select{width:58px;padding-left:8px}", ".dl select{width:58px}.dl b{left:9px}"),
    (".mtr{margin-top:36px;position:relative}",
     ".tlf{display:none}\n.mtr{margin-top:36px;position:relative}"),
    (".hav{padding:92px 0 98px}",
     ".tlf{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 20px;margin-top:26px;font-size:1.1rem}"
     ".tlf a{font:700 2.1rem/1.15 var(--d);letter-spacing:-.045em;text-decoration:none;white-space:nowrap}"
     ".tlf a:hover{text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:8px}\n"
     ".tbl{position:sticky;top:118px;align-self:start;padding-top:22px}\n.hav{padding:92px 0 98px}"),
    ('grid-template-areas:"b m" "n m" "r m";grid-template-rows:auto auto 1fr;',
     'grid-template-areas:"b m" "n m" "r m";grid-template-rows:1fr auto 1.25fr;'),
])
s = open('dil.py', encoding='utf-8').read()
a = s.index("'lead':[")
b = s.index("],\n", a)
YENI = """'lead':['Yeri seçin ya da taksiyi sürükleyin, tutarı binmeden görün.','Pick a place or drag the taxi, and see the fare before you get in.','Ziel wählen oder das Taxi ziehen: So sehen Sie den Preis vor dem Einsteigen.','Kies een bestemming of sleep de taxi en zie de prijs voor u instapt.','Choisissez un lieu ou faites glisser le taxi : le tarif s’affiche avant le départ.','Scelga una destinazione o trascini il taxi: vede la tariffa prima di salire.','Elija un destino o arrastre el taxi y vea el precio antes de subir.'"""
s = s[:a] + YENI + s[b:]
TLF = """'tlf':['Telefonla çağırın','Order by phone','Telefonisch bestellen','Bestel per telefoon','Commander par téléphone','Prenoti per telefono','Pedir por teléfono'],
'tut':["""
assert s.count("'tut':[") == 1
s = s.replace("'tut':[", TLF)
open('dil.py', 'w', encoding='utf-8').write(s)
print('tamam')
