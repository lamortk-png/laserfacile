# Dessins originaux par thème. Lancer depuis la racine : python3 outils/dessins.py  (pip install shapely)
# Chaque dessin : des couches posées l'une sur l'autre. Les traits cachés par une couche du dessus disparaissent.
import json,math,re
from shapely.geometry import Polygon,LineString,Point,MultiPolygon,box
from shapely.ops import unary_union as U
from shapely import affinity as F
R,V,VF,OR,BL,CR,BR,BC,PE,RO,NO,BE,GR,OG,VI,PA='#c0282a','#1f6a42','#174f33','#e0b040','#f7f5f0','#f0d8b4','#9a6236','#d9ab76','#edbd94','#e79a7c','#3a2a26','#4f86b5','#b9bfc4','#e8892a','#6b4a8a','#f2b8a8'
E=1.75
def lisse(p,ferme=True,n=9):
    N=len(p);o=[]
    for i in range(N if ferme else N-1):
        a,b,c,d=(p[(i-1)%N],p[i],p[(i+1)%N],p[(i+2)%N]) if ferme else (p[max(0,i-1)],p[i],p[i+1],p[min(N-1,i+2)])
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    if not ferme:o.append(p[-1])
    return o
S=lambda *p:Polygon(lisse(p)).buffer(0)
G=lambda *p:Polygon(p).buffer(0)
def el(x,y,a,b=None,r=0):return F.rotate(F.scale(Point(x,y).buffer(1,32),a,b or a),r,origin=(x,y))
def arr(x0,y0,x1,y1,r):return box(x0+r,y0+r,x1-r,y1-r).buffer(r)
def mir(g):return F.scale(g,-1,1,origin=(0,0))
def cour(*p):return LineString(lisse(p,False))
def arc(x,y,a,b,d0,d1):return LineString([(x+a*math.cos(math.radians(d0+(d1-d0)*i/24)),y+b*math.sin(math.radians(d0+(d1-d0)*i/24))) for i in range(25)])
def coeur(x,y,w,h=None):
    h=h or w*.92;return Polygon([(x+16*math.sin(t)**3/32*w,y+(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)+2.55)/28.9*h) for t in[i/80*2*math.pi for i in range(80)]]).buffer(0)
def etoile(x,y,r,k=.45,n=5,a0=90):return Polygon([(x+(r*k if i%2 else r)*math.cos(math.radians(a0+i*180/n)),y+(r*k if i%2 else r)*math.sin(math.radians(a0+i*180/n))) for i in range(2*n)])
class D:
    def __init__(s,l):s.l=l;s.t=Polygon();s.z=[];TOUT.append(s)
    def c(s,g,co,w=E):  # forme colorée avec contour
        s.t=s.t.difference(g);s.z.append((co,g))
        if w:s.t=s.t.union(g.boundary.buffer(w/2))
        return s
    def a(s,g,co):s.z.append((co,g));return s      # couleur seule
    def dans(s,g,co,f,w=E):g=g.intersection(f);return s.c(g,co,w)
    def n(s,g):s.t=s.t.union(g);return s            # noir plein
    def l_(s,*g,w=1.5):
        for q in g:s.t=s.t.union(q.buffer(w/2))
        return s
    def b(s,g):s.t=s.t.difference(g);return s       # blanc dans le noir
    def yeux(s,x,y,a=3,b=4.1,cx=0):
        for q in(-1,1):s.n(el(cx+q*x,y,a,b)).b(el(cx+q*x+a*.32,y+b*.38,a*.34,a*.4))
        return s
    def joues(s,x,y,r=4.2,co=RO):
        for q in(-1,1):s.a(el(q*x,y,r,r*.72),co)
        return s
    def sourire(s,y,w=6,h=4.5,x=0):return s.l_(arc(x,y,w,h,200,340))
TOUT=[];T={}
def th(k,l):
    def f(g):d=D(l);g(d);T[k]=d;return g
    return f
# ---- Pâques
@th('lapin','Lapin')
def _(d):
    for q in(1,-1):
        o=F.rotate(S((0,50),(6.5,40),(7.5,24),(5,8),(-5,8),(-7.5,24),(-6.5,40)),-13*q,origin=(0,0));i=F.rotate(S((0,43),(3.4,35),(3.8,22),(2,12),(-2,12),(-3.8,22),(-3.4,35)),-13*q,origin=(0,0));d.c(F.translate(o,q*7,0),BL).c(F.translate(i,q*7,0),PA,1.2)
    d.c(S((0,14),(17,10),(26,-6),(25,-22),(13,-34),(0,-36),(-13,-34),(-25,-22),(-26,-6),(-17,10)),BL).joues(17,-19).yeux(10,-7).c(el(0,-14.5,3.4,2.4),RO,1.3).l_(LineString([(0,-17),(0,-20)]),arc(-3.4,-20,3.4,3.2,180,360),arc(3.4,-20,3.4,3.2,180,360))
    d.l_(*[LineString([(q*17,-15+y),(q*30,-13+y*2.2)]) for q in(1,-1) for y in(0,-3)],w=1)
    for q in(1,-1):d.c(S((0,-39),(q*8,-33),(q*16,-32),(q*17,-41),(q*15,-49),(q*7,-45)),BE)
    d.c(el(0,-39.5,4,4.4),OR)
@th('poussin','Poussin')
def _(d):
    d.c(S((-3,40),(0,50),(4,44),(9,48),(6,37)),OR)
    for q in(1,-1):d.c(S((q*24,2),(q*36,8),(q*39,-2),(q*33,-12),(q*24,-14)),OR)
    d.c(S((0,41),(18,36),(27,20),(28,0),(22,-20),(0,-26),(-22,-20),(-28,0),(-27,20),(-18,36)),'#f0cf5c').joues(17,9).yeux(10,18)
    d.c(G((-6,11),(6,11),(0,4)).buffer(1),OG)
    p=[(-31,-8),(-23,0),(-15,-9),(-7,1),(0,-9),(8,1),(16,-9),(23,0),(31,-8)];co=Polygon(p+lisse([(31,-8),(29,-28),(17,-44),(0,-50),(-17,-44),(-29,-28),(-31,-8)],False)).buffer(0)
    d.c(co,BL)
    for x,y in((-15,-22),(2,-20),(17,-25),(-6,-36),(9,-38)):d.c(el(x,y,3.3),(BE,R,V)[(int(x)+y)%3],1.2)
@th('oeuf','Œuf décoré')
def _(d):
    o=S((0,50),(16,43),(28,22),(35,-6),(32,-28),(18,-45),(0,-50),(-18,-45),(-32,-28),(-35,-6),(-28,22),(-16,43));d.c(o,BL)
    d.dans(box(-50,14,50,27),BE,o)
    d.dans(box(-50,-37,50,-24),R,o)
    z=[(x,6+(5 if i%2 else -5)) for i,x in enumerate(range(-45,46,9))];d.dans(LineString(z).buffer(3,join_style=2),OR,o,1.4)
    for x in(-20,-7,7,20):d.c(el(x,20.5,2.8),BL,1.2)
    for x in(-22,-11,0,11,22):d.c(coeur(x,-30.5,7),BL,1.2)
    for x in(-24,-12,0,12,24):
        for k in range(5):d.a(el(x+3*math.cos(k*1.2566+1.57),-12+3*math.sin(k*1.2566+1.57),2),VI);d.n(el(x+3*math.cos(k*1.2566+1.57),-12+3*math.sin(k*1.2566+1.57),1.7))
        d.b(el(x,-12,1.6))
    d.c(etoile(0,38,6.5),OR,1.3)
