# Beaux modèles à graver : dessins calculés, noir = gravé. Repère : hauteur 100, centre 0,0, y vers le haut.
import math,random,sys,os
import numpy as np
from shapely.geometry import Polygon,MultiPolygon,LineString,Point,box,MultiLineString
from shapely.ops import unary_union as U
from shapely import affinity as A
from shapely.prepared import prep
pi=math.pi;V=Polygon()
C=lambda x,y,r:Point(x,y).buffer(r,48)
Rg=lambda r,w,x=0,y=0:C(x,y,r+w/2)-C(x,y,max(0,r-w/2))
def ln(p,w,cap=1):return LineString(p).buffer(w/2,12,cap_style=cap,join_style=1)
def bord(s,w):return s.boundary.buffer(w/2,12)
def dedans(s,w):return s-s.buffer(-w,12)
rot=lambda s,a,o=(0,0):A.rotate(s,a,origin=o)
mv=A.translate
sc=lambda s,k,l=None:A.scale(s,k,l or k,origin=(0,0))
def tour(s,n,d=0):return U([rot(s,-d-360*i/n) for i in range(n)])
def lisse(P,n=10,ferme=True):
    o=[];N=len(P)
    for i in range(N if ferme else N-1):
        g=(lambda j:P[j%N]) if ferme else (lambda j:P[max(0,min(N-1,j))])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    if not ferme:o.append(P[-1])
    return o
def bez(a,b,c,d,n=24):return [tuple((1-t)**3*a[j]+3*(1-t)**2*t*b[j]+3*(1-t)*t*t*c[j]+t**3*d[j] for j in(0,1)) for t in np.linspace(0,1,n)]
# pétale debout de r0 à r1, largeur w ; f : forme
def pet(r0,r1,w,f='lotus'):
    h=r1-r0;w/=2
    if f=='lotus':g=bez((0,r0),(w*1.25,r0+h*.12),(w*1.35,r0+h*.62),(0,r1))
    elif f=='rond':g=bez((0,r0),(w*1.0,r0+h*.25),(w*1.9,r1+h*.04),(0,r1))
    elif f=='goutte':g=bez((0,r0),(w*.3,r0+h*.4),(w*2.3,r1),(0,r1))
    elif f=='pointe':g=bez((0,r0),(w*1.7,r0+h*.25),(w*.6,r0+h*.7),(0,r1))
    elif f=='flamme':g=bez((0,r0),(w*1.9,r0+h*.2),(w*.1,r0+h*.65),(0,r1))
    elif f=='coeur':return Polygon(bez((0,r0),(w*.9,r0+h*.35),(w*1.9,r0+h*.75),(w*.75,r1))+bez((w*.75,r1),(w*.4,r1+h*.05),(0,r1-h*.02),(0,r1-h*.2))+[(-x,y) for x,y in reversed(bez((0,r0),(w*.9,r0+h*.35),(w*1.9,r0+h*.75),(w*.75,r1))+bez((w*.75,r1),(w*.4,r1+h*.05),(0,r1-h*.02),(0,r1-h*.2)))]).buffer(0)
    return Polygon(g+[(-x,y) for x,y in reversed(g[1:-1])]).buffer(0)
