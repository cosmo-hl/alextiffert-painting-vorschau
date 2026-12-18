# Baut die Vorschauseite "Alex Tiffert · Malerei" (eine Seite, Ansichten über #name).
import os, sys, json, html, statistics, shutil
from PIL import Image
# Arbeitsordner mit den nachgelieferten Bildern (neu/jpg) und Ordner, in dem beide Vorschauseiten liegen.
HIER=os.path.dirname(os.path.abspath(__file__))
S=os.environ.get("MALEREI_ARBEIT",HIER)
W=os.environ.get("MALEREI_WEBSITE",os.path.abspath(os.path.join(HIER,"..","..")))
OLD=W+"/alextiffert-malerei-vorschau"; OUT=W+"/alextiffert-painting-vorschau"
site=json.load(open(OLD+"/_quelle.json"))
SERIES=[
 ("feld","Feld","Fast leere Flächen, wenige gesetzte Eingriffe.",["wasser-13","624EBB69","nebel-4","CB31C9C6","wasser-12"]),
 ("schwarz","Schwarz","Schwarz als Grund, Gelb als Geste.",["nacht-2","nacht-1","29C05766","wasser-7","nacht-5"]),
 ("schicht","Schicht","Farbe in Lagen, mit der Rakel wieder geöffnet.",["nebel-3","nebel-5","D84B20A3","wiese-6","glut-3","glut-2"]),
 ("tusche","Tusche","Ein Fleck, viel Papier.",["1ABE2AF8","57AF7365","E1C92014","5F454A9B"]),
 ("streifen","Streifen","Gezogene Bahnen, waagerecht und senkrecht.",["spiel-6","spiel-4","spiel-5","spiel-14","spiel-9","glut-5","wiese-4"]),
 ("spachtel","Spachtel","Farbe als Block, mit dem Spachtel gesetzt.",["wasser-1","wasser-8","wasser-11","spiel-10","spiel-2","spiel-13"]),
 ("guss","Guss","Gegossene und getropfte Farbe.",["35E31B71","02B5C812","3582CB07","B97B0B08","6F078219","glut-6"]),
]
def trim(im):
    g=im.convert("L"); w,h=g.size; px=g.load()
    def scan(side):
        res=[]
        for f in (0.3,0.5,0.7):
            if side in("l","r"):
                y=int(h*f); n=w; get=(lambda i:px[i,y]) if side=="l" else (lambda i:px[w-1-i,y])
            else:
                x=int(w*f); n=h; get=(lambda i:px[x,i]) if side=="t" else (lambda i:px[x,h-1-i])
            lim=int(n*0.12); i=0
            while i<lim and get(i)<45: i+=1
            black=i
            if black<4: res.append(0); continue
            j=i
            while j<lim and get(j)>200: j+=1
            white=j-i
            res.append(j+2 if 1<=white<=max(6,int(n*0.02)) else black)
        return int(statistics.median(res))
    l,t,r,b=scan("l"),scan("t"),scan("r"),scan("b")
    if min(l,t,r,b)==0: return im
    return im.crop((l,t,w-r,h-b))
sys.path.insert(0,W+"/alextiffert-malerei-sichtung/_quelle")
import rangliste
NEU={v:k for k,v in rangliste.ONSITE.items()}
def load(key):
    if key in site:
        a=Image.open(f"{OLD}/bilder/{key}-1600.jpg").convert("RGB")
        if key in NEU:
            b=trim(Image.open(f"{S}/neu/jpg/{NEU[key]}.jpg").convert("RGB"))
            if max(b.size)>max(a.size)*1.15 and abs(b.width/b.height-a.width/a.height)<0.06: return b, f"Nachlieferung 2026-12-18, {NEU[key]}"
        return a, site[key]["src"]
    return trim(Image.open(f"{S}/neu/jpg/{key}.jpg").convert("RGB")), f"Nachlieferung 2026-12-18, {key}"
def save(im,name,sizes,q=84):
    out={}
    for s in sizes:
        c=im.copy(); c.thumbnail((s,s),Image.LANCZOS); c.save(f"{OUT}/bilder/{name}-{s}.jpg",quality=q if s>700 else 80,optimize=True,progressive=True); out[s]=c.size
    return out