@th('panier',"Panier d'œufs")
def _(d):
    an=arc(0,-8,33,56,0,180);d.c(an.buffer(3.4,cap_style=2),BR)
    for a in range(12,180,14):d.l_(LineString([(29.6*math.cos(math.radians(a)),-8+52.6*math.sin(math.radians(a))),(36.4*math.cos(math.radians(a+5)),-8+59.4*math.sin(math.radians(a+5)))]),w=1.1)
    def oe(x,y,r,c,m):
        o=F.translate(F.rotate(S((0,17),(8,11),(11.5,-2),(8,-12),(0,-15),(-8,-12),(-11.5,-2),(-8,11)),r),x,y);d.c(o,c)
        if m:d.dans(F.rotate(box(-20,-1,20,4),r).buffer(0) if 0 else F.translate(F.rotate(box(-20,-1,20,5),r),x,y),BL,o,1.3)
        else:
            for a,b in((-4,5),(4,3),(0,-3)):d.c(el(x+a,y+b,1.9),BL,1)
    oe(-19,2,14,R,1);oe(19,2,-14,V,0);oe(0,5,0,BE,1);oe(-10,-4,8,OR,0);oe(11,-4,-8,VI,1)
    d.c(G((-37,-9),(37,-9),(29,-50),(-29,-50)).buffer(1),BC);p=G((-37,-9),(37,-9),(29,-50),(-29,-50))
    for y in(-20,-30,-40):d.l_(LineString([(-37,y),(37,y)]).intersection(p))
    for j,y in enumerate((-9,-20,-30,-40)):
        for x in range(-36+4*(j%2),38,8):d.l_(LineString([(x,y),(x*.97,y-10)]).intersection(p),w=1.2)
    d.c(arr(-40,-13,40,-5,4),BR)
@th('cloche','Cloche de Pâques')
def _(d):
    d.c(el(0,-39,7),BR);d.c(S((0,30),(13,25),(19,10),(22,-12),(34,-30),(33,-35),(0,-36),(-33,-35),(-34,-30),(-22,-12),(-19,10),(-13,25)),OR)
    d.l_(cour((-25,-20),(0,-24),(25,-20)),cour((-20,0),(0,-3),(20,0)),cour((-12,18),(-14,8)));d.c(etoile(0,9,6.5),BL,1.3)
    for q in(1,-1):d.c(S((0,33),(q*10,44),(q*24,48),(q*27,36),(q*22,27),(q*9,28)),R).l_(cour((q*6,35),(q*13,37),(q*18,37)),w=1.2);
    for q in(1,-1):d.c(S((q*2,31),(q*9,26),(q*17,14),(q*24,17),(q*13,29),(q*5,34)),R)
    d.c(el(0,34,5,5.5),R)
@th('mouton','Agneau')
def _(d):
    for x in(-17,-7,9,19):d.c(arr(x-3.6,-50,x+3.6,-22,2),NO)
    co=U([el(24*math.cos(a),-8+15*math.sin(a),11) for a in[i*math.pi/5 for i in range(10)]]+[el(0,-8,24,15)]);d.c(co,BL).l_(arc(14,-8,5,5,150,360),arc(24,0,4,4,120,330),arc(8,-17,4.5,4,150,350),w=1.3)
    for q in(1,-1):d.c(F.translate(F.rotate(S((0,0),(9,4),(17,0),(9,-4)),-22 if q>0 else 202,origin=(0,0)),-14+q*11,24),PE)
    d.c(S((-14,36),(-2,31),(0,16),(-6,3),(-14,-1),(-22,3),(-28,16),(-26,31)),CR)
    d.c(U([el(-14+x,y,r) for x,y,r in((-10,34,7),(0,38,8.5),(10,34,7),(-5,31,6),(5,31,6))]),BL).yeux(6,18,2.3,3.2,-14).c(el(-14,9,2.6,1.9),RO,1.1).l_(arc(-14,7,3.6,3,205,335),w=1.2)
    for q in(-1,1):d.a(el(-14+q*9,12,2.6,1.9),RO)
# ---- Halloween
@th('citrouille','Citrouille')
def _(d):
    d.c(S((-3,28),(-5,40),(-11,47),(-4,50),(4,42),(5,28)),V)
    for x,a in((-27,19),(27,19),(-14,21),(14,21),(0,17)):d.c(el(x,-8,a,37 if abs(x)<20 else 32),OG)
    d.c(S((4,33),(14,42),(27,40),(22,31),(11,28)),V).l_(cour((6,33),(15,36),(23,37)),w=1.1)
    for q in(1,-1):d.n(G((q*8,3),(q*25,5),(q*15,17)).buffer(1.2))
    d.n(G((-4,-7),(4,-7),(0,0)).buffer(.8));b=Polygon(lisse([(-29,-10),(-14,-18),(0,-20),(14,-18),(29,-10)],False)+lisse([(29,-10),(17,-30),(0,-35),(-17,-30),(-29,-10)],False)).buffer(.6)
    d.n(b).b(U([box(-13,-21,-6,-13),box(6,-21,13,-13),box(-4,-37,4,-28.5)]).intersection(b.buffer(-.1)))
@th('fantome','Fantôme')
def _(d):
    p=[(-27,-44),(-20,-37),(-13,-47),(-6,-39),(1,-49),(8,-39),(15,-47),(21,-37),(28,-44)]
    d.c(Polygon(lisse([(28,-44),(25,-10),(38,6),(36,14),(26,10),(22,30),(10,47),(0,50),(-10,47),(-22,30),(-26,10),(-36,14),(-38,6),(-25,-10),(-27,-44)],False)+lisse(p,False)).buffer(0),BL).joues(15,11,4.4,PA).yeux(8.5,22,3.4,5)
    d.n(el(0,7,5,6.4)).a(el(0,4,3.4,2.6),RO).b(el(0,3.6,3.2,2)).l_(cour((-14,-15),(-15,-28)),cour((14,-15),(15,-28)),cour((0,-17),(1,-31)),w=1.2)
@th('chauve','Chauve-souris')
def _(d):
    for q in(1,-1):
        a=lisse([(q*10,14),(q*30,34),(q*52,40),(q*78,30)],False)+lisse([(q*78,30),(q*70,14),(q*72,-6)],False)+lisse([(q*72,-6),(q*62,4),(q*50,-2)],False)+lisse([(q*50,-2),(q*48,-10),(q*47,-22)],False)+lisse([(q*47,-22),(q*36,-10),(q*24,-14)],False)+[(q*8,-20)]
        d.c(Polygon(a).buffer(0),VI).l_(cour((q*14,12),(q*36,18),(q*50,-2)),cour((q*30,34),(q*50,24),(q*72,-6)),w=1.3)
        d.c(G((q*6,30),(q*22,50),(q*22,24)).buffer(1),'#4c3466')
    d.c(S((0,34),(18,30),(24,14),(20,-12),(10,-30),(0,-34),(-10,-30),(-20,-12),(-24,14),(-18,30)),'#4c3466')
    for q in(1,-1):d.c(el(q*8.5,14,6.4,7.4),BL,1.4);d.n(el(q*7.4,13,3,4.2)).b(el(q*7.4+1,14.6,1))
    d.n(arc(0,2,8,6,180,360).buffer(1).union(Polygon(list(arc(0,2,8,6,180,360).coords))));d.b(U([G((-6,2.2),(-2.4,2.2),(-4.2,-2.4)),G((6,2.2),(2.4,2.2),(4.2,-2.4))]))
@th('sorciere','Chapeau de sorcière')
def _(d):
    d.c(el(0,-34,56,13),'#4c3466');c=S((-28,-30),(-20,-4),(-12,18),(-4,34),(12,46),(26,44),(30,36),(18,32),(14,22),(20,0),(28,-30),(0,-36));d.c(c,VI)
    d.dans(S((-60,-18),(0,-25),(60,-18),(60,-36),(0,-42),(-60,-36)).intersection(box(-60,-60,60,0)),OG,c);d.c(arr(-9,-37,9,-20,2.5).difference(arr(-4.5,-33,4.5,-24,1.5)),OR,1.5)
    d.l_(cour((2,30),(8,27),(13,28)),cour((-10,8),(-2,5),(4,7)),w=1.3);d.c(etoile(-2,-6,5),OR,1.2);d.c(etoile(9,12,3.4),OR,1.1)
@th('araignee','Araignée')
def _(d):
    d.l_(LineString([(0,50),(0,10)]),w=1.4)
    for q in(1,-1):
        for a in(((16,2),(34,22),(46,4)),((18,-6),(40,4),(52,-16)),((18,-14),(38,-14),(46,-36)),((14,-22),(28,-30),(30,-49))):d.n(LineString([(q*x,y) for x,y in a]).buffer(1.6))
    d.c(el(0,-10,23,21),NO).b(U([]) if 0 else Polygon());d.n(el(0,-10,23,21));d.b(etoile(0,2,3.4,.4,4))
    for q in(1,-1):d.c(el(q*8.2,-10,6.6,7.6),BL,1);d.n(el(q*7,-10,2.8,3.8)).b(el(q*7+.9,-8.6,.9))
    d.b(arc(0,-20,6,4,200,340).buffer(.8))
