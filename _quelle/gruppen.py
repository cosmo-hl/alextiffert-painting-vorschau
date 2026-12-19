import re,os,sys
from PIL import Image
R=sys.argv[1]; B=R+"/bilder"
G=[("nacht","Nacht","Dunkler Grund, Farbe als Licht.",[1,2,3,17]),
   ("glut","Glut","Rot und Gelb, waagerecht gezogen.",[14,15,16]),
   ("farbe","Farbe","Gezogene Bahnen und Schichten in Gelb und Orange.",[4,5,6,22,23]),
   ("linie","Linie","Farbe, mit dem Kamm gezogen.",[20,21]),
   ("stille","Stille","Fast leere Flächen, wenige Eingriffe.",[7,8,18,19]),
   ("tusche","Tusche","Ein Fleck, viel Papier. Und der Blick ganz nah.",[9,10,11,12,13])]
D=set(range(11,24))
def det(n): return ', Detail' if n in D else ''
def sz(n,s): return Image.open(f"{B}/arbeiten-{n:02d}-{s}.jpg").size
N=sum(len(g[3]) for g in G)
def img(n,s,cap,extra=""):
    w,h=sz(n,s); return f'<img src="bilder/arbeiten-{n:02d}-{s}.jpg" width="{w}" height="{h}" alt="Alex Tiffert, {cap}"{extra}>'
idx="";sec="";kb=""
for gi,(slug,name,lead,ns) in enumerate(G,1):
    w,h=sz(ns[0],1600)
    idx+=f'<li><a href="#{slug}"{" class=on" if gi==1 else ""} data-src="bilder/arbeiten-{ns[0]:02d}-1600.jpg" data-w="{w}" data-h="{h}" data-cap="{name} 01{det(ns[0])}"><span class="no">{gi:02d}</span><span class="nm">{name}</span><sup>{len(ns)}</sup></a></li>'
    strip="";works="";fr=""
    for i,n in enumerate(ns,1):
        cap=f"{name} {i:02d}"; wid=f"{slug}-{i:02d}"; w6=sz(n,600)[0]; w16=sz(n,1600)[0]
        strip+=f'<a href="#{wid}"><span>{i:02d}</span>{img(n,600,cap)}</a>'
        works+=f'<figure id="{wid}">{img(n,1600,cap,f""" srcset="bilder/arbeiten-{n:02d}-600.jpg {w6}w, bilder/arbeiten-{n:02d}-1600.jpg {w16}w" sizes="(max-width:820px) 94vw, 80vw\""""+("" if i==1 else " loading=lazy decoding=async"))}<figcaption><span>{cap}{det(n)}</span><span>{i:02d} / {len(ns):02d}</span></figcaption></figure>'
        fr+=f'<a href="#{wid}">{img(n,600,cap)}<span>{i:02d}</span></a>'
    p=G[gi-2]; q=G[gi%len(G)]
    sec+=f'''<section class="view serie" id="v-{slug}" data-title="{name}" hidden>
<div class="side"><header class="sh"><p class="k">Gruppe {gi:02d} von {len(G):02d}</p><h1>{name}</h1><p class="lead">{lead}</p></header>
<div class="strip">{strip}</div></div>
<div class="works">{works}</div>
<nav class="pn" aria-label="Weitere Gruppen"><a href="#{p[0]}"><span>Zurück</span>{p[1]}</a><a href="#{q[0]}"><span>Weiter</span>{q[1]}</a></nav>
</section>
'''
    kb+=f'<div class="row"><a class="rl" href="#{slug}"><span>{gi:02d}</span>{name}</a><div class="fr">{fr}</div></div>\n'