os.makedirs(OUT+"/bilder",exist_ok=True)
works={}; quelle={}
for slug,name,lead,items in SERIES:
    for n,key in enumerate(items,1):
        im,src=load(key); wid=f"{slug}-{n:02d}"
        works[wid]=dict(id=wid,slug=slug,serie=name,n=n,tot=len(items),res=save(im,wid,(600,1600)),key=key)
        quelle[wid]=dict(quelle=src,schluessel=key,lange_seite=max(im.size))
for key,name,s in (("U_C968CC21","portraet",1100),("U_C569FAF5","atelier",1100),("46127683","glaskugel",1100)):
    im=trim(Image.open(f"{S}/neu/jpg/{key}.jpg").convert("RGB")); r=save(im,name,(s,)); quelle[name]=dict(schluessel=key,groesse=r[s])
    works[name]=dict(res=r)
json.dump(quelle,open(OUT+"/_quelle/quelle.json","w"),ensure_ascii=False,indent=1)
N=len([w for w in works.values() if "slug" in w]); NS=len(SERIES)
e=html.escape
SIG='<svg class="sig" viewBox="0 0 100 100" aria-hidden="true"><path d="M62 10C74 8 88 16 90 30C92 42 84 46 82 54C80 62 70 64 60 60C50 56 40 52 40 40C40 28 44 22 48 18C52 14 56 11 62 10Z" fill="#F5C400"/><circle cx="88" cy="66" r="2.3" fill="#F5C400"/><circle cx="94" cy="75" r="1.4" fill="#F5C400"/><circle cx="84.5" cy="75.5" r="1" fill="#F5C400"/><rect x="9.5" y="30.5" width="58" height="58" fill="none" stroke="currentColor" stroke-width="3.4"/></svg>'
def im(wid,size,cls="",lazy=True,sizes=None):
    w=works[wid]; W_,H_=w["res"][size]
    ss=f' srcset="bilder/{wid}-600.jpg {w["res"][600][0]}w, bilder/{wid}-1600.jpg {w["res"][1600][0]}w" sizes="{sizes}"' if sizes else ''
    return f'<img src="bilder/{wid}-{size}.jpg"{ss} width="{W_}" height="{H_}" alt="Alex Tiffert, {w["serie"]} {w["n"]:02d}"{" loading=lazy decoding=async" if lazy else ""}{f" class={cls}" if cls else ""}>'
# --- Start: Index der Serien
idx=""
for k,(slug,name,lead,items) in enumerate(SERIES,1):
    w=works[f"{slug}-01"]; W_,H_=w["res"][1600]
    idx+=f'<li><a href="#{slug}"{" class=on" if k==1 else ""} data-src="bilder/{slug}-01-1600.jpg" data-w="{W_}" data-h="{H_}" data-cap="{name} 01"><span class="no">{k:02d}</span><span class="nm">{name}</span><sup>{len(items)}</sup></a></li>'
