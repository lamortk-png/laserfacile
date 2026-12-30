import sys,os,json;os.environ.pop('SERIE',None);sys.path.insert(0,'/home/claude/laserfacile/outils')
import modeles as m
from modeles import *
from shapely.geometry import LineString as LS,MultiLineString as MLS
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
al=random.Random(7);T=3.0
sapin=m.sapin;crete=m.crete;silh=m.silh
YA,YR,YQ,YC,YB,YZ=8,23,38,51,67,88   # arche avant, Meuse, quai, collégiale, rocher, arche arrière
BX,BY0,BY1=192,-5,101
P=[];SL=[]  # pièces ; mortaises du socle (x,y,l,sens)
def rec(x0,y0,x1,y1):return box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
def lignes(L,dans=None):
    if not L:return []
    g=U([LS(l) for l in L if len(l)>1])
    if dans is not None:g=g.intersection(dans)
    return [[list(c) for c in q.coords] for q in (getattr(g,'geoms',[g])) if q.geom_type=='LineString' and q.length>.6]
def rings(g):
    from shapely.geometry.polygon import orient
    o=[]
    for p in polys(g.buffer(0)):
        if p.area<.3:continue
        p=orient(p.simplify(.02));o+=[[list(c) for c in r.coords][:-1] for r in[p.exterior,*p.interiors]]
    return o
def piece(n,g,y=None,eng=V,line=(),co='#e3bd86',O=None,u=(1,0,0),v=(0,0,1),et=0,mar=.5):
    q=polys(g.buffer(0))
    if len([a for a in q if a.area>3])>1:print('EN MORCEAUX',n,[round(a.area,1) for a in q],[tuple(round(c) for c in a.bounds) for a in q if a.area>3][:4])
    g=max(q,key=lambda a:a.area);g=Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>1.6])
    if y is not None:O=(0,y-T/2,0)
    P.append(dict(n=n,cut=rings(g),eng=rings(eng.intersection(g.buffer(-mar))) if not eng.is_empty else [],line=lignes(list(line),g.buffer(-mar)),O=O,u=u,v=v,co=co,et=et,g=g))
    return g
def pied(g,xs,y,l=16):
    # tenons sous la pièce, mortaises dans le socle
    for x in xs:g=U([g,rec(x-l/2,-T,x+l/2,.6)]);SL.append((x,y,l,0))
    return g
def flocon(x,y,r,w=1.5,L=((.4,.25),(.68,.24))):
    b=[ln([(0,0),(0,r)],w)]
    for a,l in L:b+=[ln([(0,r*a),(s*l*r*.87,r*a+l*r*.5)],w*.85) for s in(-1,1)]
    return mv(tour(U(b),6),x,y)
def rameau(x,y,a,l,w=1.3):
    b=[ln([(0,0),(0,l)],w)]
    for k in range(6):t=.12+.14*k;b+=[ln([(0,l*t),(s*l*.24*(1-t*.55),l*t+l*.2*(1-t*.4))],w*.8) for s in(-1,1)]
    return mv(rot(U(b),a),x,y)
# ---------------- arches
el=lambda a,b:A.scale(C(0,0,1).buffer(0),a,b)
def ell(a,b,n=360):return Polygon([(a*math.cos(2*pi*i/n),b*math.sin(2*pi*i/n)) for i in range(n)])
AO,BO,AI,BI=183,214,150,181;zo=lambda x:BO*math.sqrt(max(0,1-(x/AO)**2))
haut=rec(-250,0,250,400);EXT=ell(AO,BO).intersection(haut);INT=ell(AI,BI).intersection(haut);MID=ell(168,199).intersection(haut)
CX=[0,60,115,157];TAB=[]
corps=EXT
for cx in CX:
    z=217 if cx==0 else zo(cx-7)+1.5
    for s in((1,) if cx==0 else(-1,1)):
        corps=U([corps,Polygon([(s*(cx-15),z),(s*(cx+15),z),(s*(cx+15),z-7),(s*(cx+(0 if cx else 12)),z-34 if cx else z-20),(s*(cx-15),z-34 if cx else z-20)])]);TAB.append((s*cx,z))
tenh=U([rec(x-6,z-1,x+6,z+T) for x,z in TAB])
for x,h in((88,27),(137,30)):
    for s in(-1,1):corps=U([corps,sapin(s*x,zo(x)-5,h,al,.55),sapin(s*(x+(9 if x<100 else -9)),zo(x+(9 if x<100 else -9))-5,h*.72,al,.55)])
