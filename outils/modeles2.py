# suite de modeles.py : paysages, nature, animaux, voyage, cadres, motifs répétés
import json as _j,re as _r
_G=_j.loads(_r.search(r'const G=(\{.*?\});const R=',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../commun/motifs.js')).read()).group(1))
def _an(L):
    o=[]
    for d in L:
        x=y=0;r=[]
        for i in range(0,len(d),2):x+=d[i];y+=d[i+1];r.append((x/10,y/10))
        o.append(r)
    return o
def silh(k,h=100,x=0,y=0,mi=0,trait=0):
    # silhouette pleine d'un dessin du site, bas posé en y ; trait : garde les vides du dessin
    R=[Polygon(r).buffer(0) for r in _an(_G[k]['e'])];s=U(R)
    if trait:
        s=V
        for p in sorted(R,key=lambda p:-p.area):s=s.symmetric_difference(p)
    b=s.bounds;s=A.translate(s,-(b[0]+b[2])/2,-b[1]);s=A.scale(s,h/(b[3]-b[1])*(-1 if mi else 1),h/(b[3]-b[1]),origin=(0,0));return mv(s,x,y)
def sapin(x,y,h,al,l=.4):
    n=max(5,int(h/2.6));g=[];d=[]
    for i in range(n):
        t=i/n;w=h*l/2*(1-t)**.85*(1+al.uniform(-.13,.13));z=y+h*(.08+.92*t);g.append((x-w,z-h*.02));g.append((x-w*.45,z+h*.92/n*.72));d.append((x+w*(1+al.uniform(-.1,.1)),z-h*.02));d.append((x+w*.45,z+h*.92/n*.72))
    return U([Polygon(g+[(x,y+h)]+d[::-1]).buffer(0),box(x-h*.022,y-2,x+h*.022,y+h*.15)])
def crete(x0,x1,y,h,al,n=7,det=5):
    # ligne de montagnes par milieu déplacé
    P=[(x0,y)]+[(x0+(x1-x0)*(i+.5+al.uniform(-.25,.25))/n,y+h*(al.uniform(.55,1) if i%2 else al.uniform(.05,.3))) for i in range(n)]+[(x1,y)]
    for k in range(det):
        Q=[P[0]]
        for a,b in zip(P,P[1:]):L=abs(b[0]-a[0]);Q+=[((a[0]+b[0])/2+al.uniform(-.06,.06)*L,(a[1]+b[1])/2+al.uniform(-.13,.13)*L),b]
        P=Q
    return P
sous=lambda P,b=-60:Polygon([(P[0][0],b)]+P+[(P[-1][0],b)]).buffer(0)
def onde(y,a,l,ph=0,x0=-52,x1=52,n=260):return [(x0+(x1-x0)*i/n,y+a*math.sin(2*pi*(x0+(x1-x0)*i/n)/l+ph)) for i in range(n+1)]
def colline(y,amp,al,n=3):
    ph=[al.uniform(0,6.3) for _ in range(n)];return [(x,y+sum(amp/(k+1)*math.sin(x*(k+1)*.045+ph[k]) for k in range(n))) for x in np.linspace(-52,52,160)]
ROND=C(0,0,46)
def rond(m,anneau=1):return U([m.intersection(ROND),Rg(48.7,2.0),Rg(46.2,.55)])
def raies(f,pas,ep,y0=-60,y1=60,deg=0):
    # hachures ; ep : nombre ou fonction de y
    return rot(U([box(-90,y-(ep(y) if callable(ep) else ep)/2,90,y+(ep(y) if callable(ep) else ep)/2) for y in np.arange(y0,y1,pas)]),deg).intersection(f)
def etoile(x,y,r,n=4,k=.22):return Polygon([(x+(r if i%2==0 else r*k)*math.sin(i*pi/n),y+(r if i%2==0 else r*k)*math.cos(i*pi/n)) for i in range(2*n)])
def ciel(al,n,zone,libre=V,r=(.22,.5)):
    o=[]
    for _ in range(n):
        x,y=al.uniform(-45,45),al.uniform(-10,45);q=etoile(x,y,al.uniform(1,2.1)) if al.random()<.22 else C(x,y,al.uniform(*r))
        if zone.contains(q) and not libre.buffer(1).intersects(q):o.append(q)
    return U(o)
def soleil_raye(x,y,r,n=7):
    s=C(x,y,r)
    for i in range(n):
        z=y+r*.25-i*r*.19;s=s-box(x-r,z-(.12+i*.13)*r*.12,x+r,z+(.12+i*.13)*r*.12)
    return s
def ombre_mont(P,al,cote=1,pas=.95,ep=.42):
    # face à l'ombre : hachures à droite de chaque sommet
    z=[]
    pics=[i for i in range(12,len(P)-12) if P[i][1]==max(q[1] for q in P[max(0,i-22):i+23])]
    for i in pics:
        x,y=P[i];l=[(x,y+.1)];
        for k in range(1,16):l.append((x+al.uniform(-1.1,1.5)+(k%2)*1.1-k*.12,y-k*3))
        z.append(Polygon(l+[(x+k*2.6+6,y-k*3) for k in range(15,0,-1)]).buffer(0))
    m=sous(P);z=U(z).intersection(m);return raies(z,pas,ep,deg=-62)
@mod('montagnes','Lac de montagne','paysages')
def _():
    al=random.Random(5);so=C(15,24,9);P1=crete(-52,52,2,30,al,6);P2=crete(-52,52,-1,15,al,9,4);m1=sous(P1);m2=sous(P2);eau=-6
    v=[sapin(x,eau-1+al.uniform(-1,.6),al.uniform(9,19)*(1.15 if abs(x)>24 else .55),al) for x in np.arange(-46,47,3.1)];v=U(v);sol=box(-60,eau-1.2,60,eau+.6)
    ci=raies(box(-60,-6,60,60)-so.buffer(1.5),2.1,lambda y:.12+max(0,(y-4))*.011);n=(ci-m1.buffer(.6));n=U([n,ln(P1,.6),ombre_mont(P1,al)-m2]);n=U([n-m2.buffer(.5),ln(P2,.55),raies(m2.buffer(-.8),1.15,.5,deg=35)]);n=U([n-v.buffer(.5),v,sol,Rg(9,.7,15,24)])
    r=A.scale(U([m1.boundary.buffer(.3),v,ombre_mont(P1,al)]),1,-.8,origin=(0,eau));o=[]
    for y in np.arange(-46,eau-1.6,1.25):
        d=(eau-y);x=-50
        while x<50:
            L=al.uniform(3,13)*(1+d*.02);dedans_=r.intersects(Point(x+L/2,y))
            if dedans_ or al.random()<.22:o.append(ln([(x,y),(x+L,y)],.55 if dedans_ else .32))
            x+=L+al.uniform(1.2,4)
    n=n-box(-60,-60,60,eau-1.2);return rond(U([n]+o))
@mod('foret','Cerf dans la forêt','paysages')
def _():
    al=random.Random(3);lu=C(-4,14,20);lo=[];c1,c2,c3=colline(-8,3,al),colline(-17,3,al),colline(-29,3,al)
    f=lambda c,h,pas:U([sapin(x,np.interp(x,[p[0] for p in c],[p[1] for p in c])-1,al.uniform(*h),al,.34) for x in np.arange(-48,49,pas)]+[sous(c)])
    a=f(c1,(12,26),3.6);b=f(c2,(16,34),6.3)-box(-20,-5,24,60)
    ci=raies(ROND-lu.buffer(1),1.5,.5);cr=U([C(-11,20,3),C(3,7,4.2),C(5,22,2),C(-13,8,1.6)]);n=U([ci,Rg(20,.7,-4,14),bord(cr,.35)])
    n=U([n-a.buffer(.7),raies(a,1.0,.42,deg=90),bord(a,.4)]);n=U([n-b.buffer(.7),raies(b,.9,.58,deg=90),bord(b,.5)])
    s=sous(c3);t=U([sapin(-38,-32,62,al,.36),sapin(36,-31,66,al,.36),sapin(-46,-34,44,al,.4),sapin(26,-33,30,al,.4)]);ce=silh('n_cerf',34,-3,-29.5);h=[]
    for x in np.arange(-46,46,.8):
        y=np.interp(x,[p[0] for p in c3],[p[1] for p in c3]);l=al.uniform(1.5,4);h.append(Polygon([(x-.35,y-.5),(x+al.uniform(-1,1),y+l),(x+.35,y-.5)]))
    d=U([s,t,ce]+h);return rond(U([n-d.buffer(.9),d]))
@mod('desert','Caravane au désert','paysages')
def _():
    al=random.Random(11);so=soleil_raye(6,8,19,6);D=[]
    ys=[(-6,4,.05),(-14,5,.06),(-24,5,.055),(-36,4,.05)];n=U([so,ciel(al,60,ROND,C(6,8,21))])
    for i,(y,a,k) in enumerate(ys):
        ph=al.uniform(0,6);P=[(x,y+a*math.sin(x*k+ph)+a*.4*math.sin(x*k*2.3+ph*2)) for x in np.linspace(-52,52,200)];d=sous(P);w=[]
        for j in range(1,26):
            t=j*(.9+i*.22);q=[(x,yy-t-1.3*math.sin(x*.12+j*.35+i)*min(1,t/6)) for x,yy in P];a0=al.uniform(-40,0);lg=al.uniform(40,90);w.append(ln([p for p in q if a0<p[0]<a0+lg] or q,.34+.05*i))
        n=U([n-d.buffer(.4),ln(P,.7+.12*i),U(w).intersection(d)])
    ca=U([silh('n_dromadaire',h,x,y) for h,x,y in((10,-24,-10.4),(10.5,-10,-11.5),(10,4.5,-12.5))]);pa=silh('n_palmier',36,31,-24)
    n=U([n-ca.buffer(.5),ca]);return rond(U([n-pa.buffer(.8),pa]))
@mod('phare','Phare dans la tempête','paysages')
def _():
    al=random.Random(4);x=9;to=Polygon([(x-6.4,-20),(x+6.4,-20),(x+3.6,20),(x-3.6,20)]);lan=box(x-2.8,21.6,x+2.8,27.4);ga=box(x-5.4,20,x+5.4,21.6);toit=Polygon([(x-3.9,27.4),(x+3.9,27.4),(x+.4,32.4),(x+.4,34.6),(x-.4,34.6),(x-.4,32.4)])
    fa=U([Polygon([(x,24.5),(-60,24.5+s-9),(-60,24.5+s+11)]) for s in(6,)]+[Polygon([(x,24.5),(60,17),(60,35)])]);ci=raies(ROND-fa,1.35,lambda y:.62-.006*(y+20))
    ba=U([box(-60,-20+k*10,60,-15+k*10) for k in range(4)]).intersection(to);n=U([ci-U([to,lan,ga,toit]).buffer(.8),dedans(to,.6),ba,ga,toit,dedans(lan,.5),ln([(x,21.6),(x,27.4)],.5),C(x,24.4,1.2),box(x-.9,9,x+.9,12.4),box(x-1,-11.6,x+1,-8)])
    ro=Polygon(lisse([(-14,-34),(-9,-22),(-3,-20.5),(3,-17.5),(9,-18.8),(16,-17),(23,-21),(29,-24),(34,-34)],6)).buffer(0);n=U([n-ro.buffer(.7),ro-raies(ro,2.3,.45,deg=38)])
    for i,y in enumerate((-19,-24,-29.5,-35.5,-42)):
        l=17+i*2.5;ph=al.uniform(0,6);a=2+i*.35;P=[(q,y+a*(abs(math.sin(pi*(q+ph*5)/l))**.7*1.5-1)) for q in np.linspace(-52,52,320)]
        d=sous(P);w=[ln([(p[0],p[1]-t) for p in P],.42) for t in(1.5,2.9,4.2)];n=U([n-d.buffer(.5),ln(P,1.0),U(w)])
    return rond(n)
@mod('voilier','Voilier au couchant','paysages')
def _():
    al=random.Random(2);so=soleil_raye(0,2,27,8)-box(-60,-60,60,-12);co=Polygon(bez((-17,-9),(-13,-17),(10,-18),(20,-8))+[(15,-9)]).buffer(0);ma=box(.2,-9,.9,33)
    g=Polygon(bez((1.7,30),(9,16),(15,4),(17,-5.5))+bez((17,-5.5),(10,-7.4),(6,-7),(1.7,-6.5)));f=Polygon(bez((-1,27),(-3,14),(-8,3),(-14,-6))+bez((-14,-6),(-9,-4.6),(-4,-5.4),(-1,-6.5)))
    vo=U([g,f]);n=(so-U([co,ma,vo]).buffer(1));n=U([n,co,ma,dedans(vo,.7),raies(g.buffer(-1.6),2.5,.4,deg=-8),raies(f.buffer(-1.6),2.5,.4,deg=12)])
    m=[ln([(x-2.6*s,y+1.1*s),(x-1.2*s,y+1.6*s),(x,y),(x+1.2*s,y+1.6*s),(x+2.6*s,y+1.1*s)],.5) for x,y,s in((-28,24,1),(-21,29,.7),(29,27,.9))]
    e=[]
    for i,y in enumerate(np.arange(-14,-47,-2.15)):
        for x in np.arange(-50,50,1):
            pass
        P=onde(y,.45+i*.05,8+i*.9,al.uniform(0,6));x=-50
        while x<50:
            L=al.uniform(6,24);refl=abs(x+L/2)<26-i*.9;e.append(ln([p for p in P if x<=p[0]<=x+L] or P[:2],(.95 if refl else .5)));x+=L+al.uniform(1,3.6)
    return rond(U([n-box(-60,-60,60,-15),*m,U(e)-co.buffer(.7)]))
@mod('hibou','Hibou au clair de lune','paysages')
def _():
    al=random.Random(9);lu=C(7,8,28);n=raies(ROND-lu.buffer(1.1),1.45,.62);cr=[(18,22,4.5),(22,4,3),(-6,24,2.6),(14,-10,3.6),(-12,-2,2.2),(27,14,1.8)];n=U([n,Rg(28,.7,7,8)]+[U([Rg(r,.4,x,y),raies(C(x,y,r*.8),.9,.3,deg=40)]) for x,y,r in cr])
    br=Polygon([(-52,-17),(-30,-14.5),(-8,-16),(14,-14),(34,-9),(48,0),(36,-11.4),(16,-17.6),(-8,-20),(-30,-19.5),(-52,-24)]);bs=[br]
    for x,y,a,l in((-34,-15,62,18),(-22,-19,-50,16),(26,-13,-42,15),(32,-10,75,14),(-42,-20,-65,14),(12,-17,-70,9)):
        e=(x+l*math.cos(math.radians(a)),y+l*math.sin(math.radians(a)));bs.append(Polygon([(x-1,y),(x+1,y+.4),e]).buffer(.18))
        for t in(.35,.55,.75,.95):
            for s in(-1,1):bs.append(mv(rot(pet(0,5.4,2.7,'lotus'),a-90+s*42),x+(e[0]-x)*t,y+(e[1]-y)*t))
    bs=U(bs);co=Polygon(lisse([(0,26),(6,24.5),(9.6,27.5),(10,19),(12.4,6),(9,-7),(4,-14),(0,-15.5),(-4,-14),(-9,-7),(-12.4,6),(-10,19),(-9.6,27.5),(-6,24.5)],10)).buffer(0);co=mv(co,-4,0);q=mv(Polygon([(-3.6,-10),(3.6,-10),(4.6,-27),(0,-29),(-4.6,-27)]).buffer(.5),-4,0)
    pl=[];ve=mv(Polygon(lisse([(0,12),(5.4,8),(6.2,-2),(3,-11),(0,-13),(-3,-11),(-6.2,-2),(-5.4,8)],8)),-4,0)
    for j,y in enumerate(np.arange(-13,12,2.3)):
        for x in np.arange(-10,11,2.6):pl.append(mv(Rg(1.5,.45)-box(-3,0,3,3),-4+x+(j%2)*1.3,y))
    pl=U(pl).intersection(ve.buffer(-.4));ye=U([mv(U([C(0,0,4.3)-C(0,0,3.6),C(0,0,2.5)-C(.8,.8,.7)]),-4+s*4.4,17.6) for s in(-1,1)]);bl=U([mv(C(0,0,4.3),-4+s*4.4,17.6) for s in(-1,1)]);be=mv(Polygon([(-1.3,15.6),(1.3,15.6),(0,11.6)]),-4,0)
    ai=U([ln(lisse([(-4+s*(10.4-k*1.3),9-k*2.2),(-4+s*(9.6-k*1.25),-2-k),(-4+s*(5.6-k*.6),-11)],8,False),.42) for s in(-1,1) for k in range(3)])
    h=U([co-ve-bl-ai,dedans(ve,.3),pl,ye,be]);h=U([h,q-U([ln([(-4+k,-12),(-4+k*1.25,-30)],.4) for k in(-2,0,2)])]);g=U([mv(pet(0,3.4,1.7,'rond'),-4+x,-17.4) for x in(-5.4,-3.6,-1.8,1.8,3.6,5.4)])
    n=U([n-bs.buffer(.8),bs]);return rond(U([n-U([co,q,g]).buffer(.9),h,g]))
@mod('route','Route de montagne','paysages')
def _():
    al=random.Random(21);so=C(-9,21,10);P1=crete(-52,52,-2,30,al,5);P2=crete(-52,52,-5,14,al,8,4);m1,m2=sous(P1),sous(P2)
    ra=U([Polygon([(-9,21),(-9+80*math.cos(a),21+80*math.sin(a)),(-9+80*math.cos(a+.07),21+80*math.sin(a+.07))]) for a in np.arange(0,2*pi,pi/18)])-C(-9,21,12.5)
    n=U([ra,so]);n=U([n-m1.buffer(.7),ln(P1,.7),ombre_mont(P1,al)]);n=U([n-m2.buffer(.6),ln(P2,.6),raies(m2.buffer(-.8),1.2,.62,deg=30)]);h=-8
    # la route : lacets en perspective
    K=[(4,h),(9,-9.6),(-5,-12.2),(-13,-15),(6,-19.4),(20,-24.5),(2,-33),(-16,-47),(-22,-56)];c=lisse(K,24,False);W=lambda y:max(.5,(h-y)*.27+.7);g=[];d=[]
    ro=U([LineString([a,b]).buffer(W((a[1]+b[1])/2)/1,8) for a,b in zip(c,c[1:])]);ro=A.scale(ro,1,1);bo=U([LineString([a,b]).buffer(W((a[1]+b[1])/2)+max(.25,(h-a[1])*.022),8) for a,b in zip(c,c[1:])])
    ta=[];L=0
    for a,b in zip(c,c[1:]):
        e=W((a[1]+b[1])/2);L+=math.dist(a,b)/e
        if L%2.6<1.3 and e>1:ta.append(LineString([a,b]).buffer(e*.07,cap_style=2))
    sol=box(-60,-60,60,h);he=[]
    for _ in range(900):
        x,y=al.uniform(-48,48),al.uniform(-46,h-1);s=(h-y)*.05+.35;he.append(Polygon([(x-s*.25,y),(x+al.uniform(-.5,.5)*s,y+s*2.1),(x+s*.25,y)]))
    n=U([n-sol,ln([(-60,h),(60,h)],.5),U(he)-bo.buffer(.6)]);n=U([n-bo,ro-U(ta)-U([ro.buffer(0)-ro.buffer(0)])]);v=[]
    for x,y,t in((-40,-21,34),(-30,-15,19),(-46,-30,42),(38,-19,30),(31,-13,17),(44,-28,44),(25,-11,11),(-22,-11.5,10)):v.append(sapin(x,y,t,al,.38))
    v=U(v);return rond(U([n-v.buffer(.7),v]))
@mod('camp','Nuit au campement','paysages')
def _():
    al=random.Random(14);c=colline(-20,2,al);s=sous(c);v=U([sapin(x,-20,h,al,.36) for x,h in((-43,46),(-35,58),(-26,40),(-18,28),(24,34),(33,60),(42,50),(15,24))]);lu=C(4,27,8)-C(8,29.5,7.4)
    P=crete(-52,52,-16,24,al,6);m=sous(P);n=U([lu,ciel(al,120,ROND-m,C(4,27,10))]);n=U([n,ln(P,.6),ombre_mont(P,al,ep=.35)]);n=U([n-v.buffer(.8),v]);n=U([n-s.buffer(.6),s])
    te=Polygon([(-19,-26),(-7,-5.6),(7,-26)]);cote=Polygon([(-7,-5.6),(3,-7.6),(16,-24.6),(7,-26)]);po=Polygon([(-7,-7.6),(-11.6,-25.4),(-3,-25.4)])
    t=U([te,cote]);n=n-t.buffer(1.1);n=U([n,dedans(te,.7),cote.buffer(-.1)-raies(cote,1.5,.45,deg=-55),po-ln([(-7,-7),(-7.4,-25)],.4),ln([(-7,-5.6),(-6,-3)],.7),ln([(-7,-5.6),(-8.4,-3.2)],.7)])
    fx=24;fl=Polygon(lisse([(fx-4,-26),(fx-5,-21),(fx-3,-17.6),(fx-2.4,-20),(fx-.6,-12.6),(fx+1.6,-18),(fx+3,-16),(fx+4.6,-21.4),(fx+3.8,-26)],8)).buffer(0);fi=Polygon(lisse([(fx-1.8,-26),(fx-2,-22.6),(fx+.2,-18.6),(fx+2,-22.4),(fx+1.8,-26)],8));bu=U([rot(box(fx-6,-28.6,fx+6,-26.8),a,(fx,-27.6)) for a in(-12,12)]);z=U([fl,bu]).buffer(1.2)
    ha=C(fx,-22,10)-z;n=n-z-U([Rg(r,.5,fx,-22) for r in(8,10.4,12.8)]).intersection(s);return rond(U([n,fl-fi,bu-ln([(fx-7,-29),(fx+7,-26)],.35)]))
# ---- nature
@mod('arbrevie','Arbre de vie','nature')
def _():
    al=random.Random(7);B=[];F=[]
    def br(x,y,a,l,w,n,bas=0):
        P=[(x,y)];A0=a
        for i in range(6):
            a+=al.uniform(-.13,.13)+(0 if bas else .0);x+=l/6*math.cos(a);y+=l/6*math.sin(a);P.append((x,y))
        for i,(p,q) in enumerate(zip(P,P[1:])):B.append(LineString([p,q]).buffer(max(.16,w*(1-i/6*.35)/2),6))
        if math.hypot(x,y)>42.5 or n==0:
            if not bas:F.append((x,y,a))
            return
        for s in((-1,1) if al.random()<.75 else(-1,0,1)):br(x,y,a+s*al.uniform(.32,.62),l*al.uniform(.72,.88),w*.64,n-1,bas)
        if not bas and n<4:
            for s in(-1,1):
                if al.random()<.7:F.append((P[3][0],P[3][1],a+s*.9))
    for a in(1.0,1.57,2.14):br(0,-4,a,12.5,3.2,6)
    for a in(-2.7,-2.2,-1.6,-.95,-.45):br(0,-17,a,9.5,2.5,4,1)
    tr=Polygon(bez((-3.2,-2),(-2,-8),(-2.4,-13),(-6.4,-20))+bez((6.4,-20),(2.4,-13),(2,-8),(3.2,-2)));fe=[]
    for x,y,a in F:
        f=mv(rot(pet(0,3.4,1.9,'lotus'),math.degrees(a)-90),x,y)
        if C(0,0,44.2).contains(f):fe.append(f)
    b=U([U(B),tr]).intersection(C(0,0,45));g=[]
    pris=[]
    for f in fe:
        c=f.centroid
        if all(c.distance(q)>1.7 for q in pris):pris.append(c);g.append(f)
    g=U(g);n=ln([(-1.2,-4),(-1.6,-12),(-3,-18)],.35);return U([(b-n),g-(b.buffer(.25)-b) if 0 else g,Rg(48.6,2.2),Rg(45.6,.7),tour(C(0,47,.01),1)])
def rameau(l,n,f,w,fw,courbe=0,ep=.8):
    # tige courbe avec feuilles alternées ; part de 0,0 vers le haut
    P=[(courbe*l*(t*t),l*t) for t in np.linspace(0,1,40)];o=[LineString(P).buffer(ep/2,6)]
    for i in range(n):
        t=.08+.9*i/n;x,y=courbe*l*t*t,l*t;a=math.degrees(math.atan2(2*courbe*t,1))
        for s in(-1,1):
            k=(1-.45*abs(2*t-.9))*(1-.25*t);o.append(mv(rot(f(fw*k,w*k),-a+s*(48-14*t)),x,y))
    o.append(mv(rot(f(fw*.55,w*.55),-math.degrees(math.atan2(2*courbe,1))),courbe*l,l));return o
def en_cercle(n,R,f,a0,a1,taille,ep=.7,cote=(-1,1),ang=42):
    o=[ln([(R*math.sin(t),R*math.cos(t)) for t in np.linspace(a0,a1,90)],ep)];sg=1 if a1>a0 else -1
    for i in range(n+1):
        k=i/n;t=a0+(a1-a0)*k;z=taille*(.62+.5*math.sin(pi*min(1,k*.9+.1)))
        for s in cote if i<n else(0,):o.append(mv(rot(f(z),-math.degrees(t)-sg*90+s*ang),R*math.sin(t),R*math.cos(t)))
    return o
feu=lambda lw=.4,st='nervure',ra=.42,fo='lotus':(lambda z:garni(pet(0,z,z*ra,fo),st,lw))
def empile(L):
    # chaque forme cache les précédentes : L = [(forme, noir)]
    n=v=V
    import shapely as S;g=lambda q:S.set_precision(q.buffer(0),.002)
    n=v=g(V)
    for f,b in reversed(L):n=g(U([n,g(b)-v]));v=g(U([v,g(f.buffer(.12))]))
    return n
@mod('laurier','Couronne de laurier','nature')
def _():
    L=[]
    for s in(-1,1):
        for i in range(17):
            t=s*(pi*.96-i/16.5*pi*.86);k=i/16;z=11.5*(.7+.36*math.sin(pi*min(1,k+.12)));R=38
            for c in(1,-1):
                p=pet(0,z,z*.4,'lotus');q=lambda g:mv(rot(g,-math.degrees(t)+s*90+c*31),R*math.sin(t),R*math.cos(t));L.append((q(p),q(garni(p,'nervure' if c==1 else 'plein',.42))))
            if i%3==1:g=C((R-7.2)*math.sin(t+s*.05),(R-7.2)*math.cos(t+s*.05),1.15);L.append((g,g-C(g.centroid.x+.35,g.centroid.y+.35,.3)))
    r=U([ln([(R*math.sin(t),R*math.cos(t)) for t in np.linspace(s*pi*.99,s*pi*.12,90)],.8) for s in(-1,1) for R in(38,)]);n=empile(L);f=U([a for a,b in L]);no=U([dedans(mv(rot(pet(0,9,6,'rond'),s*68),0,-38),.7) for s in(-1,1)]+[mv(rot(garni(pet(0,13,3.4,'goutte'),'double',.6),180+s*24),0,-38) for s in(-1,1)]+[C(0,-38,1.8)]);nz=U([mv(rot(pet(0,9,6,'rond'),s*68),0,-38) for s in(-1,1)]+[mv(rot(pet(0,13,3.4,'goutte'),180+s*24),0,-38) for s in(-1,1)]+[C(0,-38,2.4)])
    return U([(U([n,r-f]))-nz.buffer(.6),no])
@mod('fougeres','Couronne de fougères','nature')
def _():
    L=[]
    for i in range(15):
        g=[]
        for k in range(17):
            t=k/17
            for s in(-1,1):g.append(mv(rot(pet(0,7.6*(1-t)**.75+.7,2.0*(1-t*.55),'lotus'),s*58),0,1.72*k))
        g=[*g,ln([(0,-1),(0,31)],.6)];P=[]
        cou=lambda q:Polygon([(x+ (y/31)**2*5.4,y) for x,y in q.exterior.coords]).buffer(0)
        q=U([cou(z.segmentize(1)) for z in g]);a=24*i;f=mv(rot(q,-79),0,36.5);L.append((rot(f.buffer(.75).buffer(-.1),-a),rot(f,-a)))
    n=U([b-L[i-1][0] for i,(a,b) in enumerate(L)]);v=U([a for a,b in L]);return U([n,tour(U([C(0,31,1.1),C(2.6,30.2,.75)]),15,10)-v.buffer(.4),Rg(27.4,.55)-v.buffer(.4)])
def _():
    L=[]
    for i in range(14):
        g=[]
        for k in range(15):
            t=k/15
            for s in(-1,1):g.append(mv(rot(pet(0,6.6*(1-t)**.8+.9,1.7*(1-t*.5),'lotus'),s*62),0,2+22*t))
        q=U(g+[ln([(0,0),(0,25)],.55)]);q=A.skew(q,xs=14,origin=(0,0));a=360*i/14;f=mv(rot(q,-78),0,33);h=mv(rot(q.convex_hull,-78),0,33);L.append((rot(U([f]).buffer(.45),-a),rot(f,-a)))
    n=empile(L);p=tour(C(0,30.2,.75),28,3);return U([n,p-U([a for a,b in L]),Rg(27.6,.5)])
@mod('plume','Plume légère','nature')
def _():
    al=random.Random(6);ax=lambda t:(4*math.sin(t*2.6)-t*7,-50+100*t);o=[ln([ax(t) for t in np.linspace(0,.97,80)],.9)];n=150
    lar=lambda t:15.5*math.sin(pi*min(1,max(0,(t-.13)/.87))**.72)**.8 if t>.13 else 0;tr={-1:[],1:[]};fe={-1:[al.uniform(.3,.9) for _ in range(5)],1:[al.uniform(.3,.9) for _ in range(5)]};F=[]
    for s in(-1,1):
        for i in range(n):
            t=.16+.81*i/n;x,y=ax(t);l=lar(t)
            if any(abs(t-f)<.006 for f in fe[s]):continue
            P=bez((x,y),(x+s*l*.35,y+l*.18),(x+s*l*.8,y+l*.5),(x+s*l*al.uniform(.95,1.02),y+l*1.02+2),12);o.append(LineString(P).buffer(.15,4))
    for s in(-1,1):
        for i in range(12):
            t=.1+.07*i/12;x,y=ax(t);a=s*al.uniform(.5,1.4);l=al.uniform(4,8);o.append(LineString(bez((x,y),(x+a*2,y+1),(x+a*l*.7,y+l*.2),(x+s*l,y+al.uniform(-1,3)),10)).buffer(.13,4))
    m=rot(U(o),-24);oi=[]
    for x,y,k,a in():oi.append(mv(rot(sc(U([Polygon(bez((-4,2.6),(-2.4,3.4),(-1,1.6),(0,0))+bez((0,0),(1,1.6),(2.4,3.4),(4,2.6))+bez((4,2.6),(2,2.2),(1,.6),(0,-.9))+bez((0,-.9),(-1,.6),(-2,2.2),(-4,2.6))).buffer(.12)]),k),a),x,y))
    return U([m]+oi)
def symx(L):return U([U(L),A.scale(U(L),-1,1,origin=(0,0))])
@mod('papillon','Papillon orné','nature')
def _():
    h=Polygon(bez((1,4),(8,26),(32,44),(46,36))+bez((46,36),(50,26),(38,8),(28,3))+bez((28,3),(18,-1),(6,0),(1,1)));b=Polygon(bez((1,0),(14,2),(30,-4),(33,-14))+bez((33,-14),(36,-26),(24,-32),(19,-34))+bez((19,-34),(17,-44),(13,-42),(12,-33))+bez((12,-33),(6,-24),(2,-12),(1,-3))).buffer(0)
    o=[]
    for f,c,ps in((h,(2,3),[(22,24,.0),]),(b,(2,-3),[])):
        i=f.buffer(-3.4);o+=[f-f.buffer(-1),dedans(i,.55)];ba=f.buffer(-1.3)-f.buffer(-3.1);P=np.array(f.buffer(-2.2).exterior.interpolate(np.linspace(0,1,46),normalized=True).tolist() if 0 else [f.buffer(-2.2).exterior.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,46)[:-1]]);o+=[C(*p,.62) for p in P if p[0]>5]
        ve=[]
        for a in np.linspace(-85 if f is b else 5,20 if f is b else 78,6):
            e=(c[0]+70*math.cos(math.radians(a)),c[1]+70*math.sin(math.radians(a)));ve.append(LineString(bez(c,(c[0]+(e[0]-c[0])*.3,c[1]+(e[1]-c[1])*.36),(c[0]+(e[0]-c[0])*.6,c[1]+(e[1]-c[1])*.6),e,20)).buffer(.38))
        ce=mv(C(0,0,7.5 if f is h else 6.4),*c);cel=i.buffer(-.55)-U(ve)-ce
        for k,p in enumerate(polys(cel)):
            q=p.buffer(-.75)
            if q.is_empty:continue
            o.append(dedans(q,.4));z=q.buffer(-.95);cx=q.centroid
            o+= [z-U([Rg(r,.55,*cx.coords[0]) for r in np.arange(1.4,24,1.9)])] if k%2 else [raies(z,1.15,.42,deg=20*k)]
        o+=[U(ve).intersection(i)]
    co=U([Polygon(bez((0,11),(2.6,10),(2.2,3),(1.5,0))+bez((1.5,0),(1.9,-8),(1,-17),(0,-20))+[(0,11)]).buffer(.05),C(0,11.6,2.1)]);an=ln(bez((.8,13),(3,22),(8,28),(14,30)),.55);r=C(14.4,30.2,1)
    m=symx([(U(o)-co.buffer(.6)),an,r]);c2=symx([co]);return U([m-c2.buffer(.55),c2-U([box(-3,y,3,y+.4) for y in np.arange(-17,-1,2)])])
@mod('lunefleurs','Lune fleurie','nature')
def _():
    al=random.Random(12);lu=C(0,0,47)-C(15,9,37);L=[]
    def fl(x,y,r,n,st='nervure',fo='rond',d=0):
        P=Pile();P.anneau(r*.2,C(0,0,r*.2)-tour(C(0,r*.1,r*.035),6));P.couronne(pet(r*.12,r*.62,r*.42,fo),garni(pet(r*.12,r*.62,r*.42,fo),'hachure' if r>9 else 'vide',.34),n,d);P.couronne(pet(r*.2,r,r*.56,fo),garni(pet(r*.2,r,r*.56,fo),st,.42),n,d+180/n);L.append((mv(P.v,x,y),mv(P.n,x,y)))
    def fe(x,y,z,a,st='nervure',ra=.42):p=pet(0,z,z*ra,'lotus');q=lambda g:mv(rot(g,a),x,y);L.append((q(p),q(garni(p,st,.4))))
    R=42
    for i in range(30):
        t=pi*(.18+1.36*i/29)+pi*.0;t=-(.16*pi)-t*0-(1.42*pi)*i/29-.0
        x,y=0,0
    for i in range(26):
        t=math.radians(70+218*i/25);r=41+al.uniform(-3,3)-2*(1-math.sin(pi*i/25));k=.45+.75*math.sin(pi*i/25);fe(r*math.cos(t),r*math.sin(t),12*k+3,math.degrees(t)-90+al.uniform(-75,75)+ (180 if al.random()<.5 else 0),al.choice(['nervure','plein','nervure']))
    for a,r,s,n in((180,37,13.5,10),(228,35,12,8),(140,38,10.5,8),(262,39.5,9,8),(108,41,7,6),(286,43,5.6,6),(202,29,6.4,6),(160,28.5,5.6,6),(88,43.6,4.4,6)):fl(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),s,n)
    n=empile(L);f=U([a for a,b in L]);et=U([etoile(x,y,r) for x,y,r in((22,16,5),(33,-2,3),(14,-6,2.4),(30,30,2.6),(8,24,2),(24,-20,2.2),(40,14,1.8))]+[C(x,y,.55) for x,y in((16,6),(27,6),(36,22),(17,30),(33,-14),(12,14),(23,-8))]);fil=[]
    return U([dedans(lu,.9)-f.buffer(.5),raies(lu.buffer(-1.9),1.6,.35,deg=30)-f.buffer(.6),n,et])
