# troisième série : médaillons, lettres, zodiaque, animaux, mandalas, paysages, motifs, cadres, fleurs
import shapely as _S
from shapely.ops import polylabel as _pl
_net=lambda q:_S.set_precision(q.buffer(0),.002)
ART=_j.load(open('/tmp/md/art.json'))
from fontTools.ttLib import TTFont as _TT
from fontTools.pens.recordingPen import DecomposingRecordingPen as _RP
_F={};_SI={}
def police(n):
    if n not in _F:_F[n]=_TT('/tmp/npmx/node_modules/@fontsource/noto-emoji/files/noto-emoji-emoji-600-normal.woff2' if n=='noto' else f'/tmp/md/{n}.ttf')
    return _F[n]
def glyphe(ch,n='noto'):
    f=police(n);g=f.getGlyphSet();p=_RP(g);g[f.getBestCmap()[ord(ch)]].draw(p);R=[];r=[]
    for o,a in p.value:
        if o=='moveTo':r=[a[0]]
        elif o=='lineTo':r.append(a[0])
        elif o=='qCurveTo':
            a=list(a)
            for i in range(len(a)-1):
                q=a[i];e=a[-1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);z=r[-1]
                for k in range(1,13):t=k/12;r.append(((1-t)**2*z[0]+2*t*(1-t)*q[0]+t*t*e[0],(1-t)**2*z[1]+2*t*(1-t)*q[1]+t*t*e[1]))
        elif o=='curveTo':
            z=r[-1]
            for k in range(1,17):t=k/16;r.append(tuple((1-t)**3*z[j]+3*(1-t)**2*t*a[0][j]+3*(1-t)*t*t*a[1][j]+t**3*a[2][j] for j in(0,1)))
        elif o in('closePath','endPath'):R.append(r)
    m=V
    ai=lambda r:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))/2;s=1 if ai(max(R,key=lambda r:abs(ai(r))))>0 else -1
    for r in sorted(R,key=lambda r:-abs(ai(r))):q=Polygon(r).buffer(0);m=m.union(q) if ai(r)*s>0 else m.difference(q)
    return m
def cale(m,h=None,w=None,x=0,y=0):
    b=m.bounds;k=min([v for v in((h or 1e9)/(b[3]-b[1]),(w or 1e9)/(b[2]-b[0]))]);return A.translate(A.scale(A.translate(m,-(b[0]+b[2])/2,-(b[1]+b[3])/2),k,k,origin=(0,0)),x,y)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from motifs_liste import L as _ML
_EM={q[0]:q[1][0] for q in _ML}
def dessin(k):
    # (masque, noir) d'un dessin du site, tel quel
    if k in _EM:n=glyphe(_EM[k]);s=U([Polygon(p.exterior) for p in polys(n)]);return s.buffer(8).buffer(-8),n
    a=ART[k];n=V
    for r in sorted((Polygon(r).buffer(0) for r in a['e'] if len(r)>2),key=lambda p:-p.area):n=n.symmetric_difference(r)
    s=U([Polygon(r).buffer(0) for r in a['s']]) if a['s'] else U([Polygon(p.exterior) for p in polys(n)]).buffer(2).buffer(-1.5);return U([s,n]),n
def pose(k,r,y=0,h=None):
    s,n=dessin(k);b=U([s,n]).minimum_rotated_rectangle.bounds;b=U([s,n]).bounds;c=((b[0]+b[2])/2,(b[1]+b[3])/2);d=max(math.hypot(p[0]-c[0],p[1]-c[1]) for q in polys(s) for p in q.exterior.coords);k=r/d
    f=lambda m:A.translate(A.scale(A.translate(m,-c[0],-c[1]),k,k,origin=(0,0)),0,y);return f(s),f(n)
# ---- anneaux de médaillon : intérieur libre de rayon 31
def an_laurier():
    L=[]
    for s in(-1,1):
        for i in range(15):
            t=s*(pi*.955-i/14*pi*.89);z=9.6
            for c in(1,-1):
                p=pet(0,z,z*.42,'lotus');q=lambda g:mv(rot(g,-math.degrees(t)+s*90+c*30),40.6*math.sin(t),40.6*math.cos(t));L.append((q(p),q(garni(p,'nervure' if c==1 else 'plein',.4))))
    n=empile(L);no=U([mv(rot(garni(pet(0,7,5,'rond'),'vide',.6),s*70),0,-41) for s in(-1,1)]+[C(0,-41,1.5)]);return U([n-no.convex_hull.buffer(.4),no,Rg(33.4,.7)])
