# Motos à l'encre, très détaillées : ombres franches, reflets, mécanique. Dessinées deux fois plus grand (200 de haut). Sans marque ni modèle réel.
def dec(g,x,y):return F.translate(g,x,y)
def omb(d,g,x=1.2,y=2,co=BL,w=1.1,k=1):   # forme claire, ombre franche du côté opposé à la lumière
    d.c(g,co,w);o=g.difference(dec(g,x*k,y*k)).buffer(-.18).buffer(.18);d.n(o.intersection(g));return g
def noir(d,g,x=-1,y=-1.5,w=.8,r=1.3):   # forme noire avec un reflet
    d.c(g,NR,w).n(g);i=g.buffer(-r)
    if not i.is_empty:d.b(i.difference(dec(i,x*.75,y*.75)).buffer(-.12).buffer(.12))
    return g
def lig(d,*P,w=.6):
    d.l_(*[LineString(lisse(p,False)) if len(p)>2 else LineString(p) for p in P],w=w)
def blanc(d,*P,w=.6):
    for p in P:d.b((LineString(lisse(p,False)) if len(p)>2 else LineString(p)).buffer(w/2))
def vis(d,x,y,r=1.5):d.c(disque(x,y,r),BL,.6).n(F.rotate(box(x-r*.6,y-.22,x+r*.6,y+.22),35,origin=(x,y)))
def tub(d,p,w=4,co=BL,cl=True):   # tube rond : ombre dessous, reflet dessus
    l=LineString(lisse(p,False) if len(p)>2 else p);g=l.buffer(w/2,cap_style=1);d.c(g,co if cl else NR,.9)
    if cl:d.n(g.intersection(dec(l,w*.12,-w*.3).buffer(w*.2,cap_style=2)))
    else:d.n(g);d.b(dec(l,-w*.08,w*.17).buffer(w*.09,cap_style=2).intersection(g.buffer(-.5)))
    return g
def durite(d,p,w=3.4):
    g=tub(d,p,w,cl=False)
    L=lisse(p,False)
    for i in(2,-3):
        a,b=L[i],L[i+1];t=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]));d.c(F.rotate(box(a[0]-.8,a[1]-w*.68,a[0]+.8,a[1]+w*.68),t,origin=a),BL,.6)
def roue_encre(d,x,y,R,ri,rd,nb=34,ns=18,cramp=1,bat=0,lw=1):
    K=lambda r,a:(x+r*math.cos(rad(a)),y+r*math.sin(rad(a)));t=disque(x,y,R)
    if cramp:t=t.union(U([Polygon([K(R-2,i*360/nb-3.4),K(R+3,i*360/nb-2.9),K(R+3,i*360/nb+2.6),K(R-2,i*360/nb+3.2)]) for i in range(nb)]))
    d.c(t,NR,0).n(t)
    if cramp:   # pavés sur le flanc
        d.b(*[Polygon([K(R-.6,(i+.5)*360/nb-.55),K(R-.6,(i+.5)*360/nb+.55),K(R-6.4,(i+.5)*360/nb+1.3),K(R-6.4,(i+.5)*360/nb+.6)]) for i in range(nb)])
    else:d.b(*[sect(x,y,R-3,R-2.3,a,a+16) for a in range(28,150,24)])
    d.b(sect(x,y,R-9,R-8.2,35,165),sect(x,y,R-9,R-8.5,190,205),sect(x,y,ri+1.6,ri+2.1,20,200),sect(x,y,ri+1.6,ri+2,235,330))
    d.c(disque(x,y,ri),BL,0);j=disque(x,y,ri).difference(disque(x,y,ri-4.6));d.c(j,CH,.9).l_(disque(x,y,ri-1.6).boundary,w=.45);d.n(j.difference(dec(disque(x,y,ri-3),-.9,1.3)).intersection(sect(x,y,ri-4.6,ri,185,350)).buffer(0).difference(sect(x,y,ri-1.9,ri-1.2,180,360)))
    d.n(sect(x,y,ri-4.4,ri-1.7,20,64),sect(x,y,ri-4.4,ri-1.7,128,150))
    if bat:
        for i in range(bat):
            for s in(-1,1):
                a=i*360/bat+90;g=F.rotate(G((x+8,y+s*1.2),(x+ri-4,y+s*8.6),(x+ri-4,y+s*4.6),(x+8,y-s*2.4)),a,origin=(x,y));omb(d,g,.5,1,GF,.8)
    else:
        L=[]
        for i in range(ns):
            for s,q in((1,0),(-1,.5)):
                a=(i+q)*360/ns;L.append(LineString([K(9.4,a+s*42),K(ri-4,a)]));d.n(Point(K(ri-5.6,a+s*1.2)).buffer(.85))
        d.l_(*L,w=.62*lw)
    if rd:
        q=disque(x,y,rd).difference(disque(x,y,rd-9.5));q=q.difference(U([F.rotate(el(x+rd-.2,y,1.4,2.6),i*36,origin=(x,y)) for i in range(10)]));d.c(q,CH,.9);d.n(*[Point(K(rd-2.5-k*2.5,i*22.5+k*7)).buffer(.7) for i in range(16) for k in range(3)]);d.n(sect(x,y,rd-9.4,rd-8.5,190,340))
        for i in range(5):
            g=F.rotate(S((x+6,y-3.4),(x+rd-10,y-5),(x+rd-7.4,y-2.4),(x+rd-7.4,y+2.4),(x+rd-10,y+1),(x+6,y+3.4)),i*72+18,origin=(x,y));noir(d,g,-.6,-.9,.7,1);vis(d,*K(rd-8.7,i*72+18),1.3)
    d.c(disque(x,y,8.4),GF,.9).n(sect(x,y,5.6,8.2,200,340),sect(x,y,4,5,0,360));d.c(disque(x,y,3.6),CH,.8).n(disque(x,y,1.5))
def etrier_encre(d,x,y,r,a):
    g=sect(x,y,r-9,r+3.4,a-24,a+24).buffer(1.4).buffer(-.6);noir(d,g,-.8,-1.2,.9,1.6)
    for q in(-13,0,13):vis(d,x+(r-2.4)*math.cos(rad(a+q)),y+(r-2.4)*math.sin(rad(a+q)),1.9)
    d.b(sect(x,y,r-7,r-6.4,a-15,a+15))
def spire(d,a,b,w=10,n=8):   # ressort en volume
    dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);ux,uy=dx/l,dy/l;P=lambda t,s:(a[0]+dx*t-uy*s*w/2,a[1]+dy*t+ux*s*w/2);tub(d,[a,b],w*.44)
    for i in range(n+1):d.n(LineString([P(.14+.7*i/n,1),P(.14+.7*(i-.45)/n,-1)]).buffer(.5))
    for i in range(n):
        g=LineString([P(.14+.7*i/n,-1),P(.14+.7*(i+.55)/n,1)]).buffer(1.5);d.c(g,JN,.8).n(g.difference(dec(g,.4,1)).intersection(g))
    for t in(.09,.89):noir(d,LineString([P(t,-1.15),P(t,1.15)]).buffer(1.5))
