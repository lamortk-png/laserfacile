# Dessins originaux dans le style des gravures anciennes : contours, hachures d'épaisseur variable, branches et rubans.
# Lancer depuis la racine : python3 outils/gravures.py   (pip install shapely numpy)
import json,math,os,random,sys
import numpy as np,shapely
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union as U
from shapely import affinity as F
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import dessins as B
from dessins import S,G,el,arr,cour,arc,coeur,etoile,lisse,anneaux
R,V,VF,OR,BL,CR,BR,BC,PE,RO,NO,BE,GR,OG,VI,PA=B.R,B.V,B.VF,B.OR,B.BL,B.CR,B.BR,B.BC,B.PE,B.RO,B.NO,B.BE,B.GR,B.OG,B.VI,B.PA
E=1.1;rad=math.radians
# ---- hachures : des lignes dont l'épaisseur suit l'ombre
def trame(g,ton,a=35,pas=1.5,wm=1.0,courbe=0,mini=.2,rentre=.25):
    if g.is_empty:return Polygon()
    x0,y0,x1,y1=g.bounds;cx,cy=(x0+x1)/2,(y0+y1)/2;Q=math.hypot(x1-x0,y1-y0)/2+1;u=np.arange(-Q,Q,.8);c,s=math.cos(rad(a)),math.sin(rad(a));out=[]
    for v in np.arange(-Q*(1+abs(courbe)),Q*(1+abs(courbe)),pas):
        w0=v+courbe*Q*(u/Q)**2;X=cx+u*c-w0*s;Y=cy+u*s+w0*c;w=wm*np.clip(ton(X,Y),0,1);ok=(w>mini)&(X>x0-1)&(X<x1+1)&(Y>y0-1)&(Y<y1+1);i=0
        while i<len(u):
            if not ok[i]:i+=1;continue
            j=i
            while j+1<len(u) and ok[j+1]:j+=1
            if j-i>=2:
                k=slice(i,j+1);tx=np.gradient(X[k]);ty=np.gradient(Y[k]);n=np.hypot(tx,ty);h=w[k]/2;h[0]*=.3;h[-1]*=.3
                p=list(zip(X[k]-ty/n*h,Y[k]+tx/n*h))+list(zip(X[k]+ty/n*h,Y[k]-tx/n*h))[::-1];out.append(Polygon(p).buffer(0))
            i=j+1
    return U(out).intersection(g.buffer(-rentre)) if out else Polygon()
def rond(g,lx=-.55,ly=.6,b=.05,k=.95):   # volume : clair vers la lumière, sombre à l'opposé
    x0,y0,x1,y1=g.bounds;cx,cy,rx,ry=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2+.01,(y1-y0)/2+.01
    return lambda x,y:b+k*np.clip(-((x-cx)/rx*lx+(y-cy)/ry*ly),0,1)+.35*np.clip(((x-cx)/rx)**2+((y-cy)/ry)**2-.7,0,1)
def pente(g,dx=1,dy=0,b=0,k=1):   # dégradé simple
    x0,y0,x1,y1=g.bounds;return lambda x,y:b+k*np.clip((((x-x0)/(x1-x0+.01)-.5)*dx+((y-y0)/(y1-y0+.01)-.5)*dy)+.5,0,1)
def bords(g,d=4,k=1,b=0):   # sombre le long du contour
    l=g.boundary;return lambda x,y:b+k*np.clip(1-shapely.distance(l,shapely.points(x,y))/d,0,1)
def plat(t):return lambda x,y:np.full_like(x,t)
def trait(p,w0,w1=0,n=1):   # trait effilé
    p=np.array(p,float);t=np.gradient(p,axis=0);q=np.hypot(t[:,0],t[:,1])+1e-9;z=np.linspace(0,1,len(p));h=(w0+(w1-w0)*z**n)/2;N=np.stack([-t[:,1]/q,t[:,0]/q],1);return Polygon(list(map(tuple,p+N*h[:,None]))+list(map(tuple,(p-N*h[:,None])[::-1]))).buffer(0)
def fuseau(p,w):   # trait fin aux deux bouts
    p=np.array(p,float);t=np.gradient(p,axis=0);q=np.hypot(t[:,0],t[:,1])+1e-9;h=w/2*np.sin(np.linspace(.12,math.pi-.12,len(p)));N=np.stack([-t[:,1]/q,t[:,0]/q],1);return Polygon(list(map(tuple,p+N*h[:,None]))+list(map(tuple,(p-N*h[:,None])[::-1]))).buffer(0)