def an_corde():
    o=[];n=54
    for i in range(n):
        t=2*pi*i/n;g=Polygon(lisse([(-3.4,-1.3),(-1.2,-1.5),(1.6,-.3),(3.4,1.3),(1.2,1.5),(-1.6,.3)],6));o.append(mv(rot(g,-math.degrees(t)+58),41*math.sin(t),41*math.cos(t)))
    return U(o+[Rg(46.2,.9),Rg(35.8,.9),Rg(48.8,1.4)])
def an_soleil():return U([tour(garni(pet(35.4,49.6,6.4,'flamme'),'plein',.5),16),tour(garni(pet(35.4,45,3.2,'pointe'),'vide',.45),16,11.25),Rg(34.6,1.4),Rg(32.6,.4)])
def an_engrenage():
    d=[Polygon([(-3.1,43),(-2.2,49.4),(2.2,49.4),(3.1,43)])];r=U([tour(d[0],18),C(0,0,44.4)]);return U([dedans(r,1.1),(C(0,0,42)-C(0,0,34.6))-tour(C(0,38.3,2.5),12),tour(C(0,38.3,1.5)-C(0,38.3,.6),12)])
def an_perles():return U([Rg(34,.9),tour(C(0,37.8,1.7)-C(.5,38.3,.5),40),Rg(41.6,.9),tour(garni(pet(42.4,49.6,5,'rond'),'oeil',.45),36)])
def an_dentelle():return mandala([('vide',32.6)],[('trait',33.8,.7),('festons',35.6,30,2.9),('pet',37,46,5.2,30,'goutte','oeil',1),('points',47.6,30,.9,0)],.45)
def an_deco():
    o=[Rg(48.8,1.6),Rg(46.4,.5),Rg(33.8,1.1)]
    for i in range(24):a=15*i;t=Polygon([(-1.1,35.6),(1.1,35.6),(2.6,45.2),(-2.6,45.2)]);o.append(rot(t if i%2 else U([dedans(t,.45),ln([(0,37),(0,44)],.5)]),-a))
    return U(o)
def an_etoiles():return U([Rg(48.8,1.6),Rg(46.5,.5),Rg(34.4,.9),tour(etoile(0,40.4,4.6,5,.42),12),tour(C(0,40.4,.9),12,15),tour(C(0,44.2,.5),12,15),tour(C(0,36.6,.5),12,15)])
def an_vagues():
    f=[]
    for i in range(20):
        g=Polygon(bez((-8,0),(-3,.5),(-2.2,8.4),(3.4,8.2))+bez((3.4,8.2),(6.6,7.9),(6.6,3.2),(3.4,3.4))+bez((3.4,3.4),(5.2,4.6),(3.6,6.4),(2,5.4))+bez((2,5.4),(.4,4.2),(2,.4),(8,0)));f.append(rot(mv(sc(g,.96),0,36.6),-18*i))
    return U(f+[C(0,0,37.4)-C(0,0,34.4),Rg(48.8,1.5),Rg(33,.5)])
def an_feuilles():
    L=[]
    for i in range(36):
        a=10*i;p=pet(0,14,6.4,'lotus');q=lambda g:rot(mv(rot(g,-62),0,38.4+(1.6 if i%2 else -1.6)),-a);L.append((q(p),q(garni(p,['nervure','plein','double'][i%3],.42))))
    n=U([b-L[i-1][0].buffer(.1) for i,(a,b) in enumerate(L)]);return U([n,Rg(32.6,.6)-U([a for a,b in L])])
def an_flocons():
    b=[ln([(0,0),(0,4.2)],.7)]
    for y,l in((1.7,1.4),(2.9,1.3)):b+=[ln([(0,y),(s*l*.87,y+l*.5)],.5) for s in(-1,1)]
    f=tour(U(b),6);return U([Rg(48.8,1.5),Rg(46.6,.45),Rg(33.6,1)]+[mv(f,40*math.sin(i*pi/6),40*math.cos(i*pi/6)) for i in range(12)]+[tour(C(0,42.4,.7),12,15),tour(C(0,37.4,.55),12,15)])