def grille(d,g,p=2,a=0,w=.5):
    x0,y0,x1,y1=g.bounds;m=max(x1-x0,y1-y0);cx,cy=(x0+x1)/2,(y0+y1)/2;d.b(*[F.rotate(box(cx-m,cy+v-w/2,cx+m,cy+v+w/2),a,origin=(cx,cy)).intersection(g.buffer(-.8)) for v in np.arange(-m,m,p)])
def carre(d,p,co=BL,x=1.2,y=2,w=1.1):return omb(d,G(*p).buffer(.9).buffer(-.2),x,y,co,w)
@gr('g_encretrail','Trail à l\'encre',T)
def _(d):
    A,B_=(-107,45),(107,47.5)
    # pot du fond, pneus et roues
    roue_encre(d,*A,42,31,20,30,16);roue_encre(d,*B_,45,37,26,34,18)
    # béquille, bavette arrière
    noir(d,G((-104,121),(-128,112),(-141,92),(-137,90),(-124,107),(-100,115)));noir(d,arr(-146,76,-133,93,1.4));d.b(arr(-144,78,-135,91,.6));noir(d,S((-128,104),(-136,103),(-138,99),(-130,99)))
    # chaîne et couronne
    ch=U([LineString([(-107,58),(-24,64)]).buffer(1.5),LineString([(-107,32),(-24,45)]).buffer(1.5)]);d.c(ch,GF,0).n(ch);d.b(*[Point(-104+i*3.05,58.2+i*.22).buffer(.55) for i in range(26)],*[Point(-104+i*3.05,32.5+i*.48).buffer(.55) for i in range(26)])
    cr=disque(*A,14).union(U([F.rotate(box(-94,43.9,-91.6,46.1),i*360/34,origin=A) for i in range(34)])).difference(disque(*A,9.6)).difference(U([F.rotate(el(-107+11.8,45,1.1,2.4),i*45,origin=A) for i in range(8)]));d.c(cr,OR,.8)
    # bras oscillant
    g=carre(d,[(-20,66),(-52,63),(-90,53),(-116,51),(-118,40),(-90,39),(-52,43),(-20,46)],CH,.6,4.4,1.3);lig(d,[(-26,58),(-54,56),(-88,48)],w=.7);d.c(S((-34,58),(-52,56),(-72,51),(-52,50),(-34,51)),NR,.8);d.n(S((-34,58),(-52,56),(-72,51),(-52,50),(-34,51)))
    carre(d,[(-119,51),(-99,52),(-99,38.4),(-119,39)],CH,.6,1.6);d.c(disque(*A,5.6),CH,1).n(disque(*A,3.2));d.b(disque(-108,46,1.1));vis(d,-114.5,45,1.7);noir(d,G((-22,69),(-60,69),(-92,62),(-94,59.4),(-58,65),(-22,65)))
    # cadre arrière et amortisseur
    tub(d,[(-20,112),(-70,120),(-116,128)],4.6);tub(d,[(-24,78),(-58,104),(-98,125)],4.2);tub(d,[(-60,119),(-54,101)],3);spire(d,(-44,57),(-30,103),12.5,8);noir(d,arr(-51,82,-41,99,2.6))
    # radiateur
    r=G((52,112),(64,108),(63,66),(54,64));noir(d,r);grille(d,r,2.1,-8,.55);noir(d,G((64,100),(69,98),(68,74),(63.4,74)))
    # cadre treillis derrière le moteur
    for a,b in(((60,140),(12,106)),((62,128),(30,98)),((12,106),(-24,70)),((56,120),(40,84)),((30,117),(30,98)),((30,98),(-2,92))):tub(d,[a,b],5)
    noir(d,G((-20,110),(-24,80),(-8,74),(6,86),(10,104),(4,112)).buffer(1),-.8,-1.4,1.1,1.6);d.b(*[LineString([(-15+i*4.4,86+i*.8),(-13+i*4.4,104)]).buffer(.5) for i in range(4)])
    # moteur : carter, cylindres, culasse
    c=S((-34,70),(-30,40),(-14,27),(22,26),(42,34),(48,52),(40,70),(10,78),(-20,80));noir(d,c,-1,-1.6,1.2,1.6)
    carre(d,[(2,74),(34,62),(46,92),(14,104)],GF,-1.6,3,1.2);
    for i in range(6):lig(d,[(4+i*2.1,79+i*4.6),(35.4+i*2,66.4+i*4.7)],w=1.5 if i%2 else .8)
    carre(d,[(12,102),(46,89),(51,101),(17,114)],CH,-1,3.4,1.2);carre(d,[(16,113),(50,100),(52,106),(44,114),(22,121)],GF,-1,2.6,1.2);lig(d,[(20,114.6),(48,104)],w=.7)
    for x,y in((16.6,106),(26,102.6),(36,98.6),(46,95)):vis(d,x,y,1.6)
    durite(d,[(8,94),(2,104),(4,116)],3)
    # couvercles
    e=S((-22,58),(-16,36),(4,30),(22,40),(22,60),(8,72),(-12,71));omb(d,e,1.6,3,CH,1.2);lig(d,list(e.buffer(-2.8).exterior.coords)[::6],w=.6)
    d.c(disque(1,51,14.4),CH,1.1);d.n(disque(1,51,14.4).difference(disque(-.6,53.2,13.6)).intersection(disque(1,51,14.4)));d.l_(disque(1,51,11).boundary,w=.7);d.c(disque(1,51,7.4),GF,.9).n(disque(1,51,7.4).difference(disque(.2,52.2,6.4)));d.b(sect(1,51,8.6,9.5,40,130));lig(d,[(-3,51),(5,51)],[(1,47),(1,55)],w=.9)
    for i in range(10):
        a=rad(i*36+10);vis(d,1+17.4*math.cos(a),51+17.6*math.sin(a),1.35)
    omb(d,disque(33,47,8.4),1,2,CH,1.1);d.l_(disque(33,47,5.6).boundary,w=.7);noir(d,F.rotate(arr(29.4,45.6,36.6,48.4,.8),30,origin=(33,47)));d.b(*[box(-29+i*3,59,-27.6+i*3,66) for i in range(2)])
    omb(d,disque(-25,58,6),.8,1.5,CH,1);vis(d,-25,58,2.4);durite(d,[(40,52),(52,58),(58,72)],4);durite(d,[(33,98),(44,112),(55,109)],3.6)
    # échappement
    for k in(0,1):
        p=[(50-k*3,95-k*2),(63-k*4,86-k*3),(62-k*4.6,62),(52-k*5,40+k*1.4),(30,30.4+k*2.6),(0,25+k*2),(-26,27)];tub(d,p,5.6,CH)
    for a in((53,93),):omb(d,F.rotate(arr(48,89.6,53,100,1),-22,origin=(50,95)),.6,1.4,CH,.9)
    tub(d,[(-20,26.4),(-38,31),(-46,46),(-58,60)],7.4,CH);s=G((-52,54),(-60,69),(-124,101),(-130,90),(-126,82));s=s.buffer(2).buffer(-.6);omb(d,s,1.2,5.4,CH,1.3)
    lig(d,[(-60,66),(-122,97)],w=.7);noir(d,F.rotate(S((-96,96),(-66,96),(-64,90),(-68,85),(-96,85),(-98,90)),-26.5,origin=(-81,79)).buffer(-.6) if 0 else G((-66,69.4),(-70,62.6),(-106,79.6),(-102,88)).buffer(1.2));d.b(*[F.rotate(arr(-101+i*8.4,82.6-i*4.1,-95+i*8.4,84.6-i*4.1,.8),-26,origin=(-98+i*8.4,83.6-i*4.1)) for i in range(4)]);noir(d,F.rotate(el(-127.6,91.4,3,8),-26,origin=(-127.6,91.4)));d.b(F.rotate(el(-128.2,91.4,1.1,4.6),-26,origin=(-128.2,91.4)));tub(d,[(-92,92),(-90,121)],2.8,cl=False)
    # sabot
    sa=G((68,54),(58,30),(34,18),(-12,17),(-18,24),(14,26),(42,34),(58,58)).buffer(1);omb(d,sa,-1,3,CH,1.3);
    for i in range(5):noir(d,F.rotate(arr(-6+i*9.4,19.2+max(0,i-2)*1.6,-.6+i*9.4,22+max(0,i-2)*1.6,1.1),max(0,i-2)*13,origin=(-3+i*9.4,20.6)),0,0,.6)
    vis(d,51,33,1.6);vis(d,61,46,1.6)
    # repose-pieds, sélecteur, béquille latérale
    carre(d,[(-20,46),(-36,54),(-40,66),(-34,68),(-28,58),(-14,51)],CH,.8,2);tub(d,[(-24,40),(-6,38),(10,37)],2.6);noir(d,arr(8,34.6,15,39.4,1.6));noir(d,arr(-30,38.4,-12,43,1.2));d.b(*[box(-28.4+i*2.6,41,-27.2+i*2.6,42.4) for i in range(6)])
    tub(d,[(-10,28),(-30,6)],4,cl=False);noir(d,S((-37,3),(-35,6),(-24,6),(-22,3)))
    # arceau de protection
    # selle
    s1=S((-44,122),(-40,130),(-24,127),(-4,122),(14,126),(20,133),(20,124),(12,116),(-10,113),(-34,115));noir(d,s1,-.6,-2.4,1,1.5);s2=S((-112,133),(-106,140),(-80,140),(-52,137),(-40,131),(-42,121),(-60,122),(-90,127));noir(d,s2,-.6,-2.6,1,1.5)
    blanc(d,[(-108,132.4),(-82,130),(-50,125)],w=.5);blanc(d,[(-38,118.6),(-12,115.8),(12,119.6)],w=.5)
    # flanc et coque arrière
    omb(d,S((-126,131),(-116,133),(-86,127.6),(-52,122),(-34,115),(-14,113),(-22,104),(-44,109),(-84,119),(-116,124)),.8,3.4,RG,1.3);lig(d,[(-118,128.4),(-84,123.4),(-48,115.4),(-26,109.6)],w=.8);noir(d,S((-130,130),(-122,132),(-121,125),(-128,124)));
    tub(d,[(-84,139),(-92,146),(-128,143),(-133,134)],3.6,cl=False);tub(d,[(-100,145),(-104,135)],2.6,cl=False);tub(d,[(-120,143.6),(-121,133)],2.6,cl=False)
    # réservoir et flancs
    q=S((10,121),(16,138),(30,151),(50,156),(66,152),(72,140),(60,126),(40,117),(22,114));omb(d,q,-2.6,-4.6,RG,1.4,.0001)
    d.n(S((14,122),(19,137),(31,148),(24,136),(20,124),(26,117.4)));d.n(S((34,152.4),(50,155),(63,151.6),(66,146),(54,150),(42,150.4)));lig(d,[(20,126),(34,141),(58,147)],w=.7);noir(d,el(43,155.6,7.4,1.9,3))
    f=G((38,137),(62,140),(76,132),(80,118),(72,98),(60,84),(52,92),(44,104),(30,112),(24,120)).buffer(1.6).buffer(-.6);omb(d,f,-1.8,3,RG,1.4)
    d.n(G((36,134),(60,136),(71,128),(48,124),(34,118),(29,121)));d.b(LineString([(39,131.4),(60,133),(67,129.4)]).buffer(.45));noir(d,G((58,114),(73,114),(66,98),(59.6,91),(54,97),(48,106)));d.b(*[LineString([(54.6+i*3.4,109.8-i*3.4),(69.4-i*.7,110.4-i*3.2)]).buffer(.55) for i in range(5)]);lig(d,[(32,114),(46,107),(55,94)],w=.7);vis(d,43,113.4,1.7);vis(d,75,122,1.6)
    # arceau
    tub(d,[(52,125),(74,112),(82,94),(76,72),(62,60)],4.4,cl=False);tub(d,[(80,90),(62,82),(46,74)],3.6,cl=False)
    # garde-boue avant
    gb=sect(107,47.5,48.6,53.4,38,146).buffer(.6);omb(d,gb,1,1.8,RG,1.2);noir(d,G((78,86),(90,95),(98,86),(92,72),(86,72)))
    # fourche
    h=(66,140);u=lambda t,s=0:(h[0]+(107-66)*t+s*.914,h[1]+(47.5-140)*t+s*.405)
    noir(d,LineString([u(.02),u(.56)]).buffer(5.4,cap_style=2),0,0);d.b(LineString([u(.06,-2.4),u(.54,-2.4)]).buffer(.7,cap_style=2),LineString([u(.06,2.9),u(.54,2.9)]).buffer(.3,cap_style=2))
    for t in(.1,.27):carre(d,[u(t-.03,-7.4),u(t-.03,7.4),u(t+.03,7.4),u(t+.03,-7.4)],GF,.7,1.5);vis(d,*u(t,-5.4),1.4);vis(d,*u(t,5.4),1.4)
    lo=LineString([u(.56),u(.93)]).buffer(3.2,cap_style=2);d.c(lo,CH,.9).n(LineString([u(.57,1.7),u(.92,1.7)]).buffer(.9,cap_style=2));noir(d,LineString([u(.555),u(.59)]).buffer(6,cap_style=2));gd=Polygon([u(.62,-4.6),u(.62,3),u(.95,4.4),u(.98,-5)]).buffer(1);omb(d,gd,1.4,1.4,BL,1);lig(d,[u(.68,-2.6),u(.92,-2.4)],w=.8)
    omb(d,disque(107,47.5,7),1,1.8,CH,1.1);noir(d,disque(107,47.5,3.6),-.6,-.9);d.b(disque(106.4,48.2,1));etrier_encre(d,107,47.5,26,152);durite(d,[(86,64),(78,84),(76,108),(70,128)],1.9)
    # tête de fourche, bec, phare
    b=G((62,146),(74,151),(90,147),(108,139),(125,130),(127,126.6),(108,128),(92,130),(84,123),(74,125),(67,133)).buffer(1.2).buffer(-.5);omb(d,b,-1,2.4,RG,1.4);d.n(G((97,140),(112,133.4),(122,129),(108,130.4),(96,133.4)));lig(d,[(70,146),(88,143.4),(118,130.8)],w=.8);d.b(LineString([(100,137.4),(112,132.4)]).buffer(.35))
    c=G((71,155),(86,156),(99,148),(101,141),(93,137.6),(80,138),(72,145)).buffer(1);noir(d,c,-.7,-1.1,1.2,1.2)
    for l in(G((84,152),(95,147),(97,142.4),(91,141),(86,144)),G((76,152.4),(82,152.6),(84,144),(80,141.6),(76,146))):d.c(l.buffer(.8),BL,.9);d.n(l.buffer(-1.1).difference(dec(l.buffer(-1.1),-.9,1.4)));lig(d,*[[(l.centroid.x-3+q,l.bounds[1]+1),(l.centroid.x-1.6+q,l.bounds[3]-1)] for q in(0,2.4,4.8)],w=.35)
    # bulle et support
    tub(d,[(74,154),(77,172)],2.4,cl=False);bu=S((74,155),(72,176),(66,198),(70,204),(76,201),(88,176),(94,154),(84,153.6));d.c(bu,BE,1.3);d.n(S((74,157),(73,176),(68,196),(70.6,198),(77,176),(79,157)));d.n(S((86,160),(83,176),(76,194),(80,186),(88,172),(91,158)));lig(d,[(82,158),(80,176),(73.4,196)],w=.6);vis(d,78,163,1.5);vis(d,87,161,1.5)
    noir(d,F.rotate(arr(60,156,74,170,2),14,origin=(66,162)));d.b(F.rotate(arr(62.4,158.4,71.4,167.6,1),14,origin=(66,162)));d.n(*[F.rotate(box(64,160+i*2.4,70,160.9+i*2.4),14,origin=(66,162)) for i in range(3)])
    # guidon, protège-main, rétroviseur
    tub(d,[(62,152),(60,163),(54,168)],4.4);noir(d,G((52,170.4),(28,167.6),(28.6,162),(53,164.6)));d.b(*[box(30.4+i*2.4,163.6,31.2+i*2.4,168.4) for i in range(8)]);noir(d,arr(50,161.6,58,171.6,1.6));lig(d,[(56,163),(46,159.4),(34,160)],w=1.6)
    pm=S((60,176),(66,170),(62,158),(52,153),(40,154),(44,158),(54,161),(56,168),(52,174));omb(d,pm,-1.2,2.6,BL,1.2);lig(d,[(58,172),(59.6,165),(54,158)],w=.7);noir(d,arr(24.6,162,29,168.4,1.4))
    tub(d,[(55,171),(51,184),(53,190)],2.2,cl=False);noir(d,F.rotate(S((40,188),(44,199),(58,200),(63,195),(60,188),(50,186)),4,origin=(52,192)));d.b(F.rotate(S((43.4,190),(46.6,196.6),(57,197.6),(60,194.4),(57.8,190),(50,188.6)),4,origin=(52,192)));d.n(F.rotate(S((46,191),(49,196),(53,196.4),(49.6,190.4)),4,origin=(52,192)))
    durite(d,[(54,162),(68,150),(72,134),(68,120)],1.7);noir(d,S((74,132),(82,131.6),(84,128.6),(76,127.6)));d.b(S((78,130.8),(81.6,130.4),(82.6,128.8),(78,128.6)))

