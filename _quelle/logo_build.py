import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
P=sys.argv[1]
def font(w):
    f=TTFont(P+"/fonts/inter-latin-wght-normal.woff2"); return instantiateVariableFont(f,{"wght":w})
F={300:font(300),400:font(400),500:font(500)}
def text(s,wght,size,x,y,track):
    """Outline text. size = font size px, track in em. returns (svg path d, width)"""
    f=F[wght]; gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f["head"].unitsPerEm; sc=size/upm
    d=[]; cx=x
    for i,ch in enumerate(s):
        g=gs[cmap[ord(ch)]]; pen=SVGPathPen(gs, lambda v: f"{v:.2f}")
        g.draw(TransformPen(pen,(sc,0,0,-sc,cx,y))); d.append(pen.getCommands())
        cx+=g.width*sc+(track*size if i<len(s)-1 else 0)
    return " ".join(d), cx-x
BLOT="M62 10C74 8 88 16 90 30C92 42 84 46 82 54C80 62 70 64 60 60C50 56 40 52 40 40C40 28 44 22 48 18C52 14 56 11 62 10Z"
def signet(ink,gelb="#F5C400",frame=3):
    return (f'<path d="{BLOT}" fill="{gelb}"/>'
            f'<circle cx="88" cy="66" r="2.3" fill="{gelb}"/><circle cx="94" cy="75" r="1.4" fill="{gelb}"/><circle cx="84.5" cy="75.5" r="1" fill="{gelb}"/>'
            f'<rect x="9.5" y="30.5" width="58" height="58" fill="none" stroke="{ink}" stroke-width="{frame}"/>')
def svg(w,h,body,bg=None):
    r=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="Alex Tiffert">{r}{body}</svg>\n'
def lockup(sub,ink,grey):
    d1,w1=text("ALEX TIFFERT",300,30,122,56,0.18)
    d2,w2=text(sub,400,13.5,123,82,0.30)
    W=122+max(w1,w2)+8
    return svg(W,100,signet(ink)+f'<path d="{d1}" fill="{ink}"/><path d="{d2}" fill="{grey}"/>')
def line(sub,ink,grey):
    d1,w1=text("ALEX TIFFERT",300,30,122,70,0.18)
    d2,w2=text(sub,300,30,122+w1+46,70,0.18)
    x=122+w1+23
    return svg(122+w1+46+w2+8,100,signet(ink)+f'<path d="{d1}" fill="{ink}"/><path d="M{x+5:.1f} 44L{x-5:.1f} 74" stroke="{grey}" stroke-width="1.5"/><path d="{d2}" fill="{grey}"/>')
out=P+"/logo/"
INK="#111111"; CREAM="#F3EEE6"
open(out+"signet.svg","w").write(svg(100,100,signet(INK)))
open(out+"signet-dunkel.svg","w").write(svg(100,100,signet(CREAM)))
for sub,slug in (("MALEREI","malerei"),("PAINTING","painting"),("FOTOGRAFIE","fotografie"),("PHOTOGRAPHY","photography")):
    open(out+f"logo-{slug}.svg","w").write(lockup(sub,INK,"#6B6B6B"))
    open(out+f"logo-{slug}-dunkel.svg","w").write(lockup(sub,CREAM,"#A9A49B"))
open(out+"logo-zeile-malerei.svg","w").write(line("MALEREI",INK,"#6B6B6B"))
d,w=text("ALEX TIFFERT",300,30,0,30,0.18)
open(out+"wortmarke.svg","w").write(svg(w,38,f'<path d="{d}" fill="{INK}"/>'))
# Favicon: Signet auf Weiß, etwas kräftiger
open(P+"/favicon.svg","w").write(svg(100,100,signet(INK,frame=5),bg="#FFFFFF"))
# Varianten B und C (nur zur Auswahl)
dB,wB=text("ALEX TIFFERT",300,30,122,56,0.18); dB2,_=text("MALEREI",400,13.5,123,82,0.30)
B=('<rect x="12" y="20" width="60" height="60" fill="#111"/>'
   '<path d="M72 20L72 80L34 80C38 70 30 64 40 56C50 48 44 38 54 32C60 28 60 22 64 20Z" fill="#F5C400"/>')
open(out+"variante-b.svg","w").write(svg(122+wB+8,100,B+f'<path d="{dB}" fill="{INK}"/><path d="{dB2}" fill="#6B6B6B"/>'))
dC,wC=text("ALEX TIFFERT",300,30,4,60,0.18); dC2,wC2=text("MALEREI",300,30,4+wC+56,60,0.18)
open(out+"variante-c.svg","w").write(svg(4+wC+56+wC2+6,100,f'<path d="{dC}" fill="{INK}"/><circle cx="{4+wC+28:.1f}" cy="49" r="9" fill="#F5C400"/><path d="{dC2}" fill="{INK}"/>'))
print(sorted(os.listdir(out)))