f1=works["feld-01"]
home=f'''<section class="view home" id="v-serien" data-title="Malerei">
<h1 class="vh">Alex Tiffert, Malerei</h1>
<ol class="idx">{idx}</ol>
<figure class="stage"><a href="#feld" id="stagelink"><img id="stageimg" src="bilder/feld-01-1600.jpg" width="{f1["res"][1600][0]}" height="{f1["res"][1600][1]}" alt="Alex Tiffert, Feld 01" fetchpriority="high"></a><figcaption><span id="stagecap">Feld 01</span><span>{N} Arbeiten in sieben Serien</span></figcaption></figure>
</section>'''
# --- Serien
ser=""
for k,(slug,name,lead,items) in enumerate(SERIES):
    ps,pn=SERIES[k-1][0],SERIES[k-1][1]; ns,nn=SERIES[(k+1)%NS][0],SERIES[(k+1)%NS][1]
    strip="".join(f'<a href="#{slug}-{n:02d}"><span>{n:02d}</span>{im(f"{slug}-{n:02d}",600)}</a>' for n in range(1,len(items)+1))
    figs="".join(f'<figure id="{slug}-{n:02d}">{im(f"{slug}-{n:02d}",1600,lazy=n>1,sizes="(max-width:820px) 94vw, 80vw")}<figcaption><span>{name} {n:02d}</span><span>{n:02d} / {len(items):02d}</span></figcaption></figure>' for n in range(1,len(items)+1))
    ser+=f'''<section class="view serie" id="v-{slug}" data-title="{name}" hidden>
<div class="side"><header class="sh"><p class="k">Serie {k+1:02d} von {NS:02d}</p><h1>{name}</h1><p class="lead">{e(lead)}</p></header>
<div class="strip">{strip}</div></div>
<div class="works">{figs}</div>
<nav class="pn" aria-label="Weitere Serien"><a href="#{ps}"><span>Zurück</span>{(k-1)%NS+1:02d} {pn}</a><a href="#{ns}"><span>Weiter</span>{(k+1)%NS+1:02d} {nn}</a></nav>
</section>'''
# --- Kontaktbogen
rows=""
for k,(slug,name,lead,items) in enumerate(SERIES,1):
    fr="".join(f'<a href="#{slug}-{n:02d}">{im(f"{slug}-{n:02d}",600)}<span>{n:02d}</span></a>' for n in range(1,len(items)+1))
    rows+=f'<div class="row"><a class="rl" href="#{slug}"><span>{k:02d}</span>{name}</a><div class="fr">{fr}</div></div>'