def fourche_encre(d,h,a,r1=5.4,r2=3.4,inv=1,tes=(.1,.27),co=OR,tb=.52):
    L=math.hypot(a[0]-h[0],a[1]-h[1]);ux,uy=(a[0]-h[0])/L,(a[1]-h[1])/L;u=lambda t,s=0:(h[0]+(a[0]-h[0])*t-uy*s,h[1]+(a[1]-h[1])*t+ux*s)
    A,B_=(r1,r2) if inv else (r2,r1);g=LineString([u(.0),u(tb)]).buffer(A,cap_style=2);d.c(g,co if inv else CH,1).n(LineString([u(.0,-A*.62),u(tb,-A*.62)]).buffer(A*.36,cap_style=2));lig(d,[u(.01,A*.4),u(tb-.01,A*.4)],w=.6)
    g=LineString([u(tb),u(.95)]).buffer(B_,cap_style=2);d.c(g,CH if inv else GF,1).n(LineString([u(tb,-B_*.6),u(.94,-B_*.6)]).buffer(B_*.36,cap_style=2));lig(d,[u(tb+.02,B_*.45),u(.93,B_*.45)],w=.5);noir(d,LineString([u(tb-.012),u(tb+.024)]).buffer(max(A,B_)+.8,cap_style=2),0,0)
    for t in tes:carre(d,[u(t-.03,-r1-2),u(t-.03,r1+2),u(t+.03,r1+2),u(t+.03,-r1-2)],GF,.7,1.5);vis(d,*u(t,-r1+.6),1.3);vis(d,*u(t,r1-.6),1.3)
    omb(d,disque(*a,6.6),1,1.8,CH,1.1);noir(d,disque(*a,3.4),-.6,-.9);d.b(disque(a[0]-.6,a[1]+.7,1));return u