@mod('monstera','Feuilles tropicales','nature')
def _():
    def mon():
        c=Polygon(bez((0,-16),(20,-30),(38,4),(0,34))+bez((0,34),(-38,4),(-20,-30),(0,-16))).buffer(0);f=[]
        for s in(-1,1):
            for k,(y,a) in enumerate(((-11,-24),(-3,-6),(5,12),(13,28),(20,42))):
                f.append(mv(rot(A.translate(pet(0,34,4.6-k*.3,'goutte'),0,5.5-k*.55),s*(-90+a)),0,y));f.append(mv(rot(A.scale(C(0,0,1),1,2.1),s*(-90+a)),s*(3.4)*math.cos(math.radians(a)),y+3.4*math.sin(math.radians(a))-1.6) if k<4 else V)
        c=c-U(f);n=[ln([(0,-30),(0,31)],.9)]
        for s in(-1,1):
            for y,a in((-15,-38),(-7,-15),(1,3),(9,20),(16.5,35)):n.append(ln([(0,y),(s*26*math.cos(math.radians(a)),y+26*math.sin(math.radians(a)))],.5))
        return c,U([c-U(n[1:]).buffer(.12)-n[0].buffer(.0)])
    def pal(l=44,n=13):
        g=[]
        for k in range(n):
            t=k/n
            for s in(-1,1):g.append(mv(rot(pet(0,(1-t*.75)*15+2,2.6,'pointe'),s*(66-44*t)),0,l*t))
        q=U(g+[ln([(0,-6),(0,l)],.8)]);return q.buffer(.2),q
    def ban():
        p=pet(0,46,17,'lotus');return p,garni(p,'nervure',.5)
    c,n=mon();L=[]
    for g,a,x,y,k in((pal(),34,-6,-10,1),(pal(),-38,8,-10,1),(ban(),78,-6,-12,.82),(ban(),-80,8,-12,.82),(pal(),112,-6,-14,.8),(pal(),-114,8,-14,.8),(ban(),14,-3,-2,1.02),(ban(),-16,5,-2,1.02)):
        L.append(tuple(mv(rot(sc(z,k),a),x,y) for z in g))
    L.append((mv(rot(c.buffer(.5),8),1,-8),mv(rot(n,8),1,-8)));return empile(L)