kb=f'''<section class="view kb" id="v-kontaktbogen" data-title="Kontaktbogen" hidden>
<header class="sh"><p class="k">Alle {N} Arbeiten</p><h1>Kontaktbogen</h1><p class="lead">Jede Serie eine Zeile, jedes Bild eine Nummer. Wie auf einem Filmstreifen.</p></header>
{rows}</section>'''
# --- Über (Biografie von de.alextiffert.com/about, gelesen am 18.12.2026)
BIO=["Alex Tiffert ist ein in Lübeck ansässiger Fotograf. Er betrachtet die Welt nicht als eine Summe von Dingen, sondern als ein Geflecht von Beziehungen zwischen Menschen, Objekten und Räumen – und dieses Geflecht ist niemals statisch. In seinen Arbeiten untersucht er, wie die Realität durch die Wahrnehmung geprägt wird: durch das, was wir wahrnehmen, auswählen und in den Fokus rücken.",
"Er hat einen ganz eigenen Ansatz für die Straßenfotografie (Poetische Streetfotografie) entwickelt, der über die Dokumentation entscheidender Momente hinausgeht. Stattdessen betrachtet er die Straße als einen Raum, in dem die Realität fließend, vieldeutig und offen für Veränderungen wird.",
"Tiffert arbeitet intuitiv im öffentlichen Raum und reagiert auf flüchtige Konstellationen aus Licht, Farbe, Bewegung und menschlicher Präsenz. Reflexionen, Transparenzen, Schatten, Gesten und visuelle Überlagerungen verwandeln alltägliche städtische Situationen in vielschichtige Bilder. Anstatt die Welt als feststehende Ordnung darzustellen, zeigen seine Fotografien, wie Räume, Figuren und Bedeutungen durch den Akt des Sehens ständig neu konstruiert werden.",
"Seine Sichtweise ist geprägt von seiner Tätigkeit im Bereich der Organisationsentwicklung sowie von seiner langjährigen Auseinandersetzung mit Systemtheorie, Gruppendynamik, Spiritualität und Emotionspsychologie. Diese Fachgebiete beeinflussen sein Interesse daran, wie Menschen Bedeutung konstruieren, wie Wahrnehmung durch Kontext und Beziehungen beeinflusst wird und wie aus ein und derselben Situation unterschiedliche Realitäten entstehen können. Er promovierte auf dem Gebiet der Emotionspsychologie und ist unter seinem vollständigen Namen, Dr. Alexander Tiffert, im Bereich der Organisationsentwicklung tätig.",
"Zu seinen Fotobüchern gehören <i>Spuren der Suche</i>, <i>Urban Silence</i>, <i>Listen to the White Rabbit</i> und <i>Lettera d’amore</i>. Seine Werke wurden in Deutschland und im Ausland ausgestellt. Außerdem hält er Vorlesungen über Poetische Streetfotografie an Universitäten und Kunsthochschulen."]
pw,ph=works["portraet"]["res"][1100]; aw,ah=works["atelier"]["res"][1100]; gw,gh=works["glaskugel"]["res"][1100]
about=f'''<section class="view about" id="v-ueber" data-title="Über" hidden>
<div class="ab"><figure class="port"><img src="bilder/portraet-1100.jpg" width="{pw}" height="{ph}" alt="Alex Tiffert im Atelier" loading="lazy"></figure>
<div class="tx"><p class="k">Über</p><h1 class="vh">Über Alex Tiffert</h1>
<blockquote>„Ich liebe es, wenn die Wahrnehmung die Realität neu erfindet.“</blockquote>
<p class="lead">Alex Tiffert fotografiert und malt. In der Serie <a class="ext" href="https://www.alextiffert.com/work-1/layers" target="_blank" rel="noopener">Layers</a> übermalt er eigene Fotografien. Hier steht die Malerei für sich: abstrakt, die meisten Bilder entstanden 2021 und 2022.</p>
{"".join(f"<p>{p}</p>" for p in BIO)}
<p class="src">Biografie von <a href="https://www.alextiffert.com/about" target="_blank" rel="noopener">alextiffert.com</a></p></div></div>
<div class="duo"><figure><img src="bilder/atelier-1100.jpg" width="{aw}" height="{ah}" alt="Atelierwand mit Farbspuren und einem roten Bild" loading="lazy"><figcaption><span>Atelierwand</span></figcaption></figure>
<figure><a href="https://www.alextiffert.com" target="_blank" rel="noopener"><img src="bilder/glaskugel-1100.jpg" width="{gw}" height="{gh}" alt="Fotografie: Glaskugel vor der Atelierwand" loading="lazy"></a><figcaption><span>Glaskugel vor der Atelierwand</span><a class="ext" href="https://www.alextiffert.com/work-1/layers" target="_blank" rel="noopener">Layers: übermalte Fotografien</a></figcaption></figure></div>
</section>'''
contact='''<section class="view contact" id="v-kontakt" data-title="Kontakt" hidden>
<p class="k">Kontakt</p><h1>Anfragen zu Bildern und Ausstellungen</h1>
<p class="lead">Anfragen laufen über die Kontaktseite von alextiffert.com.</p>
<ul class="links"><li><a class="ext" href="https://www.alextiffert.com/contact" target="_blank" rel="noopener">Kontakt über alextiffert.com</a></li><li><a class="ext" href="https://www.instagram.com/alex_tiffert" target="_blank" rel="noopener">Instagram</a></li><li><a class="ext" href="https://www.alextiffert.com/work-1/layers" target="_blank" rel="noopener">Layers, übermalte Fotografien</a></li><li><a class="ext" href="https://www.alextiffert.com" target="_blank" rel="noopener">Fotografie</a></li></ul>
<p class="fine">Vorschau, Stand 18. Dezember 2026. Nur über den Link erreichbar und für Suchmaschinen gesperrt.</p>
</section>'''
logo='''<section class="view lg" id="v-logo" data-title="Logo" hidden>
<p class="k">Logo</p><h1>Sucher und Fleck</h1>
<p class="lead">Ein Zeichen für beide Arbeiten. Der Rahmen steht für den Bildausschnitt der Fotografie, der gelbe Fleck für die Malerei. Der Fleck hält sich nicht an den Rahmen.</p>
<p>Wie in der Serie Layers liegt die Farbe über dem Bild. Die Form des Flecks stammt aus den Tuschen, das Gelb aus den schwarz-gelben Bildern. Der Name ist gesetzt wie auf alextiffert.com: Inter Light, Versalien, weit gesperrt.</p>
<h2>Hauptform</h2>
<div class="t t2"><div class="f"><img src="logo/logo-malerei.svg" alt="Logo Alex Tiffert Malerei" width="420" height="100"></div><div class="f d"><img src="logo/logo-malerei-dunkel.svg" alt="Logo auf Schwarz" width="420" height="100"></div></div>
<h2>Ein Zeichen, zwei Seiten</h2>
<div class="t t2"><div class="f"><img src="logo/logo-fotografie.svg" alt="Logo Alex Tiffert Fotografie" width="420" height="100"></div><div class="f p"><img src="logo/logo-photography-dunkel.svg" alt="Logo Alex Tiffert Photography auf dunklem Grund" width="420" height="100"></div></div>
<p class="cap">Dasselbe Zeichen kann auf alextiffert.com stehen. Nur die zweite Zeile wechselt.</p>
<div class="t t2 gap"><div class="f"><img src="logo/logo-painting.svg" alt="Logo Alex Tiffert Painting" width="420" height="100"></div><div class="f"><img src="logo/logo-zeile-malerei.svg" alt="Logo in einer Zeile" width="520" height="100"></div></div>
<p class="cap">Englische Fassung und einzeilige Fassung für schmale Kopfzeilen.</p>
<h2>Zeichen allein</h2>
<div class="t t3"><div class="f"><img src="logo/signet.svg" alt="Zeichen" width="150" height="150"></div><div class="f d"><img src="logo/signet-dunkel.svg" alt="Zeichen auf Schwarz" width="150" height="150"></div><div class="f mini"><img src="logo/signet.svg" alt="" width="64" height="64"><img src="favicon.svg" alt="" width="32" height="32"><img src="favicon.svg" alt="" width="16" height="16"></div></div>
<p class="cap">Für Profilbilder, Stempel und das kleine Symbol im Browser.</p>
<h2>Zwei weitere Richtungen zur Auswahl</h2>
<div class="t t2"><div class="f"><img src="logo/variante-b.svg" alt="Variante B" width="420" height="100"></div><div class="f"><img src="logo/variante-c.svg" alt="Variante C" width="520" height="100"></div></div>
<p class="cap">Links ein Quadrat, zur Hälfte Fotografie, zur Hälfte Farbe. Rechts nur Schrift, ein gelber Punkt trennt Name und Fach.</p>
</section>'''
page=f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>Alex Tiffert · Malerei (Vorschau)</title>
<meta name="claude:search" content="Vorschau einer Künstlerseite für abstrakte Malerei. Eine große Liste von sieben Serien führt zu {N} Bildern, dazu ein dunkler Kontaktbogen mit allen Arbeiten, eine Seite Über mit Porträt und Biografie und ein Blatt mit dem Logo. Weißer Grund, große Serifenschrift, ein gelber Fleck als Akzent. Portfolio, Galerie, Werkübersicht.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="Alex Tiffert, Malerei. {N} abstrakte Arbeiten in sieben Serien.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<noscript><style>.view[hidden]{{display:block!important}}</style></noscript>
</head>
<body data-view="serien">
<header class="top"><a class="brand" href="#serien" aria-label="Alex Tiffert, Malerei, zur Übersicht">{SIG}<span class="wm">ALEX TIFFERT</span><span class="fach">Malerei</span></a>
<nav aria-label="Hauptmenü"><a href="#serien">Serien</a><a href="#kontaktbogen">Kontaktbogen</a><a href="#ueber">Über</a><a href="#kontakt">Kontakt</a><a class="ext" href="https://www.alextiffert.com" target="_blank" rel="noopener">Fotografie</a></nav></header>
<main>
{home}
{ser}
{kb}
{about}
{contact}
{logo}
</main>
<footer class="ft"><span>© Alex Tiffert</span><a href="#logo">Logo</a><span>Vorschau, für Suchmaschinen gesperrt</span></footer>
<script src="app.js"></script>
</body>
</html>
'''
open(OUT+"/index.html","w").write(page)
open(OUT+"/robots.txt","w").write("User-agent: *\nDisallow: /\n")
for f in ("site_build.py","logo_build.py"): shutil.copy(f"{S}/{f}",OUT+"/_quelle/")
tot=sum(os.path.getsize(os.path.join(OUT,"bilder",f)) for f in os.listdir(OUT+"/bilder"))
print(N,"Arbeiten",len(os.listdir(OUT+"/bilder")),"Dateien",round(tot/1e6,1),"MB", len(page))
small=[(k,v["lange_seite"]) for k,v in quelle.items() if v.get("lange_seite",9999)<1200]; print("klein:",small)