def place(g,x=0,y=0,k=1,r=0):return F.translate(F.rotate(F.scale(g,k,k,origin=(0,0)),r,origin=(0,0)),x,y)
TOUT={}
class D:
    def __init__(s,l=''):s.l=l;s.t=Polygon();s.z=[]
    def c(s,g,co,w=E):
        s.t=s.t.difference(g);s.z.append((co,g))
        if w:s.t=s.t.union(g.boundary.buffer(w/2))
        return s
    def h(s,g,ton,a=35,pas=1.5,wm=1.0,courbe=0,**k):s.t=s.t.union(trame(g,ton,a,pas,wm,courbe,**k));return s
    def v(s,g,co,a=35,pas=1.5,wm=1.0,courbe=0,w=E,**k):return s.c(g,co,w).h(g,rond(g,**k),a,pas,wm,courbe)   # forme en volume
    def n(s,*g):s.t=U([s.t,*g]);return s
    def b(s,*g):s.t=s.t.difference(U(g));return s
    def l_(s,*g,w=.8):s.t=U([s.t]+[q.buffer(w/2) for q in g]);return s
    def pose(s,o,x=0,y=0,k=1,r=0,miroir=False,halo=.7):   # colle un autre dessin par-dessus, avec un liseré blanc
        f=lambda g:place(F.scale(g,-1,1,origin=(0,0)) if miroir else g,x,y,k,r);zone=U([f(o.t)]+[f(g) for _,g in o.z]);s.t=s.t.difference(zone.buffer(halo)).union(f(o.t));s.z+=[(co,f(g)) for co,g in o.z];return s
def gr(k,l,th):
    def f(fn):
        random.seed(k);d=D(l);fn(d);d.th=th;TOUT[k]=d;return fn
    return f
# ---- éléments
def branche(L=40,cb=.12,n=None,ln=9,w=.95,seme=1):   # branche de sapin, part de (0,0) vers +x
    r=random.Random(seme);d=D();n=n or int(L*.62);P=lambda t:(L*t,cb*L*4*t*(1-t));d.n(trait([P(i/14) for i in range(15)],1.7,.6))
    for i in range(n):
        t=.06+.94*i/n;x,y=P(t)
        for q in(1,-1):
            a=math.atan(cb*4*(1-2*t))+q*rad(r.uniform(34,52)*(1-.45*t));l=ln*(.75+.5*math.sin(math.pi*min(1,t*1.1+.12)))*r.uniform(.8,1.12);d.n(trait([(x+l*z*math.cos(a-q*.22*z),y+l*z*math.sin(a-q*.22*z)) for z in(0,.33,.66,1)],w,.12))
    x,y=P(1);d.n(trait([(x,y),(x+ln*.7,y-cb*ln)],w,.1));z=Polygon([P(i/14) for i in range(15)]+[(L,cb*2)]).buffer(ln*.45);d.z.append((V,z));return d
def lobee(l=16,co=V):   # feuille à trois lobes : vigne, houblon, citrouille
    d=D();g=U([place(S((0,0),(l*.35,l*.24),(l*.7,l*.2),(l*q,0),(l*.7,-l*.2),(l*.35,-l*.24)),0,0,1,a) for a,q in((0,1),(52,.86),(-52,.86))]+[el(l*.16,0,l*.2)]);d.c(g,co,.95)
    for a,q in((0,1),(52,.86),(-52,.86)):
        z=place(S((0,0),(l*.35,l*.24),(l*.7,l*.2),(l*q,0),(l*.7,-l*.2),(l*.35,-l*.24)),0,0,1,a);d.h(z.intersection(place(box(0,-l,l*1.2,0),0,0,1,a)).intersection(g.buffer(-.3)),plat(.75),a+58,1.25,.75)
        d.n(trait([(0,0),(l*q*.92*math.cos(rad(a)),l*q*.92*math.sin(rad(a)))],1,.2))
    return d