# empile des couronnes : la première est devant. (forme, noir) : forme cache ce qui est derrière
class Pile:
    def __init__(s):s.v=V;s.n=V
    def met(s,forme,noir):s.n=U([s.n,noir.intersection(forme.buffer(.01))-s.v]);s.v=U([s.v,forme]);return s
    def couronne(s,f,noir,n,d=0,rangs=2):
        # les pétales impairs passent derrière les pairs
        if rangs==1:return s.met(tour(f,n,d),tour(noir,n,d))
        s.met(tour(f,n//2,d),tour(noir,n//2,d));return s.met(tour(f,n//2,d+360/n),tour(noir,n//2,d+360/n))
    def anneau(s,r,noir):return s.met(C(0,0,r),noir)
def garni(p,style,lw):
    y0,y1=p.bounds[1],p.bounds[3];h=y1-y0;c=(0,y0+h*.45)
    n=dedans(p,lw)
    if style=='vide':return n
    if style=='double':return U([n,dedans(p.buffer(-lw*2.2),lw*.6)])
    if style=='plein':return U([n,p.buffer(-lw*2.4)])
    if style=='nervure':
        i=p.buffer(-lw*2);t=[ln([(0,y0),(0,y1-h*.12)],lw*.7)]
        for k in range(1,9):
            y=y0+h*(.1+.085*k)
            for q in(-1,1):t.append(ln([(0,y),(q*h*.5,y+h*.3)],lw*.45))
        return U([n,U(t).intersection(i)])
    if style=='oeil':return U([n,dedans(A.scale(p,.62,.62,origin=c),lw*.7),A.scale(p,.34,.34,origin=c)])
    if style=='perles':return U([n]+[C(0,y0+h*(.24+.135*k),h*(.018+.017*[1,2,3,2.4,1.3][k])) for k in range(5)])
    if style=='hachure':
        i=p.buffer(-lw*2);return U([n,U([ln([(-50,y0+k*lw*2.1),(50,y0+k*lw*2.1)],lw*.7) for k in range(int(h/lw/2.1)+1)]).intersection(i)])
    if style=='cible':return U([n]+[Rg(h*q,lw*.6,0,y1-h*.36) for q in(.07,.14)]+[C(0,y1-h*.36,h*.025)]+[ln([(0,y0),(0,y1-h*.52)],lw*.6)])
def mandala(coeur,couches,lw=.55):
    P=Pile()
    for q in[*coeur,*couches]:
        k=q[0]
        if k=='disque':P.anneau(q[1],C(0,0,q[1]))
        elif k=='vide':P.anneau(q[1],V)
        elif k=='trait':P.anneau(q[1],dedans(C(0,0,q[1]),q[2] if len(q)>2 else lw))
        elif k=='perles':# perles posées sur un anneau r, n perles de rayon a
            _,r,n,a=q[:4];P.anneau(r+a*1.45,U([dedans(C(0,0,r+a*1.45),lw*.7),dedans(tour(C(0,r,a),n),lw*.6) if len(q)>4 else tour(C(0,r,a),n)]))
        elif k=='dents':
            _,r,h,n=q;t=Polygon([(-pi*r/n,r),(pi*r/n,r),(0,r+h)]);P.anneau(r+h+lw,U([tour(t,n),dedans(C(0,0,r+h+lw),lw*.7)]))
        elif k=='festons':
            _,r,n,a=q;f=C(0,r,a);P.couronne(f,U([dedans(f,lw),C(0,r+a*.35,a*.3)]),n)
        elif k=='treillis':
            _,r,h,n=q;l=[ln([(0,r),(s*(r+h)*math.sin(2*pi/n*1.5),(r+h)*math.cos(2*pi/n*1.5))],lw*.55) for s in(-1,1)];P.anneau(r+h,U([tour(U(l),n)-C(0,0,r),dedans(C(0,0,r+h),lw*.8)]))
        elif k=='pet':
            _,r0,r1,w,n,f,st=q[:7];d=q[7] if len(q)>7 else 0;p=pet(r0,r1,w,f);P.couronne(p,garni(p,st,lw),n,d*180/n,q[8] if len(q)>8 else 2)
        elif k=='points':
            _,r,n,a,d=q;P.n=U([P.n,tour(C(0,r,a),n,d*180/n)-P.v])
    return P.n
M={}
def mod(k,l,th):
    def d(f):M[k]=(l,th,f);return f
    return d
# ---- mandalas
@mod('lotus','Mandala lotus','mandalas')
def _():return mandala([('disque',2),('vide',3),('perles',4.2,12,.75)],[('pet',4,13,5.2,8,'lotus','oeil'),('pet',5,18,7,16,'lotus','nervure',1),('perles',19.4,40,.8),('pet',19,30,9.5,16,'lotus','oeil'),('pet',22,37,9,32,'pointe','perles',1),('pet',28,49.4,15,16,'lotus','nervure'),('points',46.5,16,1.1,1)])
@mod('soleil','Mandala soleil','mandalas')
def _():return mandala([('disque',3.4),('vide',4.6)],[('pet',3,11,3.6,12,'goutte','plein'),('trait',12.2,.8),('dents',12.4,2.6,36),('pet',13,25,7,16,'rond','oeil'),('perles',26,48,.9),('trait',28.6,.5),('pet',26,41,8.5,24,'flamme','plein'),('pet',26,49.6,7,24,'flamme','hachure',1)])
@mod('dentelle','Mandala dentelle','mandalas')
def _():return mandala([('disque',1.6),('vide',2.6)],[('pet',2,8,3.4,10,'rond','vide'),('treillis',8.5,5,40),('perles',15,34,.95),('pet',15,24,6.4,20,'rond','cible'),('trait',24.8,.5),('treillis',24.9,6.4,60),('festons',32.6,24,4.3),('pet',34,42.6,6.4,24,'goutte','oeil',1),('festons',43.4,48,2.9),('points',48.6,48,.7,0)],.45)
@mod('plumes','Mandala de plumes','mandalas')
def _():return mandala([('disque',2.4),('vide',3.4),('trait',4.4)],[('pet',4,12,4,12,'pointe','double'),('perles',13,28,.9),('pet',12,30,6,18,'lotus','nervure'),('pet',16,40,6.4,18,'lotus','cible',1),('pet',26,49.6,7,36,'lotus','nervure',.5)],.42)
@mod('coeurs','Mandala de cœurs','mandalas')
def _():return mandala([('pet',0,8,7,6,'coeur','double')],[('perles',10.2,24,.8),('pet',8,21,11,12,'coeur','plein'),('trait',22.6,.5),('perles',24.4,44,.95),('pet',22,38,16.5,14,'coeur','oeil'),('pet',30,49,14,14,'coeur','double',1),('points',47.6,14,1.2,0)],.55)
@mod('flocon','Mandala de givre','mandalas')
def _():
    b=[ln([(0,0),(0,48)],1.5)]
    for y,l in((10,7),(17,11),(25,14.5),(33,10.5),(40,6)):
        for s in(-1,1):
            e=(s*l*math.sin(pi/3),y+l*math.cos(pi/3));b+=[ln([(0,y),e],1.15),C(*e,1.05)]
            if l>9:
                m=(s*l*.55*math.sin(pi/3),y+l*.55*math.cos(pi/3));b+=[ln([m,(m[0],m[1]+l*.38)],.8),ln([m,(m[0]+s*l*.33,m[1]-l*.19)],.8)]
    b+=[C(0,48,1.7)];d=pet(12,29,7,'pointe');e=pet(33,44,4,'goutte')
    return U([tour(U(b),6),tour(garni(d,'oeil',.6),6,30),tour(garni(e,'plein',.55),6,30),tour(dedans(Polygon([(0,2),(3.2,7.5),(0,11),(-3.2,7.5)]),.6),6,30)])
@mod('automne','Mandala de feuilles','mandalas')
def _():return mandala([('disque',2),('vide',3),('pet',3,10,3.6,10,'goutte','plein')],[('pet',8,23,8.5,10,'lotus','nervure',1),('pet',10,28,8,10,'lotus','nervure'),('perles',29.6,50,.85),('pet',28,44,8.6,20,'lotus','nervure'),('pet',33,49.6,6.6,20,'pointe','plein',1)],.5)
@mod('etoile8','Mandala étoile du berger','mandalas')
def _():
    P=Pile();lw=.55
    for r,n,f in((8,8,.42),(18,8,.55),(30,16,.66),(43,16,.78)):
        p=Polygon([((r if i%2==0 else r*f)*math.sin(i*pi/n),(r if i%2==0 else r*f)*math.cos(i*pi/n)) for i in range(2*n)]);t=Polygon([(0,0),(0,r),(r*f*math.sin(pi/n),r*f*math.cos(pi/n))])
        P.met(p,U([dedans(p,lw),tour(t,n).buffer(-.3)]));q=p.buffer(1.2,join_style=2);P.met(q,V);q2=q.buffer(.5,join_style=2);P.met(q2,q2)
        P.n=U([P.n,tour(C(0,r*f+(r*(1-f))*.62+1.2,.35+r*.018),n,180/n)-P.v.buffer(.3)])
    return U([P.n,Rg(48.8,1.7),Rg(46.7,.5)])
# ---- géométrie
@mod('fleurvie','Fleur de vie','geometrie')
def _():
    r=14.6;P=[(r*(a+b/2),r*b*math.sqrt(3)/2) for a in range(-4,5) for b in range(-4,5)];d=C(0,0,r*3.02);ps=[p for p in P if math.hypot(*p)<r*2.05]
    return U([U([Rg(r,.85,*p) for p in ps]).intersection(d),Rg(r*3.02+.4,1),Rg(r*3.02+3,1.6)]+[tour(C(0,r*3.02+1.65,.45),90)])
@mod('arabesque','Étoiles arabes','geometrie')
def _():
    # étoiles à 12 et triangles, par la méthode des polygones en contact
    s=9.2;R=s/2/math.tan(pi/12);D=2*R;o=[]
    def poly(n,cx,cy,a0,ang):
        ap=s/2/math.tan(pi/n);l=[]
        for i in range(n):
            t=a0+2*pi*i/n;m=(cx+ap*math.cos(t),cy+ap*math.sin(t))
            for q in(-1,1):
                d=t+pi+q*(pi/2-ang);L=ap*math.sin(pi/n)/math.sin(pi/2-ang+pi/n) if n>3 else s*.29
                l.append(((m[0],m[1]),(m[0]+L*math.cos(d),m[1]+L*math.sin(d))))
        return l
    seg=[]
    for i in range(-3,4):
        for j in range(-3,4):
            x=D*(i+j/2);y=D*j*math.sqrt(3)/2
            if math.hypot(x,y)<75:
                seg+=poly(12,x,y,0,math.radians(67))
                for k in range(6):
                    t=pi/6+k*pi/3;cx=x+D/math.sqrt(3)*math.cos(t);cy=y+D/math.sqrt(3)*math.sin(t);seg+=poly(3,cx,cy,t+pi,math.radians(67))
    b=U([ln(q,2.1) for q in seg]);f=U([ln(q,.75) for q in seg]);d=C(0,0,45.5)
    ro=U([garni(tour(pet(2.6,11.2,3.6,'lotus'),1),'plein',.45)]);ro=U([tour(ro,12),dedans(C(0,0,2),.6)]);ro=U([mv(ro,D*(i+j/2),D*j*math.sqrt(3)/2) for i in range(-3,4) for j in range(-3,4)])
    return U([(b-f).intersection(d),ro.intersection(d),Rg(46,1),Rg(48.8,1.8)])
def tresse(n,brins,r0,r1,w,lw):
    # tresse celtique fermée en anneau : brins sinusoïdaux, dessus / dessous alternés
    K=n;o=V;T=[];per=brins
    pts=lambda ph:[((lambda t,r:(r*math.sin(t),r*math.cos(t)))(2*pi*u/900,(r0+r1)/2+(r1-r0)/2*math.sin(K*2*pi*u/900/1+ph))) for u in range(901)]
    out=[]
    for b in range(brins):out.append(pts(2*pi*b/brins))
    Bd=[];
    for p in out:Bd.append((LineString(p).buffer(w/2,8),p))
    noir=U([b-LineString(p).buffer(w/2-lw,8) for b,p in Bd])
    # croisements
    X=[]
    for i in range(brins):
        for j in range(i+1,brins):
            I=LineString(out[i]).intersection(LineString(out[j]));g=[I] if I.geom_type=='Point' else list(getattr(I,'geoms',[]))
            for q in g:
                if q.geom_type=='Point':X.append((math.atan2(q.x,q.y)%(2*pi),math.hypot(q.x,q.y),i,j,q))
    X.sort(key=lambda x:x[0]);
    for m,(t,r,i,j,q) in enumerate(X):
        # au-dessus : celui qui monte
        def pente(p):
            u=round(t/2/pi*900)%900;a,b=p[u],p[(u+2)%900];return math.hypot(*b)-math.hypot(*a)
        niv=round((r-r0)/(r1-r0)*(brins*2));monte=pente(out[i])>pente(out[j]);h=i if monte==(niv%2==0) else j
        z=C(q.x,q.y,w*1.05);B,p=Bd[h];b2=LineString(p)
        noir=U([noir-(b2.buffer(w/2+lw*1.6,8).intersection(z)),(B-b2.buffer(w/2-lw,8)).intersection(z.buffer(.02))])
    return noir
@mod('celtique','Entrelacs celtique','geometrie')
def _():
    t=tresse(14,2,33,44.5,3.6,.7);r=13.2;ce=[(r/math.sqrt(3)*math.cos(pi/2+k*2*pi/3),r/math.sqrt(3)*math.sin(pi/2+k*2*pi/3)) for k in range(3)];w=1.7;L=[]
    for i in range(3):L.append(C(*ce[i],r).boundary.intersection(U([C(*ce[j],r+.01) for j in range(3) if j!=i])))
    B=[l.buffer(w,8) for l in L];n=U([b-l.buffer(w-.75,8) for b,l in zip(B,L)])
    for i in range(3):
        j=(i+1)%3;k=3-i-j;z=C(*ce[k],w*2.2);n=U([n-L[i].buffer(w+.8,8).intersection(z),(B[i]-L[i].buffer(w-.75,8)).intersection(z.buffer(.02))])
    for k in range(3):
        a=pi/2+pi+k*2*pi/3;z=C(r*2/math.sqrt(3)*math.cos(a),r*2/math.sqrt(3)*math.sin(a),w*2.6);n=U([n-z,(U(B)-U([l.buffer(w-.75,8) for l in L])).intersection(z.buffer(.02))])
    n=A.scale(n,1.45,1.45,origin=(0,0))
    a=Rg(9.4,3.2);a2=Rg(9.4,1.7)
    return U([t,Rg(29,.8),Rg(48.8,1.7),n,tour(C(0,26,.8),40)])
@mod('guilloche','Guilloché','geometrie')
def _():
    o=[]
    for a,b,n,m in((37.5,7.5,16,12),(23.5,5.5,12,12),(12,5,8,10)):
        for k in range(m):
            o.append(ln([((a+b*math.sin(n*2*pi*u/900+2*pi*k/m))*math.sin(2*pi*u/900),(a+b*math.sin(n*2*pi*u/900+2*pi*k/m))*math.cos(2*pi*u/900)) for u in range(901)],.3))
    return U(o+[Rg(46.6,.5),Rg(48.9,1.8),C(0,0,5.6)-C(0,0,4.6),tour(garni(pet(0,4.2,2.2,'lotus'),'vide',.4),8)])
@mod('tournesol','Spirale de tournesol','geometrie')
def _():
    o=[];g=pi*(3-math.sqrt(5))
    for i in range(1,520):
        r=2.12*math.sqrt(i);t=i*g
        if r>48:break
        a=.45+.024*r
        o.append(mv(rot(sc(Polygon([(0,-1),(.72,0),(0,1.25),(-.72,0)]).buffer(.25,8),a),-math.degrees(t)),r*math.sin(t),r*math.cos(t)))
    return U(o)
@mod('cubes','Cubes en relief','geometrie')
def _():
    s=7.6;o=[];h=Polygon([(50*math.cos(pi/6+k*pi/3),50*math.sin(pi/6+k*pi/3)) for k in range(6)])
    for i in range(-6,7):
        for j in range(-6,7):
            x=s*math.sqrt(3)*(i+j/2);y=s*1.5*j;p=[(x+s*math.cos(pi/6+k*pi/3),y+s*math.sin(pi/6+k*pi/3)) for k in range(6)];c=(x,y)
            g=Polygon([c,p[2],p[3],p[4]]);d=Polygon([c,p[4],p[5],p[0]]);t=Polygon([c,p[0],p[1],p[2]])
            o+=[g.buffer(-.28,join_style=2),U([ln([(x-20,y+k*1.05-20*.0),(x+20,y+k*1.05+20*math.tan(pi/6)*1.0)],.4) for k in range(-24,24)]).intersection(d.buffer(-.4,join_style=2)),dedans(t.buffer(-.1,join_style=2),.35)]
    return U([U(o).intersection(h.buffer(-2.6,join_style=2)),dedans(h,1.3)])
@mod('artdeco','Soleil Art déco','geometrie')
def _():
    o=[];c=(0,-44);cad=box(-34,-48,34,48)
    for r0,r1,n in((10,24,14),(27,46,20),(49,92,28)):
        for i in range(n):
            a0=pi*(i+.12)/n;a1=pi*(i+.88)/n;am=(a0+a1)/2;w=(a1-a0)/2
            p=[(c[0]+r*math.cos(a),c[1]+r*math.sin(a)) for r,a in[(r0,a0),(r1-w*r1*.9,a0),(r1,am),(r1-w*r1*.9,a1),(r0,a1)]];P=Polygon(p)
            o.append(P if i%2 else U([dedans(P,.5),P.buffer(-1.15,join_style=2)-P.buffer(-1.6,join_style=2)]))
    o+=[mv(C(0,0,8)-C(0,0,6.6),*c),mv(C(0,0,5),*c)]+[mv(Rg(r,.6),*c) for r in(25.5,47.6)]
    i=box(-31,-45,31,45);k=U([box(-34,-48,-27.5,-41.5),box(27.5,-48,34,-41.5),box(-34,41.5,-27.5,48),box(27.5,41.5,34,48)])
    f=U([dedans(cad,1.1),dedans(cad.buffer(-2.1,join_style=2),.5)])
    return U([U(o).intersection(i.buffer(-1,join_style=2))-k,f-k,U([dedans(b,1) for b in k.geoms]),U([b.buffer(-2,join_style=2) for b in k.geoms])])
@mod('labyrinthe','Labyrinthe de cathédrale','geometrie')
def _():
    random.seed(8);N=12;r=lambda k:6+k*3.45;sect=[1]+[12]*2+[24]*4+[48]*(N-6);W=[(k,i) for k in range(N) for i in range(48)]
    # arbre couvrant sur une grille polaire à 24 secteurs
    S=24;vu={(0,0)};cel=[(k,i) for k in range(N-0) for i in range(S)];p=[(0,0)];ouv=set()
    while p:
        k,i=p[-1];v=[(k+1,i),(k-1,i),(k,(i+1)%S),(k,(i-1)%S)];v=[q for q in v if 0<=q[0]<N and q not in vu]
        if not v:p.pop();continue
        q=random.choice(v if random.random()<.45 else [z for z in v if z[0]==k] or v);vu.add(q);ouv|={((k,i),q),(q,(k,i))};p.append(q)
    o=[];lw=.85;arc=lambda R,a,b:ln([(R*math.sin(t),R*math.cos(t)) for t in np.linspace(a,b,10)],lw)
    for k in range(N):
        for i in range(S):
            a,b=2*pi*i/S,2*pi*(i+1)/S
            if k+1<N and((k,i),(k+1,i)) not in ouv:o.append(arc(r(k+1),a,b))
            if((k,i),(k,(i+1)%S)) not in ouv:o.append(ln([(r(k)*math.sin(b),r(k)*math.cos(b)),(r(k+1)*math.sin(b),r(k+1)*math.cos(b))],lw))
            if k==0 and i:o.append(arc(r(0),a,b))
            if k==N-1 and i!=S//2:o.append(arc(r(N),a,b))
    return U(o+[tour(garni(pet(0,4.4,2.6,'rond'),'vide',.4),6)])
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'modeles2.py')).read())
def cadre(m):
    b=m.bounds;k=100/max(b[3]-b[1],(b[2]-b[0])/1.6);return A.scale(A.translate(m,-(b[0]+b[2])/2,-(b[1]+b[3])/2),k,k,origin=(0,0))