corps=corps.buffer(.35).buffer(-.35)-U([rec(x-15.3,z,x+15.3,z+75) for x,z in TAB])
flo=U([flocon(s*math.cos(a)*166.5,math.sin(a)*197.5,r) for s in(-1,1) for a,r in((math.radians(24),10.5),(math.radians(44),10),(math.radians(62),10))])
ram=U([rameau(s*math.cos(a)*167,math.sin(a)*198,s*(-(90-math.degrees(a))+90)+180*(s<0)*0,17) for s in(-1,1) for a in(math.radians(34),math.radians(53))])
# bande de devant : berge et roseaux
def roseaux(x,h,n=5):
    o=[]
    for i in range(n):
        d=(i-(n-1)/2)*2.6;a=d*2.4+al.uniform(-3,3);k=h*al.uniform(.72,1);o.append(mv(rot(Polygon([(-1,0),(1,0),(.55,k)]).buffer(.35),-a),x+d,8))
        if i%2:o.append(mv(rot(U([rec(-.75,0,.75,k+3),A.scale(C(0,0,1),1.7,5).__class__(A.translate(A.scale(C(0,0,1),1.7,4.6),0,k).exterior)]),-a*.7),x+d,8))
    return U(o)
berge=Polygon([(-180,0)]+[(x,8+2*math.sin(x*.05+1)+1.2*math.sin(x*.13)) for x in np.linspace(-172,172,140)]+[(180,0)])
bande=U([berge,roseaux(-138,27,6),roseaux(-120,17,4),roseaux(142,25,5)])
sus=U([flocon(sg*84,140.5,11,1.9,((.42,.36),(.7,.27))) for sg in(-1,1)]);av=U([corps-INT,tenh,bande,sus]);av=pied(av,[-155,-60,60,155],YA,14)
herbe=[[(x,3+al.uniform(-1,3)),(x+al.uniform(3,9),3.4+al.uniform(-1,3))] for x in np.arange(-150,150,9)]
filet=[[(k*math.cos(t)*1.0,kz*math.sin(t)) for t in np.linspace(.03,pi-.03,160)] for k,kz in((153.2,184.2),(179.6,210.6))]
av2=av-flo-ram
piece('Arche avant',av2,YA,line=filet+herbe,et=3)
# arche arrière : ciel étoilé, nuages, collines
nua=[(x,146+7*math.sin(x*.045+.6)+4*abs(math.sin(x*.09))) for x in np.linspace(-150,150,200)]
ciel=INT.buffer(1).intersection(Polygon(nua+[(150,260),(-150,260)]))
et=[]
for x,y,r in((-86,163,0),(-62,165,4.4),(-38,172,2.6),(-24,160,3.4),(-4,171,5.2),(18,163,2.8),(36,172,3.6),(58,163,5),(80,160,2.8),(-104,150,3.4),(98,150,3.8),(6,157,2.2),(-48,156,2.2),(72,168,2)):
    if r:et.append(etoile(x,y,r,4,.3))
et=U(et)
col=U([Polygon([(x,z) for x,z in[(-176,0)]+[(x,46+16*math.cos((x+140)*.018)+5*math.sin(x*.07)) for x in np.linspace(-172,172,150)]+[(176,0)]])]+[sapin(x,40+16*math.cos((x+140)*.018),al.uniform(16,26),al,.5) for x in(-128,-116,-104,96,108,120,132,144)]).intersection(ell(165,196))
ar=U([corps-INT,tenh,ciel,col.intersection(haut)]);ar=pied(ar,[-172,-80,0,80,172],YZ,14);ar=ar-et-flo
piece('Arche arrière',ar,YZ,line=[[(x,z-9) for x,z in nua if abs(x)<118],[(x,z-0+12) for x,z in nua if abs(x)<96]][1:],et=1)
# ---------------- rocher et citadelle : repère de la photo
f=lambda px,py:((px-515)*.373+42,24+(640-py)*.373)
F=lambda L:[f(*p) for p in L]
rocher=F([(0,640),(0,452),(24,470),(60,455),(95,415),(130,392),(170,372),(205,352),(230,330),(262,318),(300,318),(340,325),(390,340),(420,362),(455,385),(492,400),(530,412),(580,425),(640,420),(700,418),(750,412),(800,408),(830,425),(880,455),(930,500),(930,640)])
def rug(L,k,al,n=2):
    for _ in range(n):
        Q=[L[0]]
        for a,b in zip(L,L[1:]):d=math.dist(a,b);Q+=[((a[0]+b[0])/2+al.uniform(-k,k)*d,(a[1]+b[1])/2+al.uniform(-k,k)*d),b]
        L=Q
    return L