def an_houx():
    L=[]
    h=Polygon([(0,0)]+[(1.9 if k%2 else 3.6,1.1+k*1.35) for k in range(8)]+[(0,12.6)]+[(-(1.9 if k%2 else 3.6),1.1+k*1.35) for k in range(7,-1,-1)]).buffer(-.25).buffer(.25)
    for i in range(32):
        q=lambda g:rot(mv(rot(g,-62),0,40+(2.2 if i%2 else -2.4)),-360*i/32);L.append((q(h),q(U([h-ln([(0,.6),(0,11)],.55)]) if i%2 else garni(h,'nervure',.42))))
    n=U([b-L[i-1][0].buffer(.12) for i,(a,b) in enumerate(L)]);ba=[]
    for k in range(4):
        for d,r in((-3.4,38.6),(3.2,39.4),(0,43)):t=math.radians(90*k+45+d);ba.append((r*math.sin(t),r*math.cos(t)))
    m=U([C(x,y,2.5) for x,y in ba]);return U([n-m,U([C(x,y,2)-C(x+.6,y+.6,.5) for x,y in ba])])
def an_coeurs():
    c=pet(0,8,8,'coeur');return U([Rg(33.4,.8),tour(mv(garni(c,'plein',.5),0,36),18),tour(mv(sc(c,.5),0,42.4),18,10),Rg(48.8,1.3)])
def an_notes():
    o=[Rg(r,.45) for r in(35,37.4,39.8,42.2,44.6)];n=[]
    for i in range(14):
        t=360/14*i;y=[36.2,38.6,41][i*5%3];g=U([mv(rot(A.scale(C(0,0,1.5),1.25,.9),24),0,y),box(1.35,y,1.95,y+6.2)]+([Polygon([(1.4,y+6.2),(1.95,y+6.2),(4.4,y+3.2),(3.9,y+2.6),(1.4,y+4.8)])] if i%2 else []));n.append(rot(g,-t))
    n=U(n);return U([U(o)-n.buffer(.4),n,Rg(48.8,1.5),Rg(32.8,1)])
def medaillon(k,an,fond=0,r=29.5):
    s,n=pose(k,r);a=an();li=31.2
    if fond:
        bg={1:lambda:raies(C(0,0,li),1.7,.42),2:lambda:tour(Polygon([(0,0),(-1.5,li),(1.5,li)]),24),3:lambda:U([C(x+(j%2)*1.6,j*2.8,.42) for j in range(-11,12) for x in np.arange(-32,33,3.2)]).intersection(C(0,0,li-.5)),4:lambda:U([Rg(q,.36) for q in np.arange(3,li,2.1)])}[fond]();n=U([n,bg-s.buffer(1.3)])
    return U([a,n])
def serie(th,ans,L):
    for i,k in enumerate(L.split()):
        q=k if k in ART else 'n_'+k;an=ans[i%len(ans)];fo=[0,1,2,3,0,4][i%6]
        def f(q=q,an=an,fo=fo):return medaillon(q,an,fo)
        M['m_'+k]=(ART[q]['l'],th,f)
serie('moto',[an_engrenage,an_corde,an_deco,an_laurier,an_soleil],'moto casque scooter formule tracteur pompiers camion loco velo helico fusee voiture avion bus auto cleancienne')
serie('noel',[an_houx,an_flocons,an_etoiles,an_perles],'noel renne lutin neige ours sapin pingouin mere clin lutine epice cerf cloche bougie chaussette patin cadeau nicolas biscuit luge')
serie('metiers',[an_engrenage,an_corde,an_deco,an_feuilles,an_etoiles],'marteau scie caisse hache tournevis cleplate ciseaux bobine stetho ampoule enclume palette livres photo grue engrenage microscope ordinateur')
serie('sport',[an_laurier,an_etoiles,an_deco,an_corde],'football basket tennis volley rugby bowling pingpong badminton golf boxe judo ski surf cycliste nageur cavalier arc_fleche coureur haltere skate peche cible')
serie('cuisine',[an_feuilles,an_dentelle,an_perles,an_deco],'cafe theiere pizza burger vin biere croissant fromage couverts marmite pain cerises raisin fraise citron carotte miel cupcake glace bretzel ananas pomme')
serie('musique',[an_notes],'guitare violon piano saxo trompette accordeon batterie micro note masques disco')
serie('fetes',[an_coeurs,an_perles,an_dentelle,an_etoiles,an_feuilles],'coeurs alliances colombe rose fleche coupes couronne ourson licorne manege landau biberon ballons gateau cotillon champagne trophee diplome roue chapiteau lapin poussin oeuf tulipe eclos')
serie('halloween',[an_soleil,an_etoiles,an_corde,an_flocons][:3],'citrouille chauve sorciere araignee fantome crane vampire tombe mage balai')
serie('mer',[an_vagues,an_corde],'ancre crabe pieuvre voilier coquillage dauphin homard boussole baleine requin poissonexo tortue phoque bouee')
serie('nature',[an_feuilles,an_laurier,an_soleil],'tournesol erable cactus champignon trefle abeille coccinelle ecureuil hibou renard grenouille escargot')
# ---- lettres décorées
_FO={}
def feuillage(g):
    if g in _FO:return _FO[g]
    al=random.Random(40+g);P=[];L=[]
    for _ in range(2600):
        x,y=al.uniform(-47,47),al.uniform(-47,47);z=al.uniform(11,19)
        if all(math.hypot(x-a,y-b)>(z+c)*.33 for a,b,c in P):P.append((x,y,z))
    for i,(x,y,z) in enumerate(P):
        a=al.uniform(0,360)
        if i%7==0:
            Q=Pile();r=z*.42;Q.anneau(r*.22,C(0,0,r*.22));q1=pet(r*.15,r,r*.75,'rond');Q.couronne(q1,garni(q1,'hachure',.36),8);L.append((mv(rot(Q.v,a),x,y).buffer(.35),mv(rot(Q.n,a),x,y)));continue
        p=mv(pet(0,z,z*al.choice([.36,.48]),'lotus'),0,-z/2);q=lambda g:mv(rot(g,a),x,y);L.append((q(p).buffer(.3),q(garni(p,al.choice(['nervure','nervure','plein','double','hachure']),.4))))
    f=U([a for a,b in L]);d=[]
    for _ in range(700):
        c=C(al.uniform(-46,46),al.uniform(-46,46),al.uniform(.35,.75))
        if not f.buffer(.7).intersects(c) and all(c.distance(e)>1 for e in d):d.append(c)
    _FO[g]=U([empile(L)]+d).buffer(0);return _FO[g]