# ---- Amour et mariage
@th('coeurs','Deux cœurs')
def _(d):
    d.c(F.rotate(coeur(-20,8,66),14),R).c(F.rotate(coeur(24,-10,54),-14),RO).l_(F.rotate(arc(-36,18,10,10,110,190),0),arc(10,0,8,8,100,180),w=2.2)
@th('alliances','Alliances')
def _(d):
    a=el(-19,-14,33);b=el(-19,-14,25.5);c=el(21,-14,29);e=el(21,-14,22)
    d.c(a.difference(b),OR).c(c.difference(e),GR);k=a.difference(b).intersection(box(-10,-60,30,-14));d.t=d.t.difference(k);d.a(k,OR);d.t=d.t.union(a.boundary.union(b.boundary).buffer(E/2).intersection(box(-10,-60,30,-14))).difference(Polygon())
    g=G((21-13,33),(21-7,41),(21+7,41),(21+13,33),(21,17));d.c(g,'#dcebf3').l_(LineString([(8,33),(34,33)]),LineString([(16,33),(21,18)]),LineString([(26,33),(21,18)]),LineString([(14,41),(16,33),(21,41),(26,33),(28,41)]),w=1.1)
    d.l_(*[LineString([(21+20*math.cos(math.radians(t)),30+20*math.sin(math.radians(t))),(21+26*math.cos(math.radians(t)),30+26*math.sin(math.radians(t)))]) for t in(40,90,140)],w=1.6)
    d.c(coeur(-19,34,17),R)
@th('colombe','Colombe')
def _(d):
    d.c(S((-26,-6),(-50,-10),(-62,-22),(-52,-24),(-58,-34),(-44,-32),(-22,-20)),BL)
    d.c(S((-30,-10),(-10,-2),(10,4),(20,16),(32,20),(41,12),(40,0),(30,-18),(12,-30),(-12,-28)),BL)
    d.c(S((8,2),(4,24),(-8,42),(-26,50),(-24,40),(-36,38),(-30,28),(-40,22),(-30,14),(-26,0),(-10,-10)),BL).l_(cour((-24,40),(-12,30),(-4,14)),cour((-30,28),(-18,20),(-10,6)),cour((-30,14),(-22,8),(-16,0)),w=1.3)
    d.c(G((40,13),(52,8),(41,5)).buffer(.8),OR).n(el(33,11,2,2.5)).b(el(33.6,12,.7))
    d.l_(cour((50,7),(56,0),(58,-14)),w=1.6)
    for x,y,r in((52,0,-40),(60,-4,20),(53,-10,-50),(62,-14,10)):d.c(F.rotate(el(x,y,5,2.2),r),V,1.1)
    d.c(coeur(20,42,12),R,1.5)
@th('rose','Rose')
def _(d):
    d.c(cour((0,2),(-2,-20),(1,-50)).buffer(1.8),V)
    for q,y in((1,-22),(-1,-32)):d.c(S((0,y-6),(q*8,y+6),(q*24,y+9),(q*26,y+4),(q*15,y-6)),V).l_(cour((q*2,y-4),(q*12,y+1),(q*21,y+5)),w=1.1)
    d.c(S((-22,30),(-25,12),(-14,-2),(0,-6),(14,-2),(25,12),(22,30),(10,26),(0,30),(-10,26)),R)
    d.c(S((-15,38),(-19,24),(-8,10),(4,6),(16,18),(17,36),(8,44),(-6,45)),R);d.c(S((-22,30),(-12,26),(2,12),(4,-5),(-14,-2),(-25,12)),R);d.c(S((22,30),(14,24),(4,10),(3,-5),(14,-2),(25,12)),R)
    d.l_(cour((-9,37),(-4,41),(5,40),(10,34),(6,27),(-2,27),(-6,32),(-1,35),(3,33)),w=1.6)
@th('ourson','Ourson au cœur')
def _(d):
    for q in(1,-1):d.c(el(q*18,40,9.5),BR).c(el(q*18,40,5),BC,1.2)
    for q in(1,-1):d.c(el(q*17,-42,11,8,-q*12),BR).c(el(q*18,-42,5.5,4,-q*12),BC,1.1)
    d.c(el(0,-22,24,23),BR);d.c(el(0,23,27,22),BR).c(el(0,14,12.5,9.5),CR,1.4).joues(20,15,3.6).yeux(9.5,26,2.7,3.6).n(el(0,18.5,3.6,2.5)).l_(LineString([(0,16),(0,13)]),arc(-3,13,3,2.6,180,360),arc(3,13,3,2.6,180,360),w=1.3)
    d.c(coeur(0,-20,32),R)
    for q in(1,-1):d.c(el(q*18,-16,7,10.5,q*48),BR)
# ---- Naissance
@th('biberon','Biberon')
def _(d):
    d.c(S((0,50),(5,46),(5,39),(11,33),(11,27),(-11,27),(-11,33),(-5,39),(-5,46)),CR);d.c(arr(-15,18,15,29,3),BE).l_(*[LineString([(x,20.5),(x,26.5)]) for x in(-9,-3,3,9)],w=1.2)
    c=arr(-19,-50,19,19,9);d.c(c,BL).dans(box(-30,-60,30,-2),'#f6e7c8',c,1.3);d.l_(*[LineString([(9,y),(17,y)]) for y in(8,-2,-12,-22,-32)],w=1.2);d.c(coeur(-3,-27,17),R)
@th('landau','Landau')
def _(d):
    d.l_(cour((34,6),(46,12),(50,24)),w=3);d.n(el(50,25,3.4))
    for x in(-20,20):d.c(el(x,-38,12).difference(el(x,-38,8)),NO,1).c(el(x,-38,3),OR,1.2).l_(*[LineString([(x+3*math.cos(a),-38+3*math.sin(a)),(x+8.4*math.cos(a),-38+8.4*math.sin(a))]) for a in[k*math.pi/4 for k in range(8)]],w=1)
    d.l_(cour((-26,-27),(0,-22),(26,-27)),w=2.6)
    n=Polygon([(-38,6),(38,6)]+lisse([(38,6),(33,-14),(17,-25),(-17,-25),(-33,-14),(-38,6)],False)).buffer(0);d.c(n,BE);d.dans(box(-60,-3,60,3),BL,n,1.2)
    h=Polygon([(-2,6)]+list(arc(-2,6,38,42,90,180).coords)).buffer(0);d.c(h,'#7fb0d6');d.l_(*[LineString([(-2,6),(-2+38*math.cos(math.radians(a)),6+42*math.sin(math.radians(a)))]) for a in(113,136,158)],w=1.4)
    for a in(101,124,147,169):d.c(el(-2+38*math.cos(math.radians(a)),6+42*math.sin(math.radians(a)),6),BL,1.3)
    d.t=d.t.difference(h.buffer(-E));d.t=d.t.union(U([LineString([(-2,6),(-2+38*math.cos(math.radians(a)),6+42*math.sin(math.radians(a)))]).buffer(.7) for a in(113,136,158)]));d.a(h,'#7fb0d6');d.t=d.t.union(h.boundary.buffer(E/2))
    d.c(coeur(0,-13,13),R,1.4)
@th('dodo','Lune endormie')
def _(d):
    l=el(0,0,47).difference(el(24,12,38));d.c(l.buffer(-1.5).buffer(1.5),'#f0cf5c');d.l_(arc(-25,2,6,4.5,195,345),arc(-21,-19,6,4.5,200,330));d.a(el(-32,-10,4,3),RO).l_(*[LineString([(-25+6*math.cos(math.radians(t)),2+4.5*math.sin(math.radians(t))),(-25+9*math.cos(math.radians(t)),2+7.4*math.sin(math.radians(t)))]) for t in(225,270,315)],w=1.1)
    b=S((-34,34),(-20,50),(6,50),(20,42),(8,30),(-10,20));d.c(etoile(18,6,9),OR);d.c(etoile(36,28,6.5),OR);d.c(etoile(36,-14,5.5),OR);d.l_(LineString([(18,40),(18,15)]),w=1.1)