@mod('pissenlit','Pissenlit au vent','nature')
def _():
    al=random.Random(5);o=[];X,Y=-14,14
    def gr(x,y,a,l,k=1):
        e=(x+l*math.cos(a),y+l*math.sin(a));r=[ln([(x,y),e],.32*k),mv(rot(sc(pet(-1.6,1.4,.9,'goutte'),k),math.degrees(a)+90),x,y)]
        for j in range(11):b=a+math.radians(-62+124*j/10);r.append(ln([e,(e[0]+5.2*k*math.cos(b),e[1]+5.2*k*math.sin(b))],.24));r.append(C(e[0]+5.2*k*math.cos(b),e[1]+5.2*k*math.sin(b),.3))
        return U(r)
    for i in range(30):
        a=2*pi*i/30
        if -.5<(a if a<pi else a-2*pi)<.75 and i%2:continue
        o.append(gr(X+3.4*math.cos(a),Y+3.4*math.sin(a),a,15.5))
    for i in range(16):o.append(gr(X+2*math.cos(i*pi/8+.1),Y+2*math.sin(i*pi/8+.1),i*pi/8+.1,7,.7))
    o.append(C(X,Y,3)-U([C(X+1.8*math.cos(k),Y+1.8*math.sin(k),.32) for k in np.arange(0,6.2,.78)]))
    t=bez((X,Y-2.6),(X+2,-8),(X+9,-30),(X+5,-52),40);o.append(U([LineString([a,b]).buffer(.45+.012*i) for i,(a,b) in enumerate(zip(t,t[1:]))]))
    for x,y,a,k in((14,20,.5,.9),(25,31,.2,.8),(31,15,.8,.75),(20,6,1.1,.7),(41,25,.4,.62),(37,39,.9,.6),(46,10,1.0,.5)):o.append(gr(x,y,a,8*k,k))
    for s,l,a in((-1,30,40),(1,34,-34),(-1,23,68),(1,21,-66)):
        g=[ln([(0,0),(l,0)],1.6)]
        for k in range(1,7):
            for e in(-1,1):q=k/7;g.append(mv(rot(pet(0,7.4*math.sin(pi*(q*.75+.2)),3.8,'pointe'),-90+e*62),l*q*.92,0))
        g.append(mv(rot(pet(0,l*.24,5,'lotus'),-90),l*.84,0));f=U(g).buffer(.6).buffer(-.5);o.append(mv(rot(f-ln([(0,0),(l*.93,0)],.5),90+a),X+5.2,-50))
    return U(o)