def houx(k=1):   # une feuille vers +x, longue de 24
    d=D();p=[(0,0),(3,4.6),(5.4,8.6),(7.6,5.4),(11,6),(13.6,9),(15.2,4.6),(18.6,4),(24,0),(18.6,-4),(15.2,-4.6),(13.6,-9),(11,-6),(7.6,-5.4),(5.4,-8.6),(3,-4.6)];o=[]
    for i,a in enumerate(p):
        b=p[(i+1)%len(p)];m=((a[0]+b[0])/2,(a[1]+b[1])/2*.86);o+=[((1-t)**2*a[0]+2*t*(1-t)*m[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*m[1]+t*t*b[1]) for t in(0,.25,.5,.75)]
    g=Polygon(o).buffer(0);d.c(g,V);b=g.intersection(box(0,-20,30,0));d.h(b,lambda x,y:.55+.45*np.clip(-y/7,0,1),62,1.25,.95).h(g.intersection(box(0,0,30,20)),lambda x,y:.75-np.clip(y/6,0,1),-62,1.4,.8).n(trait([(0,0),(10,.5),(23,0)],1.3,.3));return d
def baie(r=3.4):
    g=el(0,0,r);d=D();d.c(g,R).n(g.buffer(-.2).difference(el(-r*.28,r*.3,r*.66)));d.h(el(-r*.28,r*.3,r*.66),lambda x,y:.6-.5*(-x/r+y/r),40,.9,.6);return d
def bouquet_houx(n=3,b=3,seme=0):
    d=D();A={2:(20,160),3:(8,92,172),4:(-6,48,132,186)}[n]
    for a in A:d.pose(houx(),3*math.cos(rad(a)),3*math.sin(rad(a)),1,a)
    for i in range(b):
        a=90+i*360/b;d.pose(baie(),3.4*math.cos(rad(a)),3.4*math.sin(rad(a))-.5,1,halo=.3)
    return d
def pomme(h=26):   # pomme de pin, tête en haut
    d=D();L=h/2;g=S((0,L),(L*.42,L*.62),(L*.62,-L*.1),(L*.45,-L*.8),(0,-L),(-L*.45,-L*.8),(-L*.62,-L*.1),(-L*.42,L*.62));d.c(g,BR)
    n=7
    for j in range(n):
        y=L*.86-j*h*.86/n*1.05;larg=np.interp(-y,[-L,-L*.6,L*.1,L*.8,L],[1,L*.42,L*.64,L*.46,L*.2]);m=max(1,round(larg/2.6))
        for i in range(m+1 if j%2 else m):
            nb=(m+1 if j%2 else m);x=0 if nb==1 else -larg*.86+2*larg*.86*i/(nb-1);e=S((-2.7,1.2),(0,2.2),(2.7,1.2),(1.9,-2),(0,-3.4),(-1.9,-2));e=F.scale(e,h/26,h/26,origin=(0,0));e=F.translate(e,x,y);d.c(e,BC,.8).h(e,lambda X,Y,y=y:.95-np.clip((y+2-Y)/5,0,1),90,.75,.55)
    return d
def noeud(l=16,co=R,pans=True):   # nœud de ruban centré
    d=D()
    if pans:
        for q in(1,-1):
            p=S((q*1,0),(q*6,-5),(q*7,-13),(q*13,-20),(q*12.5,-25),(q*7.5,-22),(q*5,-25),(q*2,-14),(q*-1,-5));p=F.scale(p,l/16,l/16,origin=(0,0));d.c(p,co).h(p,pente(p,.5,.9),q*70,1.2,.8)
    for q in(1,-1):
        g=F.scale(S((0,1),(q*6,7),(q*13,9),(q*17,5),(q*16,-3),(q*9,-6),(0,-2)),l/16,l/16,origin=(0,0));d.c(g,co);i=F.scale(S((q*8,3),(q*13,5),(q*15,2),(q*13,-2),(q*8,-2)),l/16,l/16,origin=(0,0));d.h(g.difference(i),lambda x,y,q=q:1.05-np.abs(x)/(l*.75),q*-8,1.15,.85).c(i,co,.8).h(i,plat(.95),q*78,1,.75)
    k=el(0,.4,l*.17,l*.2);return d.v(k,co,80,1,.8)
def cadeau(w=24,h=20,co=R,ru=OR,motif=0,p=7):   # boîte en perspective, base centrée en 0
    d=D();f=box(-w/2,0,w/2,h);c=G((w/2,0),(w/2+p,p*.6),(w/2+p,h+p*.6),(w/2,h));t=G((-w/2,h),(w/2,h),(w/2+p,h+p*.6),(-w/2+p,h+p*.6));d.c(f,co).c(c,co).c(t,co).h(c,plat(.9),90,1.1,.8).h(f,pente(f,.5,-.8,0,.6),0,1.6,.6)
    if motif:
        for i in range(3):
            for j in range(2):
                x,y=-w/2+w*(.17+.33*i),h*(.28+.44*j)
                if abs(x)<w*.13:continue
                d.c(el(x,y,1.7) if motif==1 else etoile(x,y,2.6),BL,.7)
    v=box(-w*.09,0,w*.09,h);d.c(v,ru).h(v,pente(v),90,.8,.6);g=G((-w*.09,h),(w*.09,h),(w*.09+p,h+p*.6),(-w*.09+p,h+p*.6));d.c(g,ru);k=G((w/2+p*.38,p*.23),(w/2+p*.64,p*.39),(w/2+p*.64,h+p*.39),(w/2+p*.38,h+p*.23));d.c(k,ru);d.pose(noeud(w*.42,ru,False),p*.5,h+p*.3+w*.1);return d
def flamme(h=11):
    d=D();g=S((0,h),(h*.2,h*.55),(h*.26,h*.2),(0,0),(-h*.26,h*.2),(-h*.14,h*.55));return d.c(g,OR,.9).c(S((0,h*.55),(h*.11,h*.22),(0,h*.05),(-h*.11,h*.22)),BL,.6)
def bougie(w=12,h=34,seme=1,rayons=True):
    r=random.Random(seme);d=D();g=arr(-w/2,0,w/2,h,1.2);d.c(g,CR).h(g,lambda x,y:np.clip((x+w*.05)/(w*.5),0,1)*.95+.3*np.clip((-x-w*.36)/(w*.14),0,1),90,1.05,.85)
    p=[(-w/2-.7,h-1)];xs=[-w*.36,-w*.12,w*.1,w*.34]
    for i,x in enumerate(xs):l=r.uniform(4,h*.42);p+=[(x-w*.07,h-l*.6),(x,h-l),(x+w*.07,h-l*.6),(x+w*.11,h-3)]
    p+=[(w/2+.7,h-1),(w*.4,h+1.7),(0,h+2.4),(-w*.4,h+1.7)];d.c(S(*p),BL,.95);d.c(el(0,h+.6,w*.36,1.2),CR,.6);d.n(trait([(0,h+.4),(.3,h+2.5),(0,h+4)],1,.8));d.pose(flamme(),0,h+3.6,halo=.2)
    if rayons:
        for i in range(15):
            a=rad(-20+i*220/14);d.n(fuseau([(math.cos(a)*(8+3*(i%2))+0,h+8.5+math.sin(a)*(9+3*(i%2))),(math.cos(a)*(12.5+3*(i%2)),h+8.5+math.sin(a)*(14+3*(i%2)))],.7))
    return d
def eclat(r=6,k=.09):   # étoile brillante à quatre branches
    d=D();return d.c(etoile(0,0,r,k*2.4,4),OR,0).n(etoile(0,0,r,k*2.4,4))
def flocon(r=6):
    d=D();o=[]
    for i in range(6):
        a=rad(i*60+30);P=lambda u,v:(u*math.cos(a)-v*math.sin(a),u*math.sin(a)+v*math.cos(a));o.append(LineString([(0,0),P(r,0)]))
        for t in(.45,.72):
            for q in(1,-1):o.append(LineString([P(r*t,0),P(r*(t+.22),q*r*.22)]))
    return d.n(U(o).buffer(r*.055))
def boule(r=8,co=R,m=0):
    d=D();g=el(0,0,r);d.v(g,co,20,1.15,.95,.25)
    if m==1:z=box(-r,-r*.28,r,r*.28).intersection(g);d.c(z,BL,.8);[d.c(el(x*r,0,r*.13),OR,.5) for x in(-.66,-.33,0,.33,.66)]
    if m==2:d.pose(flocon(r*.6),0,0,halo=1.1)
    d.c(arr(-r*.2,r*.94,r*.2,r*1.24,.4),OR,.8).l_(el(0,r*1.4,r*.15).boundary,w=.6);return d
def cloche(h=30,co=OR):
    d=D();k=h/30;s=lambda g:F.scale(g,k,k,origin=(0,0));d.v(s(el(0,-15.5,3.4)),BR,30,.9,.8);g=s(S((0,15),(6,13),(8.8,6),(10,-4),(15,-12.5),(14.5,-14.5),(0,-15.5),(-14.5,-14.5),(-15,-12.5),(-10,-4),(-8.8,6),(-6,13)));d.c(g,co).h(g,lambda x,y:np.clip((x/k+1)/10,0,1)*.95+.45*np.clip((-x/k-7)/6,0,1),84,1.2,.95);d.l_(s(cour((-10.6,-6),(0,-8),(10.6,-6))),s(cour((-12.6,-9.5),(0,-11.4),(12.6,-9.5))),w=.9);return d
def sapin(h=60,neige=True,seme=1):
    r=random.Random(seme);d=D();d.v(box(-h*.04,-h*.02,h*.04,h*.1),BR,90,.9,.8);n=5
    for j in range(n):
        y0=h*(.07+.155*j);y1=y0+h*(.36-.02*j);w=h*(.34-.055*j);p=[(0,y1)];m=5
        for i in range(m+1):x=w-2*w*i/m;p+=[(x,y0+abs(x)*-.06+(h*.012)),(x-w/m,y0+h*.035)] if i<m else [(x,y0+abs(x)*-.06+(h*.012))]
        g=Polygon(p).buffer(h*.006);d.c(g,V,.9).h(g,lambda x,y,w=w,y0=y0:.45+.55*np.clip(x/w+.3,0,1)-.25*np.clip((y-y0)/(h*.3),0,1),78,1.2,.95)
        if neige:
            q=[(0,y1+.4)];a=w*.62
            for i in range(7):x=a-2*a*i/6;yy=y1-(y1-y0)*(.46 if i in(0,6) else (.62 if i%2 else .42));q.append((x*(1 if i in(0,6) else .9),yy))
            d.c(Polygon(lisse(q,True,5)).buffer(0),BL,.8)
    return d
def maison(w=30,h=20,t=16,co=CR,colomb=True,seme=1,chem=True,lum=True):
    d=D()
    if chem:c=box(w*.2,h+t*.3,w*.36,h+t*1.05);d.c(c,BR).h(c,plat(.7),0,1.3,.7).c(arr(w*.17,h+t*1.0,w*.39,h+t*1.16,.8),BL,.8);[d.n(fuseau([(w*.28+math.sin(z*1.1)*1.6*z**.5,h+t*1.25+z*1.9) for z in np.linspace(0,5.5,14)],.9))]
    f=box(-w/2,0,w/2,h);d.c(f,co).h(f,pente(f,.6,.8,-.1,.75),0,1.5,.6)
    if colomb:
        for x in(-w/2+1,-w*.18,w*.18,w/2-1):d.c(box(x-.9,0,x+.9,h),BR,.6)
        d.c(box(-w/2,h*.52,w/2,h*.6),BR,.6)
        for q in(1,-1):d.c(LineString([(q*w*.2,h*.6),(q*w*.47,h)]).buffer(.8,cap_style=2),BR,.6)
    toit=G((-w/2-3.5,h-1),(w/2+3.5,h-1),(w*.34,h+t),(-w*.34,h+t));d.c(toit,BL);b=S((-w/2-4.5,h-3.4),(-w*.36,h-1.2),(-w*.22,h-3.6),(-w*.04,h-1),(w*.14,h-3.4),(w*.3,h-1.2),(w/2+4.5,h-3.2),(w/2+4.4,h+1),(0,h+2),(-w/2-4.4,h+1));d.h(toit,lambda x,y:.8*np.clip((x-w*.05)/(w*.5),0,1)+.3*np.clip((h+4-y)/6,0,1),68,1.5,.75).c(b,BL,.95)
    p=arr(-w*.1,0,w*.1,h*.5,1);d.c(p,BR).h(p,plat(.75),90,1.2,.8).n(el(w*.055,h*.24,.7))
    for q in(1,-1):
        o=box(q*w*.31-w*.085,h*.16,q*w*.31+w*.085,h*.46);d.c(o.buffer(.7),BL,.7).c(o,OR if lum else NO,.7)
        if not lum:d.n(o)
        d.l_(LineString([(q*w*.31,h*.16),(q*w*.31,h*.46)]),LineString([(q*w*.31-w*.085,h*.31),(q*w*.31+w*.085,h*.31)]),w=.7)
    return d
def eglise(h=50):
    d=D();d.pose(maison(22,13,11,GR,False,2,False),9,0);t=box(-9,0,3,h*.56);d.c(t,GR).h(t,pente(t,.9,0,.05,.7),0,1.4,.65).c(arr(-5.5,0,-.5,8,2.4),BR,.8).n(arr(-4.6,0,-1.4,6.6,1.5));o=arr(-5,h*.36,-1,h*.48,1.9);d.n(o);f=G((-10.5,h*.55),(4.5,h*.55),(-3,h*.92));d.c(f,BL).h(f.intersection(box(-3,0,9,99)),plat(.8),70,1.2,.8);d.l_(LineString([(-3,h*.92),(-3,h*1.03)]),LineString([(-5.2,h*.985),(-.8,h*.985)]),w=1);return d
def sol(w=120,b=6,seme=1):   # neige au sol, avec quelques lignes
    r=random.Random(seme);d=D();n=9;p=[(-w/2+w*i/n,r.uniform(-1.5,1.8)+(0 if 0<i<n else -2.5)) for i in range(n+1)];g=Polygon(lisse(p,False)+[(w/2,-b*.6),(w*.3,-b),(-w*.3,-b),(-w/2,-b*.6)]).buffer(0);d.c(g,BL,0).l_(LineString(lisse(p,False)),w=1)
    for i in range(int(w/5)):x=r.uniform(-w*.44,w*.44);y=r.uniform(-b*.85,-1.8);l=r.uniform(4,12);d.n(fuseau([(x,y),(x+l/2,y+.6),(x+l,y)],.75))
    return d
def feuille(l=16,w=4.5,co=V):
    d=D();g=S((0,0),(l*.3,w*.9),(l*.65,w*.8),(l,0),(l*.65,-w*.8),(l*.3,-w*.9));d.c(g,co,.95).h(g.intersection(box(-1,-20,99,0)),plat(.85),58,1.15,.8).h(g.intersection(box(-1,0,99,20)),lambda x,y:.75-y/w*.7,-58,1.3,.7).n(trait([(0,0),(l*.95,0)],.95,.2));return d
def rose(r=12,co=R):
    d=D()
    for k,(q,n,o) in enumerate(((1,5,0),(.76,5,36),(.52,4,10))):
        for i in range(n):
            a=o+i*360/n;p=place(S((0,-r*.2),(r*.55,r*.1),(r*.62,r*.6),(r*.25,r*.98),(-r*.25,r*.98),(-r*.62,r*.6),(-r*.55,r*.1)),0,0,q,a);d.c(p,co,.95);c=(math.cos(rad(a+90)),math.sin(rad(a+90)));d.h(p,lambda x,y,c=c,q=q:1.05-np.clip((x*c[0]+y*c[1])/(r*q)*1.25,0,1.05),a+90,1.15,.9)
    c=el(0,0,r*.3);d.c(c,co,.9);d.n(LineString([(r*.026*t*math.cos(t),r*.026*t*math.sin(t)) for t in np.linspace(0,9.5,50)]).buffer(.5));return d
def marguerite(r=8,co=BL,n=11,ce=OR):
    d=D()
    for i in range(n):p=place(S((r*.2,0),(r*.6,r*.2),(r*.98,r*.1),(r*.98,-r*.1),(r*.6,-r*.2)),0,0,1,i*360/n);d.c(p,co,.75).l_(place(LineString([(r*.3,0),(r*.68,0)]),0,0,1,i*360/n),w=.5)
    c=el(0,0,r*.28);return d.v(c,ce,45,.8,.7)
def tulipe(h=20,co=R):
    d=D();a=S((0,h),(h*.2,h*.62),(h*.24,h*.2),(0,0),(-h*.24,h*.2),(-h*.2,h*.62))
    for q in(1,-1):p=S((q*h*.36,h*.94),(q*h*.42,h*.5),(q*h*.24,h*.06),(0,0),(q*h*.02,h*.4),(q*h*.16,h*.72));d.c(p,co).h(p,pente(p,q*.9,-.3),84,1.1,.85)
    return d.c(a,co).h(a,lambda x,y:.9-np.clip(y/h*1.2,0,1)+.3*np.clip(x/h*4,0,1),90,1.1,.8)
def couronne(r=40,ln=9,seme=1,n=11):
    d=D()
    for k in(0,1):
        for i in range(n):a=(i+k*.5)*360/n;d.pose(branche(r*.62,.1*(1 if k else -1),None,ln,1,seme+i+k*20),(r-k*3)*math.cos(rad(a)),(r-k*3)*math.sin(rad(a)),1,a+90+(12 if k else -10),halo=.35)
    return d
def oeil(d,x,y,r=2,b=1):
    d.n(el(x,y,r,r*1.15));d.b(el(x+r*.3*b,y+r*.4,r*.36));return d
if __name__=='__main__':exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gravures_sujets.py')).read())
