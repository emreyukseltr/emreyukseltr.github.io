# python3 og.py resim <sayfa,…|hepsi>   → media/paylas/<sayfa>.jpg (pay/h/*.png'den)
# python3 og.py etiket <sayfa,…|hepsi>  → sayfaların head'ine ey-og bloğu (tekrar çalıştırılabilir)
import sys,re,os,json,html
R='/home/user/emreyukseltr.github.io/';S='/tmp/ey/'
U='https://eystudios.com.tr/'
_t=open(R+'media/dil/tr.js').read();N=json.loads(_t[_t.index('.tr=')+4:].rstrip().rstrip(';'))['n']
sys.path.insert(0,S+'yeni/ana')
from kart1 import K1
_k=[l for l in K1['tr'].split('\n')]
def yk(i):return _k[i].split('|')[-1]
def eski(k):return N['dd_'+k]
# sayfa: (paylaşım başlığı, açıklama)
OG={
'avukat':('Avukat ve hukuk bürosu için örnek web sitesi',eski('avukat')),
'doktor':('Doktor ve muayenehane için örnek web sitesi',eski('doktor')),
'dis-klinigi':('Diş kliniği için örnek web sitesi',eski('inci')),
'diyetisyen':('Diyetisyen için örnek web sitesi',eski('diyetisyen')),
'psikolog':('Psikolog için örnek web sitesi',yk(15)),
'mimar':('Mimarlık ofisi için örnek web sitesi',eski('mimar')),
'restoran-ocakbasi':('Restoran için örnek web sitesi',eski('ocakbasi')),
'pastane':('Pastane için örnek web sitesi',yk(17)),
'pide':('Pide ve lahmacun salonu için örnek web sitesi',eski('pide')),
'masa':('Masadan sipariş ve QR menü örneği',eski('masa')),
'kuafor':('Kuaför için örnek web sitesi',eski('kuafor')),
'berber':('Berber için örnek web sitesi',eski('berber')),
'tirnak':('Tırnak stüdyosu için örnek web sitesi',eski('tirnak')),
'kuyumcu':('Kuyumcu için örnek web sitesi',eski('kuyumcu')),
'galeri':('Oto galeri için örnek web sitesi',eski('galeri')),
'optik':('Optik mağazası için örnek web sitesi','Bulanık harfleri netleştiren gözlük, yüzde çerçeve deneme, cam kalınlığı ve fiyat hesabı.'),
'cicekci':('Çiçekçi için örnek web sitesi',yk(16)),
'taki':('Takı mağazası için örnek web sitesi',eski('taki')),
'oto':('Oto yıkama ve kaplama için örnek web sitesi',eski('oto')),
'taksi':('Taksi durağı için örnek web sitesi','Gidilecek yeri seçince işleyen taksimetre, yol fişi ve havalimanı karşılaması.'),
'davet':('Davet salonu için örnek web sitesi',eski('davet')),
'kargo':('Kargo ve kurye için örnek web sitesi',eski('kargo')),
'hafriyat':('Hafriyat firması için örnek web sitesi',eski('hafriyat')),
'emlak':('Emlak ofisi için örnek web sitesi',eski('emlak')),
'tadilat':('Tadilat firması için örnek web sitesi',eski('tadilat')),
'kartvizit':('Dijital kartvizit örneği',eski('kartvizit')),
'guzellik':('Güzellik merkezi için örnek web sitesi',yk(0)),
'otel':('Otel ve pansiyon için örnek web sitesi',yk(1)),
'veteriner':('Veteriner kliniği için örnek web sitesi',yk(2)),
'fotografci':('Fotoğrafçı için örnek web sitesi',yk(3)),
'kafe':('Kafe için örnek web sitesi',yk(4)),
'kurs':('Kurs ve etüt merkezi için örnek web sitesi',yk(5)),
'oto-servis':('Oto servis için örnek web sitesi',yk(6)),
'cekici':('Çekici ve yol yardım için örnek web sitesi',yk(7)),
'peyzaj':('Peyzaj firması için örnek web sitesi',yk(8)),
'nakliyat':('Evden eve nakliyat için örnek web sitesi',yk(9)),
'tekne':('Tekne turu için örnek web sitesi',yk(10)),
'spor':('Yoga ve pilates stüdyosu için örnek web sitesi',yk(11)),
'temizlik':('Temizlik şirketi için örnek web sitesi',yk(12)),
'incir':('Yöresel ürün satışı için örnek web sitesi',yk(13)),
'arac-kiralama':('Araç kiralama için örnek web sitesi',yk(14)),
}
# yönlendirme sayfası: gittiği örnek
YON={'avukat-super':'avukat','dis-hekimi':'dis-klinigi','dis-klinigi-eski':'dis-klinigi','dis-klinigi-super':'dis-klinigi','hafriyat-super':'hafriyat','kuafor-eski':'kuafor','kuyumcu-super':'kuyumcu','restoran':'restoran-ocakbasi'}
def blok(sayfa,b,a,resim=None,url=None):
    e=lambda s:html.escape(s,quote=True);r=resim or f'media/paylas/{sayfa}.jpg'
    return ('<!-- ey-og: bağlantı paylaşılınca görünen başlık, açıklama ve resim -->\n<meta property="og:type" content="website"><meta property="og:site_name" content="EY Studios"><meta property="og:locale" content="tr_TR">\n'
      f'<meta property="og:url" content="{url or U+sayfa}"><meta property="og:title" content="{e(b)}"><meta property="og:description" content="{e(a)}">\n'
      f'<meta property="og:image" content="{U}{r}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(b)}"><meta name="twitter:card" content="summary_large_image">\n<!-- /ey-og -->')
def koy(yol,bl):
    s=open(yol,newline='').read();nl='\r\n' if '\r\n' in s else '\n';o=s
    s=re.sub(r'<!-- ey-og:.*?<!-- /ey-og -->\r?\n?','',s,flags=re.S)
    s=re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>(?:\r?\n)?','',s)
    m=re.search(r'<meta name="description"[^>]*>[ \t]*(?:\r?\n)?',s) or re.search(r'</title>[ \t]*(?:\r?\n)?',s)
    s=s[:m.end()]+bl.replace('\n',nl)+nl+s[m.end():]
    if s!=o:open(yol,'w',newline='').write(s);return True
    return False
def resim(p):
    from PIL import Image
    im=Image.open(S+f'pay/h/{p}.png').convert('RGB').resize((1200,630),Image.LANCZOS);q=86;y=R+f'media/paylas/{p}.jpg';os.makedirs(R+'media/paylas',exist_ok=True)
    while True:
        im.save(y,'JPEG',quality=q,optimize=True,progressive=True,subsampling=0 if q>80 else 2)
        if os.path.getsize(y)<230_000 or q<60:break
        q-=5
    return os.path.getsize(y)//1024,q
if __name__=='__main__':
    is_,L=sys.argv[1],sys.argv[2];L=list(OG) if L=='hepsi' else L.split(',')
    for p in L:
        if is_=='resim':print(p,*resim(p),end=' | ')
        else:print(p,'yazıldı' if koy(R+p+'.html',blok(p,*OG[p])) else 'aynı',end=' | ')
    print()