for i,c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    def f(c=c,i=i):
        g=glyphe(c,'classique');l=cale(g,66,72);l=l.buffer(.7);b=box(-44,-44,44,44);q=rot(feuillage(i%4),90*(i//4%4)).intersection(b);co=[mv(etoile(0,0,3.2,4,.35),a*46.9,b_*46.9) for a in(-1,1) for b_ in(-1,1)]
        ca=U([dedans(box(-50,-50,50,50),1.1),dedans(box(-45.4,-45.4,45.4,45.4),.8),U([C(x,s*47.2,.75) for s in(-1,1) for x in np.arange(-41,42,4.1)]+[C(s*47.2,x,.75) for s in(-1,1) for x in np.arange(-41,42,4.1)])])
        return U([ca,*co,(q-l.buffer(2.6)),l-dedans(l.buffer(-1.0),.5)])
    M['l_'+c.lower()]=('Lettre '+c,'lettres',f)
# ---- zodiaque
for i,(k,l) in enumerate(zip('belier taureau gemeaux cancer lion_z vierge balance scorpion sagittaire capricorne verseau poissons'.split(),'Bélier,Taureau,Gémeaux,Cancer,Lion,Vierge,Balance,Scorpion,Sagittaire,Capricorne,Verseau,Poissons'.split(','))):
    def f(i=i):
        g=glyphe(chr(0x2648+i));h=U([Polygon(r) for p in polys(g) for r in p.interiors]) ;p0=max(polys(g),key=lambda p:p.area)
        sy=U([Polygon(r) for r in p0.interiors])-U([p for p in polys(g) if p is not p0]);sy=cale(sy,29,29);al=random.Random(i);st=[]
        for _ in range(60):
            a,r=al.uniform(0,2*pi),al.uniform(18,27);q=(etoile(r*math.sin(a),r*math.cos(a),al.uniform(1.2,2.4)) if al.random()<.35 else C(r*math.sin(a),r*math.cos(a),al.uniform(.25,.55)))
            if not sy.buffer(1.8).intersects(q) and all(q.distance(z)>1.6 for z in st):st.append(q)
        ray=U([tour(garni(pet(31,42.6,5.2,'flamme'),'plein',.5),12),tour(ln([(0,31.6),(0,40)],.6),12,15),tour(C(0,41.4,.8),12,15)]);return U([sy,*st,Rg(30.2,.9),ray,Rg(44,.5),Rg(48.8,1.6)]+[rot(ln([(0,44.4),(0,46.6 if k%6 else 47.8)],.35 if k%6 else .8),-5*k) for k in range(72)])
    M['z_'+k]=(l,'zodiaque',f)
# ---- animaux ornés, mandalas posés tout seuls au plus large
def animal2(k,seq,reste='ecaille',mi=0):
    s=cale(U([Polygon(p.exterior) for p in polys(glyphe(_EM['n_'+k]))]),100,150)
    if mi:s=A.scale(s,-1,1,origin=(0,0))
    s=max(polys(s.buffer(1.4).buffer(-1.4)),key=lambda p:p.area);li=s.buffer(-1.4);L=[];r0=None
    for m in seq:
        g=max(polys(li),key=lambda p:p.area)
        if g.area<60:break
        c=_pl(g,.4);r=c.distance(g.boundary)*1.12
        if r<6:break
        L.append((m,c.x,c.y,r/49.8));li=li-C(c.x,c.y,r+1.4)
    n,v=fond(L);b=s.bounds;R=3.3
    f=U([n,(_net(ecaille(b[0],b[2],b[1],b[3],R)) if reste=='ecaille' else raies(s.envelope,1.8,.48,-160,160,35) if reste=='raies' else _net(U([C(x+(j%2)*1.7,y,.55) for j,y in enumerate(np.arange(b[1],b[3],2.9)) for x in np.arange(b[0],b[2],3.4)])))-v.buffer(.6)]);return orne(s,f)
for i,(k,q) in enumerate({'tigre':'soleil automne','girafe':'lotus soleil','zebre':'plumes soleil','vache':'lotus coeurs','cochon':'coeurs soleil','chevre':'automne soleil','agneau':'coeurs lotus','ecureuil':'automne lotus','herisson':'soleil','lapinassis':'lotus coeurs','kangourou':'soleil lotus','dromadaire':'lotus soleil','crocodile':'soleil plumes','diplodocus':'soleil lotus','trex':'automne soleil','paon':'plumes lotus','flamant':'lotus','perroquet':'plumes soleil','aigle':'plumes','dauphin':'lotus','requin':'soleil','poissonexo':'lotus','phoque':'coeurs','escargot':'lotus soleil','poule':'automne','singe':'soleil lotus','lezard':'soleil','papillonx':''}.items()):
    if not q or k in 'tigre zebre chevre agneau crocodile paon escargot poule phoque'.split():continue
    def f(k=k,q=q,i=i):return animal2(k,q.split(),['ecaille','raies','points'][i%3])
    M['a_'+k]=(ART['n_'+k]['l']+' orné',"animaux",f)
# ---- mandalas au hasard dirigé
def mandala_g(g):
    al=random.Random(g);n=al.choice([6,8,8,10,12]);F=['lotus','rond','goutte','pointe','flamme','coeur'];S=['oeil','nervure','plein','perles','hachure','cible','double'];co=[('disque',2),('vide',3)];q=[];r=3.2;q.append(('pet',2.6,r+7,5.4*8/n,n,al.choice(['lotus','rond','goutte']),al.choice(['plein','oeil'])));r=11;k=n;pr=''
    while r<43:
        t=al.random()
        if t<.3 and pr!='a':
            u=al.choice(['perles','trait','dents','treillis']);pr='a'
            if u=='perles':a=al.uniform(.7,1.1);q.append(('perles',r+a,int(2*pi*r/(a*3.1)),a));r+=2.5*a
            elif u=='trait':q.append(('trait',r+1.2,al.choice([.5,.9])));r+=1.6
            elif u=='dents':q.append(('dents',r+.4,2.2,int(r*2.4)));r+=3.2
            else:h=al.uniform(3.5,5.5);q.append(('treillis',r+.2,h,int(r*2.3)));r+=h+.4
        else:
            pr='p'
            if r>17 and k==n:k=n*2
            h=al.uniform(8,13.5);R=min(49.4,r+h);f=al.choice(F);w=2*pi*(r+h*.45)/k*al.uniform(1.0,1.25)
            if f in('flamme','pointe'):w*=1.05
            q.append(('pet',max(2,r-2.4),R,w,k,f,al.choice(S),0));
            if al.random()<.6:q.append(('pet',r,min(49.5,R+2.6),w*.8,k,al.choice(['pointe','lotus','goutte']),al.choice(['plein','nervure','perles','double']),1));R+=2
            r=R+.3
    if al.random()<.5 and r<48:q.append(('points',min(48.6,r+1),2*k,.8,1))
    return mandala(co,q,.5)
NM='aurore,corail,étoile de mer,jardin,cristal,comète,rosace,dahlia,orchidée,océan,sahara,nénuphar,vitrail,boréal,tropiques,manège,camélia,topaze,saphir,rubis,ambre,jade,opale,perle'.split(',')
for g in range(60):M['g_%02d'%g]=('Mandala %d'%g,'mandalas_essai',(lambda g=g:mandala_g(g+100)))