w,h=sz(1,1600)
home=f'''<section class="view home" id="v-serien" data-title="Malerei">
<h1 class="vh">Alex Tiffert, Malerei</h1>
<ol class="idx">{idx}</ol>
<figure class="stage"><a href="#nacht" id="stagelink"><img id="stageimg" src="bilder/arbeiten-01-1600.jpg" width="{w}" height="{h}" alt="Alex Tiffert, Nacht 01" fetchpriority="high"></a><figcaption><span id="stagecap">Nacht 01</span><span>{N} Arbeiten in sechs Gruppen</span></figcaption></figure>
</section>
'''
kbs=f'''<section class="view kb" id="v-alle" data-title="Alle Arbeiten" hidden>
<header class="sh"><p class="k">Alle {N} Arbeiten</p><h1>Übersicht</h1><p class="lead">Jede Gruppe eine Zeile, jedes Bild eine Nummer.</p></header>
{kb}</section>
'''
about='''<section class="view about" id="v-ueber" data-title="Über" hidden>
<div class="ab"><figure class="port"><img src="bilder/portraet-1100.jpg" width="768" height="1024" alt="Alex Tiffert im Atelier" loading="lazy"></figure>
<div class="tx"><p class="k">Über</p><h1 class="vh">Über Alex Tiffert</h1>
<blockquote>„Ich liebe es, wenn die Wahrnehmung die Realität neu erfindet.“</blockquote>
<p class="lead">Alex Tiffert lebt in Lübeck und malt abstrakt: mit Rakel und Spachtel in dichten Schichten, und mit Tusche auf Papier.</p>
<figure style="margin:5vh 0 0"><img src="bilder/atelier-1100.jpg" width="768" height="1024" alt="Atelierwand mit Farbspuren und einem roten Bild" loading="lazy" style="max-width:420px;width:100%"><figcaption style="font-size:13px;color:var(--mute);padding-top:12px">Atelierwand</figcaption></figure></div></div>
</section>
'''
h=open(R+"/index.html",encoding="utf-8").read()
head,rest=h.split('<main>\n',1); tail=rest[rest.index('<section class="view contact"'):]
tail=tail.replace('<li><a class="ext" href="https://www.alextiffert.com/work-1/layers" target="_blank" rel="noopener">Layers, übermalte Fotografien</a></li><li><a class="ext" href="https://www.alextiffert.com" target="_blank" rel="noopener">Fotografie</a></li>','')
tail=re.sub(r'<p class="lead">Ein Zeichen für beide Arbeiten\..*?</p>\n<p>Wie in der Serie Layers.*?</p>','<p class="lead">Der Rahmen steht für das Bild, der gelbe Fleck für die Farbe. Der Fleck hält sich nicht an den Rahmen.</p>\n<p>Die Form des Flecks stammt aus den Tuschen, das Gelb aus den schwarz-gelben Bildern. Der Name ist in Inter Light gesetzt, in Versalien, weit gesperrt.</p>',tail,flags=re.S)
tail=re.sub(r'<h2>Ein Zeichen, zwei Seiten</h2>\n.*?</p>\n<div class="t t2 gap">','<h2>Weitere Fassungen</h2>\n<div class="t t2">',tail,flags=re.S)
tail=re.sub(r'<h2>Zwei weitere Richtungen zur Auswahl</h2>.*?</p>\n','<h2>Alternative</h2>\n<div class="t t2"><div class="f"><img src="logo/variante-c.svg" alt="Variante C" width="520" height="100"></div></div>\n<p class="cap">Nur Schrift, ein gelber Punkt trennt Name und Fach.</p>\n',tail,flags=re.S)
head=re.sub(r'<nav aria-label="Hauptmenü">.*?</nav>','<nav aria-label="Hauptmenü"><a href="#serien">Arbeiten</a><a href="#alle">Übersicht</a><a href="#ueber">Über</a><a href="#kontakt">Kontakt</a></nav>',head)
head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="Alex Tiffert, Malerei. {N} abstrakte Arbeiten in sechs Gruppen.">',head)
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Vorschau einer Künstlerseite für abstrakte Malerei. Sechs Gruppen (Nacht, Glut, Farbe, Linie, Stille, Tusche) führen zu 23 ausgewählten Bildern, dazu eine Übersicht aller Arbeiten, eine Seite Über mit Porträt und ein Blatt mit dem Logo. Weißer Grund, große Serifenschrift, ein gelber Fleck als Akzent. Portfolio, Galerie, Auswahl.">',head)
h=head+'<main>\n'+home+sec+kbs+about+tail
open(R+"/index.html","w",encoding="utf-8").write(h)
for f in ("glaskugel-1100.jpg",):
    if os.path.exists(f"{B}/{f}"): os.remove(f"{B}/{f}")
print(len(re.findall('Fotograf|Layers|glaskugel|photography',h,flags=re.I)),h.count('class="view'))