def poignee_encre(d,te,b,g,lev=1):   # té, coude, bout de poignée
    tub(d,[te,b],4);t=math.degrees(math.atan2(g[1]-b[1],g[0]-b[0]));l=math.hypot(g[0]-b[0],g[1]-b[1]);R=lambda q:F.rotate(q,t,origin=b);noir(d,R(arr(b[0]+4,b[1]-2.7,b[0]+l,b[1]+2.7,1)),0,0);d.b(*[R(box(b[0]+8+i*2.4,b[1]-2,b[0]+8.8+i*2.4,b[1]+2)) for i in range(int((l-12)/2.4))]);noir(d,R(arr(b[0]-3,b[1]-4.6,b[0]+4.6,b[1]+4.6,1.6)),-.5,-.8)
    if lev:lig(d,[b,((b[0]+g[0])/2,(b[1]+g[1])/2-5),(g[0]+2,g[1]-5)],w=1.7)
def retro_encre(d,a,b,r=4,k=1,rond=0):
    tub(d,[a,((a[0]+b[0])/2-2,(a[1]+b[1])/2),b],2.2,cl=False);m=(disque(0,0,7) if rond else S((-12,-4),(-8,7),(6,8),(11,3),(8,-4),(-2,-6)));f=lambda q:F.translate(F.rotate(F.scale(q,k,k,origin=(0,0)),r,origin=(0,0)),b[0],b[1]+5);noir(d,f(m),0,0);d.b(f(m.buffer(-2)));d.n(f(m.buffer(-2).intersection(F.rotate(box(-4,-9,0,9),-24,origin=(0,0)))))