# ---- animaux ornés
def orne(s,fond,lw=1.1,marge=1.1,plus=V):
    import shapely as S;fond=S.set_precision(fond.buffer(0),.002);s=s.buffer(.35).buffer(-.35);i=s.buffer(-lw-marge);return U([dedans(s,lw),fond.intersection(i)-plus.buffer(1.1),plus])
_MB=M if 0 else {}
def _md(k,x,y,z):
    if k not in _MB:_MB[k]=M[k][2]()
    return mv(sc(_MB[k],z),x,y)
def fond(L):
    # mandalas posés les uns sur les autres
    n=v=V
    for k,x,y,z in L:
        import shapely as S;c=C(x,y,49.8*z);n=U([n,S.set_precision(_md(k,x,y,z).buffer(0),.002)-v]);v=U([v,c])
    return n,v
def ecaille(x0,x1,y0,y1,r,lw=.4,pt=1):
    o=[];y=y0;j=0
    while y<y1+r:
        for x in np.arange(x0-r,x1+r,2*r):
            X=x+(j%2)*r;d=C(X,y,r);bas=U([C(X-r,y-r*.62,r),C(X+r,y-r*.62,r)]);o.append((U([Rg(r-lw/2,lw,X,y),Rg(r*.62,lw*.8,X,y)]+([C(X,y+.25*r,r*.2)] if pt else []))-bas))
        y+=r*.62;j+=1
    return U(o)