@th('canard','Canard de bain')
def _(d):
    d.c(S((-36,2),(-46,12),(-40,-14),(-26,-32),(0,-38),(24,-34),(36,-18),(34,0),(22,8),(4,4),(-14,0)),'#f0cf5c')
    d.c(S((-24,-4),(-8,-2),(10,-8),(6,-20),(-10,-26),(-24,-20)),'#e6bd42').l_(cour((-16,-12),(-6,-13),(0,-17)),w=1.3)
    d.c(el(17,22,21,20),'#f0cf5c');d.c(S((36,24),(44,20),(54,20),(52,13),(42,10),(35,13)),OG).l_(cour((37,17),(45,16),(52,17)),w=1.2);d.n(el(24,27,3,4)).b(el(25,28.8,1.1)).a(el(15,16,4,2.8),RO)
    d.c(S((10,40),(12,50),(18,45),(24,49),(22,40)),'#f0cf5c')
    for i,x in enumerate(range(-48,60,16)):d.l_(arc(x,-44,8,5,180,360),w=1.8)
# ---- Anniversaire et fêtes
@th('gateau','Gâteau')
def _(d):
    for x,c in((-14,BE),(0,R),(14,V)):d.c(arr(x-2.4,20,x+2.4,37,1),c).c(S((x,50),(x+3.6,42),(x,37.6),(x-3.6,42)),OR,1.3)
    def et(x,y0,y1,co,n):
        d.c(arr(-x,y0,x,y1,3),co);st=2*x/n
        pt=[(-x,y1)]
        for i in range(n):
            a=-x+i*st;pt+= [(a+st*.12,y1-5),(a+st*.5,y1-(12 if i%2 else 8.5)),(a+st*.88,y1-5)]
        d.c(Polygon([(-x,y1-1),(x,y1-1)][::-1] and lisse(pt+[(x,y1)],False)).buffer(.5),BL)
    et(24,-6,22,RO,5);et(38,-43,-4,BC,7)
    for x in(-26,-9,9,26):d.c(coeur(x,-29,9),R,1.3)
    d.c(arr(-48,-50,48,-42,3.5),GR)
@th('ballons','Ballons')
def _(d):
    for x,y,c,r in((-24,16,BE,10),(24,16,V,-10),(0,26,R,0)):
        d.l_(cour((x*.93,y-24),(x*.35,-28),(0,-48)),w=1.3);d.c(F.rotate(G((x,y-21),(x-4,y-27),(x+4,y-27)).buffer(.5),r,origin=(x,y)),c,1.4).c(F.rotate(S((x,y+24),(x+14,y+17),(x+18,y+2),(x+10,y-14),(x,y-22),(x-10,y-14),(x-18,y+2),(x-14,y+17)),r,origin=(x,y)),c).l_(F.rotate(arc(x,y+2,12,15,100,160),r,origin=(x,y)),w=2)
    for q in(1,-1):d.c(S((0,-42),(q*8,-36),(q*13,-41),(q*8,-47)),OR,1.4)
    d.c(el(0,-42,2.6),OR,1.3)
@th('cadeau','Cadeau')
def _(d):
    d.c(arr(-33,-50,33,8,2),R).c(box(-6.5,-50,6.5,8),OR);d.c(arr(-38,5,38,21,2),R).c(box(-7.5,5,7.5,21),OR)
    for q in(1,-1):d.c(S((0,22),(q*8,38),(q*22,49),(q*32,42),(q*28,28),(q*14,21)),OR).c(S((q*7,27),(q*14,36),(q*23,40),(q*22,31),(q*13,26)),'#b98a2a',1.3)
    d.c(el(0,26,6.5,6),OR)
    for x,y in((-20,-8),(20,-8),(-20,-34),(20,-34)):d.c(etoile(x,y,5.5),BL,1.2)
@th('coupes','Verres de fête')
def _(d):
    for q in(1,-1):
        f=lambda g:F.translate(F.rotate(g,q*17,origin=(0,0)),q*22,0)
        d.c(f(arr(-12,-48,12,-43,2)),'#dcebf3').c(f(box(-1.6,-44,1.6,-14)),'#dcebf3');v=S((-9,37),(9,37),(10,14),(6,-8),(0,-15),(-6,-8),(-10,14));v=Polygon([(-9,38),(9,38)]+lisse([(9,38),(10,14),(6,-8),(0,-15),(-6,-8),(-10,14),(-9,38)],False)).buffer(0);d.c(f(v),'#dcebf3');d.c(f(v.buffer(-2.2).intersection(box(-30,-30,30,24))),OR,1.2)
        for x,y in((-3,4),(3,11),(-2,17),(1,-4)):d.c(f(el(x,y,1.5)),BL,.9)
    d.c(etoile(0,45,5),OR,1.2)
    for a in(-28,28):d.l_(LineString([(a*.3,37),(a*.55,46)]),w=1.5)
@th('trophee','Coupe du vainqueur')
def _(d):
    for q in(1,-1):d.c(LineString(lisse([(q*20,34),(q*38,34),(q*36,14),(q*16,4)],False)).buffer(3.2),OR)
    d.c(arr(-19,-50,19,-38,2),BR).c(S((-6,-14),(6,-14),(5,-28),(13,-38),(-13,-38),(-5,-28)),OR)
    d.c(Polygon([(-25,46),(25,46)]+lisse([(25,46),(23,18),(13,-6),(0,-16),(-13,-6),(-23,18),(-25,46)],False)).buffer(0),OR).c(arr(-28,43,28,50,3),OR).c(etoile(0,20,12),BL,1.6).l_(cour((-18,36),(-16,18),(-10,4)),w=1.6)
# ---- Animaux
@th('chaton','Chat')
def _(d):
    for q in(1,-1):d.c(G((q*8,30),(q*31,50),(q*36,10)).buffer(1.5),'#e0a060').c(G((q*16,30),(q*28,41),(q*31,18)).buffer(.6),PA,1.2)
    d.c(S((0,35),(20,31),(35,12),(36,-10),(24,-28),(0,-34),(-24,-28),(-36,-10),(-35,12),(-20,31)),'#e0a060').c(S((0,-6),(12,-6),(17,-16),(10,-25),(0,-26),(-10,-25),(-17,-16),(-12,-6)),BL,0)
    d.joues(24,-10).yeux(14,5,4,5.4).n(S((-3.6,-7),(3.6,-7),(0,-11))).l_(LineString([(0,-10),(0,-14)]),arc(-4,-14,4,3.4,180,360),arc(4,-14,4,3.4,180,360),LineString([(0,34),(0,22)]),LineString([(-8,33),(-7,24)]),LineString([(8,33),(7,24)]))
    d.l_(*[LineString([(q*24,-14+y),(q*44,-11+y*2.4)]) for q in(1,-1) for y in(2,-2)],w=1.2)
    d.c(S((-24,-29),(0,-36),(24,-29),(25,-37),(0,-44),(-25,-37)),R).c(el(0,-43,5.4),OR).l_(LineString([(-4.6,-43),(4.6,-43)]),w=1.1)
@th('chiot','Chien')
def _(d):
    d.c(S((0,44),(20,41),(31,24),(31,0),(22,-20),(0,-27),(-22,-20),(-31,0),(-31,24),(-20,41)),'#d9b48a');d.dans(el(14,16,12,16,-10),'#8a5732',S((0,44),(20,41),(31,24),(31,0),(22,-20),(0,-27),(-22,-20),(-31,0),(-31,24),(-20,41)),0)
    for q in(1,-1):d.c(S((q*18,42),(q*33,36),(q*43,16),(q*44,-8),(q*36,-14),(q*28,-2),(q*26,18)),'#8a5732')
    d.c(S((0,8),(12,3),(17,-9),(10,-20),(0,-23),(-10,-20),(-17,-9),(-12,3)),BL,1.4).c(S((-5,-15),(5,-15),(5,-26),(0,-30),(-5,-26)),RO,1.4).yeux(13,17,3.4,4.5).n(S((-6,4),(0,6),(6,4),(4,-2),(0,-4),(-4,-2))).l_(LineString([(0,-4),(0,-10)]),arc(-5,-10,5,5,180,360),arc(5,-10,5,5,180,360))
    d.c(S((-22,-26),(0,-34),(22,-26),(24,-35),(0,-43),(-24,-35)),BE).c(el(0,-42.5,7),OR).c(coeur(0,-42.5,7),R,1)