ro=Polygon(rug(rocher[1:-1],.07,al,3)+[(F([(930,0)])[0][0],0),(F([(0,0)])[0][0],0)]).buffer(0)
cit=Polygon(F([(204,365),(204,328),(236,322),(258,322),(258,304),(282,280),(312,291),(312,297),(380,310),(440,342),(492,374),(492,391),(530,396),(584,408),(584,402),(700,402),(744,391),(756,386),(790,386),(790,425),(700,428),(584,430),(490,420),(420,372),(330,335),(258,335)])).buffer(0)
bat=U([Polygon(F([(604,404),(604,388),(601,386),(614,378),(627,386),(624,388),(624,404)]))]);drap=U([rec(*f(280.5,284),*f(284.6,262)).buffer(.05),Polygon(F([(283,262),(283,247),(300,250),(300,261)]))])
drap=U([rec(f(282,0)[0]-.75,f(0,283)[1]-2,f(282,0)[0]+.75,f(0,262)[1]+4),Polygon([(f(282,0)[0],f(0,262)[1]+4.6),(f(282,0)[0]+8,f(0,262)[1]+4),(f(282,0)[0]+8,f(0,262)[1]-.6),(f(282,0)[0],f(0,262)[1]-1)])])
arb=U([C(*f(px,py),r) for px,py,r in((120,380,5),(140,372,5),(160,376,4.6),(185,352,4.4),(100,400,5),(640,392,4.4),(655,380,5),(672,372,5.6),(690,366,5.6),(708,364,5.6),(726,370,5),(738,382,4),(800,378,4.6),(815,384,5),(840,410,5),(866,430,5),(890,452,5),(30,452,5),(55,438,5),(80,424,5))]);
g=U([ro,cit,bat,drap,arb]).intersection(MID);L=[]
cb=cit.intersection(MID)
L+=[F([(204,334),(236,328),(258,328),(258,335)]),F([(258,310),(282,287),(312,298),(380,317),(440,349),(492,381),(584,410),(700,408),(790,392)])]
for k in range(3):L.append(F([(258,318+k*5),(330,322+k*5),(420,358+k*5),(492,392+k*4),(584,415+k*4),(700,413+k*4),(790,398+k*5)]))
for px in range(210,790,13):x=f(px,0)[0];L.append([(x,f(0,425)[1]),(x,f(0,425)[1]+80)])
Lc=lignes(L,cb.buffer(-.5));L=[]
# failles du rocher
roc=ro-cit.buffer(.8)-arb
for i in range(120):
    px=al.uniform(20,480);py=al.uniform(345,600);x,z=f(px,py);l=al.uniform(8,30);a=math.radians(al.uniform(58,80) if px<260 else al.uniform(96,122));q=[(x,z)]
    for k in range(6):q.append((q[-1][0]+l/6*math.cos(a)+al.uniform(-.7,.7),q[-1][1]+l/6*math.sin(a)));
    L.append(q)
gar=[]
for q in L:
    s=LS(q)
    if all(s.distance(o)>1.5 for o in gar):gar.append(s)
ombre=[]
for i,s in enumerate(gar):
    if i%3==0:c=list(s.coords);ombre.append(Polygon(c+[(x+1.6*math.sin(pi*k/(len(c)-1)),y) for k,(x,y) in list(enumerate(c))[::-1]]).buffer(0))
Lr=lignes([list(s.coords) for s in gar],roc.buffer(-1))
# feuillage à droite
fe=[]
for _ in range(500):
    px,py=al.uniform(590,900),al.uniform(420,600);x,z=f(px,py);r=al.uniform(1.8,3.6);a=al.uniform(-.3,.5)
    if roc.contains(Point(x,z)) and all(math.hypot(x-u,z-w)>(r+q)*.8 for u,w,q in fe):fe.append((x,z,r))
Lf=[[(x+r*math.cos(t),z+r*math.sin(t)*.8) for t in np.linspace(.1,pi-.1,9)] for x,z,r in fe]+[[(q.x+3*math.cos(t),q.y+2.6*math.sin(t)) for t in np.linspace(.2,2.6,8)] for q in[Point(*f(px,py)) for px,py in((120,382),(140,376),(655,384),(690,370),(708,369),(726,374),(840,414),(866,434),(55,442),(100,404),(672,376))]]
g=U([g,rec(-150,0,150,30),Polygon([(-172,0),(-160,60),(-148,88),(-120,60),(-120,0)])]).intersection(MID);g=pied(g,[-120,-40,40,120],YB)
piece('Rocher et citadelle',g,YB,eng=U(ombre).intersection(roc.buffer(-1)),line=Lc+Lr+Lf,et=1,co='#d9b07a')
# ---------------- collégiale
K=.373;X0=42;c=lambda dx,py:(X0+dx*K,24+(640-py)*K);S=lambda L:Polygon([c(*p) for p in L]+[c(-x,y) for x,y in L[::-1] if x>.01]).buffer(0)
tr=lambda s,L:Polygon([c(s*x,y) for x,y in L]).buffer(0)
tours=U([tr(s,[(22,652),(22,456),(68,456),(68,560),(78,566),(78,652)]) for s in(-1,1)]);caps=U([tr(s,[(18,457),(45,418),(72,457)]) for s in(-1,1)])
nef=S([(24,652),(24,462)]);nef=rec(*c(-26,652),*c(26,460))
socle=S([(23,462),(20,432)]);socle=Polygon([c(-24,462),c(-20,430),c(20,430),c(24,462)]);tamb=rec(*c(-21,434),*c(21,404));corn=rec(*c(-24,407),*c(24,402))
bu=lisse([(0,346),(9,346),(12,350),(20,362),(24.5,376),(24,388),(18,399),(16,404),(0,404)],8,False);bul=Polygon([c(x,y) for x,y in bu]+[c(-x,y) for x,y in bu[::-1]]).buffer(0)
lan=rec(*c(-9.5,348),*c(9.5,318));co2=rec(*c(-12.5,320),*c(12.5,315.5));b2=lisse([(0,276),(2.3,277),(3.2,288),(9,300),(11,307),(8,316),(0,316)],8,False);bp=Polygon([c(x,y) for x,y in b2]+[c(-x,y) for x,y in b2[::-1]]).buffer(0);fl=Polygon([c(-2.6,282),c(2.6,282),c(2.2,246),c(-2.2,246)]);cr=U([rec(*c(-9,262.5),*c(9,257.8)),C(*c(0,272),1.5),C(*c(0,245),1.35)])
eg=U([tours,caps,nef,socle,tamb,corn,bul,lan,co2,bp,fl,cr]).buffer(.12).buffer(-.12)
def ogive(dx,y0,y1,w):
    # fenêtre en arc brisé, bas y0, pointe y1 (pixels), demi-largeur w
    h=y0-y1;q=[(-w,y0),(-w,y1+min(h*.7,w*1.6))]+[(-w+w*(1-math.cos(t)),y1+min(h*.7,w*1.6)*(1-math.sin(t))) for t in np.linspace(0,pi/2,9)];q+=[(-a,b) for a,b in q[::-1]];return Polygon([c(dx+a,b) for a,b in q]).buffer(0)
