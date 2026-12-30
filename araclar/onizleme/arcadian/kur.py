# python3 kur.py → onizleme/arcadian.html
import re,html,os,sys
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,B)
from menu import K,B as BAR,S,etiket
from PIL import Image
KOK=os.environ.get('KOK',os.path.abspath(B+'/../../..'));O=KOK+'/onizleme/';e=lambda s:html.escape(s,quote=True)
guard=re.search(r'<!-- ey-guard.*?<!-- /ey-guard -->',open(O+'new-fuji.html',encoding='utf8').read(),re.S).group(0)
FOTO={"Sizzling Beef Short Ribs":("beef-short-ribs","Glazed beef short ribs on noodles"),"Arcadian Meat Platter":("meat-platter","A round platter of grilled meats, sliced steak, charred tomatoes and yellow rice around a square of golden mash"),"Rosé Pasta":("rose-pasta","Rosé pasta topped with shrimps, with a slice of garlic bread"),"Parmesan Chicken":("parmesan-chicken","Breaded chicken breast under melted cheese beside rosé spaghetti"),"Lamb Chops":("lamb-chops","Lamb chops with grilled asparagus and tomato"),"Steak with Lobster Tail":("steak-lobster","Grilled steak topped with a lobster tail"),"Seafood Pasta":("seafood-pasta","Rosé spaghetti with mussels, shrimps and calamari rings"),"Peri-Peri Shrimps":("peri-peri-shrimps","A skewer of seasoned shrimps with peri-peri sauce and lemon"),"Chocolate Lava Cake":("chocolate-lava-cake","Chocolate lava cake with a scoop of vanilla ice cream")}
SID=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower().replace('é','e').replace('ñ','n')).strip('-')
olc=lambda n:Image.open(O+f'arcadian/{n}').size
def yemek(ad,f,ac,ek,et=True):
    s,a=etiket(ad,ac,ek) if et else ([],[]);k=SID(ad);c=' '.join(dict.fromkeys(x for x,_ in s));t=''
    if s or a or (et and not ac):
        t='<p class="tag">'+''.join(f'<span>{e(x)}</span>' for _,x in s)+(f'<span class="ac">{"Heat: "+", ".join(a)}</span>' if a else '')+('<span class="yok">Ingredients not listed</span>' if et and not ac else '')+'</p>'
    if isinstance(f,tuple):fi='<br>'.join(f'<small>{x}</small> ${y}' for x,y in f);ff=','.join(f'{x}:{y}' for x,y in f)
    else:fi=f'${f}';ff=str(f)
    im='';fo=''
    if ad in FOTO and et:
        d,alt=FOTO[ad];w,h=olc(f'd-{d}.webp');im=f'<img class="kf" src="arcadian/d-{d}.webp" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async">';fo=f' data-f="{d}"'
    ekl=f'<p>Add: {e(ek.replace(" · ",", "))}</p>' if ek and not re.match(r'^(Shrimps? \$)',ek) else ''
    return f'<li class="ye" id="m-{k}" data-c="{c}"{" data-a" if a else ""} data-p="{ff}"{fo}><div><h4>{e(ad)}</h4>{f"<p>{e(ac)}</p>" if ac else ""}{ekl}{t}</div><span class="fi">{fi}</span><button type="button" class="ekle" aria-pressed="false" aria-label="Add {e(ad)} to my table">+</button>{im}</li>'
def grup(g,n,L,et=True):return f'<section class="grup" id="g-{SID(g)}"><h3>{e(g)}</h3>{f"<p>{e(n)}</p>" if n else ""}<ul>'+'\n'.join(yemek(*x,et) for x in L)+'</ul></section>'
kit='\n'.join(grup(*g) for g in K);bar='\n'.join(grup(*g,False) for g in BAR)
def sg():
    o=''
    for g,f,L in S:
        if isinstance(L,tuple):L2=[(n,p,"","") for n,p in L]
        else:L2=[(n.strip(),f,"","") for n in L.split(',')]
        o+=grup(g,"",L2,False)
    return o
shi=sg()
T=open(B+'/govde.html',encoding='utf8').read();css=open(B+'/stil.css',encoding='utf8').read();js=open(B+'/betik.js',encoding='utf8').read()
css=re.sub(r'\s*\n\s*','\n',css);
for a,b in dict(GUARD=guard,KAT=''.join(f'<a href="#g-{SID(g)}">{e(g)}</a>' for g,_,_ in K),CSS=css,JS=js,KITCHEN=kit,BAR=bar,SHISHA=shi,NYEMEK=str(sum(len(l) for _,_,l in K))).items():T=T.replace('{{'+a+'}}',b)
assert '{{' not in T,re.findall(r'\{\{\w+',T)
open(O+'arcadian.html','w',encoding='utf8').write(T);print(len(T)//1024,'KB')