@th('hibou','Hibou')
def _(d):
    d.c(arr(-44,-50,44,-43,3),BR)
    for q in(1,-1):d.c(S((q*22,16),(q*36,0),(q*36,-22),(q*22,-36),(q*18,-10)),'#8a5732')
    d.c(S((0,34),(16,40),(28,50),(30,32),(29,6),(26,-22),(14,-40),(0,-43),(-14,-40),(-26,-22),(-29,6),(-30,32),(-28,50),(-16,40)),BR);v=S((0,2),(14,0),(19,-16),(12,-34),(0,-38),(-12,-34),(-19,-16),(-14,0));d.c(v,CR,1.4)
    for j,y in enumerate((-8,-17,-26)):d.l_(*[arc(x,y,3.6,3.4,180,360) for x in((-8,0,8) if j%2==0 else(-11,-4,4,11))],w=1.2)
    for q in(1,-1):d.c(el(q*12,20,12.5),BL).c(el(q*12,20,8.6),OR,1.3).n(el(q*12,20,5.2)).b(el(q*12+1.8,22.2,1.7))
    d.c(G((-4.5,14),(4.5,14),(0,3)).buffer(1),OG)
    for q in(1,-1):d.c(U([el(q*9+x,-43,2.4,4) for x in(-4,0,4)]),OG,1.2)
@th('renard','Renard')
def _(d):
    for q in(1,-1):d.c(G((q*8,26),(q*34,50),(q*38,8)).buffer(1.5),OG).c(G((q*18,28),(q*30,40),(q*32,18)).buffer(.6),NO,1)
    t=Polygon(lisse([(0,32),(22,28),(38,8),(46,-10),(30,-22),(12,-40),(0,-46),(-12,-40),(-30,-22),(-46,-10),(-38,8),(-22,28)])).buffer(0);d.c(t,OG)
    for q in(1,-1):d.dans(S((q*50,-10),(q*26,-4),(q*14,-14),(q*4,-28),(q*2,-50),(q*30,-40)),BL,t,1.4)
    d.joues(27,-13,4.4).yeux(15,2,3.4,4.8).n(el(0,-41,5,3.8)).l_(LineString([(0,30),(0,20)]),w=1.5)
@th('poisson','Poisson')
def _(d):
    d.c(S((-30,0),(-48,24),(-62,28),(-56,0),(-62,-28),(-48,-24)),BE).l_(LineString([(-42,4),(-54,14)]),LineString([(-42,-4),(-54,-14)]),w=1.3)
    d.c(S((-14,22),(-6,44),(16,46),(26,26)),BE).c(S((-6,-22),(-2,-42),(14,-40),(14,-24)),BE);c=S((-36,0),(-18,22),(10,31),(36,22),(52,2),(38,-20),(10,-30),(-18,-22));d.c(c,BE)
    for x in(-14,16):d.dans(S((x-5,40),(x+5,40),(x+9,0),(x+5,-40),(x-5,-40),(x-1,0)),OR,c)
    d.n(el(36,8,3.8,5)).b(el(37.2,10,1.4)).a(el(33,-5,4,2.8),RO).l_(arc(45,-4,6,5,190,280),cour((-2,4),(4,0),(-2,-5)))
    for x,y,r in((60,16,3.4),(66,28,2.4),(62,38,3)):d.c(el(x,y,r),'#dcebf3',1.2)
# ---- Nature
@th('soleil','Soleil')
def _(d):
    for i in range(12):
        a=i*30;L=50 if i%2==0 else 43;d.c(F.rotate(G((-6,28),(6,28),(0,L)).buffer(.8),a,origin=(0,0)),OG if i%2 else OR)
    d.c(el(0,0,27),'#f0cf5c').joues(16,-4).yeux(9,6).sourire(-4,9,8)
@th('trefle','Trèfle porte-bonheur')
def _(d):
    d.c(cour((0,2),(4,-22),(16,-46)).buffer(2.4),V)
    for a in(0,90,180,270):d.c(F.rotate(coeur(0,26,42,40),a,origin=(0,4)),V).l_(F.rotate(LineString([(0,8),(0,24)]),a,origin=(0,4)),w=1.4)
@th('champignon','Champignon')
def _(d):
    d.c(S((-14,2),(-12,-20),(-19,-42),(0,-48),(19,-42),(12,-20),(14,2)),CR);h=Polygon(lisse([(-46,2),(-40,28),(-20,46),(0,50),(20,46),(40,28),(46,2)],False)+lisse([(46,2),(24,-7),(0,-9),(-24,-7),(-46,2)],False)).buffer(0);d.c(h,R)
    for x,y,r in((0,30,9),(-25,17,7),(25,17,7),(-4,6,5),(38,3,5),(-39,0,4)):d.dans(el(x,y,r,r*.9),BL,h,1.4)
    d.joues(9,-28,2.8).yeux(6,-21,2,2.9).sourire(-26,4,3.4)
    for q in(1,-1):d.c(G((q*18,-49),(q*20,-34),(q*25,-46),(q*31,-36),(q*32,-49)).buffer(.6),V,1.3)
# ---- Famille et école
@th('bouquet','Bouquet')
def _(d):
    for x in(-10,-3,4,11):d.c(LineString([(x*.5,-20),(x*1.5,-49)]).buffer(1.5),V,1.3)
    for x,y,r in((-34,6,150),(34,6,30),(-26,-6,170),(26,-6,10)):d.c(F.rotate(el(x,y,11,5),r-90 if 0 else r),V,1.4)
    d.c(G((-30,8),(30,8),(7,-24),(-7,-24)).buffer(1.5),CR).l_(LineString([(-14,6),(-3,-23)]),LineString([(14,6),(3,-23)]),w=1.3)
    def fl(x,y,c,r=11):
        d.c(U([el(x+r*.62*math.cos(k*math.pi/3),y+r*.62*math.sin(k*math.pi/3),r*.48) for k in range(6)]),c).c(el(x,y,r*.36),OR,1.3)
    fl(-15,36,BL,12);fl(15,36,RO,12);fl(-28,17,VI,12);fl(28,17,BL,12);fl(0,19,R,15)
    for q in(1,-1):d.c(S((0,-22),(q*10,-15),(q*17,-21),(q*10,-28)),R)
    d.c(el(0,-22,3.6),R)
@th('moustache','Moustache et nœud')
def _(d):
    m=S((0,30),(12,38),(28,36),(42,26),(58,30),(62,40),(66,28),(54,14),(34,12),(12,16),(0,22));m=U([m,mir(m)]);d.c(m,NO).n(m).b(cour((10,31),(24,31),(38,23)).buffer(.8)).b(cour((-10,31),(-24,31),(-38,23)).buffer(.8))
    for q in(1,-1):d.c(S((q*2,-16),(q*20,-3),(q*40,2),(q*42,-20),(q*40,-42),(q*20,-37),(q*2,-24)),R).l_(cour((q*8,-18),(q*18,-14),(q*26,-13)),cour((q*8,-23),(q*18,-26),(q*26,-27)),w=1.4)
    d.c(arr(-8,-30,8,-10,4),R)
@th('diplome','Toque de diplômé')
def _(d):
    d.c(Polygon([(-28,16),(28,16)]+lisse([(28,16),(28,-14),(0,-24),(-28,-14),(-28,16)],False)).buffer(0),'#2c3644').c(G((0,44),(56,20),(0,-4),(-56,20)).buffer(1),'#2c3644').b(LineString([(-44,20),(0,38.5),(44,20)]).buffer(.6))
    d.c(el(0,20,4,2.4),OR,1.2);d.c(LineString([(2,20),(44,10),(44,-14)]).buffer(1.3),OR,1.1).c(G((40,-14),(48,-14),(51,-32),(37,-32)).buffer(.8),OR,1.3).l_(LineString([(42,-18),(41,-31)]),LineString([(46,-18),(47,-31)]),w=1)
    f=lambda g:F.rotate(g,-7,origin=(0,-40));d.c(f(arr(-34,-50,24,-36,3)),CR).c(f(el(24,-43,4,7)),CR).l_(f(arc(24,-43,2,3.6,0,300)),w=1.1).c(f(box(-9,-50.5,-2,-35.5)),R)