def polys(m):return [m] if isinstance(m,Polygon) else [p for p in getattr(m,'geoms',[]) if isinstance(p,Polygon)]
def net(m):# enlève miettes et trous trop fins pour un laser
    return MultiPolygon([Polygon(p.exterior,[i for i in p.interiors if abs(Polygon(i).area)>.02]) for p in polys(m.buffer(0).simplify(.012)) if p.area>.02])
if os.environ.get('SERIE'):
    _DEJA=list(M)
    for _f in('modeles3.py','modeles4.py'):exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),_f)).read())
def code(R):
    o=[]
    for r in R:
        q=[(round(x*100),round(y*100)) for x,y in list(r.coords)[:-1]];d=[];a=(0,0)
        for v in q:
            if v!=a or not d:d+=[v[0]-a[0],v[1]-a[1]]
            a=v
        if len(d)>5:o.append(d)
    return o
if __name__=='__main__':
    import json,glob,cairocffi as c
    ici=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');
    ici=os.environ.get('SORTIE',ici)
    if not os.environ.get('SORTIE'):raise SystemExit('Indiquer SORTIE=dossier : les 343 dessins de commun/md-* ne doivent pas être effacés. SERIE=1 ajoute modeles3 et modeles4, qui demandent /tmp/md (polices et art.json).')
    T=[];tot=0
    for k,(l,th,f) in M.items():
        jm=f'{ici}/meta-{k}.json'
        if os.environ.get('SORTIE') and os.path.exists(jm):T.append(json.load(open(jm)));continue
        g=net(cadre(f()));b=g.bounds
        # trait le plus fin : épaisseur sous laquelle 4 % du noir disparaît
        fin=next((e for e in np.arange(.12,1.4,.04) if g.buffer(-e/2,2).buffer(e/2,2).area<g.area*.96),1.4)
        s=g.buffer(9,6).buffer(-9,6).buffer(.1);s=U([Polygon(p.exterior) for p in polys(s)]).simplify(.05)
        if len(polys(s))>1:s=U([Polygon(p.exterior) for p in polys(g.buffer(16,6).buffer(-15.5,6))]).simplify(.05)
        E=[]
        for p in polys(g):
            from shapely.geometry.polygon import orient
            p=orient(p);E+=[p.exterior,*p.interiors]
        j=json.dumps([code(E),code([p.exterior for p in polys(s)])],separators=(',',':'));tot+=len(j);open(f'{ici}/commun/md-{k}.js','w').write(f'(window.MODELES=window.MODELES||{{}})["{k}"]={j};\n')
        W,H=360,270;S=c.ImageSurface(c.FORMAT_RGB24,W,H);x=c.Context(S);x.set_source_rgb(.945,.885,.78);x.paint();z=min((W-20)/(b[2]-b[0]),(H-20)/(b[3]-b[1]));x.translate(W/2,H/2);x.scale(z,-z);x.set_source_rgb(.23,.13,.06)
        for p in polys(g):
            for r in[p.exterior,*p.interiors]:
                q=list(r.coords);x.move_to(*q[0]);[x.line_to(*v) for v in q[1:]]
            x.set_fill_rule(c.FILL_RULE_EVEN_ODD);x.fill()
        S.write_to_png(f'{ici}/commun/md-{k}.png');T.append([k,l,th,round(b[2]-b[0],1),round(float(fin),2),len(polys(s))]);
        if os.environ.get('SORTIE'):json.dump(T[-1],open(jm,'w'))
        print(T[-1],len(j)//1000,'ko',flush=True)
    json.dump(T,open('/tmp/md/T%s.json'%os.environ.get('PART','').replace('/','_'),'w'),ensure_ascii=False);print(len(T),'modèles',tot//1000,'ko')