def carter_encre(d,x,y,r=15,co=CH):   # grand couvercle rond et ses vis
    omb(d,disque(x,y,r+5.4),1.4,2.8,co,1.2);d.c(disque(x,y,r),co,1).n(disque(x,y,r).difference(dec(disque(x,y,r-.8),-1.3,2)));d.l_(disque(x,y,r*.74).boundary,w=.7);d.c(disque(x,y,r*.46),GF,.9).n(disque(x,y,r*.46).difference(dec(disque(x,y,r*.4),-.8,1)));d.b(sect(x,y,r*.55,r*.62,40,130))
    for i in range(9):a=rad(i*40+12);vis(d,x+(r+2.8)*math.cos(a),y+(r+2.8)*math.sin(a),1.3)
def silencieux_encre(d,a,b,w0,w1,ecr=1):
    dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);t=math.degrees(math.atan2(dy,dx));f=lambda *p:F.translate(F.rotate(G(*p),t,origin=(0,0)),*a);s=f((-7,-w0*.24),(-7,w0*.24),(2,w0/2),(l,w1/2),(l,-w1/2),(2,-w0/2)).buffer(1.4).buffer(-.5);hx,hy=(1,1) if abs(t)>90 else (1,1);omb(d,s,.6,w1*.34,CH,1.3);q=lambda g:F.translate(F.rotate(g,t,origin=(0,0)),*a)
    for v in(.06,.9):d.c(q(arr(l*v-1.4,-w1/2-.6,l*v+1.4,w1/2+.6,.8)),CH,.8);d.n(q(box(l*v-.2,-w1/2,l*v+.9,w1/2)))
    if ecr:g=q(arr(l*.2,-w1*.26,l*.72,w1*.26,2.4));noir(d,g,0,0);d.b(*[q(arr(l*(.25+i*.11),-w1*.12,l*(.25+i*.11)+l*.075,w1*.12,.8)) for i in range(4)])
    noir(d,q(el(l+.4,0,2.2,w1*.42)),0,0);d.b(q(el(l+.9,0,.8,w1*.2)))
def cylindre_encre(d,cx,cy,w,h,a,n=9,couv=1):   # cylindre à ailettes, penché
    f=lambda g:F.translate(F.rotate(g,a,origin=(0,0)),cx,cy);L=[]
    for i in range(n):
        y=h*i/n;k=w*(1+.07*(i%2));g=f(arr(-k/2,y,k/2,y+h/n*.62,.5));d.c(f(box(-w*.4,y+h/n*.5,w*.4,y+h/n)),NR,0).n(f(box(-w*.4,y+h/n*.5,w*.4,y+h/n)));d.c(g,CH,.7);d.n(f(box(w*.16,y,k/2,y+h/n*.62)))
    if couv:g=f(arr(-w*.52,h,w*.52,h+w*.3,w*.12));omb(d,g,-.6,2.8,CH,1.1);[vis(d,*f(Point(x,h+w*.09)).coords[0],1.3) for x in(-w*.38,0,w*.38)]
def optique_ronde(d,x,y,r=11):
    c=S((x-r*1.15,y),(x-r*.8,y+r*.74),(x,y+r),(x+r*.35,y+r),(x+r*.35,y-r),(x,y-r),(x-r*.8,y-r*.74));omb(d,c,.8,4,CH,1.2);d.c(arr(x+r*.3,y-r*1.06,x+r*.55,y+r*1.06,.6),CH,.9);g=S((x+r*.55,y+r),(x+r*.86,y+r*.5),(x+r*.94,y),(x+r*.86,y-r*.5),(x+r*.55,y-r));d.c(g,BL,1);lig(d,*[[(x+r*(.6+i*.08),y-r*(.85-i*.12)),(x+r*(.6+i*.08),y+r*(.85-i*.12))] for i in range(4)],w=.35)