vit=ogive(0,575,522,16.5);tre=U([ln([c(-5.4,580),c(-5.4,545)],.95),ln([c(5.4,580),c(5.4,545)],.95),ln([c(-17,548),c(17,548)],.95),ln([c(-9,548),c(0,533)],.9),ln([c(9,548),c(0,533)],.9)]);vt=vit-tre
porte=ogive(0,641,592,14)-ln([c(0,645),c(0,612)],1.1)-ln([c(-15,614),c(15,614)],1.1);rose=C(*c(0,499),2.1)
lam=U([ogive(s*45,482,462,3.6) for s in(-1,1)]+[ogive(s*45,540,500,3.4) for s in(-1,1)]+[ogive(s*45,628,588,3.4) for s in(-1,1)]);lou=U([rec(*c(a-3.4,427),*c(a+3.4,411)) for a in(-10.5,0,10.5)]);lo2=U([rec(*c(a-1.9,343),*c(a+1.9,324)) for a in(-4.6,4.6)])
trou=U([vt,porte,rose,lam,lo2])
Le=[]
for s in(-1,1):
    for x in(22,30,60,68):Le.append([c(s*x,648),c(s*x,458)])
    for y in(488,494,548,554,580):Le.append([c(s*22,y),c(s*68,y)])
    for i in range(5):Le.append([c(s*(22+i*1),457-0-i*7),c(s*(68-i*1),457-i*7)])
    Le.append([c(s*31,640),c(0,556)]);Le.append([c(s*26,640),c(0,566)]);Le.append([c(s*68,600),c(s*78,600)])
    for w in(17.5,20.5):Le.append([c(s*w,641),c(s*w,612),c(s*w*.82,600),c(s*w*.45,590),c(0,584)])
    for w in(19.6,):Le.append([c(s*w,577),c(s*w,545),c(s*w*.8,532),c(s*w*.4,522),c(0,516)])