def animal(k,L,oeil=None,mi=0,reste='ecaille',r=3.2):
    s=silh(k,100,0,-50,mi);n,v=fond(L);b=s.bounds;f=U([n,(ecaille(b[0],b[2],b[1],b[3],r) if reste=='ecaille' else raies(s,1.7,.45,deg=35) if reste=='raies' else V)-v.buffer(.6)]);e=V
    if oeil:e=U([C(*oeil,1.5)-C(oeil[0]+.5,oeil[1]+.5,.45),Rg(2.4,.5,*oeil)]);f=f-C(*oeil,3.4)
    return U([orne(s,f),e])
@mod('elephant','Éléphant orné','animaux')
def _():return animal('n_elephant',[('lotus',-14,16,.62),('soleil',34,16,.36)])
@mod('cheval','Cheval orné','animaux')
def _():return animal('n_cheval',[('automne',-4,0,.42),('lotus',-52,2,.3)],reste='raies')
@mod('tortue','Tortue ornée','animaux')
def _():return animal('n_tortue',[('soleil',0,8,.72)],r=3.6)
@mod('cygne','Cygne orné','animaux')
def _():return animal('n_cygne',[('plumes',4,-14,.62)],r=3)
@mod('baleine','Baleine ornée','animaux')
def _():return animal('n_baleine',[('coeurs',-6,-18,.52)],r=3)
@mod('cerf','Tête de cerf ornée','animaux')
def _():
    te=Polygon(lisse([(0,-46),(5.4,-45),(8,-40),(8.2,-33),(11,-24),(14.5,-14),(15,-5),(11,2),(5,4.6),(0,5),(-5,4.6),(-11,2),(-15,-5),(-14.5,-14),(-11,-24),(-8.2,-33),(-8,-40),(-5.4,-45)],10)).buffer(0)
    oe=mv(rot(pet(0,19,10,'lotus'),-72),12.5,-3);an=[]
    def br(P,w0,w1):q=lisse(P,14,False);return U([LineString([a,b]).buffer(w0+(w1-w0)*k/len(q),6) for k,(a,b) in enumerate(zip(q,q[1:]))])
    an=U([br([(6,3),(12,12),(25,19),(34,30),(35,42),(29,53)],2.1,.5),br([(10,9),(14,18),(12,27)],1.5,.4),br([(20,16.6),(25,27),(22,38)],1.5,.4),br([(33.6,28),(42,34),(45,43)],1.4,.4),br([(12.6,12),(21,10.6),(28,13.6)],1.2,.4)]);A2=symx([an])
    ra=(raies(A2.buffer(-.75),1.5,.45,deg=30));ne=Polygon(lisse([(-5.6,-37.5),(0,-36),(5.6,-37.5),(5.2,-41.5),(1.4,-44),(-1.4,-44),(-5.2,-41.5)],8)).buffer(0);ye=U([mv(rot(garni(pet(0,6.6,3.6,'lotus'),'plein',.5),s*62),s*11.6,-19) for s in(-1,1)])
    mi=U([mv(rot(garni(pet(0,l,w,'lotus'),st,.42),a),0,-9) for l,w,a,st in((13,6,0,'nervure'),(11,5,48,'plein'),(11,5,-48,'plein'),(9,4.4,90,'oeil'),(9,4.4,-90,'oeil'))]+[C(0,-9,1.3)]);ba=mv(garni(rot(pet(0,24,7.4,'goutte'),180),'nervure',.42),0,-11.4)
    pt=U([C(s*(5.6-k*.2),-24.6-k*2,.62-.04*k) for s in(-1,1) for k in range(5)]);jo=raies(te.buffer(-1.8),1.35,.42,deg=-50).intersection(U([Polygon([(s*8.4,-20),(s*15,-8),(s*15,-22),(s*8,-38),(s*5.4,-34)]) for s in(-1,1)]))-ye.convex_hull if 0 else V
    t=U([dedans(te,1),mi,ba-mi.buffer(.3),pt,ne,ye]);o=symx([U([dedans(oe,1),garni(mv(oe,0,0).buffer(-2.1),'vide',.4),raies(oe.buffer(-3.1),1.1,.4,deg=60)])]);a=U([dedans(A2,.65),ra])
    fl=mv(sc(garni(tour(pet(2,11,6,'rond'),1),'nervure',.5),1),0,0);L=[(A2,a),(symx([oe]),o),(te,t)]
    for x,y,k,n in((-13,5,.62,8),(13,5,.62,8),(0,9,.86,8)):
        q=pet(1.6,10,6.4,'rond');P=Pile();P.anneau(2,U([C(0,0,2)-tour(C(0,1.1,.35),6)]));P.couronne(sc(q,.62),garni(sc(q,.62),'hachure',.4),n);P.couronne(q,garni(q,'nervure',.5),n,22.5);L.append((mv(sc(P.v,k),x,y),mv(sc(P.n,k),x,y)))
    fe=[]
    for x,y,a in((-22,3,70),(-20,-1,100),(22,3,-70),(20,-1,-100),(-7,14,28),(7,14,-28)):p=pet(0,11,4.6,'lotus');fe.append((mv(rot(p,a),x*.72,y),mv(rot(garni(p,'plein' if y>10 else 'nervure',.42),a),x*.72,y)))
    return empile(L[:3]+fe+L[3:])