def feu_encre(d,x,y,a=0):g=F.rotate(S((x-4,y),(x-2,y+2.4),(x+3,y+2),(x+4,y),(x+3,y-2),(x-2,y-2.4)),a,origin=(x,y));d.c(g,OR2,.9);d.n(g.difference(dec(g,.4,1.4)))
@gr('g_encreroadster','Roadster à l\'encre',T)
def _(d):
    A,B_=(-98,44),(98,44);roue_encre(d,*A,44,30,0,0,0,0,5);roue_encre(d,*B_,44,31,25,0,0,0,5)
    ch=U([LineString([(-98,57),(-24,63)]).buffer(1.4),LineString([(-98,31),(-24,46)]).buffer(1.4)]);d.n(ch);d.b(*[Point(-95+i*3,57.3+i*.24).buffer(.5) for i in range(24)],*[Point(-95+i*3,31.6+i*.6).buffer(.5) for i in range(24)]);cr=disque(*A,13.6).difference(disque(*A,9));d.c(cr,OR,.8).n(*[F.rotate(box(-84.6,43.4,-82.8,44.6),i*12,origin=A) for i in range(30)])
    carre(d,[(-18,66),(-46,66),(-82,54),(-110,51),(-111,38),(-84,38),(-48,44),(-18,44)],CH,.6,5,1.3);lig(d,[(-24,60),(-48,58),(-84,48)],w=.7);noir(d,S((-34,57),(-50,56),(-70,50),(-52,48),(-34,49)));d.c(disque(*A,6),CH,1).n(disque(*A,3.6));d.b(disque(-99,45,1.2))
    r=G((50,108),(63,102),(64,58),(54,56));noir(d,r);grille(d,r,2.1,-6,.55)
    carre(d,[(58,132),(66,126),(48,96),(10,70),(-20,62),(-28,72),(-10,96),(6,112),(30,122)],GF,.6,4,1.3);d.n(G((38,104),(8,82),(-14,74),(-2,96),(20,106)))
    silencieux_encre(d,(-34,40),(-84,72),15,17)
    c=S((-32,68),(-28,38),(-12,25),(24,25),(42,34),(46,50),(38,68),(8,76),(-18,78));noir(d,c,-1,-1.6,1.2,1.6)
    g=G((2,70),(40,56),(52,90),(14,104)).buffer(.6);d.c(g,GF,1.2)
    for i in range(9):d.n(LineString([(3+i*1.35,73+i*3.4),(41+i*1.3,59.4+i*3.4)]).buffer(.85))
    carre(d,[(12,103),(53,88),(58,99),(18,114)],CH,-1,3.6,1.2);[vis(d,16+i*9.2,108-i*3.4,1.5) for i in range(5)]
    for k in range(4):p=[(54-k*1.4,92-k*1.4),(66-k*3.6,80-k*3),(64-k*5.2,56-k*2),(52-k*7,31-k*.6),(18-k*5,21.4),(-16,25)];tub(d,p,5.2,CH)
    tub(d,[(-8,24),(-24,28),(-36,41)],8,CH);carter_encre(d,-6,48,14);omb(d,disque(28,42,9),1,2,CH,1.1);d.l_(disque(28,42,6).boundary,w=.7);noir(d,F.rotate(arr(24.4,40.6,31.6,43.4,.8),-20,origin=(28,42)));durite(d,[(36,46),(48,52),(56,64)],4)
    carre(d,[(-22,46),(-34,56),(-38,66),(-31,67),(-26,58),(-15,50)],CH,.8,2);tub(d,[(-24,42),(-6,31),(6,31)],2.4);noir(d,arr(-30,39,-14,43.4,1.2));tub(d,[(-14,26),(-34,5)],4,cl=False);noir(d,S((-41,2),(-39,5),(-28,5),(-26,2)))
    # coque, selle
    noir(d,G((-92,112),(-118,98),(-124,80),(-120,78),(-113,95),(-88,106)));d.c(arr(-130,64,-118,81,1.4),BL,1.1);feu_encre(d,-117,104,20)
    q=S((-124,140),(-104,142),(-72,130),(-42,116),(-16,110),(-22,98),(-56,106),(-92,124));omb(d,q,.8,4,VT,1.4);lig(d,[(-116,137),(-76,122),(-34,107)],w=.8);noir(d,S((-130,141),(-120,142),(-117,136),(-126,136)))
    s2=S((-104,144),(-94,151),(-70,142),(-46,128),(-12,122),(6,128),(2,116),(-18,111),(-46,118),(-76,133));noir(d,s2,-.6,-2.6,1,1.6);blanc(d,[(-96,144),(-70,134),(-44,122.4),(-14,115.4)],w=.5);[lig(d) for _ in()]
    # réservoir, écope
    q=S((-8,118),(0,138),(22,152),(50,152),(66,140),(60,120),(40,110),(12,109));omb(d,q,-3,-5.4,VT,1.4);d.n(S((-4,118),(2,136),(18,147),(10,132),(6,118)));d.n(S((24,149.6),(48,150),(62,140),(56,141),(42,145)));lig(d,[(8,124),(30,138),(60,134)],w=.8);noir(d,el(34,152.6,7,1.8,0))
    f=G((24,120),(50,126),(78,116),(74,98),(56,88),(46,98),(34,108)).buffer(1.6).buffer(-.6);omb(d,f,-1.4,3,VT,1.4);noir(d,G((36,113),(56,117),(70,111),(66,99),(56,94),(48,103)).buffer(.6));d.b(*[LineString([(48+i*3,103.6-i*2),(68-i*.8,109.6-i*3)]).buffer(.5) for i in range(4)]);vis(d,31,115,1.6)
    gb=sect(98,44,45.4,49.6,42,142).buffer(.6);omb(d,gb,1,1.8,VT,1.2);noir(d,G((72,80),(84,88),(92,80),(86,68),(80,68)))
    fourche_encre(d,(66,132),B_,6,3.6,1);etrier_encre(d,98,44,25,155);durite(d,[(80,60),(74,78),(72,100),(68,118)],1.9)
    # optique
    c=S((62,140),(76,147),(94,140),(104,126),(100,112),(84,106),(70,112),(64,124));omb(d,c,-2,4,VT,1.4);l=G((84,136),(101,125),(100,115),(82,119)).buffer(1);d.c(l,BL,1.1);d.n(l.buffer(-1.6).difference(dec(l.buffer(-1.6),-1.4,2.6)));lig(d,[(84,128),(101,120)],w=.9);lig(d,*[[(86+i*3.4,121+i*0),(87+i*3.4,133-i*2.2)] for i in range(4)],w=.35);noir(d,S((66,146),(78,162),(86,160),(88,147),(78,150)));lig(d,[(68,134),(80,140),(92,134)],w=.7)
    noir(d,F.rotate(arr(56,150,68,160,2),20,origin=(62,155)));poignee_encre(d,(60,142),(56,156),(30,152));retro_encre(d,(54,158),(48,176),6);feu_encre(d,76,104);