@th('livre','Livre')
def _(d):
    for q in(1,-1):d.c(S((0,-34),(q*28,-28),(q*56,-32),(q*56,24),(q*28,30),(0,22)) if 0 else Polygon([(0,-38),(q*56,-34),(q*56,26),(0,22)]).buffer(1),BE)
    for q in(1,-1):
        p=Polygon(lisse([(0,28),(q*14,36),(q*32,37),(q*50,31)],False)+lisse([(q*50,-27),(q*32,-22),(q*14,-23),(0,-32)],False)).buffer(0);d.c(p,BL)
        if q<0:d.l_(*[cour((-7,y),(-20,y+5),(-32,y+6),(-43,y+3)) for y in(20,11,2,-7,-16)],w=1.4)
    d.c(etoile(26,10,14),OR,1.6)
# ---- Saint-Nicolas
@th('nicolas','Saint Nicolas')
def _(d):
    d.c(S((-24,-30),(-34,-49),(0,-51),(34,-49),(24,-30)).intersection(box(-60,-49.5,60,0)),R)
    d.c(LineString([(33,-49),(33,24)]+lisse([(33,24),(33,38),(42,44),(50,36),(45,28),(40,32)],False)).buffer(1.6),OR,1.3)
    d.c(S((-21,10),(-25,-8),(-20,-30),(0,-46),(20,-30),(25,-8),(21,10)),BL)
    d.c(S((-18,14),(18,14),(18,-4),(8,-14),(-8,-14),(-18,-4)),PE).joues(12.5,-3,3.6).yeux(7.5,4,2.3,3.2)
    d.c(S((0,-8),(8,-6),(18,-10),(22,-6),(20,-26),(0,-44),(-20,-26),(-22,-6),(-18,-10),(-8,-6)),BL).c(S((0,-9),(8,-7),(15,-13),(6,-15),(0,-13),(-6,-15),(-15,-13),(-8,-7)),BL,1.4).c(el(0,-4,3.4,2.8),RO,1.3).n(el(0,-17.4,3.4,2)).l_(cour((-8,-24),(-6,-32)),cour((8,-24),(6,-32)),cour((0,-25),(0,-37)),w=1.2)
    for q in(1,-1):d.l_(arc(q*7.5,8,4,3,40,140),w=1.8)
    m=Polygon([(-20,12)]+lisse([(-20,12),(-24,28),(-14,42),(0,51),(14,42),(24,28),(20,12)],False)).buffer(0);d.c(m,R).dans(box(-3.4,16,3.4,60),OR,m,1.3).dans(box(-30,29,30,34.5),OR,m,1.3);d.t=d.t.difference(box(-3.3,28,3.3,35.4).buffer(-.2));d.c(arr(-23,9,23,17,3),OR)
# ---- Personnages en pied : le corps est dessiné ici, la tête vient des dessins d'origine
import subprocess
ORIG=json.loads(subprocess.check_output(['node','-e',"const w={};new Function('window',require('fs').readFileSync('commun/dessins.js','utf8'))(w);process.stdout.write(JSON.stringify(w.DESSINS))"]))
def forme(rs):
    g=Polygon()
    for r in rs:g=g.symmetric_difference(Polygon(r).buffer(0))
    return g
def tete(d,k,q,x,y):
    f=lambda g:F.translate(F.scale(g,q,q,origin=(0,0)),x,y);a=ORIG[k];e=forme(a['e']);z=[(c,forme(r)) for c,r in a['z']];t=U([Polygon(g.exterior) for h in[U([e]+[g for _,g in z])] for g in(h.geoms if hasattr(h,'geoms') else[h])])
    d.t=d.t.difference(f(t));d.z+= [(c,f(g)) for c,g in z];d.t=d.t.union(f(e).buffer(.2))
def bottes(d,x,y,c=NO):
    for q in(1,-1):d.c(S((q*(x-6),y+13),(q*(x+6),y+13),(q*(x+7),y+3),(q*(x+15),y-1),(q*(x+15),y-6),(q*(x-6),y-6)),c)
@th('noelp','Père Noël en pied')
def _(d):
    d.c(S((22,0),(34,-10),(40,-32),(38,-46),(24,-48),(20,-26)),BR).l_(cour((26,-6),(31,-18),(32,-34)),w=1.3).c(U([el(24,0,5,4),el(30,-1,4.5,4)]),BC,1.3)
    bottes(d,10,-64)
    d.c(S((-20,-34),(20,-34),(20,-52),(2,-53),(0,-47),(-2,-53),(-20,-52)),R)
    d.c(S((-18,10),(18,10),(27,-14),(28,-40),(0,-44),(-28,-40),(-27,-14)),R).c(arr(-29,-46,29,-37,4.5),BL)
    c=S((-18,10),(18,10),(27,-14),(28,-40),(0,-44),(-28,-40),(-27,-14));d.dans(box(-40,-28,40,-20),NO,c).c(arr(-6,-30,6,-18,2).difference(arr(-2.8,-26.8,2.8,-21.2,1)),OR,1.3).dans(box(-3.6,-37,3.6,-30.5),BL,c,1.2)
    for q in(1,-1):d.c(S((q*15,6),(q*25,2),(q*34,-12),(q*30,-22),(q*22,-18),(q*17,-8)),R).c(F.rotate(arr(q*30-7,-24,q*30+7,-18,3),q*28,origin=(q*30,-21)),BL,1.4).c(el(q*32,-27,5,5.5),V)
    tete(d,'noel',.62,0,24)
@th('merep','Mère Noël en pied')
def _(d):
    bottes(d,7,-64);d.c(S((-14,8),(14,8),(19,-16),(32,-52),(0,-58),(-32,-52),(-19,-16)),R).c(S((-34,-49),(0,-55),(34,-49),(34,-57),(0,-63),(-34,-57)),BL)
    d.c(S((-9,-8),(9,-8),(17,-44),(0,-48),(-17,-44)),BL).c(coeur(0,-32,11),R,1.3);d.c(arr(-17,-13,17,-7,2.5),V,1.4)
    for q in(1,-1):d.c(S((q*12,6),(q*21,2),(q*30,-10),(q*27,-19),(q*19,-15),(q*15,-7)),R).c(el(q*28,-22,4.6,5),PE)
    d.c(el(38,-24,12,4),GR);d.c(el(35,-19,4.4,3.6),BC,1.2).c(el(42,-19,4.4,3.6),BC,1.2)
    tete(d,'mere',.56,0,24)
def lutin(d,k,q,y,co,bas,bo,w=0,objet=None):
    for m in(1,-1):
        j=G((m*3,-24),(m*12,-24),(m*11,-52),(m*4,-52)).buffer(.5);d.c(j,BL)
        for i in range(3):d.dans(box(-30,-34-i*8,30,-30-i*8),bas,j,1.1)
        d.c(S((m*2,-50),(m*12,-50),(m*20,-54),(m*28,-48),(m*30,-54),(m*22,-61),(m*2,-61)),bo).c(el(m*29.5,-48.5,2.6),OR,1.2)
    b=S((-12,8),(12,8),(18,-14),(21,-28),(0,-31),(-21,-28),(-18,-14));d.c(b,co)
    z=[(-22,-26),(22,-26),(22,-29),(16,-37),(10,-29),(5,-38),(0,-30),(-5,-38),(-10,-29),(-16,-37),(-22,-29)];d.c(G(*z).buffer(.6),bas)
    d.dans(box(-30,-19,30,-13),NO,b,1.4).c(arr(-4.5,-20.5,4.5,-11.5,1.5).difference(arr(-2,-18,2,-14,.8)),OR,1.2)
    for m in(1,-1):
        haut=m==1 and objet!='cadeau'
        if haut:d.c(S((10,7),(17,6),(31,17),(35,24),(28,27),(19,17),(11,-2)),co).c(F.rotate(arr(25,18,36,23,2.2),-38),BL,1.2).c(el(33.5,28,4.6),PE)
        else:d.c(S((m*11,6),(m*18,3),(m*27,-9),(m*23,-16),(m*17,-12),(m*13,-6)),co).c(el(m*25,-18,4.4),PE)
    if objet=='cadeau':d.c(arr(-14,-32,14,-10,1.5),R).c(box(-3,-32,3,-10),OR,1.2).c(S((0,-10),(8,-3),(12,-8),(5,-11)),OR,1.2).c(S((0,-10),(-8,-3),(-12,-8),(-5,-11)),OR,1.2).c(el(-15,-20,4.2),PE).c(el(15,-20,4.2),PE)
    if objet=='marteau':d.n(LineString([(33,20),(40,46)]).buffer(1.6)).c(F.rotate(arr(31,42,50,51,2),-15),GR)
    tete(d,k,q,w,y)