def _():return animal('n_cerf',[('automne',4,-8,.4)],reste='raies')
@mod('coq','Coq orné','animaux')
def _():return animal('n_coq',[('soleil',0,-4,.42)],r=2.8)
@mod('chat','Chat dormeur orné','animaux')
def _():
    c=Polygon(lisse([(-44,-22),(-46,-6),(-36,12),(-14,22),(8,20),(20,14),(22,20),(27,12),(36,12),(41,19),(43,8),(48,-4),(44,-16),(34,-23),(10,-26),(-20,-27)],12)).buffer(0);qu=LineString(lisse([(-40,-12),(-30,-24),(-6,-26),(16,-23),(24,-19)],14,False)).buffer(4.6);qu=U([qu,C(24,-18.6,4.4)])
    te=Polygon(lisse([(18,2),(21,21),(28,13.4),(35,13.4),(42,21),(45,2),(41,-10),(31.5,-14),(22,-10)],12)).buffer(0);n,v=fond([('soleil',-14,-3,.5)]);co=orne(c,U([n,ecaille(-50,50,-30,30,3)-v.buffer(.5)]))
    qn=U([dedans(qu,.9),U([ln([(x,-40),(x+5,-10)],1.2) for x in np.arange(-42,28,4.4)]).intersection(qu.buffer(-2))]);ye=U([ln(bez((31.5+s*9.6,1),(31.5+s*8,-1.8),(31.5+s*4.6,-1.8),(31.5+s*3.2,1)),.8) for s in(-1,1)]);nz=U([Polygon([(30,-3.6),(33,-3.6),(31.5,-5.6)]).buffer(.3)]+[ln(bez((31.5,-5.6),(31.5,-8.4),(31.5+s*3.4,-8.4),(31.5+s*4,-6.6)),.55) for s in(-1,1)]+[ln([(31.5+s*7.6,-4.4-k*1.7),(31.5+s*17,-3-k*2.8)],.38) for s in(-1,1) for k in range(3)]);or_=U([Polygon([(31.5+s*9.4,17),(31.5+s*5.6,12.4),(31.5+s*11.2,10.6)]).buffer(.2) for s in(-1,1)]);fr=mv(sc(tour(garni(pet(0,8,4,'lotus'),'plein',.5),5,36),.42),31.5,8)
    tn=U([dedans(te,1),ye,nz.intersection(U([te.buffer(-1),box(12,-14,52,-3)])),or_,fr]);return empile([(c,co),(qu,qn),(te,tn)])
# ---- voyage et temps
def lettre(t,x,y,h,e=None,a=0):
    # lettres en traits, pour N S E O et les chiffres romains
    e=e or h*.17;w=h*.62;T={'N':[[(0,0),(0,1),(1,0),(1,1)]],'S':[lisse([(.95,.8),(.5,1),(.05,.77),(.5,.5),(.95,.24),(.5,0),(.03,.2)],8,False)],'E':[[(1,1),(0,1),(0,0),(1,0)],[(0,.52),(.8,.52)]],'O':[[(.5+.5*math.cos(u),.5+.5*math.sin(u)) for u in np.linspace(0,2*pi,40)]],'I':[[(.5,0),(.5,1)]],'V':[[(0,1),(.5,0),(1,1)]],'X':[[(0,0),(1,1)],[(0,1),(1,0)]]};L=[];X=0
    for c in t:
        lw=w*(.34 if c=='I' else 1)
        for p in T[c]:L.append(ln([(X+(q[0]-(.5 if c=='I' else 0))*lw+(lw/2 if c=='I' else 0),q[1]*h) for q in p],e,2 if c in'IVXNE' else 1))
        if c in'IVX':
            z=[(X+lw/2,0),(X+lw/2,h)] if c=='I' else [(X,h),(X+lw,h)] if c=='V' else [(X,0),(X+lw,0),(X,h),(X+lw,h)];L+=[ln([(q[0]-h*.13,q[1]),(q[0]+h*.13,q[1])],e*.45,2) for q in z]
        X+=lw+h*.3
    X-=h*.3;return mv(rot(mv(U(L),-X/2,-h/2),a),x,y)
@mod('rosevents','Rose des vents','voyage')
def _():
    P=Pile();o=[]
    def br(r,l,n,d,h=0):
        g=Polygon([(0,0),(-l,l/math.tan(pi/8) if 0 else l*1.0),(0,r)]);dr=Polygon([(0,0),(l,l),(0,r)]);f=U([g,dr]);nn=U([dr,dedans(f,.45)] if not h else [raies(dr,1.0,.45,deg=45),dedans(f,.45)]);P.met(tour(f,n,d),tour(nn,n,d))
    P.anneau(3,U([Rg(2.6,.6),C(0,0,1.2)]));br(37,5.4,4,0);br(27,4.4,4,45,1);P.met(C(0,0,14.6),Rg(14.2,.5));P.met(C(0,0,16.6),Rg(16.2,.7));br(22.5,3.2,8,22.5);P.met(C(0,0,30),Rg(29.6,.5))
    g=U([ln([(0,r0),(0,r1)],w) for r0,r1,w in((38.6,40,.3),)]);gr=[rot(ln([(0,39.2),(0,41.4 if k%10 else 42.6)],.3 if k%10 else .55),-k*2) for k in range(180)]
    le=U([lettre(c,45.8*math.sin(a),45.8*math.cos(a),4.6,.95) for c,a in(('N',0),('E',pi/2),('S',pi),('O',3*pi/2))]);pe=tour(etoile(0,45.8,1.8),4,45)
    return U([P.n,Rg(38.6,.9),Rg(43,.5),*gr,le,pe,(Rg(49.4,.9))])
@mod('topo','Courbes de niveau','voyage')
def _():
    from contourpy import contour_generator as cg
    r=np.random.RandomState(8);N=260;X,Y=np.meshgrid(np.linspace(-50,50,N),np.linspace(-50,50,N));Z=np.zeros((N,N))
    for _ in range(26):
        x,y=r.uniform(-52,52,2);s=r.uniform(7,20);t=r.uniform(0,3);u=(X-x)*np.cos(t)+(Y-y)*np.sin(t);v=-(X-x)*np.sin(t)+(Y-y)*np.cos(t);Z+=r.uniform(.4,1.3)*np.exp(-(u*u/s**2+v*v/(s*.62)**2))
    g=cg(X,Y,Z);o=[];ni=np.linspace(Z.min(),Z.max(),30)[1:-1]
    for i,z in enumerate(ni):o+=[LineString(l).simplify(.03).buffer(.3 if i%5==0 else .15,4) for l in g.lines(z) if len(l)>12]
    k=np.unravel_index(Z.argmax(),Z.shape);t=Polygon([(-1.5,-1),(1.5,-1),(0,1.8)]);t=mv(t,X[k],Y[k]);n=U(o)-t.buffer(.8);return rond(U([n,t]))