@gr('g_encresport','Sportive à l\'encre',T)
def _(d):
    A,B_=(-94,44),(96,44);roue_encre(d,*A,44,30,0,0,0,0,5);roue_encre(d,*B_,44,31,26,0,0,0,5)
    ch=U([LineString([(-94,56),(-24,63)]).buffer(1.4),LineString([(-94,32),(-24,46)]).buffer(1.4)]);d.n(ch);d.b(*[Point(-91+i*3,56.4+i*.28).buffer(.5) for i in range(22)],*[Point(-91+i*3,32.6+i*.6).buffer(.5) for i in range(22)]);d.c(disque(*A,13).difference(disque(*A,8.6)),OR,.8)
    g=carre(d,[(-16,68),(-50,70),(-86,54),(-106,51),(-107,37),(-84,37),(-46,40),(-16,42)],CH,.6,5,1.3);noir(d,S((-28,60),(-50,61),(-70,52),(-52,47),(-28,49)));lig(d,[(-22,64),(-50,66),(-84,51)],w=.7);d.c(disque(*A,6),CH,1).n(disque(*A,3.6));d.b(disque(-95,45,1.2))
    c=S((-32,68),(-26,38),(-10,25),(26,24),(42,34),(44,56),(20,80),(-16,82));noir(d,c,-1,-1.6,1.2,1.6)
    carre(d,[(60,132),(66,122),(44,92),(4,76),(-24,72),(-30,88),(-14,104),(20,116)],CH,.6,4.4,1.3);d.n(G((22,106),(28,96),(0,84),(-16,80),(-18,88),(-6,98)));vis(d,-22,80,3)
    silencieux_encre(d,(-36,38),(-72,66),14,19);tub(d,[(-4,24),(-22,27),(-38,37)],8,CH);carter_encre(d,-8,49,13)
    carre(d,[(-24,46),(-36,58),(-39,68),(-32,69),(-27,60),(-16,51)],CH,.8,2);noir(d,arr(-34,44,-19,48.2,1.2));tub(d,[(-14,26),(-32,5)],4,cl=False);noir(d,S((-39,2),(-37,5),(-26,5),(-24,2)))
    gb=sect(96,44,45.4,49.6,46,166).buffer(.6);omb(d,gb,1,1.8,BU,1.2);fourche_encre(d,(62,126),B_,6,3.6,1);etrier_encre(d,96,44,26,158)
    # carénage
    c=S((74,140),(92,118),(86,104),(74,86),(64,56),(46,26),(8,19),(-24,24),(-18,32),(8,38),(16,64),(2,88),(20,106),(50,126));omb(d,c,-2.4,4.6,BU,1.5)
    h=S((16,92),(44,112),(82,112),(74,96),(56,84),(36,78));d.c(h,BL,1.2);d.n(S((44,108),(80,109.6),(72,98),(56,90),(62,102)));lig(d,[(20,93),(46,106),(66,109)],w=.7)
    v=G((30,44),(56,70),(66,66),(56,44),(38,28)).buffer(2);noir(d,v,-1,-1.4,1.2,1.6);d.b(*[LineString([(34+i*5,40+i*3),(44+i*5,60+i*2.6)]).buffer(.8) for i in range(4)])
    lig(d,[(12,36),(26,56),(24,76),(12,90)],w=.9);lig(d,[(-12,28),(12,26),(42,33),(56,56)],w=.8);d.n(S((-10,24.6),(12,22.6),(36,26),(20,28),(0,27.6)));[vis(d,x,y,1.6) for x,y in((8,30),(30,37),(62,82),(12,84),(68,124))]
    lig(d,[(54,124),(70,119),(88,116)],w=.8)
    p=G((76,136),(96,117),(95,111),(80,118),(72,128)).buffer(.8);d.c(p,BL,1.2);d.n(p.buffer(-1.4).difference(dec(p.buffer(-1.4),-1.8,2.6)));lig(d,*[[(79+i*3.6,121.4-i*2),(80+i*3.6,130.6-i*3.2)] for i in range(4)],w=.35)
    u=S((44,136),(58,157),(74,155),(86,138),(78,130),(62,134));d.c(u,BE,1.3);d.n(S((48,137),(58,152),(66,153),(58,140)));d.n(S((76,150),(83,138.6),(78,133.6),(74,140)));lig(d,[(62,138),(70,151)],w=.6)
    # coque, selle, réservoir
    noir(d,G((-94,130),(-118,112),(-116,107),(-90,121)));feu_encre(d,-108,116,34)
    q=G((-134,157),(-108,151),(-70,130),(-36,110),(-20,104),(-40,98),(-74,112),(-110,140)).buffer(1.6).buffer(-.5);omb(d,q,.8,4.4,BU,1.4);k=G((-122,153),(-98,146),(-72,131),(-84,131),(-108,143)).buffer(.6);d.c(k,BL,1);d.n(k.difference(dec(k,1,2)));lig(d,[(-104,138),(-72,117),(-42,103)],w=.8);noir(d,G((-137,158),(-126,155),(-130,151)))
    s1=S((-76,132),(-64,138),(-44,124),(-14,114),(6,120),(0,106),(-26,103),(-52,113));noir(d,s1,-.6,-2.6,1,1.6);blanc(d,[(-68,130),(-46,117),(-20,107.6)],w=.5)
    q=S((-10,110),(0,134),(22,147),(46,144),(60,130),(52,114),(22,104));omb(d,q,-3,-5.4,BU,1.4);d.n(S((-6,111),(2,132),(17,142),(10,128),(8,112)));d.n(S((24,144.6),(44,142),(56,130),(50,132),(38,139)));k=S((6,114),(24,130),(48,130),(38,117));d.c(k,BL,1);d.n(k.difference(dec(k,-1.4,2.8)));noir(d,el(30,146.6,6.4,1.7,-4))
    poignee_encre(d,(58,130),(50,138),(26,131));retro_encre(d,(74,150),(66,166),14)
@gr('g_encrecustom','Custom à l\'encre',T)
def _(d):
    A,B_=(-104,41),(136,43);roue_encre(d,*A,41,27,0,0,26,0);roue_encre(d,*B_,43,33,20,0,30,0)
    gb=sect(-104,41,42.6,49,18,184).buffer(.8);omb(d,gb,.8,2.6,RG,1.3);tub(d,[(-104,41),(-66,42),(-30,44)],8);noir(d,G((-146,66),(-138,68),(-139,54),(-148,54)));feu_encre(d,-147,62,80)
    # cadre
    tub(d,[(70,124),(46,74),(26,24),(-24,22),(-48,54),(-28,92),(30,104),(70,120)],6,cl=False)
    # échappements
    tub(d,[(28,62),(42,48),(34,24),(-14,17),(-60,19)],8.4,CH);silencieux_encre(d,(-46,20),(-134,23),11,12.6,0);tub(d,[(-22,68),(-4,52),(-24,34),(-56,32)],8,CH);silencieux_encre(d,(-52,32),(-134,37),11,12.6,0)
    # moteur en V
    c=S((-38,40),(-24,20),(24,20),(38,38),(26,58),(-26,58));omb(d,c,1.4,3.6,CH,1.3);cylindre_encre(d,-8,50,24,34,24);cylindre_encre(d,10,50,24,34,-24)
    for s_,x in((1,-8),(-1,10)):
        g=F.translate(F.rotate(S((-13,40),(-13,48),(-8,52),(8,52),(13,48),(13,40)),24*s_,origin=(0,0)),x,50);omb(d,g,-1,3,CH,1.2)
    f=disque(2,78,11.6);omb(d,f,1.4,2.8,CH,1.3);d.l_(disque(2,78,8.4).boundary,w=.8);noir(d,etoile(2,78,6,.5));d.c(disque(2,78,2),CH,.7);durite(d,[(12,72),(22,64),(26,52)],2.6)
    carter_encre(d,-12,39,13);omb(d,disque(21,37,10.4),1.2,2.4,CH,1.2);d.l_(disque(21,37,7.4).boundary,w=.7);[vis(d,21+8.9*math.cos(rad(i*60)),37+8.9*math.sin(rad(i*60)),1.1) for i in range(6)]
    tub(d,[(34,24),(62,28)],4,cl=False);noir(d,arr(50,25,68,30.4,1.4));d.b(*[box(52+i*2.6,28.4,53.2+i*2.6,29.8) for i in range(6)]);tub(d,[(-8,22),(-28,3)],4,cl=False);noir(d,S((-35,1),(-33,4),(-22,4),(-20,1)))
    fourche_encre(d,(72,124),B_,5.4,3.6,0,(.05,.2),CH,.48);gb=sect(136,43,44.4,49.4,46,150).buffer(.8);omb(d,gb,.8,2.4,RG,1.3);etrier_encre(d,136,43,20,158)
    # selle, réservoir
    s1=S((-114,100),(-108,111),(-82,106),(-70,88),(-48,82),(-18,86),(-8,96),(-14,78),(-50,70),(-84,84));noir(d,s1,-.8,-3,1.1,1.8);blanc(d,[(-106,103),(-84,97),(-70,81),(-48,75)],w=.5);d.b(*[Point(x,y).buffer(.8) for x,y in((-100,98),(-90,95),(-60,77),(-40,74.6),(-26,76))])
    tub(d,[(-108,86),(-126,110),(-125,140)],3.4);noir(d,S((-130,126),(-125,148),(-115,149),(-116,126)),-1,-1.6,1.1,1.6)
    q=S((-16,92),(0,108),(32,120),(62,118),(72,106),(54,96),(14,88));omb(d,q,-3,-4.6,RG,1.5);k=S((4,99),(24,109.6),(54,109.6),(42,101));d.c(k,CR,1);d.n(k.difference(dec(k,-1,2.4)));d.n(S((32,117.6),(60,115.6),(68,107),(60,109),(46,113.6)));omb(d,S((22,119),(26,123),(42,123.4),(46,120)),.4,1.4,CH,1)
    # sacoche
    c=S((-132,84),(-88,87),(-58,81),(-58,52),(-72,45),(-122,47),(-134,58));omb(d,c,1,4.4,BR,1.4);r=S((-134,87),(-88,90),(-56,84),(-59,68),(-86,62),(-132,66));omb(d,r,.6,2.6,BR,1.2);lig(d,[(-130,69),(-86,65.4),(-62,71)],w=.5)
    for x in(-116,-78):noir(d,arr(x-3,51,x+3,82,1));d.c(arr(x-4,60,x+4,67,.9),CH,.9);d.n(box(x-1.6,61.6,x+1.6,65.4))
    optique_ronde(d,96,114,12);tub(d,[(74,118),(84,116)],4);feu_encre(d,88,99)
    tub(d,[(70,124),(68,150),(54,170),(42,172)],4);noir(d,F.rotate(arr(20,166,44,172.4,1.4),8,origin=(42,170)),0,0);d.b(*[F.rotate(box(23+i*2.6,167.4,23.9+i*2.6,171),8,origin=(42,170)) for i in range(7)]);lig(d,[(44,169),(34,162),(22,160)],w=1.7);[lig(d,[(24+i*3.4,163.4),(17+i*3.4,152-i)],w=1) for i in range(4)];retro_encre(d,(52,171),(48,187),4,.95,1);noir(d,arr(41,164,48,175,1.6));durite(d,[(52,166),(64,146),(70,120)],1.8)