Le+=[[c(-26,582),c(26,582)],[c(-24,462),c(24,462)],[c(-21,433),c(21,433)],[c(-24,407),c(24,407)],[c(-10,348),c(10,348)],[c(-12,320),c(12,320)],[c(-26,510),c(-8,510)],[c(26,510),c(8,510)]]
for k in(-.72,-.36,0,.36,.72):Le.append([c(x*k,y) for x,y in bu[4:-4]]);Le.append([c(x*k,y) for x,y in b2[14:-4]]) if abs(k)<.5 else 0
for y in range(437,462,6):Le.append([c(-23,y),c(23,y)])
kg=U([eg,rec(X0-34,0,X0+34,26)]);kg=pied(kg,[X0-20,X0+20],YC)-trou
Le=lignes(Le,kg.buffer(-.5)-U([trou.buffer(.5),lou.buffer(.4)]))
piece('Collégiale',kg,YC,eng=U([lou]+[tr(s,[(38,454),(45,440),(52,454)]) for s in(-1,1)]),line=Le,et=1,co='#ecca97')
# ---------------- quai et maisons
Z=22;mais=[];eng=[];lig=[];tro=[]
def maison(x,w,h,toit,al,et_=3):
    m_=[rec(x,Z-2,x+w,Z+h)];r=h+al.uniform(8,11)
    if toit=='mans':m_.append(Polygon([(x-.4,Z+h),(x+w+.4,Z+h),(x+w-2,Z+r),(x+2,Z+r)]));n=max(1,int(w//8));
    elif toit=='pign':m_.append(Polygon([(x-.4,Z+h),(x+w+.4,Z+h),(x+w/2,Z+h+w*.62)]))
    elif toit=='grad':
        k=4;m_+= [rec(x+i*w/2/k*.95,Z+h-1,x+w-i*w/2/k*.95,Z+h+(i+1)*w*.15) for i in range(k)]
    else:m_.append(Polygon([(x-.4,Z+h),(x+w+.4,Z+h),(x+w-.4,Z+h+6),(x+.4,Z+h+6)]))
    if toit in('mans','plat'):
        cx=x+w*al.choice([.12,.72]);m_.append(rec(cx,Z+h,cx+2.6,Z+r+3.4))
        for i in range(max(1,int(w//8))):
            d=x+w*(i+.5)/max(1,int(w//8));m_.append(Polygon([(d-2.2,Z+h-.5),(d+2.2,Z+h-.5),(d+2.2,Z+h+5),(d,Z+h+7.4),(d-2.2,Z+h+5)]));tro.append(rec(d-1.05,Z+h+1.4,d+1.05,Z+h+4.4));lig.append([(d-2.2,Z+h),(d-2.2,Z+h+5),(d,Z+h+7.4),(d+2.2,Z+h+5),(d+2.2,Z+h)])
        for k in range(1,4):lig.append([(x,Z+h+k*2.4),(x+w,Z+h+k*2.4)])
    else:tro.append(C(x+w/2,Z+h+w*.2,1.15))
    mais.append(U(m_));lig.append([(x,Z+h),(x+w,Z+h)]);lig.append([(x,Z),(x,Z+h+3)]);lig.append([(x+w,Z),(x+w,Z+h+3)])
    n=max(2,int(round(w/5.4)));eh=(h-9)/et_
    for e in range(et_):
        z0=Z+9+e*eh
        lig.append([(x,z0-.9),(x+w,z0-.9)])
        for i in range(n):
            q=x+w*(i+.5)/n;b=rec(q-1.15,z0+.7,q+1.15,z0+eh-2);(tro if al.random()<.6 else eng).append(b)
            lig.append([(q-1.9,z0+.1),(q+1.9,z0+.1)])
    # rez-de-chaussée : store, porte, vitrine
    p=x+w*al.choice([.2,.8]);eng.append(rec(p-1.4,Z+.4,p+1.4,Z+5.6));a,b=(x+1.2,p-2.4) if p>x+w/2 else(p+2.4,x+w-1.2);tro.append(rec(a+.6,Z+1.6,b-.6,Z+5))
    lig.append([(a,Z+6.2),(b,Z+6.2)]);lig.append([(a,Z+8),(b,Z+8)]);[lig.append([(q,Z+6.2),(q,Z+8)]) for q in np.arange(a,b,1.8)]
x=-166;ty='mans pign mans plat grad mans pign mans plat mans'.split();i=0
while x<X0-33-9:
    w=al.uniform(14.5,19.5);w=min(w,X0-33-x) if X0-33-x-w<10 else w;maison(x,w,al.uniform(27,35),ty[i%10],al);x+=w;i+=1
x=X0+34;tz='mans plat pign mans plat grad mans'.split();i=0
while x<166:w=al.uniform(13.5,17.5);maison(x,w,al.uniform(16,20),tz[i%7],al,2);x+=w;i+=1
quai=rec(-176,0,176,Z);gq=U([quai]+mais).intersection(MID);tr2=U(tro).intersection(gq.buffer(-1.3))
for j,z in enumerate((4,8,12,16,20)):
    lig.append([(-176,z),(176,z)])
    for q in np.arange(-176+(j%2)*5,176,10):lig.append([(q,z),(q,z+4)]) if z<20 else 0
gq=pied(gq,[-140,-70,0,70,140],YQ)
bal=[[(X0-32,24),(X0+33,24)]];
piece('Quai et maisons',gq-tr2,YQ,eng=U(eng)-tr2.buffer(.4),line=lignes(lig,gq-tr2.buffer(.45)-U(eng).buffer(.3)),et=2,co='#f0d3a4')
# ---------------- Meuse, bateau et pont aux saxophones
pw=lambda x:15+1.6*math.sin(x*.07)+1*math.sin(x*.17+1);eau=Polygon([(-176,0)]+[(x,pw(x)) for x in np.linspace(-172,172,200)]+[(176,0)])
# pont : tablier qui monte vers la droite, poutres courbes, une pile
zd=lambda x:33+ (x-30)*.045;px0,px1=66,176
tab=Polygon([(px0-8,zd(px0-8)-4)]+[(x,zd(x)) for x in(px0-8,px1)]+[(px1,zd(px1)-3.6-9*((px1-124)/52)**2*0-3)]+[(x,zd(x)-4.2-10*max(0,1-abs(x-122)/52)**1.7) for x in np.linspace(px1,px0-8,60)]).buffer(0)
pile=Polygon([(110,2),(134,2),(136,zd(122)-10),(108,zd(122)-10)]);gc=rec(px0-8,0,0,0) if 0 else V
gard=U([ln([(px0-8,zd(px0-8)+4.6),(px1,zd(px1)+4.6)],1.3)]+[ln([(x,zd(x)-1),(x,zd(x)+4.6)],1.2) for x in np.arange(px0-7.4,px1,5)])
cul=rec(px0-14,0,px0-2,zd(px0-8))
def saxo(x,z,h,mi=1):
    s=cale_(h);return mv(A.scale(s,mi,1,origin=(0,0)),x,z)
def cale_(h):
    # saxophone : bec, tube, culasse, pavillon
    c1=lisse([(-9,27),(-5.4,29),(-2.4,27),(-1.6,18),(-.4,4),(3.4,.4),(7.4,3.4),(8.6,10),(10.4,17)],10,False);o=[LS([a,b]).buffer(1.1+1.75*k/len(c1),6) for k,(a,b) in enumerate(zip(c1,c1[1:]))]
    pav=Polygon([(5.9,12),(4.2,18.6),(15.6,20.4),(12.4,11)]).buffer(.6);bec=rot(box(-12.4,26,-8.4,28.2),0);clé=U([C(1.9,y,1.0) for y in(9,13,17,21)])
    g=U(o+[pav,bec]);k=h/30;return A.scale(g,k,k,origin=(0,0))
SX=((76,'#d8453b'),(100,'#e8b32a'),(124,'#2f7fb8'))
# bateau de promenade
bx,bz=-66,12;coq=Polygon(bez((bx-34,bz+9),(bx-30,bz-1),(bx+22,bz-3),(bx+40,bz+11))+[(bx+34,bz+9.4)]).buffer(0);cab=Polygon([(bx-26,bz+8),(bx-26,bz+19),(bx+17,bz+19),(bx+23,bz+8)]);toi=rec(bx-28.4,bz+18.6,bx+20,bz+20.8);gb=U([ln([(bx-26,bz+25.4),(bx+4,bz+25.4)],1.2)]+[ln([(x,bz+20),(x,bz+25.4)],1.2) for x in np.arange(bx-25.4,bx+5,7.2)]);mat=U([rec(bx+11,bz+20,bx+12.4,bz+31),Polygon([(bx+12,bz+31),(bx+19.6,bz+30),(bx+19.6,bz+26.4),(bx+12,bz+26)])])
fen=U([rec(x,bz+11,x+4.6,bz+16.4) for x in np.arange(bx-23.4,bx+11,6.4)]);bat_=U([coq,cab,toi,gb,mat])
def cygne(x,z,k,mi=1):
    s=U([Polygon(lisse([(-7,3.4),(-8.4,6.4),(-3,6),(3,5.4),(5,3),(3.4,0),(-4,0)],8)),ln(lisse([(3.4,2.6),(5.6,6),(3.8,9.4),(4.8,12),(7,11.6)],10,False),1.5),Polygon([(6.4,12.4),(9.4,10.8),(6.6,10.6)])]);return mv(A.scale(s,k*mi,k,origin=(0,0)),x,z)
cyg=U([cygne(0,pw(0)-1.6,1.25,1),cygne(33,pw(33)-1.6,1.15,-1)])
gr=U([eau,tab,pile,gard,cul,bat_,cyg]).buffer(.1).buffer(-.1).intersection(U([MID,rec(-172,0,172,20)]))
va=[]
for z in(3,6.4,9.8,13):
    x=-168
    while x<168:l=al.uniform(9,24);va.append([(q,z+.9*math.sin((q-x)/l*2*pi)) for q in np.linspace(x,x+l,14)]);x+=l+al.uniform(4,12)
fente=U([Polygon(lisse([(x,z),(x+l*.5,z+1.4),(x+l,z+.2),(x+l*.5,z-.2)],6)) for x,z,l in((-150,4.6,20),(-40,5,22),(30,4.4,20),(72,6,18),(-112,3.4,16),(146,4.8,16))]).buffer(.3)
gr=pied(gr,[-130,-50,30,122],YR)
lb=[[(bx-34,bz+7.6),(bx+36,bz+8.6)],[(bx-32,bz+4.6),(bx+28,bz+4)]]+[[(x,zd(x)-1.8) for x in(px0-8,px1)]]+[[(x,zd(x)-4.4-8.4*max(0,1-abs(x-122)/52)**1.7) for x in np.linspace(px0-6,px1,50)]]+[[(108,z),(136,z)] for z in(6,10,14,18)]+[[(x,z),(x,z+4)] for j,z in enumerate((2,6,10,14)) for x in np.arange(110+(j%2)*3,136,6)]+[[(px0-14,z),(px0-2,z)] for z in np.arange(4,30,4)]
masq=U([bat_,tab,pile,cul]).buffer(.6);corp2=gr-fen-fente
piece('Meuse, bateau et pont',corp2,YR,eng=V,line=lignes(va,corp2-masq-cyg.buffer(.5)-fente.buffer(.6))+lignes(lb,corp2),et=2,co='#e6c08c')
for i,(x,co) in enumerate(SX):
    h=30;k=h/30;z=zd(x)-4.5;g=U([saxo(x,z,h),rec(x-1,z,x+9,z+5)])
    cle=U([A.translate(A.scale(C(-.9+(y<10)*.4,y,1.0),k,k,origin=(0,0)),x,z) for y in(8,12,16,20)])
    piece(f'Saxophone {i+1}',g,YR-T,eng=cle,line=[[(x+4.6*k,z+18.2*k),(x+15*k,z+19.6*k)]],et=4,co=co)
# ---------------- grands sapins, ruban, branches du sommet
for s,n in((-1,'gauche'),(1,'droit')):
    x=s*168;h=104;b=random.Random(5);G=[];D=[];nb=9
    for i in range(nb):
        t=i/nb;w=25*(1-t)**.9;z=9+h*.88*t;G+=[(-w,z-2.6),(-w*.82,z+.2),(-w*.42,z+7.4*(1-t*.5))];D+=[(w,z-2.6),(w*.82,z+.2),(w*.42,z+7.4*(1-t*.5))]
    sa=Polygon(G+[(0,h+4)]+D[::-1]).buffer(.3).buffer(-.2);sa=U([sa,rec(-3,0,3,14)]);sa=mv(sa,x,0);sa=U([sa,rec(x-3,-T,x+3,1)]);xx=x;SL.append((x,YA-T,6,0))
    li=[]
    for i in range(1,nb):
        t=i/nb;w=25*(1-t)**.9;z=9+h*.88*t
        for k in(-.6,-.2,.2,.6):li.append([(x+k*w*.5,z+3),(x+k*w*1.05,z-1.6)])
    piece('Sapin '+n,sa,YA-T,line=li,et=4,co='#c99a5e')
f_=TTFont('/tmp/md/elegante.ttf');gs=f_.getGlyphSet()
def texte(t,h,x,y):
    import modeles as mm
    X=0;o=[]
    for ch in t:
        n=f_.getBestCmap()[ord(ch)];p=DecomposingRecordingPen(gs);gs[n].draw(p);R=[];r=[]
        for a,b in p.value:
            if a=='moveTo':r=[b[0]]
            elif a=='lineTo':r.append(b[0])
            elif a=='qCurveTo':
                b=list(b)
                for i in range(len(b)-1):
                    q=b[i];e=b[-1] if i==len(b)-2 else ((b[i][0]+b[i+1][0])/2,(b[i][1]+b[i+1][1])/2);z=r[-1]
                    for k in range(1,9):u=k/8;r.append(((1-u)**2*z[0]+2*u*(1-u)*q[0]+u*u*e[0],(1-u)**2*z[1]+2*u*(1-u)*q[1]+u*u*e[1]))
            elif a=='curveTo':
                z=r[-1]
                for k in range(1,13):u=k/12;r.append(tuple((1-u)**3*z[j]+3*(1-u)**2*u*b[0][j]+3*(1-u)*u*u*b[1][j]+u**3*b[2][j] for j in(0,1)))
            else:R.append(r)
        g_=V;ar_=lambda r:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))/2
        if R:
            s=1 if ar_(max(R,key=lambda r:abs(ar_(r))))>0 else -1
            for r in sorted(R,key=lambda r:-abs(ar_(r))):q=Polygon(r).buffer(0);g_=g_.union(q) if ar_(r)*s>0 else g_.difference(q)
        o.append(mv(g_,X,0));X+=f_['hmtx'][n][0]
    g_=U(o);b=g_.bounds;k=h/(b[3]-b[1]);return mv(sc(mv(g_,-(b[0]+b[2])/2,-(b[1]+b[3])/2),k),x,y)
rc=lambda x,z:(x,z-(x/60)**2*3.5);ce=Polygon([rc(x,27) for x in np.linspace(-46,46,40)]+[rc(x,7) for x in np.linspace(46,-46,40)]);q=[ce];lr=[[rc(x,25.4) for x in np.linspace(-44,44,30)],[rc(x,8.6) for x in np.linspace(-44,44,30)]]
for s in(-1,1):q.append(Polygon([(s*40,20),(s*62,18),(s*56,10),(s*63,2),(s*38,4)]));lr+=[[rc(s*46,27),rc(s*46,7)],[(s*47,rc(46,20)[1]),(s*46,3)]]
q8=lambda g:A.translate(A.scale(g,.78,.78,origin=(0,0)),0,-24.6);piece('Ruban',q8(U(q)),-1-T,eng=q8(texte('Dinant',13.5,0,17)),line=[[(a*.78,b*.78-24.6) for a,b in l] for l in lr],et=4,co='#f3dcb4')
for s,n in((-1,'gauche'),(1,'droite')):
    b=[]
    for a,l in((98,44),(124,38),(80,24),(34,21)):b.append(rot(U([ln([(0,0),(0,l)],2)]+[ln([(0,l*t),(u*(7.6-4.2*t),l*t+5.6-1.6*t)],1.45) for t in np.arange(.08,.99,3.7/l) for u in(-1,1)]),-s*a))
    b=mv(U(b+[C(0,0,4)]).buffer(.15),s*17,199)-U([rec(x_-15.3,z_-.3,x_+15.3,z_+3.3) for x_,z_ in TAB]);piece('Branche '+n,b,YA-T,line=[],et=4,co='#cfa066')
# ---------------- tablettes et bougies
YS=(23,73)
def croix(L=10):return U([rec(-L/2,-T/2,L/2,T/2),rec(-T/2,-L/2,T/2,L/2)])
for i,(x,z) in enumerate(TAB):
    g=rec(-15,1,15,95).buffer(-3).buffer(3)-U([rec(-6,y-T/2,6,y+T/2) for y in(YA,YZ)])-U([mv(croix(),0,y) for y in YS])
    piece(f'Tablette',g,O=(x,0,z+T),u=(1,0,0),v=(0,1,0),et=5,co='#d7ab70')
    for y in YS:
        pr=[(9,0),(9,2.6),(6.8,4.6),(8.2,8),(9,11.6),(6.4,12.4),(6.4,44)];a=Polygon(pr+[(1.7,44),(1.5,47)]+[(4,52),(3.2,57),(0,64),(-3.2,57),(-4,52)]+[(-1.5,47),(-1.7,44)]+[(-u,v) for u,v in pr[::-1]]);a=Polygon(pr+[(1.7,44),(1.6,47)]+lisse([(1.6,47),(4.2,53),(2.6,59),(0,65),(-2.6,59),(-4.2,53),(-1.6,47)],6,False)+[(-1.7,44)]+[(-u,v) for u,v in pr[::-1]]).buffer(0)
        b=Polygon(pr+[(-u,v) for u,v in pr[::-1]]);ten=rec(-5,-T,5,.5);a=U([a,ten])-rec(-T/2,-T-1,T/2,22);b=U([b,ten])-rec(-T/2,22,T/2,46)
        go=[[(6,40),(5,40),(5,33),(4,33),(4,37),(2.6,37),(2.6,42)],[(-6,38),(-4.6,38),(-4.6,30),(-3.6,30),(-3.6,41)],[(-9,2.6),(9,2.6)],[(-7,12),(7,12)]]
        piece('Bougie, flamme',a,O=(x,y-T/2,z+T),line=go,et=5,co='#f6e6c6');piece('Bougie, croisillon',b,O=(x+T/2,y,z+T),u=(0,1,0),v=(0,0,1),line=go[2:],et=5,co='#f6e6c6')
# ---------------- socle
soc=rec(-BX,BY0,BX,BY1).buffer(-4).buffer(4);HS=24
JU=[(x,-1.0,24,0) for x in(-140,-50,50,140)]+[(x,97.0,24,0) for x in(-140,-50,50,140)]+[(s*186,y,20,1) for s in(-1,1) for y in(28,68)]
mo=U([rec(x-l/2,y-T/2,x+l/2,y+T/2) if o==0 else rec(x-T/2,y-l/2,x+T/2,y+l/2) for x,y,l,o in SL+JU]);trous=U([C(x,y,4) for x in(-150,150) for y in(59,78)]+[C(0,78,4)])
if mo.area<sum(l*T for _,_,l,_ in SL+JU)-1:print('MORTAISES QUI SE TOUCHENT')
piece('Socle',soc-mo-trous,O=(0,0,0),u=(1,0,0),v=(0,1,0),et=0,co='#d3a566')
et_=lambda L:[mv(etoile(0,0,3.6,4,.3),x,-HS/2) for x in L]
for n,y in(('avant',-1.0),('arrière',97.0)):
    g=U([rec(-187.5,-HS,187.5,-T)]+[rec(x-12,-T-1,x+12,0) for x in(-140,-50,50,140)])
    if n=='arrière':g=g-U([C(0,-HS+7,4),rec(-4,-HS-1,4,-HS+7)])
    piece('Côté '+n,g,y,eng=U(et_((-170,-140,-110,-80,80,110,140,170))) if n=='avant' else V,line=[[(-184,-5.4),(184,-5.4)],[(-184,-HS+2.6),(184,-HS+2.6)]] if n=='avant' else [],et=0,co='#c4955a')
for s,n in((-1,'gauche'),(1,'droit')):
    g=U([rec(.5,-HS,95.5,-T)]+[rec(y-10,-T-1,y+10,0) for y in(28,68)]);piece('Côté '+n,g,O=(s*186+T/2,0,0),u=(0,1,0),v=(0,0,1),et=0,co='#c4955a')
import pickle;pickle.dump(P,open('/tmp/di/p.pkl','wb'))
json.dump([{k:v for k,v in p.items() if k!='g'} for p in P],open('/tmp/di/p.json','w'))
print(len(P),'pièces');[print(p['n'],[round(v,1) for v in p['g'].bounds],len(p['line']),len(p['eng'])) for p in P if 'Bougie' not in p['n'] and p['n']!='Tablette']
