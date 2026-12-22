import re
p = '/tmp/ey/yeni/optik/'


def oku(f):
    return open(p + f, encoding='utf-8').read()


def yaz(f, s):
    open(p + f, 'w', encoding='utf-8').write(s)


def d(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


# metin: açıklamalar kısaltmayı tekrar etmesin
t = oku('dil.py')
Y = {
    "xS": ["Uzak numaranızdır. Eksi miyop, artı hipermetrop demektir.", "Your main number. Minus means short-sighted, plus means long-sighted.", "Ihre Hauptstärke. Minus heißt kurzsichtig, plus weitsichtig.", "Uw hoofdsterkte. Min betekent bijziend, plus verziend.", "Votre correction principale. Moins : myope, plus : hypermétrope.", "La gradazione principale. Meno significa miopia, più ipermetropia.", "Su graduación principal. Menos es miopía, más es hipermetropía."],
    "xC": ["Astigmat derecesidir. Reçetede yazmıyorsa boş bırakın.", "The astigmatism value. Leave it empty if it is not on your prescription.", "Der Wert der Hornhautverkrümmung. Leer lassen, wenn er nicht auf dem Rezept steht.", "De cilinder (astigmatisme). Laat leeg als die niet op uw voorschrift staat.", "La valeur de l’astigmatisme. Laissez vide si elle ne figure pas sur l’ordonnance.", "Il valore dell’astigmatismo. Lo lasci vuoto se non c’è sulla ricetta.", "El valor del astigmatismo. Déjelo vacío si no aparece en la receta."],
    "xA": ["Astigmatın açısıdır, 0 ile 180 arasında yazılır.", "The angle of the astigmatism, between 0 and 180.", "Der Winkel (Achse) der Hornhautverkrümmung, zwischen 0 und 180.", "De as van de cilinder, tussen 0 en 180.", "L’angle de l’astigmatisme, entre 0 et 180.", "L’angolo dell’astigmatismo, tra 0 e 180.", "El ángulo del astigmatismo, entre 0 y 180."],
    "xD": ["Yakın için eklenen değerdir; progresif gözlükte gerekir.", "The extra power for near; varifocals need it.", "Der Zusatz für die Nähe; Gleitsichtgläser brauchen ihn.", "De extra sterkte voor dichtbij; nodig voor multifocale glazen.", "L’addition pour la vision de près, nécessaire aux verres progressifs.", "L’aggiunta per vicino; serve per le lenti progressive.", "La adición para cerca; hace falta en las lentes progresivas."],
}
for k, v in Y.items():
    r = re.compile(r"^'" + k + r"': \[.*?\],$", re.M)
    assert len(r.findall(t)) == 1, k
    t = r.sub(lambda m: "'" + k + "': [" + ', '.join('"' + x + '"' for x in v) + '],', t)
yaz('dil.py', t)

g = oku('govde.html')
g = d(g, '<b data-ad>Berrak Optik</b><span data-adr>Hükümet Blv. No: 22, Efeler / Aydın</span>', '<b data-ad>Berrak Optik</b><span class="uz" data-adr>Hükümet Blv. No: 22, Efeler / Aydın</span><span class="ks" data-adk>Efeler / Aydın</span>')
g = d(g, 'M112 38c-10 30-37 42-55 60', 'M112 47c-11 26-37 34-55 51')
g = d(g, '-3-16-7-27-14-34-18-18-45-30-55-60z', '-3-16-7-27-14-34-18-17-44-25-55-51z')
yaz('govde.html', g)

j = oku('betik.js')
j = d(j, "$$('[data-adr]').forEach(function(e){if(ADR)e.textContent=ADR;else e.remove()});", "$$('[data-adr]').forEach(function(e){if(ADR)e.textContent=ADR;else e.remove()});$('[data-adk]').textContent=ADR.split(',').pop().trim();")
j = d(j, "function sinir(x){return Math.max(B.g*.36,Math.min(B.W-B.g*.36,x))}", "function sinir(x){var a=B.g*.44-B.k+8;return Math.max(a,Math.min(B.W-a,x))}")
j = d(j, "B.g=B.W*.86;", "B.g=B.W*.86;B.k=lv.getBoundingClientRect().left;")
j = d(j, ";gz.classList.toggle('gun',S.m==='kaptan')", "")
j = d(j, "gw=crc.offsetWidth*k,gh=gw*517/1200", "gw=crc.offsetWidth*k,gh=gw*620/1440")
j = d(j, "x.drawImage(crc,cx-gw/2,(YO.y*h+3/150*crc.offsetWidth)*k-gh/2,gw,gh);", "x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=8;x.shadowOffsetY=6;x.drawImage(crc,cx-gw/2,(YO.y*h+3/150*crc.offsetWidth)*k-gh/2,gw,gh);x.shadowColor='transparent';")
j = d(j, ",cy=(crc.offsetTop+crc.offsetHeight/2)*k", "")
j = d(j, 'width="900" height="570"', 'width="900" height="472"')
yaz('betik.js', j)

c = oku('stil.css')
c = d(c, '*{box-sizing:border-box;margin:0;padding:0}', '*,*::before,*::after{box-sizing:border-box}*{margin:0;padding:0}')
c = d(c, '.hrf p{--t:20;--a:1.2;display:flex;justify-content:space-between;line-height:1;white-space:nowrap;font-size:min(calc(var(--t)*1cqw),calc(100cqw/(var(--n)*var(--a))))}', '.hrf p{--t:20;--a:1.2;display:flex;justify-content:space-between;line-height:1;white-space:nowrap;font-size:calc(var(--t)*.9vw)}\n@supports(width:1cqw){.hrf p{font-size:min(calc(var(--t)*1cqw),calc(100cqw/(var(--n)*var(--a))))}}')
c = d(c, '.gun .mrc::after{background:linear-gradient(rgba(6,28,16,.8) 12%,rgba(6,28,16,.3) 88%)}\n', '')
c = d(c, '.dcm b{font:400 1.06rem/1 var(--o)}', '.dcm b{font:700 1.42rem/1 var(--m);letter-spacing:-.03em}')
c = d(c, '.dcm b{font-size:.94rem}', '.dcm b{font-size:1.24rem}')
c = d(c, 'left:calc(100% + 6px);top:50%;width:13px;height:24px;margin-top:-12px;', 'left:calc(100% + 7px);top:50%;width:14px;height:22px;margin-top:-11px;')
c = d(c, '.ad span{font-size:.92rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}', '.ad span{font-size:.92rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ad .uz{display:none}')
c = d(c, '@media(min-width:560px){:root{--sol:28px}', '@media(max-width:559px){.tab .ln{display:none}}\n@media(min-width:560px){:root{--sol:28px}.ad .uz{display:block}.ad .ks{display:none}')
c = d(c, 'background:linear-gradient(#fff 0 52%,#e3efe8 52% 100%)', 'background:linear-gradient(#fff 0 45%,#e3efe8 45% 100%)')
c = d(c, '.rfl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin-top:clamp(20px,3vw,40px);row-gap:18px}', '.rfl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin-top:26px;row-gap:22px}')
c = d(c, '.kl strong{white-space:nowrap}', '.kl strong,.kl .mm{text-align:right}.kl strong{white-space:nowrap}')
c = d(c, 'footer{background:#000;color:#fff;padding:26px 0 86px;font-size:1rem}', 'footer{background:#000;color:#fff;padding:26px 0 30px;font-size:1rem}')
c = d(c, '\nfooter{padding-bottom:30px}footer .kap{padding-left:270px}}', '}')
c = d(c, '.dny .kap,.cm .kap,.rct .kap{display:grid;grid-template-columns:minmax(0,1fr);gap:30px}', '.dny .kap,.cm .kap,.rct .kap{display:grid;grid-template-columns:minmax(0,1fr);gap:30px}\n@media(max-width:959px){.dny .kap{display:flex;flex-direction:column;gap:20px}.dny .kmt{display:contents}.dny h2{order:-1}.ayna{flex:none}}')
c = d(c, '.crc{position:absolute;', '.dny:not([data-mod=yuz]) .crc{filter:drop-shadow(0 4px 3px rgba(0,0,0,.3))}\n.crc{position:absolute;')
c = d(c, '.acl dt{font:400 1.02rem/1.5 var(--o)}', '.acl dt{font:400 1.02rem/1.5 var(--o)}\n@media(min-width:960px){.acl{gap:0;margin-top:34px}.acl div{grid-template-columns:7.200rem minmax(0,1fr);gap:20px;align-items:center;padding:14px 0;border-top:3px solid #000}.acl dt{font-size:1.9rem;line-height:1}}')
c = d(c, '.dkr,.dys{padding:10px clamp(28px,4vw,64px) 80px}', '.dkr,.dys{padding:10px clamp(28px,4vw,64px) 80px}\n.u:first-child .et,.u:nth-child(3) .et{padding-left:max(var(--sol),calc((100vw - 1360px)/2 + var(--sol)))}')
yaz('stil.css', c)
print('tamam')