@mod('ciel','Carte du ciel boréal','voyage')
def _():
    # ascension droite (h), déclinaison (degrés), magnitude : étoiles des figures les plus connues
    E={'Pol':(2.53,89.3,2),'uD':(17.54,86.6,4.3),'uE':(16.77,82,4.2),'uZ':(15.73,77.8,4.3),'uB':(14.85,74.2,2.1),'uG':(15.35,71.8,3),'uH':(16.29,75.8,4.9),'Dub':(11.06,61.8,1.8),'Mer':(11.03,56.4,2.4),'Phe':(11.9,53.7,2.4),'Meg':(12.26,57,3.3),'Ali':(12.9,56,1.8),'Miz':(13.4,54.9,2.2),'Alk':(13.79,49.3,1.9),'cB':(.15,59.1,2.3),'cA':(.68,56.5,2.2),'cG':(.95,60.7,2.4),'cD':(1.43,60.2,2.7),'cE':(1.91,63.7,3.4),'dG':(17.94,51.5,2.2),'dB':(17.51,52.3,2.8),'dN':(17.54,55.2,4.9),'dX':(17.89,56.9,3.7),'dD':(19.21,67.7,3.1),'dE':(19.8,70.3,3.8),'dC':(18.35,72.7,3.6),'dZ':(17.15,65.7,3.2),'dH':(16.4,61.5,2.7),'dT':(16.03,58.6,4),'dI':(15.42,59,3.3),'dA':(14.07,64.4,3.7),'dK':(12.56,69.8,3.9),'dL':(11.52,69.3,3.8),'eA':(21.31,62.6,2.5),'eB':(21.48,70.6,3.2),'eG':(23.66,77.6,3.2),'eI':(22.83,66.2,3.5),'eZ':(22.18,58.2,3.4),'Den':(20.69,45.3,1.25),'yG':(20.37,40.3,2.2),'yB':(19.51,28,3.1),'yD':(19.75,45.1,2.9),'yE':(20.77,34,2.5),'Veg':(18.62,38.8,0),'lZ':(18.75,37.6,4.3),'lD':(18.91,36.9,4.2),'lG':(18.98,32.7,3.2),'lB':(18.83,33.4,3.5),'Cap':(5.28,46,.1),'aB':(5.99,44.9,1.9),'aT':(5.99,37.2,2.6),'aI':(4.95,33.2,2.7),'aE':(5.03,43.8,3),'elN':(5.44,28.6,1.65),'pA':(3.41,49.9,1.8),'pG':(3.08,53.5,2.9),'pD':(3.72,47.8,3),'pE':(3.96,40,2.9),'pZ':(3.9,31.9,2.9),'pB':(3.14,41,2.1),'nA':(2.07,42.3,2.1),'nB':(1.16,35.6,2.1),'nD':(.66,30.9,3.3),'bB':(15.03,40.4,3.5),'bG':(14.53,38.3,3),'bD':(15.26,33.3,3.5),'bE':(14.75,27.1,2.4),'bR':(14.53,30.4,3.6),'hE':(17,30.9,3.9),'hZ':(16.69,31.6,2.8),'hH':(16.71,38.9,3.5),'hP':(17.25,36.8,3.2),'xA':(15.58,26.7,2.2),'xB':(15.46,29.1,3.7),'Cas':(7.58,31.9,1.6),'Pox':(7.76,28,1.1)}
    F='Pol uD uE uZ uB uG uH uZ,Dub Mer Phe Meg Dub,Meg Ali Miz Alk,cB cA cG cD cE,dG dB dN dX dG,dX dD dE dC dZ dH dT dI dA dK dL,eA eB eG eI eZ eA,eB eI,Den yG yB,yD yG yE,Veg lZ lD lG lB lZ,Cap aB aT elN aI aE Cap,pG pA pD pE pZ,pA pB,nA nB nD,bB bG bR,bB bD bE,hE hZ hH hP hE,xA xB,Cas Pox'.split(',')
    R=43.2;p=lambda q:((90-q[1])/65*R*math.sin(-q[0]*pi/12),(90-q[1])/65*R*math.cos(q[0]*pi/12));al=random.Random(30);st=[(C if e[2]>2.05 else(lambda x,y,r:etoile(x,y,r*2.1,4,.3)))(*p(e),max(.42,1.28-.2*e[2])) for e in E.values()]
    li=U([ln([p(E[a]),p(E[b])],.3) for f in F for a,b in zip(f.split(),f.split()[1:])])-U([s.buffer(.55) for s in st]);gr=U([U([ln([((90-d)/65*R*math.sin(t),(90-d)/65*R*math.cos(t)) for t in(u,u+pi/90)],.18) for u in np.arange(0,2*pi,pi/45)]) for d in(70,50,30)]+[rot(U([ln([(0,y),(0,y+.9)],.18) for y in np.arange(3,R,2)]),k*30) for k in range(12)]);S=U(st);po=[]
    while len(po)<240:
        r=R*math.sqrt(al.random());t=al.uniform(0,2*pi);q=C(r*math.sin(t),r*math.cos(t),al.uniform(.12,.26))
        if not S.buffer(1).intersects(q):po.append(q)
    return U([S,li,gr-S.buffer(.7)-li.buffer(.4),*po,Rg(R+.6,.6),Rg(48.8,1.6)]+[rot(ln([(0,R+1),(0,R+(3.2 if k%6 else 4.4))],.3 if k%6 else .6),k*2.5) for k in range(144)])
@mod('cadran','Cadran d\'horloge','voyage')
def _():
    r='XII I II III IV V VI VII VIII IX X XI'.split();o=[]
    for i,t in enumerate(r):a=i*pi/6;o.append(lettre(t,37.5*math.sin(a),37.5*math.cos(a),8.4,1.35,-math.degrees(a)))
    m=[rot(box(-.22,44.4,.22,47),-6*k) if k%5 else rot(Polygon([(-.9,47),(.9,47),(0,43.7)]),-6*k) for k in range(60)];return U([*o,*m,Rg(47.3,.6),Rg(49.2,1.4),Rg(44,.35),Rg(31,.5),sc(M['soleil'][2](),.58),Rg(29.6,.35)])
# ---- cadres et étiquettes : le milieu reste libre pour un texte
def coin4(q,w,h):
    a=mv(q,-w,-h);b=A.scale(a,-1,1,origin=(0,0));return U([a,b,A.scale(a,1,-1,origin=(0,0)),A.scale(b,1,-1,origin=(0,0))])
def volute(x,y,r,a0,s=1,t=2.4,e=.9):
    P=[(x+r*(1-k/70)**1.25*math.cos(a0+s*k/70*t*2*pi)-0,y+r*(1-k/70)**1.25*math.sin(a0+s*k/70*t*2*pi)) for k in range(64)];return U([LineString([a,b]).buffer(e/2*(1.15-k/90)) for k,(a,b) in enumerate(zip(P,P[1:]))]+[C(*P[-1],e*.95)])
@mod('c_deco','Cadre Art déco','cadres')
def _():
    W,H=70,48;o=[]
    for d,e in((0,1.5),(2.8,.5)):
        k=10+d*.4;p=Polygon([(-W+d,-H+k),(-W+k*.5+d*.6,-H+k),(-W+k*.5+d*.6,-H+k*.5+d*.6),(-W+k,-H+k*.5+d*.6),(-W+k,-H+d),(W-k,-H+d),(W-k,-H+k*.5+d*.6),(W-k*.5-d*.6,-H+k*.5+d*.6),(W-k*.5-d*.6,-H+k),(W-d,-H+k),(W-d,H-k),(W-k*.5-d*.6,H-k),(W-k*.5-d*.6,H-k*.5-d*.6),(W-k,H-k*.5-d*.6),(W-k,H-d),(-W+k,H-d),(-W+k,H-k*.5-d*.6),(-W+k*.5+d*.6,H-k*.5-d*.6),(-W+k*.5+d*.6,H-k),(-W+d,H-k)]).buffer(0);o.append(dedans(p,e))
    ev=[]
    for i in range(9):
        a=math.radians(6+i*21-12);t=Polygon([(2.4*math.cos(a-.12),2.4*math.sin(a-.12)),((15-abs(i-4)*1.1)*math.cos(a-.055),(15-abs(i-4)*1.1)*math.sin(a-.055)),((16.6-abs(i-4)*1.1)*math.cos(a),(16.6-abs(i-4)*1.1)*math.sin(a)),((15-abs(i-4)*1.1)*math.cos(a+.055),(15-abs(i-4)*1.1)*math.sin(a+.055)),(2.4*math.cos(a+.12),2.4*math.sin(a+.12))]);ev.append(t if i%2==0 else dedans(t,.38))
    ev=U(ev+[C(0,0,1.9)]);h=mv(ev,0,-H+5.6);bl=U([box(-19,-H+4.6,19,-H+5.2),A.scale(box(-19,-H+4.6,19,-H+5.2),1,-1,origin=(0,0))]);o+=[h,A.scale(h,1,-1,origin=(0,0)),bl]
    for s in(-1,1):
        o+=[Polygon([(s*(W-9),0),(s*(W-6),3),(s*(W-3.6),0),(s*(W-6),-3)]),ln([(s*(W-6),5),(s*(W-6),24)],.6),ln([(s*(W-6),-5),(s*(W-6),-24)],.6),C(s*(W-6),26,1),C(s*(W-6),-26,1)]
    return U(o)
@mod('c_feuilles','Cadre de feuillage','cadres')
def _():
    W,H=70,46;L=[]
    for i in range(11):
        t=i/10;x=bez((0,34),(-2,14),(4,2),(34,0),11)[i];q=1.05-.5*abs(2*t-1)
        for s in(-1,1):
            a=[(-2-22*t*3.6)][0];p=pet(0,12*q,5*q,'lotus');k=-90*t+s*46-0;g=lambda z:mv(rot(z,(0 if t<.5 else -90)*0-(t*90)+s*44+ (0)),*x);L.append((g(p),g(garni(p,'nervure' if (i+s)%3 else 'plein',.42))))
    fl=Pile();fl.anneau(1.7,C(0,0,1.7));fl.couronne(pet(1.2,5,3.4,'rond'),garni(pet(1.2,5,3.4,'rond'),'hachure',.35),8);fl.couronne(pet(1.6,8,4.4,'rond'),garni(pet(1.6,8,4.4,'rond'),'nervure',.4),8,22.5);L.append((mv(fl.v,7,6),mv(fl.n,7,6)));q=empile(L);f=U([a for a,b in L]);Q=coin4(q,W,H);F=coin4(f,W,H).buffer(.6);b=U([dedans(box(-W+3,-H+3,W-3,H-3),.8),dedans(box(-W+5.4,-H+5.4,W-5.4,H-5.4),.35)]);return U([b-F,Q])