@th('clinp','Lutin au marteau')
def _(d):lutin(d,'clin',.62,28,V,R,V,1.5,'marteau')
@th('lutinp','Lutin au cadeau')
def _(d):lutin(d,'lutin',.66,29,V,R,R,0,'cadeau')
@th('lutinep','Lutine qui salue')
def _(d):lutin(d,'lutine',.52,26,R,V,V)
# ---- Crèche : des santons aux formes rondes
def tete_s(d,x,y,r=13,barbe=None,dort=False,pe=PE):
    d.c(el(x,y,r,r*1.02),pe)
    if barbe:
        d.c(S((x-r*.98,y+1),(x-r*.6,y-r*.2),(x,y-r*.3),(x+r*.6,y-r*.2),(x+r*.98,y+1),(x+r*.8,y-r),(x,y-r*1.75),(x-r*.8,y-r)),barbe,1.4).l_(arc(x,y-r*.42,3.4,2.4,190,350),w=1.2)
    elif not dort:d.l_(arc(x,y-r*.3,4.6,3.6,205,335),w=1.3)
    if dort:d.l_(arc(x-4.6,y+1,2.6,2,200,340),arc(x+4.6,y+1,2.6,2,200,340),w=1.3)
    else:d.yeux(4.8,y+2.4,2,2.9,x)
    for q in(-1,1):d.a(el(x+q*8,y-2.6,2.5,1.8),RO)
def plis(d,*l):d.l_(*[cour(*p) for p in l],w=1.3)
@th('sjesus','Enfant Jésus')
def _(d):
    for q in(1,-1):d.c(F.rotate(arr(-3.4,-38,3.4,14,1.4),q*34,origin=(0,-14)),BR)
    d.c(S((-37,2),(-28,-12),(0,-17),(28,-12),(37,2),(30,9),(0,11),(-30,9)),OR);plis(d,((-30,3),(-24,-5),(-20,-11)),((-16,2),(-13,-8),(-10,-15)),((16,2),(13,-8),(10,-15)),((30,3),(24,-5),(20,-11)),((0,-1),(1,-9),(0,-16)))
    d.c(S((-26,6),(-20,17),(0,20),(16,17),(22,8),(10,1),(-12,1)),BL);plis(d,((-14,17),(-8,10),(2,4)),((-2,19),(5,12),(14,6)))
    d.c(el(20,20,15,15),OR,1.3);tete_s(d,20,18,10.5,dort=True);d.l_(cour((18,27),(20,24),(23,26)),w=1.2)
@th('smarie','Marie')
def _(d):
    c=S((0,48),(17,38),(20,20),(25,-4),(34,-40),(38,-58),(0,-62),(-38,-58),(-34,-40),(-25,-4),(-20,20),(-17,38));d.c(c,BE)
    d.c(S((0,10),(9,4),(13,-20),(19,-58),(0,-61),(-19,-58),(-13,-20),(-9,4)),BL);plis(d,((-5,-24),(-7,-42),(-8,-58)),((5,-24),(7,-42),(8,-58)))
    d.c(S((0,42),(13,34),(15,20),(10,8),(-10,8),(-15,20),(-13,34)),BL);tete_s(d,0,23,12.4)
    for q in(1,-1):d.c(S((q*20,4),(q*25,-10),(q*17,-22),(q*4,-13),(q*4,-7),(q*12,-8)),BE)
    d.c(S((0,1),(4.6,-6),(4.4,-15),(0,-18),(-4.4,-15),(-4.6,-6)),PE,1.3).l_(LineString([(0,-1),(0,-17)]),w=1.1);plis(d,((-28,-22),(-30,-40),(-31,-57)),((28,-22),(30,-40),(31,-57)))
@th('sjoseph','Joseph')
def _(d):
    d.c(U([arr(27,-62,31.5,34,2),LineString(arc(23,34,6.2,8,0,190).coords).buffer(2.2)]),BR)
    d.c(S((-14,14),(14,14),(23,-18),(28,-60),(0,-63),(-28,-60),(-23,-18)),BR);d.c(S((-7,12),(7,12),(10,-20),(13,-61),(0,-63),(-13,-61),(-10,-20)),BC);d.c(arr(-13,-20,13,-14,2),CR,1.3);plis(d,((-20,-26),(-22,-42),(-22,-58)),((20,-26),(22,-42),(22,-58)),((0,-24),(0,-42),(1,-60)))
    d.c(S((14,10),(22,4),(31,-8),(29,-16),(21,-12),(14,-4)),BR).c(el(29.5,-11,4.6,4.4),PE);d.c(S((-14,10),(-21,3),(-24,-12),(-14,-20),(-6,-16),(-13,-8)),BR).c(el(-5,-16,4.4,4),PE)
    d.c(S((0,49),(15,42),(18,28),(17,8),(9,12),(-9,12),(-17,8),(-18,28),(-15,42)),CR);tete_s(d,0,27,12.6,BR);d.c(S((-13.5,34),(0,38),(13.5,34),(13.5,39),(0,43),(-13.5,39)),OR,1.3)
@th('sberger','Berger')
def _(d):
    d.c(U([arr(-32,-62,-27.6,30,2),arc(-23.4,30,6.4,9,-10,180).buffer(2.2)]),BR)
    d.c(S((-13,14),(13,14),(20,-14),(24,-46),(0,-49),(-24,-46),(-20,-14)),V)
    for q in(1,-1):d.c(S((q*2,-46),(q*14,-46),(q*15,-58),(q*17,-63),(q*2,-63)),BR)
    d.c(S((-13,13),(13,13),(16,-18),(10,-24),(5,-19),(0,-25),(-5,-19),(-10,-24),(-16,-18)),BL);d.c(arr(-17,-14,17,-8.6,2),BR,1.3)
    d.c(S((-13,10),(-20,4),(-32,-6),(-31,-14),(-22,-12),(-13,-4)),V).c(el(-30,-9,4.6,4.4),PE)
    co=U([el(20+13*math.cos(a),-20+7*math.sin(a),6) for a in[i*math.pi/4 for i in range(8)]]+[el(20,-20,13,8)]);d.c(co,BL).l_(arc(16,-20,3.6,3.4,150,360),arc(24,-15,3,3,120,330),w=1.1).c(S((31,-4),(38,-8),(38,-17),(33,-21),(28,-15)),CR,1.3).n(el(34.5,-11,1.3,1.7))
    d.c(S((13,10),(20,4),(23,-10),(14,-24),(5,-24),(4,-18),(13,-14)),V).c(el(6,-21,4.4,4.2),PE)
    tete_s(d,0,26,12.6);d.c(S((-24,33),(-12,37),(-10,49),(0,52),(10,49),(12,37),(24,33),(0,30.5)),OR)