@gr('g_encrecafe','Café racer à l\'encre',T)
def _(d):
    A,B_=(-98,44),(102,44);roue_encre(d,*A,44,33,0,0,26,0);roue_encre(d,*B_,44,34,22,0,28,0)
    gb=sect(-98,44,45.6,49.4,56,160).buffer(.6);omb(d,gb,.6,1.8,CH,1.1);tub(d,[(-98,44),(-60,46),(-22,50)],6.6,cl=False);cr=disque(*A,13).difference(disque(*A,8.4));d.c(cr,OR,.8);d.c(disque(*A,5.4),CH,1).n(disque(*A,3))
    spire(d,(-88,50),(-64,102),11,9)
    tub(d,[(62,126),(50,84),(38,28),(-26,26),(-38,52),(-54,102)],5.4,cl=False);tub(d,[(60,122),(6,106),(-58,104),(-100,112)],5,cl=False);tub(d,[(-32,102),(-30,58)],4.4,cl=False)
    b=G((-30,96),(-28,70),(-12,66),(-6,92)).buffer(3);omb(d,b,1,3,VF,1.2);d.c(el(-18,81,6.4,6.4),BL,.9);noir(d,F.rotate(S((-36,98),(-40,74),(-32,72),(-28,96)),0,origin=(0,0)))
    c=S((-34,54),(-28,32),(-10,25),(22,25),(36,36),(34,58),(8,66),(-20,66));omb(d,c,1.4,4,CH,1.4);cylindre_encre(d,8,60,30,38,-6,10);
    g=F.translate(F.rotate(S((-17,46),(-15,56),(0,60),(15,56),(17,46)),-6,origin=(0,0)),8,60);omb(d,g,-1,3,CH,1.2);noir(d,F.rotate(arr(-12,82,2,95,2),0,origin=(0,0)));omb(d,S((-18,96),(-24,88),(-18,80),(-8,82),(-8,94)),1,2,CH,1.1)
    carter_encre(d,-11,45,12.4);omb(d,disque(20,43,9.6),1.2,2.4,CH,1.2);d.l_(disque(20,43,6.8).boundary,w=.7);noir(d,F.rotate(arr(16,41.6,24,44.4,.8),24,origin=(20,43)))
    tub(d,[(26,92),(46,80),(44,38),(20,22),(-24,21)],7,CH);silencieux_encre(d,(-26,22),(-122,32),9,16,0)
    tub(d,[(-26,40),(-12,31),(2,31)],2.4);noir(d,arr(-34,43,-18,47.2,1.2));tub(d,[(-12,26),(-32,5)],4,cl=False);noir(d,S((-39,2),(-37,5),(-26,5),(-24,2)))
    gb=sect(102,44,45.6,49.4,44,134).buffer(.6);omb(d,gb,.6,1.8,CH,1.1);u=fourche_encre(d,(62,130),B_,5.4,3.6,0,(.07,.24),GF,.5);
    so=LineString([u(.28),u(.5)]).buffer(6,cap_style=2);noir(d,so,0,0);d.b(*[LineString([u(.3+i*.028,-5),u(.3+i*.028,5)]).buffer(.45) for i in range(7)]);etrier_encre(d,102,44,22,155);durite(d,[(86,64),(78,84),(76,104),(66,124)],1.8)
    s1=S((-84,112),(-72,118),(-38,115),(-8,120),(-6,108),(-42,103),(-78,104));noir(d,s1,-.6,-2.6,1,1.6);blanc(d,[(-78,109),(-42,107),(-12,111.4)],w=.5);d.b(*[LineString([(x,106),(x+1,114)]).buffer(.35) for x in range(-70,-14,9)])
    c=S((-126,120),(-114,134),(-88,128),(-72,112),(-84,103),(-114,107));omb(d,c,1.4,5,VF,1.5);d.c(disque(-98,117,9),BL,1.1);n=U([LineString([(-101.4,122),(-94.6,122),(-98.6,112)]).buffer(1.2)]);d.n(n);d.c(el(-126,117,2.8,5),RG,1);lig(d,[(-120,125),(-104,130)],w=.7)
    q=S((-12,110),(-6,130),(22,142),(52,139),(64,127),(54,114),(18,108));omb(d,q,-3.4,-6,VF,1.5);k=S((4,115),(16,127),(44,126),(44,116));noir(d,k,-1,-2,1,1.4);d.b(*[LineString([(9+i*4.4,115),(14+i*4.4,126)]).buffer(.35) for i in range(7)]);d.n(S((22,139.4),(50,137),(60,128),(54,129),(40,135)));lig(d,[(-6,128),(20,138),(54,134)],w=.7);omb(d,el(20,143,5.4,2),.3,1,CH,.9)
    optique_ronde(d,88,124,11);tub(d,[(66,122),(78,123)],4);
    for x,y in((77,140),(66,141.6)):noir(d,disque(x,y,6),0,0);d.c(disque(x,y,4.2),BL,.7);lig(d,[(x,y),(x+2.2,y+2.4)],w=.8)
    poignee_encre(d,(62,128),(54,124),(34,117));retro_encre(d,(36,118),(24,100),-10,.72,1);feu_encre(d,82,108);noir(d,arr(-102,96,-94,103,1));feu_encre(d,-104,98,20)