@mod('c_volutes','Cadre à volutes','cadres')
def _():
    W,H=70,46;q=U([volute(15,9,8.6,-pi/2,1,1.7,1.3),volute(9,15,8.6,pi,-1,1.7,1.3),ln([(15,.4),(46,.4)],1.2),ln([(.4,15),(.4,30)],1.2),volute(30,5.6,5,-pi/2,1,1.5,1),mv(rot(garni(pet(0,13,6.4,'lotus'),'double',.6),-45),3,3),volute(6.2,30,5,pi,-1,1.4,1) if 0 else V,ln(bez((35,5),(42,8),(48,6),(56,2)),.8),mv(rot(pet(0,6,2.6,'lotus'),-62),41,5.8),mv(rot(pet(0,5,2.2,'lotus'),-118),46,5.4)]);m=U([mv(garni(tour(pet(1.5,7,3.6,'lotus'),1),'plein',.45),0,0)]);r=U([tour(garni(pet(1.5,6.4,3.4,'lotus'),'plein',.45),8),C(0,0,1.2)]);o=[coin4(q,W,H),mv(r,0,-H+3),mv(r,0,H-3)]
    for s in(-1,1):o+=[ln([(s*(W-.4),-16.4),(s*(W-.4),16.4)],1.2),mv(etoile(0,0,3.4,4,.35),s*(W-5),0),C(s*(W-5),6,.7),C(s*(W-5),-6,.7)]
    return U(o+[ln([(-24,s*(H-.4)),(-7.4,s*(H-.4))],1.2) for s in(-1,1)]+[ln([(24,s*(H-.4)),(7.4,s*(H-.4))],1.2) for s in(-1,1)])
@mod('c_ovale','Médaillon ovale','cadres')
def _():
    el=lambda a,b:A.scale(C(0,0,1),a,b);o=[dedans(el(66,46),1.3),dedans(el(63.6,43.6),.4),dedans(el(52.5,32.5),.5),dedans(el(50.6,30.6),1)];n=64;ps=[]
    l=el(58,38).exterior;T=[l.interpolate(i/n,normalized=True) for i in range(n+1)]
    for i in range(n):
        a,b=T[i],T[i+1];t=math.degrees(math.atan2(b.y-a.y,b.x-a.x));p=pet(0,8.2,3,'lotus')
        for s in(-1,1):ps.append(mv(rot(garni(p,'nervure' if s==1 else 'plein',.32),t-90+s*24),a.x,a.y))
    z=el(62.6,42.6)-el(53.6,33.6);return U([U(ps).intersection(z)]+o)
@mod('c_vintage','Étiquette ancienne','cadres')
def _():
    W,H=74,44
    def f(d):
        r=13-d*.2;b=box(-W+d,-H+d,W-d,H-d);return b-U([C(s*W,t*H,r+d*1.0) for s in(-1,1) for t in(-1,1)])
    o=[dedans(f(0),1.5),dedans(f(2.6),.45),dedans(f(4.2),.45)];pe=f(3.4).exterior;L=pe.length;q=[]
    s=U([tour(garni(pet(1.4,6.4,3.6,'lotus'),'plein',.42),6),C(0,0,1)]);o+=[mv(s,a*(W-2.8),b*(H-2.8)) for a in(-1,1) for b in(-1,1)]
    for t in(-1,1):
        y=t*(H-11);o+=[mv(etoile(0,0,3,4,.35),0,y)]
        for s2 in(-1,1):o+=[ln([(s2*5,y),(s2*30,y)],.55),volute(s2*30,y+1.9*1,1.9,-pi/2,s2,1.2,.55),mv(rot(garni(pet(0,8,2.8,'lotus'),'nervure',.32),-s2*78),s2*6,y+.6),mv(rot(garni(pet(0,8,2.8,'lotus'),'nervure',.32),-s2*102),s2*6,y-.6),C(s2*36,y,.7),C(s2*39,y,.5)]
    return U(o)
@mod('c_rond','Napperon rond','cadres')
def _():
    m=mandala([('vide',25.6)],[('trait',27,.7),('perles',28.4,56,.75),('festons',31,28,3.6),('pet',32,43,6.6,28,'rond','cible'),('pet',36,49.6,6.4,28,'lotus','plein',1)],.45);return m
# ---- motifs répétés, bord à bord
def pave(k,l,g,W=62,H=50):
    M[k]=(l,'motifs',lambda:U([g().intersection(box(-W+1.6,-H+1.6,W-1.6,H-1.6)),dedans(box(-W,-H,W,H),.9)]))
def _sei():
    r=8.4;o=[];j=0
    for y in np.arange(54,-66,-r*.5):
        for x in np.arange(-70,71,2*r):o.append((x+(j%2)*r,y))
        j+=1
    n=v=V
    for x,y in reversed(o):n=U([n,U([Rg(q*r,.75,x,y) for q in(.95,.7,.45)]+[C(x,y,r*.18)])-v]);v=U([v,C(x,y,r)])
    return n
pave('p_vagues','Vagues japonaises',_sei)
def _asa():
    s=9.6;h=s*math.sqrt(3)/2;L=set();rd=lambda p:(round(p[0],3),round(p[1],3))
    for j in range(-8,9):
        for i in range(-10,11):
            for u in(0,1):
                a=(s*(i+j/2),h*j);b=(a[0]+s,a[1]);c=(a[0]+s/2,a[1]+h) if u==0 else(a[0]+s/2,a[1]-h);g=((a[0]+b[0]+c[0])/3,(a[1]+b[1]+c[1])/3)
                for p,q in((a,b),(b,c),(a,c),(a,g),(b,g),(c,g)):L.add(tuple(sorted((rd(p),rd(q)))))
    return U([ln(l,.62) for l in L if max(abs(l[0][0]),abs(l[0][1]))<75])
pave('p_chanvre','Étoiles de chanvre',_asa)
def _mar():
    s=17.6;o=[]
    q=Polygon(bez((0,-s/2),(1.4,-s*.36),(s*.13,-s*.32),(s*.2,-s*.3))+bez((s*.2,-s*.3),(s*.34,-s*.26),(s*.26,-s*.13),(s*.36,-s*.07))+[(s/2,0)]+bez((s*.36,s*.07),(s*.26,s*.13),(s*.34,s*.26),(s*.2,s*.3))+bez((s*.2,s*.3),(s*.13,s*.32),(1.4,s*.36),(0,s/2)))
    q=U([q,A.scale(q,-1,1,origin=(0,0))]).buffer(.05);m=U([dedans(q.buffer(-.5),.55),q.buffer(-1.9)-tour(pet(.8,4.6,2.4,'lotus'),8)-C(0,0,.5)])
    for i in range(-6,7):
        for j in range(-8,9):o.append(mv(m,s*(i+(j%2)/2),s*j/2*1.0))
    return U(o)
pave('p_marocain','Carreaux marocains',_mar)
def _can():
    s=10;o=[]
    f=lambda a,b,w:[U([ln([p,q],w) for p,q in L]) for L in(a,b)]
    H=[[(-80,y+d),(80,y+d)] for y in np.arange(-70,71,s) for d in(-1.1,1.1)];Ve=[[(x+d,-80),(x+d,80)] for x in np.arange(-70,71,s) for d in(-1.1,1.1)];D1=[[(c-80,-80),(c+80,80)] for c in np.arange(-150,151,s)];D2=[[(c-80,80),(c+80,-80)] for c in np.arange(-150,151,s)]
    n=v=V
    for L,w in((D1,1.5),(D2,1.5),(H,1.2),(Ve,1.2)):
        b=U([ln(p,w,2) for p in L]);n=U([n,dedans(b,.34)-v]);v=U([v,b.buffer(.3)])
    return U([n,(box(-80,-80,80,80)-v).buffer(-.25)])
pave('p_cannage','Cannage de chaise',_can)
def _her():
    w,l=4.4,17.6;g=[]
    for i in range(-50,51):
        for j in range(-7,8):
            for k,b in enumerate((box(0,0,l,w),box(0,w,w,w+l))):
                z=rot(mv(b,i*w+j*l,i*w-j*l),45);c=z.centroid
                if abs(c.x)<80 and abs(c.y)<68:
                    q=z.buffer(-.3,join_style=2);u=45 if k==0 else 135;g.append(U([dedans(q,.35),raies(q.buffer(-.85,join_style=2),1.05,.32+.24*((i*7+j*3+k)%3),-110,110,u)]))
    return U(g)
pave('p_parquet','Parquet à chevrons',_her)
def _feu():
    al=random.Random(3);L=[];P=[]
    for _ in range(4000):
        x,y=al.uniform(-66,66),al.uniform(-54,54);z=al.uniform(9,17)
        if all(math.hypot(x-a,y-b)>(z+c)*.36 for a,b,c in P):P.append((x,y,z))
    for x,y,z in P:
        a=al.uniform(0,360);p=mv(pet(0,z,z*al.choice([.36,.46]),'lotus'),0,-z/2);q=lambda g:mv(rot(g,a),x,y);L.append((q(p).buffer(.3),q(garni(p,al.choice(['nervure','nervure','plein','double']),.42))))
    f=U([a for a,b in L]);d=[]
    for _ in range(900):
        c=C(al.uniform(-62,62),al.uniform(-50,50),al.uniform(.35,.75))
        if not f.buffer(.8).intersects(c) and all(c.distance(e)>1 for e in d):d.append(c)
    return U([empile(L)]+d)
pave('p_feuilles','Tapis de feuilles',_feu)