def mage(d,rb,mt,barbe,obj,co,pe=PE):
    d.c(S((-15,14),(15,14),(28,-18),(36,-60),(0,-63),(-36,-60),(-28,-18)),mt);d.c(S((-8,12),(8,12),(13,-18),(18,-61),(0,-63),(-18,-61),(-13,-18)),rb)
    for y in(-30,-42,-54):d.c(etoile(0,y,3.6,.5,4),OR,1)
    for q in(1,-1):plis(d,((q*22,-24),(q*26,-42),(q*28,-58)));d.dans(LineString([(q*19,-58.5),(q*37,-57)]).buffer(3),BL,U([el(0,0,99,99)]),1.2)
    if obj=='or':d.c(arr(-11,-19,11,-6,1.4),OR).c(S((-11,-6),(-8,0),(8,0),(11,-6)),OR).c(el(0,-9,2.4),R,1.1)
    elif obj=='encens':d.c(S((-7,-19),(7,-19),(11,-11),(0,-7),(-11,-11)),OR).c(S((-10,-9),(-5,-2),(0,3),(5,-2),(10,-9)),OR)
    else:d.c(S((-6,-19),(6,-19),(8,-11),(4,-4),(4,1),(-4,1),(-4,-4),(-8,-11)),GR).c(el(0,2,5,2.2),GR,1.2)
    for q in(1,-1):d.c(S((q*15,9),(q*23,2),(q*24,-12),(q*14,-21),(q*7,-18),(q*14,-9)),mt).c(el(q*10,-18,4.4,4.2),pe)
    d.c(S((-18,14),(0,9),(18,14),(15,18),(-15,18)),BL,1.3)
    if co:d.c(S((-15,34),(-16,20),(-12,12),(12,12),(16,20),(15,34)),co)
    tete_s(d,0,27,12.6,barbe,pe=pe)
@th('sgaspard','Gaspard')
def _(d):mage(d,CR,V,None,'encens',BR);d.c(G((-14,35),(14,35),(17,51),(9,43),(0,54),(-9,43),(-17,51)).buffer(.6),OR).c(el(0,40,2.2),R,1.1)
@th('smelchior','Melchior')
def _(d):mage(d,BL,R,BL,'or',BL);d.c(G((-13.5,35),(13.5,35),(14,45),(7,41),(0,48),(-7,41),(-14,45)).buffer(.6),OR).c(el(0,39.6,2),V,1.1)
@th('sbalthazar','Balthazar')
def _(d):mage(d,OR,VI,NO,'myrrhe',None,'#b07a52');d.c(S((-15,33),(-17,44),(0,53),(17,44),(15,33),(0,36)),BL).l_(cour((-15,39),(0,43),(14,49)),cour((-14,46),(0,39),(15,37)),w=1.2).c(el(0,41,3),R,1.2).c(S((0,44),(4,52),(1,61),(-3,53)),V,1.2)
@th('sange','Ange')
def _(d):
    for q in(1,-1):
        d.c(S((q*8,8),(q*20,26),(q*38,30),(q*42,16),(q*36,2),(q*30,-10),(q*20,-14),(q*9,-6)),BL);plis(d,((q*16,10),(q*28,14),(q*38,14)),((q*16,2),(q*26,2),(q*34,2)))
    d.c(S((-11,12),(11,12),(17,-14),(29,-56),(0,-61),(-29,-56),(-17,-14)),BL);plis(d,((-8,-22),(-13,-40),(-16,-55)),((8,-22),(13,-40),(16,-55)),((0,-24),(0,-42),(0,-57)));d.c(arr(-15,-17,15,-11.6,2),OR,1.3)
    for q in(1,-1):d.c(S((q*11,9),(q*18,3),(q*21,-8),(q*12,-14),(q*3,-6),(q*4,-1),(q*11,-3)),BL)
    d.c(S((0,5),(4.2,-1),(4,-8),(0,-11),(-4,-8),(-4.2,-1)),PE,1.3).l_(LineString([(0,3),(0,-10)]),w=1.1)
    d.c(U([el(0,24,14.5,14)]+[el(14*math.cos(a),25+13*math.sin(a),5) for a in[i*math.pi/7 for i in range(-1,9)]]),OR);tete_s(d,0,21.5,11.6);d.c(el(0,47,13,4.4).difference(el(0,47,8.6,1.7)),OR,1.3)
@th('sane','Âne')
def _(d):
    d.l_(cour((-36,-4),(-44,-14),(-43,-28)),w=3).n(el(-43,-31,3,5.4))
    for x in(-27,-15,11,22):d.c(arr(x-4.4,-56,x+4.4,-14,2),GR).dans(box(x-9,-60,x+9,-49),NO,arr(x-4.4,-56,x+4.4,-14,2),1.2)
    d.c(S((-36,2),(-20,7),(8,6),(24,10),(30,-4),(26,-20),(4,-23),(-24,-23),(-37,-15)),GR)
    for q in(1,-1):d.c(F.rotate(S((0,0),(6,10),(5,26),(0,34),(-5,26),(-6,10)),-14*q,origin=(0,0)).buffer(0) if 0 else F.translate(F.rotate(S((0,0),(6,10),(5,26),(0,33),(-5,26),(-6,10)),-17*q,origin=(0,0)),25+q*7,28),GR).a(F.translate(F.rotate(S((0,6),(2.6,14),(0,27),(-2.6,14)),-17*q,origin=(0,0)),25+q*7,28),PA)
    d.c(S((12,14),(14,30),(25,36),(36,30),(38,14),(37,-2),(25,-9),(13,-2)),GR);d.dans(S((11,4),(25,8),(39,4),(40,-12),(25,-14),(10,-12)),BL,S((12,14),(14,30),(25,36),(36,30),(38,14),(37,-2),(25,-9),(13,-2)),1.4)
    d.yeux(6.4,18,2.6,3.6,25).n(el(21,0,1.5,2)).n(el(29,0,1.5,2)).l_(arc(25,-2,5,3.4,205,335),w=1.3);d.c(S((19,34),(22,42),(25,38),(28,43),(31,34),(25,29)),NO)
@th('sboeuf','Bœuf')
def _(d):
    d.l_(cour((-40,2),(-47,-10),(-45,-24)),w=3).n(el(-45,-27,3.4,5.4))
    d.c(S((-42,4),(-26,12),(4,10),(22,12),(30,-8),(24,-28),(0,-32),(-32,-32),(-44,-20)),BR);d.c(S((-32,-32),(-12,-33),(-8,-26),(-20,-20),(-34,-22)),BR);d.c(S((-24,4),(-12,7),(-8,-3),(-18,-9),(-27,-4)),CR,1.3).c(S((2,-28),(18,-30),(26,-26),(16,-21),(4,-22)),BR)
    for q in(1,-1):d.c(S((23+q*9,22),(23+q*17,24),(23+q*21,34),(23+q*14,30),(23+q*7,28)),BL).c(S((23+q*13,18),(23+q*24,19),(23+q*27,12),(23+q*18,9),(23+q*12,11)),BR)
    d.c(S((9,20),(23,27),(37,20),(36,4),(33,-10),(23,-14),(13,-10),(10,4)),BR).c(S((23,24),(28,16),(26,4),(20,4),(18,16)),CR,1.2).c(S((9,-3),(23,1),(37,-3),(37,-14),(23,-18),(9,-14)),PA)
    d.yeux(8.6,10,2.6,3.6,23).n(el(17.6,-7,1.8,1.5)).n(el(28.4,-7,1.8,1.5)).l_(arc(23,-9,6,3.6,200,340),w=1.3)
def anneaux(g,tol=.06,mini=.12):
    o=[]
    for p in(g.geoms if hasattr(g,'geoms') else[g]):
        if p.geom_type!='Polygon' or p.area<mini:continue
        p=p.simplify(tol)
        for i,r in enumerate([p.exterior,*p.interiors]):
            c=list(r.coords)[:-1]
            if i and Polygon(c).area<mini:continue
            if r.is_ccw!=(i==0):c.reverse()
            o.append(c)
    return o
if __name__=='__main__':
    f='commun/dessins.js';s=open(f).read();m=re.search(r'\n// Dessins par thème.*',s,re.S);s=(s[:m.start()] if m else s.rstrip())
    J={}
    for k,d in T.items():
        a,b,c,e=U([d.t]+[g for _,g in d.z]).bounds;q=100/(e-b);mv=lambda g:F.scale(F.translate(g,-(a+c)/2,-(b+e)/2),q,q,origin=(0,0));P=lambda g,n=2,t=.06:[[[round(x,n),round(y,n)] for x,y in r] for r in anneaux(mv(g),t)]
        J[k]={'l':d.l,'w':round((c-a)*q,1),'e':P(d.t),'z':[[co,P(g,1,.12)] for co,g in d.z if not g.is_empty]}
    t=json.dumps(J,ensure_ascii=False,separators=(',',':'));open(f,'w').write(s+'\n// Dessins par thème, faits par outils/dessins.py\nObject.assign(window.DESSINS,'+t+');\n');print(len(J),'dessins',len(t)//1024,'Ko')
