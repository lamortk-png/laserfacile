# ---- paysages, suite
def terre(n,c,ep=.6):return U([n-sous(c).buffer(.6),ln(c,ep)])
yde=lambda c,x:np.interp(x,[p[0] for p in c],[p[1] for p in c])
def maison(x,y,w,h,al,t=1.0):
    m=box(x-w/2,y,x+w/2,y+h);to=Polygon([(x-w*.64,y+h*.96),(x,y+h+w*.55*t),(x+w*.64,y+h*.96)]);ch=box(x+w*.2,y+h+w*.1,x+w*.34,y+h+w*.62);f=[box(x+s*w*.24-w*.1,y+h*.42,x+s*w*.24+w*.1,y+h*.76) for s in(-1,1)];po=box(x-w*.09,y,x+w*.09,y+h*.44) if w>9 else V
    return U([m,to,ch]),U([m-U(f).buffer(.0)-po if 0 else U([dedans(m,.5),U(f)-U([ln([(q.centroid.x,q.bounds[1]),(q.centroid.x,q.bounds[3])],.3) for q in f]),po]),to-raies(to,1.5,.4),ch])
@mod('vnoel','Village de Noël','paysages2')
def _():
    al=random.Random(3);c1=colline(-2,3,al);c2=colline(-17,2.4,al);c3=colline(-32,2,al);lu=C(20,27,7.5);n=U([lu,ciel(al,150,ROND,lu.buffer(1),(.25,.75))]);P=crete(-52,52,-6,28,al,5);n=terre(n,P);n=U([n,ombre_mont(P,al,ep=.35)]);v=U([sapin(x,yde(c1,x)-1,al.uniform(8,16),al) for x in np.arange(-46,47,4.4)]);n=U([n-v.buffer(.5),v]);n=terre(n,c1)
    for c,X,w in((c2,(-33,-19,-4,12,28),11),(c3,(-24,-1,25),15)):
        for x in X:
            f,b=maison(x,yde(c,x)-1,w,w*.62,al);fu=U([C(x+w*.27+k*.9,yde(c,x)+w*1.25+k*2.2,.7+k*.35) for k in range(4)]);n=U([n-f.buffer(.7),b,dedans(fu,.4)])
        sa=U([sapin(x,yde(c,x)-1,w*al.uniform(.9,1.5),al) for x in(X[0]-w*.95,X[0]+w*.68,X[-1]+w*.95)]);n=U([n-sa.buffer(.5),sa]);n=terre(n,c,.8)
    for x in np.arange(-44,45,2.2):
        for y in(-37,-40.5,-44):
            if al.random()<.5:n=U([n,ln([(x,y+al.uniform(-1,1)),(x+al.uniform(1,3),y)],.4)])
    return rond(n)
@mod('motard','Balade à moto','paysages2')
def _():
    al=random.Random(6);so=soleil_raye(0,8,30,9);P=crete(-52,52,-12,20,al,7);m=sous(P);n=(so-m.buffer(.7));n=U([n,m-ombre_mont(P,al,pas=1.2,ep=.5)]);n=n-box(-60,-60,60,-13);s,b=pose('moto',25,0);s=mv(A.translate(s,0,-s.bounds[1]),0,-23.4);b2=dessin('moto')[1];b=mv(A.translate(b,0,-b.bounds[1]),0,-23.4)
    ro=box(-60,-60,60,-14);t=U([box(x,-34,x+9,-32.6) for x in np.arange(-50,50,15)]+[box(-60,-15,60,-14),box(-60,-46,60,-42)]);n=U([n,U([raies(ro,1.25,.42,-46,-14)])-U([box(x-1,-35,x+10,-31.6) for x in np.arange(-50,50,15)]),t]);oi=U([ln([(x-2.4*k,y+k),(x-1.1*k,y+1.5*k),(x,y),(x+1.1*k,y+1.5*k),(x+2.4*k,y+k)],.5) for x,y,k in((-34,30,1),(-28,34,.7),(33,33,.9))])
    return rond(U([n-s.buffer(1.3),b,oi]))
@mod('montgolf','Montgolfières','paysages2')
def _():
    al=random.Random(8);P=crete(-52,52,-26,20,al,6);n=ombre_mont(P,al);n=U([n,ln(P,.6),raies(box(-60,-20,60,60)-sous(P).buffer(.6),3.2,lambda y:max(.12,.45-.007*(y+20)))]);v=U([sapin(x,-37+al.uniform(-1,1),al.uniform(9,17),al) for x in np.arange(-47,48,3.6)]);n=U([n-v.buffer(.5),v,box(-60,-60,60,-36)])
    def bal(x,y,r,st):
        e=Polygon(bez((-r*.22,-r*1.32),(-r*.9,-r*.7),(-r*1.25,r*.95),(0,r))+bez((0,r),(r*1.25,r*.95),(r*.9,-r*.7),(r*.22,-r*1.32))).buffer(0);g=[]
        for k in range(7):
            a=(k-3)/3.5;b=(k-2)/3.5;f=lambda q:[(A.translate(Point(0,0),0,0).x+xx*q,yy) for xx,yy in e.exterior.coords if xx>=-.001];
            L=sorted([(yy,xx) for xx,yy in e.exterior.coords if xx>=-.001]);z=Polygon([(q*a,p) for p,q in L]+[(q*b,p) for p,q in L[::-1]]).buffer(0)
            g.append(z if (k%2==0)==(st%2==0) else raies(z,1.5,.45) if st>1 else V)
        na=box(-r*.2,-r*1.95,r*.2,-r*1.62);c=U([ln([(s*r*.2,-r*1.32),(s*r*.18,-r*1.64)],.35) for s in(-1,1)]);q=U([U(g).intersection(e),dedans(e,.6),ln([(-r*1.0,0),(r*1.0,0)],.01),na,c]);return mv(U([e,na,c]),x,y),mv(q,x,y)
    for x,y,r,st in((-16,16,15,0),(20,24,9.5,1),(27,-3,6.5,2),(-34,-5,5.4,3),(4,36,4.6,3)):f,b=bal(x,y,r,st);n=U([n-f.buffer(1),b])
    return rond(n)
@mod('train','Train de montagne','paysages2')
def _():
    al=random.Random(5);so=C(22,25,9);P=crete(-52,52,-4,32,al,5);n=U([raies(ROND-so.buffer(1),2.2,.35),dedans(so,.7)]);n=U([terre(n,P),ombre_mont(P,al)]);v=U([sapin(x,-10+al.uniform(-1,1),al.uniform(9,18),al) for x in np.arange(-47,48,3.4)]);n=U([n-v.buffer(.5),v]);n=n-box(-60,-60,60,-9)
    # viaduc
    vi=box(-60,-46,60,-9);ar=U([U([C(x,-20,5),box(x-5,-60,x+5,-20)]) for x in np.arange(-49,50,14)]);p=vi-ar;br=U([raies(p.buffer(-.5),2.4,.35)]+[box(x,y,x+.35,y+2.4) for j,y in enumerate(np.arange(-46,-9,2.4)) for x in np.arange(-50+(j%2)*2,50,4)]).intersection(p.buffer(-.5));n=U([n,dedans(p,.7),br,box(-60,-10,60,-8.4),raies(ar.intersection(box(-60,-60,60,-34)),2,.4)])
    s=[];b=[];x=-34
    for k in range(3):q=box(x,-7,x+15,1.6).buffer(.8);w=U([box(x+1.6+i*3.4,-3.4,x+3.8+i*3.4,-.2) for i in range(4)]);r=U([C(x+a,-7.4,1.25) for a in(2.5,5.5,9.5,12.5)]);s.append(U([q,r]));b.append(U([q-w,r]));x+=17.4
    lo=U([box(x,-6.6,x+15,-1),box(x,-6.6,x+6.4,4.4),box(x-.8,4.4,x+7.2,5.6),box(x+11,-1,x+13,3.6),box(x+10.4,3.4,x+13.6,4.6),Polygon([(x+15,-6.6),(x+18.4,-7.6),(x+15,-3.4)])]);r=U([C(x+a,-6.6,2) for a in(3,7.6,12.2)]);w=box(x+1.4,-.4,x+4.8,3);s.append(U([lo,r]));b.append(U([lo-r.buffer(.5)-w,r-U([C(x+a,-6.6,.7) for a in(3,7.6,12.2)])]))
    fu=U([C(x+12-k*4.4,8+k*1.7+al.uniform(-.6,.6),1.7+k*.42) for k in range(9)]);s.append(fu);b.append(dedans(fu,.55));s=U(s);return rond(U([n-s.buffer(.8),U(b)]))
@mod('volcan','Île au volcan','paysages2')
def _():
    al=random.Random(12);vo=Polygon([(-44,-12),(-30,-6),(-16,6),(-7,19),(6,19),(14,7),(30,-6),(46,-12)]);n=U([ciel(al,90,ROND,box(-22,10,22,50))]);nu=U([C(al.gauss(0,1)*(3+k*.9),25+k*1.15,3+k*.22) for k in range(17)]);la=U([Polygon(lisse([(-6,19),(-7,13),(-10,6),(-9,0),(-6,5),(-4,10),(-2,3),(0,-4),(2,5),(3,12),(6,7),(7,13),(5.4,19)],6)).buffer(0)]);n=U([n-nu.buffer(.8),dedans(nu,.7),U([Rg(q,.4,x,y) for x,y,q in((-4,32,3),(5,37,4),(-7,42,3),(1,27,2))]).intersection(nu)])
    n=U([n-vo.buffer(.7),vo-la-raies(vo.buffer(-1.6),2.1,.5,deg=52)-la.buffer(.6)]);et=[ln([(0,21),(a*.55,21+q*.7),(a,21+q)],.4) for a,q in((-10,9),(-6,13),(7,13),(11,9),(3,16))]
    me=[]
    for i,y in enumerate(np.arange(-14,-47,-2.3)):
        P=onde(y,.6+i*.05,10+i*.8,al.uniform(0,6));x=-50
        while x<50:L=al.uniform(8,26);me.append(ln([p for p in P if x<=p[0]<=x+L] or P[:2],.5+.02*i));x+=L+al.uniform(1.4,4)
    pa=silh('n_palmier',34,-30,-40);pb=A.scale(silh('n_palmier',24,-18,-40),1,1);il=Polygon(bez((-52,-44),(-40,-36),(-22,-36),(-4,-47))+[(-4,-60),(-52,-60)]).buffer(0);f=U([pa,il]);n=U([n-box(-60,-60,60,-12.6),U(me)]);return rond(U([n-f.buffer(.9),f,*[e-nu.buffer(.5) for e in et]]))
@mod('saturne','Voyage vers Saturne','paysages2')
def _():
    al=random.Random(15);g=C(7,9,17);an=rot(A.scale(C(0,0,1),32,8.6),18);tr=rot(A.scale(C(0,0,1),20.5,4.4),18);an=mv(an,7,9);tr=mv(tr,7,9);ann=an-tr;av=rot(mv(box(-60,-60,60,0),7,9),18,(7,9));gl=U([dedans(g,.7),U([ln([(-40,y+9),(60,y+9)],w) for y,w in((-13,.9),(-10.4,2),(-6.4,.6),(-3.6,1.4),(1,.7),(4,2.6),(8.6,.8),(12,1.6))])]);gl=rot(gl,18,(7,9)).intersection(g);rl=U([dedans(ann,.6)]+[dedans(mv(rot(A.scale(C(0,0,1),a,b),18),7,9),.5) for a,b in((28.6,7.4),(25.6,6.2),(23.6,5.4))])
    ca=U([ann.intersection(av),ann-g]);n=U([gl-ann.intersection(av).buffer(.6),rl.intersection(ca)]);et=ciel(al,150,ROND,U([g,an]));et=U([et,ciel(random.Random(16),60,ROND,U([g,an,box(-50,-60,50,-20)]))]);so=Polygon([(-60,-30)]+[(x,-31+2.4*math.sin(x*.13)+1.3*math.sin(x*.31+1)) for x in np.linspace(-52,52,120)]+[(60,-30),(60,-60),(-60,-60)]).buffer(0);cr=U([mv(A.scale(C(0,0,1),a,b),x,y) for x,y,a,b in((-20,-37,7,2.1),(12,-41,10,2.6),(30,-35,4.6,1.4),(-4,-35.4,3,.9))]);so2=so-dedans(cr,.7)
    s,b=dessin('n_fusee');bb_=s.bounds;f=lambda m,q=17/(bb_[3]-bb_[1]):mv(sc(mv(m,-(bb_[0]+bb_[2])/2,-(bb_[1]+bb_[3])/2),q),-25,-10);tr=U([ln([(-31-k*1.7,-17-k*1.9),(-32.2-k*1.7,-18.4-k*1.9)],.6) for k in range(5)]);return rond(U([n,et-f(s).buffer(2),so2])-f(s).buffer(1)).union(f(b)).union(tr)
@mod('moulinp','Moulin dans les blés','paysages2')
def _():
    al=random.Random(18);so=C(-18,16,8);c1=colline(-6,2,al);n=U([so,raies(ROND-so.buffer(1.6),2.4,lambda y:max(.12,.5-.008*(y+5)))]);n=terre(n,c1);n=U([n-sous(c1),raies(sous(c1),1.5,.3)]);x=14;y=-14;to=Polygon([(x-9,y),(x+9,y),(x+5.4,y+29),(x-5.4,y+29)]);ca=Polygon(bez((x-6.4,y+29),(x-5.6,y+38),(x+5.6,y+38),(x+6.4,y+29)));br=U([raies(to.buffer(-.6),2.4,.32)]+[box(a,b,a+.32,b+2.4) for j,b in enumerate(np.arange(y,y+30,2.4)) for a in np.arange(x-10+(j%2)*1.8,x+10,3.6)]).intersection(to.buffer(-.6));tw=U([dedans(to,.7),br]);op=U([box(x-2,y,x+2,y+6.4).union(C(x,y+6.4,2)),box(x-1.3,y+15,x+1.3,y+19)])
    m=U([tw-op.buffer(.4),op,ca]);n=U([n-U([to,ca]).buffer(.9),m]);cx,cy=x,y+31;ai=[];am=[]
    for k in range(4):
        q=U([box(-.45,0,.45,26),box(.45,6,5.6,25)-U([box(.9+i*1.6,6.5+j*3.1,2.1+i*1.6,9.1+j*3.1) for i in range(3) for j in range(6)])]);ai.append(mv(rot(q,20+90*k),cx,cy));am.append(mv(rot(box(-.6,0,5.7,26),20+90*k),cx,cy))
    n=U([n-U(am).buffer(.7),*ai,C(cx,cy,1.6)]);bl=[];ma=[]
    for r,(yb,h,e) in enumerate(((-20,9,2.1),(-30,14,2.8),(-41,19,3.6))):
        g=[]
        for a in np.arange(-48,49,e):
            a+=al.uniform(-.5,.5);t=al.uniform(-2,2);H=h*al.uniform(.8,1.1);g.append(ln(bez((a,yb-10),(a,yb),(a+t*.3,yb+H*.6),(a+t,yb+H),10),.35+.1*r));
            for i in range(5):
                for s_ in(-1,1):g.append(mv(rot(pet(0,h*.17,h*.075,'lotus'),-s_*28-t*2),a+t*(.72+.07*i),yb+H*(.72+.07*i)))
        g=U(g);n=U([n-g.buffer(.45),g])
    return rond(n)
@mod('baleinem','Baleine sous la lune','paysages2')
def _():
    al=random.Random(4);lu=C(10,16,17);n=U([raies(ROND-lu.buffer(1),1.6,.6),dedans(lu,.6)]);n=U([n]+[Rg(r,.4,x,y) for x,y,r in((16,22,3),(4,12,2.2),(18,10,1.7))]);b=Polygon(lisse([(-30,-15),(-31,-4),(-27,9),(-19,18),(-9,20),(-4,14),(-6,6),(-3,-3),(4,-10),(9,-16)],12)).buffer(0);na=Polygon(lisse([(-6,2),(4,8),(13,9),(8,2),(-1,-5)],8)).buffer(0);na=mv(rot(na,-10,(0,0)),1,-2);vn=[]
    for k in range(8):vn.append(ln(bez((-28+k*1.6,-16),(-28.6+k*1.9,-4),(-24+k*2,8-k*.6),(-15+k*1.5,16.4-k*1.6)),.45))
    ba=U([b-(U(vn).intersection(Polygon([(-34,-16),(-34,12),(-14,20),(-20,2),(-14,-16)]))),]);oe=C(-12,7,.9);co=U([b,na]);n=n-co.buffer(1);w=U([ba-na.buffer(.6)-oe,na-U([ln([(1+k*2,1),(8+k*1.4,6)],.4) for k in range(3)])]);ec=[]
    for x0 in(-30,9):
        for k in range(9):a=math.radians(50+k*10);r=al.uniform(5,12);ec.append(C(x0+r*math.cos(a)*(1 if x0>0 else -1),-15+r*math.sin(a),al.uniform(.4,1.1)))
    n=U([n,w]);
    for i,y in enumerate((-15,-20,-26,-33,-41)):
        l=13+i*2.4;a=1.9+i*.35;ph=al.uniform(0,6);P=[(q,y+a*(abs(math.sin(pi*(q+ph*5)/l))**.7*1.5-1)) for q in np.linspace(-52,52,320)];d=sous(P);n=U([n-d.buffer(.5),ln(P,1),U([ln([(p[0],p[1]-t) for p in P],.42) for t in(1.5,2.9,4.2)])])
    return rond(U([n]+[e-lu if 0 else e for e in ec]))
@mod('villenuit','Ville la nuit','paysages2')
def _():
    al=random.Random(22);lu=C(-15,24,9);n=U([lu,ciel(al,110,ROND,lu.buffer(2))]);y0=-14
    for r in range(3):
        x=-50;q=[];w=[]
        while x<50:
            L=al.uniform(5,11);h=(38-r*11)*al.uniform(.45,1);b=box(x,y0,x+L,y0+h);z=[b]
            t=al.random()
            if t<.25:z.append(Polygon([(x,y0+h),(x+L/2,y0+h+L*.6),(x+L,y0+h)]))
            elif t<.45:z+=[box(x+L*.25,y0+h,x+L*.75,y0+h+2.4),box(x+L/2-.25,y0+h,x+L/2+.25,y0+h+8)]
            z=U(z);q.append(z);w+= [box(x+1+i*1.9,y0+1.6+j*2.6,x+2+i*1.9,y0+3.1+j*2.6) for i in range(int((L-1)/1.9)) for j in range(int((h-2)/2.6)) if al.random()<.62];x+=L+al.uniform(-.2,.6)
        f=U(q);b=f-U(w) if r==2 else U([dedans(f,.45),raies(f.buffer(-.5),1.25,.5 if r else .3,deg=90)-U(w).buffer(.35),U(w)]) if r else U([dedans(f,.4),raies(f.buffer(-.4),1.5,.32)]);n=U([n-f.buffer(.7),b])
    eau=[]
    for y in np.arange(-16.4,-46,-1.6):
        x=-50
        while x<50:L=al.uniform(3,14);(eau.append(ln([(x,y),(x+L,y)],al.choice([.4,.6,.85]))) if al.random()<.62 else 0);x+=L+al.uniform(1,3)
    return rond(U([n-box(-60,-60,60,y0-.8),box(-60,y0-1,60,y0+.6),*eau]))
@mod('loup','Loup hurlant','paysages2')
def _():
    al=random.Random(31);lu=C(3,10,27);n=U([raies(ROND-lu.buffer(1.1),1.6,.6),dedans(lu,.6)]+[Rg(r,.4,x,y) for x,y,r in((14,20,4),(-9,22,2.6),(20,4,2.4),(8,29,2))])
    l=Polygon(lisse([(-22,-27),(-20,-18),(-15,-10),(-8,-3),(-3,5),(0,12),(-3,14.5),(-2.4,17),(1.4,16.4),(4,18.4),(9,26),(13,33),(15,33.6),(14.6,30.6),(13.4,28),(16.6,29.8),(17.6,28.4),(14.4,24),(12.4,18),(11.6,10),(11.4,2),(9.6,-6),(9.4,-14),(10.6,-22),(13.6,-26),(8,-27),(5.6,-20),(3.4,-13),(-1,-14),(-3,-20),(2,-25.6),(1,-27)],6)).buffer(0);qu=Polygon(lisse([(-18,-25),(-26,-26),(-33,-22),(-37,-15),(-31,-18),(-25,-19.6),(-18,-19)],8)).buffer(0);l=U([l,qu]);po=U([ln([(x,y),(x+dx,y+dy)],.4) for x,y,dx,dy in((-12,-9,3,4),(-9,-9,3,4),(-5,-2,2.6,4.4),(-2,-3,2.4,4.6),(1,5,1.6,4.4),(4,4,1.4,4.6),(6,12,1.4,4),(-15,-15,3,3.4),(-11,-16,3,3.6),(3,-4,1.4,4),(6,-3,1,4))])
    ro=Polygon([(-60,-60),(-60,-33),(-40,-29),(-30,-27.6),(-10,-26.6),(16,-26),(24,-28),(30,-36),(38,-38),(60,-42),(60,-60)]);v=U([sapin(x,y,h,al,.36) for x,y,h in((-41,-32,34),(-45,-34,46),(35,-39,30),(42,-41,42),(28,-37,17))]);n=n-U([l,ro,v]).buffer(1);return rond(U([n,l-po,ro-raies(ro.buffer(-1.4),2.6,.4,deg=24),v]))
# ---- motifs répétés, suite
pave('p_ecailles','Écailles de sirène',lambda:ecaille(-66,66,-56,56,5.4,.6,0))
def _hexa():
    s=6.4;o=[]
    for i in range(-14,15):
        for j in range(-12,13):
            x=s*math.sqrt(3)*(i+(j%2)/2);y=s*1.5*j
            if abs(x)>70 or abs(y)>58:continue
            h=lambda r:Polygon([(x+r*math.cos(pi/6+k*pi/3),y+r*math.sin(pi/6+k*pi/3)) for k in range(6)]);o+=[h(s*.93)-h(s*.8),h(s*.62)-h(s*.5) if (i-j)%3 else h(s*.55)]
    return U(o)
pave('p_ruche','Nid d\'abeille',_hexa)
def _pdp():
    u=1.45;o=[]
    for i in range(-46,46):
        for j in range(-38,38):
            if ((i%8<4) if (i+j)%4<2 else (j%8<4)):o.append(box(i*u,j*u,(i+1)*u+.01,(j+1)*u+.01))
    return U(o).buffer(.02).buffer(-.12,join_style=2)
pave('p_poule','Pied-de-poule',_pdp)
def _los():
    o=[];w,h=11,15.5
    for i in range(-14,15):
        for j in range(-8,9):
            x=i*w/2;y=(j+(i%2)/2)*h
            for k,e in((.94,.55),(.74,.4),(.52,.4)):p=Polygon([(x,y-h/2*k),(x+w/2*k,y),(x,y+h/2*k),(x-w/2*k,y)]);o.append(dedans(p,e))
            o.append(Polygon([(x,y-h/2*.28),(x+w/2*.28,y),(x,y+h/2*.28),(x-w/2*.28,y)]))
    return U(o)
pave('p_losange','Losanges Art déco',_los)
pave('p_cercles','Cercles entrelacés',lambda:U([U([Rg(7.6,.6,x,y),Rg(6.5,.35,x,y)]) for x in np.arange(-76,77,7.6) for y in np.arange(-60.8,61,7.6)]))
def _bri():
    al=random.Random(2);o=[]
    for j,y in enumerate(np.arange(-54,54,6)):
        for x in np.arange(-78+(j%2)*7,78,14):
            b=box(x+.45,y+.45,x+13.55,y+5.55).buffer(-.5).buffer(.5);t=al.random();o.append(U([dedans(b,.45),raies(b.buffer(-.9),1.1,.4) if t<.35 else raies(b.buffer(-.9),1.3,.35,deg=50) if t<.6 else U([C(al.uniform(x+2,x+12),al.uniform(y+1.6,y+4.4),.3) for _ in range(6)]) if t<.85 else b]))
    return U(o)
pave('p_briques','Mur de briques',_bri)
def _gre():
    s=2.05;o=[];q=[(0,0),(0,6),(6,6),(6,1.5),(2.6,1.5),(2.6,4),(4.3,4)];
    for j in range(-5,6):
        y=j*s*9.6;L=[]
        for i in range(-8,9):L.append(ln([(x*s+i*s*8,yy*s+y-6) for x,yy in[(0,0),(0,6),(6,6),(6,1.6),(2.4,1.6),(2.4,4),(4.2,4)]],s*.8,3));L.append(ln([(i*s*8,y-6),(i*s*8-2*s,y-6),(i*s*8-2*s,y-6)],s*.8,3))
        o+=L+[box(-80,y-6-s*1.9,80,y-6-s*1.3),box(-80,y-6+7.1*s,80,y-6+7.5*s)]
    return U(o)
pave('p_grecque','Frise grecque',_gre)
def _eco():
    o=[];
    for a in(0,90):
        L=[]
        for x in np.arange(-88,89,22):
            for d,w in((0,5),(4.6,1),(7,1),(-4.6,1),(-7,1),(11,2.6)):L.append(box(x+d-w/2,-90,x+d+w/2,90))
        b=U(L);o.append(rot(raies(b,1.15,.55,-110,110,45),a))
    return U(o)
pave('p_ecossais','Tissu écossais',_eco)
def _semi(f,pas=11,al=None):
    def g():
        r=random.Random(5);return U([mv(rot(f((i+j)%3),r.uniform(-18,18)),i*pas+(j%2)*pas/2,j*pas*.86) for i in range(-7,8) for j in range(-7,8)])
    return g
pave('p_coeurs','Semis de cœurs',_semi(lambda k:mv(garni(pet(0,7.4,7.4,'coeur'),['plein','double','hachure'][k],.45),0,-3.7)))
pave('p_flocons','Semis de flocons',_semi(lambda k:sc(tour(U([ln([(0,0),(0,5)],.6)]+[ln([(0,y),(s*l*.87,y+l*.5)],.45) for y,l in(((1.8,1.5),(3.2,1.4)),((2.4,2.1),),((1.5,1),(2.6,1.3),(3.7,.9)))[k] for s in(-1,1)]),6),.95)))
pave('p_fleurs','Semis de fleurs',_semi(lambda k:U([tour(garni(pet(1.3,5,3.3 if k else 2.6,'rond'),['plein','nervure','oeil'][k],.4),[8,6,6][k]),C(0,0,.9)])))
pave('p_pattes','Semis de pattes',_semi(lambda k:sc(U([Polygon(lisse([(0,-2.4),(2.6,-3),(3,-1),(1.4,1.2),(0,1.8),(-1.4,1.2),(-3,-1),(-2.6,-3)],8)).buffer(0)]+[mv(rot(A.scale(C(0,0,1),.95,1.35),a),x,y) for x,y,a in((-3.6,1.4,24),(-1.4,3.8,8),(1.4,3.8,-8),(3.6,1.4,-24))]),.92)))
def _tri():
    al=random.Random(9);s=13;h=s*math.sqrt(3)/2;o=[]
    for j in range(-6,6):
        for i in range(-13,14):
            x=i*s/2;y=j*h;u=(i+j)%2;p=Polygon([(x-s/2,y),(x+s/2,y),(x,y+h)] if u else[(x-s/2,y+h),(x+s/2,y+h),(x,y)]).buffer(-.35,join_style=2);t=al.randrange(5);o.append([p,raies(p,1.2,.45),U([dedans(p,.4),dedans(p.buffer(-1.2,join_style=2),.4),p.buffer(-2.6,join_style=2)]),raies(p,1.2,.45,deg=60),dedans(p,.5)][t])
    return U(o)
pave('p_triangles','Triangles',_tri)
def _plu():
    o=[];r=7.4;L=[]
    for j,y in enumerate(np.arange(62,-66,-r*1.1)):
        for x in np.arange(-74,75,2*r):
            p=mv(rot(pet(0,r*2.5,r*2.3,'rond'),180),x+(j%2)*r,y+r);n=mv(rot(garni(pet(0,r*2.5,r*2.3,'rond'),'oeil',.5),180),x+(j%2)*r,y+r);L.append((p,n))
    return empile(L[::-1])
pave('p_paon','Plumes de paon',_plu)
# ---- fleurs
def fleur(cs,coeur):
    P=Pile();P.anneau(coeur[0],coeur[1])
    for r0,r1,w,n,f,st,d in cs:p=pet(r0,r1,w,f);P.couronne(p,garni(p,st,.45),n,d*180/n)
    return P.n
@mod('f_tournesol','Grand tournesol','fleurs')
def _():
    o=[Rg(17.6,.7)];g=pi*(3-math.sqrt(5))
    for i in range(1,230):
        r=1.15*math.sqrt(i)
        if r>16.4:break
        t=i*g;o.append(C(r*math.sin(t),r*math.cos(t),.22+.024*r))
    return fleur([(14,39,10.5,22,'lotus','nervure',0),(14,49.6,11,22,'lotus','nervure',1)],(18,U(o)))
@mod('f_dahlia','Dahlia','fleurs')
def _():return fleur([(1.6+k*3.6,8+k*5.2,4.4+k*1.05,12+4*(k//3)*2,'pointe' if k%2 else 'lotus','nervure' if k>3 else 'double' if k>1 else 'plein',k%2) for k in range(9)],(2,C(0,0,2)))
@mod('f_marguerite','Marguerite','fleurs')
def _():return fleur([(8,42,8.4,20,'goutte','hachure',0),(8,49.6,8.4,20,'goutte','nervure',1)],(11,U([Rg(10.6,.7)]+[C(r*math.sin(a+r),r*math.cos(a+r),.6) for r in(2.2,4.6,7,9) for a in np.arange(0,2*pi,2*pi/int(r*3))]+[C(0,0,.7)])))
@mod('f_hibiscus','Hibiscus','fleurs')
def _():
    p=Polygon(lisse([(0,3),(9,10),(18,22),(21,34),(17,43),(9,45),(5,49),(0,45.6),(-5,49),(-9,45),(-17,43),(-21,34),(-18,22),(-9,10)],10)).buffer(0);i=p.buffer(-1.6);v=U([ln(bez((0,4),(a*.25,16),(a*.8,28),(a*1.25,41)),.5) for a in(-13,-9,-5,0,5,9,13)]);n=U([dedans(p,.8),v.intersection(i),ln([(0,3),(0,20)],1.4)]);L=[(rot(p,-72*k),rot(n,-72*k)) for k in range(5)];n=U([b-L[i-1][0].buffer(.12) for i,(a,b) in enumerate(L)]);st=U([ln(bez((0,0),(4,8),(10,14),(17,20)),2.2)]+[C(8+k*1.7+s*2.4*.7,12.2+k*1.5-s*2.4,.85) for k in range(6) for s in(-1,1)]+[C(18.6+a,21.6+b,1) for a,b in((0,0),(2,.6),(.6,2.2),(-1.4,1.6))]);return U([n-U([st,C(0,0,3.4)]).buffer(.7),st,C(0,0,2.7)])
@mod('f_rose','Rose ouverte','fleurs')
def _():
    al=random.Random(3);L=[]
    for k in range(28):
        r=3+k*1.55;a=k*137.5;w=7+k*1.15;q=Polygon(lisse([(-w,r*.1),(-w*.9,r*.66),(-w*.45,r*1.0),(0,r*1.07),(w*.45,r*.98),(w*.95,r*.62),(w,r*.1),(0,-r*.2)],8)).buffer(0);h=[ln([(x,r*.35),(x*1.12,r*(.68+.12*math.cos(x)))],.36) for x in np.arange(-w*.6,w*.61,max(1.5,w*.11))];n=U([dedans(q,.75),dedans(q.buffer(-1.5),.32) if k>5 else V,U(h).intersection(q.buffer(-1.6)) if k>3 else V]);L.append((rot(q,a),rot(n,a)))
    fe=[(rot(pet(26,49.8,17,'lotus'),x),rot(garni(pet(26,49.8,17,'lotus'),'nervure',.55),x)) for x in(20,92,164,236,308)];return empile(fe+L[::-1])
@mod('f_bouquet','Couronne de fleurs','fleurs')
def _():
    al=random.Random(8);L=[]
    for i in range(84):t=2*pi*i/84;z=al.uniform(10,14);p=pet(0,z,z*.42,'lotus');s=al.choice([-1,1]);q=lambda g:mv(rot(g,-math.degrees(t)+90+s*al2),35*math.sin(t),35*math.cos(t));al2=al.uniform(25,75);L.append((q(p),q(garni(p,al.choice(['nervure','plein','nervure','double']),.42))))
    for i in range(12):
        t=2*pi*i/12+.1;r=[9.6,6,7.6][i%3];P=Pile();P.anneau(r*.2,C(0,0,r*.2)-tour(C(0,r*.1,r*.035),5));f=['rond','lotus','coeur'][i%3];p=pet(r*.12,r*.62,r*.44,f);P.couronne(p,garni(p,'hachure',.36),8);p=pet(r*.2,r,r*.58,f);P.couronne(p,garni(p,'nervure',.42),8,22.5);L.append((mv(P.v,35*math.sin(t),35*math.cos(t)),mv(P.n,35*math.sin(t),35*math.cos(t))))
    return empile(L)
@mod('f_branche','Branche de cerisier','fleurs')
def _():
    al=random.Random(4);b=[];fl=[]
    def br(P,w0,w1):q=lisse(P,14,False);return U([LineString([a,c]).buffer(w0+(w1-w0)*k/len(q),6) for k,(a,c) in enumerate(zip(q,q[1:]))]),q
    for P,w0,w1 in(([(-62,-38),(-40,-24),(-16,-14),(10,-8),(36,8),(58,30)],2.6,.6),([(-34,-21),(-24,-2),(-20,16),(-8,34)],1.6,.4),([(8,-8.6),(16,10),(14,26),(24,42)],1.4,.4),([(-14,-13),(2,-26),(22,-34),(40,-34)],1.4,.4),([(-46,-27),(-52,-10),(-46,6)],1.3,.4)):
        g,q=br(P,w0,w1);b.append(g);fl+=[q[i] for i in range(12,len(q),13)]+[q[-1]]
    L=[(U(b).buffer(.1),U(b)-U([mv(rot(ln([(-2,0),(2,0)],.3),30),x,y) for x,y in fl]))]
    for x,y in fl:
        if al.random()<.3:p=mv(rot(garni(pet(0,5,3,'rond'),'plein',.45),al.uniform(-60,60)),x,y);L.append((p.convex_hull,p));continue
        r=al.uniform(5,8.4);x+=al.uniform(-2.5,2.5);y+=al.uniform(-2,3);p=Polygon([q if 1 else q for q in pet(r*.08,r,r*.82,'coeur').exterior.coords]).buffer(0);P=Pile();P.anneau(r*.13,C(0,0,r*.13));sti=U([tour(ln([(0,r*.1),(0,r*.46)],.32),10),tour(C(0,r*.5,.42),10)]);f=tour(p,5);n=tour(dedans(p,.5),5);a=al.uniform(0,72);L.append((mv(rot(f,a),x,y),mv(rot(U([n-sti.buffer(.2),sti,C(0,0,r*.13)]),a),x,y)))
    pe=[]
    for _ in range(12):pe.append(mv(rot(dedans(pet(0,3.2,2.6,'coeur'),.4),al.uniform(0,360)),al.uniform(-50,55),al.uniform(-48,46)))
    n=empile(L);f=U([a for a,c in L]).buffer(1);return U([n]+[p for p in pe if not f.intersects(p)])
@mod('f_lavande','Brins de lavande','fleurs')
def _():
    al=random.Random(5);L=[]
    for i,(x,a,h) in enumerate(((-15,20,84),(-9,11,94),(-3,3,100),(4,-5,96),(10,-13,90),(16,-22,82))):
        g=[ln(bez((0,-46),(0,-20),(0,0),(0,h-52)),.8)];y0=h-52
        for k in range(11):
            y=y0-k*3.1;w=.55+.5*math.sin(pi*min(1,(k+1.5)/9))
            for s in(-1,1):g+=[mv(rot(garni(pet(0,5.2*w+1,3.2*w+.5,'rond'),'plein' if k%2 else 'double',.38),-s*52),0,y)]
        g.append(mv(garni(pet(0,4,2.4,'lotus'),'plein',.4),0,y0));
        for s in(-1,1):g.append(mv(rot(garni(pet(0,15,2.8,'lotus'),'double',.4),s*20),0,-36+i*1.7))
        q=rot(U(g),a,(0,-30));L.append((q.buffer(.35),q))
    n=empile(L);r=Polygon(bez((-7,-27),(-3,-25),(3,-25),(7,-27))+bez((7,-31),(3,-29),(-3,-29),(-7,-31))).buffer(0);no=U([mv(rot(garni(pet(0,13,8,'rond'),'double',.6),s*78),0,-28.6) for s in(-1,1)]+[mv(rot(garni(pet(0,17,4,'goutte'),'vide',.6),180+s*22),0,-28.6) for s in(-1,1)]+[C(0,-28.6,2.2)]);nz=U([mv(rot(pet(0,13,8,'rond'),s*78),0,-28.6) for s in(-1,1)]+[mv(rot(pet(0,17,4,'goutte'),180+s*22),0,-28.6) for s in(-1,1)]);return U([n-U([nz,r]).buffer(.6),r-nz.buffer(.4),no])
# ---- cadres, suite
@mod('c_corde','Cadre en corde','cadres2')
def _():
    W,H=70,46;b=box(-W,-H,W,H).buffer(-12).buffer(12);l=b.buffer(-3).exterior;n=round(l.length/4.7);o=[]
    g=Polygon(lisse([(-3.6,-1.4),(-1.2,-1.8),(1.8,-.5),(3.6,1.4),(1.2,1.8),(-1.8,.5)],6))
    for i in range(n):p=l.interpolate(i/n,normalized=True);q=l.interpolate((i/n+.002)%1,normalized=True);o.append(mv(rot(g,math.degrees(math.atan2(q.y-p.y,q.x-p.x))+28),p.x,p.y))
    an=silh('n_ancre',17,0,0);an=cale(an,17);no=U([mv(an,0,-H+3)]);return U([U(o)-an.minimum_rotated_rectangle.buffer(1) if 0 else U(o)-mv(C(0,0,11.4),0,-H+3),dedans(b.buffer(-7),.6)-mv(C(0,0,11.4),0,-H+3),no,mv(Rg(10.4,.8),0,-H+3)])
@mod('c_ecusson','Écusson','cadres2')
def _():
    f=lambda k:Polygon(bez((-44*k,38*k),(-26*k,33*k),(-12*k,40*k),(0,46*k))+bez((0,46*k),(12*k,40*k),(26*k,33*k),(44*k,38*k))+bez((44*k,38*k),(48*k,-6*k),(30*k,-36*k),(0,-54*k))+bez((0,-54*k),(-30*k,-36*k),(-48*k,-6*k),(-44*k,38*k))).buffer(0)
    a=f(1);r=[mv(etoile(0,0,3.6,5,.42),x,y) for x,y in((-12,28),(0,31),(12,28))];L=[]
    for s in(-1,1):
        for i in range(8):
            t=math.radians(200+i*9.4);x,y=30*math.cos(t)*1,30*math.sin(t)-2
            for c in(-1,1):p=pet(0,8.4,3.4,'lotus');q=lambda g:mv(rot(g,s*(math.degrees(t)-180+0)+s*0+c*28+(0 if s==1 else 0)),-s*x*-1,y);
    return U([dedans(a,1.8),dedans(a.buffer(-2.9),.5),dedans(a.buffer(-4.2),.5),*r,mv(garni(tour(pet(1,6.4,3.4,'lotus'),1),'plein',.45),0,0) if 0 else V,mv(U([tour(garni(pet(1.2,6.6,3.6,'lotus'),'plein',.45),8),C(0,0,1)]),0,-34),ln([(-24,20),(24,20)],.6),ln([(-20,-22),(20,-22)],.6)]+[C(s*27,20,.8) for s in(-1,1)]+[C(s*23,-22,.8) for s in(-1,1)])
@mod('c_ruban','Ruban à message','cadres2')
def _():
    c=lambda x,y:(x,y-(x/60)**2*13);ce=Polygon([c(x,12) for x in np.linspace(-50,50,60)]+[c(x,-12) for x in np.linspace(50,-50,60)]);o=[dedans(ce,1),dedans(ce.buffer(-2),.4)];m=[ce]
    for s in(-1,1):
        q=Polygon([(s*40,-14),(s*72,-22),(s*66,-32),(s*74,-43),(s*41,-34)]);pl=Polygon([(s*50,c(50,-12)[1]),(s*40,c(40,-12)[1]),(s*41,-14-14)]);q=q-ce.buffer(.5);o+=[dedans(q,1),raies(q.buffer(-1.8),1.8,.4,deg=s*14),pl-ce]
    for s in(-1,1):o.append(mv(etoile(0,0,3.2,5,.42),s*44,c(44,0)[1]))
    la=[]
    for s in(-1,1):
        for i in range(9):
            t=i/8;x=s*(6+34*t);y=22-(x/60)**2*13-4*0
            for d in(-1,1):p=pet(0,8*(1-.4*t),3.3*(1-.3*t),'lotus');la.append(mv(rot(garni(p,'nervure' if d==1 else 'plein',.4),-s*90+s*8+d*30),x,y))
    return U(o+la+[C(0,22,2),tour(C(0,0,0.01),1)])
@mod('c_houx','Cadre de houx','cadres2')
def _():
    h=Polygon([(0,0)]+[(2.4 if k%2 else 4.8,1.4+k*1.8) for k in range(8)]+[(0,16.4)]+[(-(2.4 if k%2 else 4.8),1.4+k*1.8) for k in range(7,-1,-1)]).buffer(-.3).buffer(.3);L=[]
    for a,st in((38,0),(-8,1),(-52,0),(-98,1),(-142,0)):n=U([h-ln([(0,.8),(0,14)],.7)-U([ln([(0,y),(s*3,y+1.6)],.35) for y in(3.6,7,10.4) for s in(-1,1)])]) if st==0 else garni(h,'nervure',.5);L.append((mv(rot(h,a),6,6),mv(rot(n,a),6,6)))
    q=empile(L);ba=[(4,8),(9,8.4),(7,4)];q=U([q-U([C(x,y,3.1) for x,y in ba]),U([C(x,y,2.6)-C(x+.8,y+.8,.65) for x,y in ba])]);f=U([a for a,b in L]+[C(x,y,3.1) for x,y in ba]);W,H=66,42;Q=coin4(q,W,H);F=coin4(f,W,H).buffer(.8);e=U([mv(tour(U([ln([(0,0),(0,3)],.5)]+[ln([(0,1.6),(s*1,2.3)],.4) for s in(-1,1)]),6),x,y) for x,y in((0,H-3),(0,-H+3))]);k=e.buffer(1.6);return U([dedans(box(-W+3,-H+3,W-3,H-3),.9)-F-k,dedans(box(-W+6,-H+6,W-6,H-6),.35)-F-k,Q,e])
@mod('c_coeur','Cœur fleuri','cadres2')
def _():
    al=random.Random(7);c=mv(pet(0,92,98,'coeur'),0,-48);l=c.buffer(-7).exterior;L=[];n=92
    for i in range(n):
        p=l.interpolate(i/n,normalized=True);q=l.interpolate((i/n+.004)%1,normalized=True);t=math.degrees(math.atan2(q.y-p.y,q.x-p.x))-90;z=al.uniform(9,12);f=pet(0,z,z*.42,'lotus');a=t+(30 if i%2 else -30)+(180 if i%5==0 else 0);L.append((mv(rot(f,a),p.x,p.y),mv(rot(garni(f,['nervure','plein','nervure','double'][i%4],.42),a),p.x,p.y)))
    for i in range(12):
        p=l.interpolate((i+.3)/12,normalized=True);r=[8.4,5.4,6.6][i%3];P=Pile();P.anneau(r*.2,C(0,0,r*.2));f=pet(r*.12,r*.62,r*.44,'rond');P.couronne(f,garni(f,'hachure',.36),8);f=pet(r*.2,r,r*.58,'rond');P.couronne(f,garni(f,'nervure',.42),8,22.5);L.append((mv(P.v,p.x,p.y),mv(P.n,p.x,p.y)))
    return empile(L)
@mod('c_etoiles','Cadre étoilé','cadres2')
def _():
    al=random.Random(2);W,H=70,46;b=box(-W,-H,W,H);o=[dedans(b,1.3),dedans(b.buffer(-2.4,join_style=2),.4)];S=[];z=b.buffer(-4.4)-box(-W+17,-H+15,W-17,H-15)
    for r in(4.2,3,2,1.2,.6):
        for _ in range(900):
            x,y=al.uniform(-W,W),al.uniform(-H,H);q=C(x,y,r)
            if z.contains(q) and all(math.hypot(x-a,y-c)>r+d+.7 for a,c,d in S):S.append((x,y,r))
    for x,y,r in S:p=rot(etoile(x,y,r,5,.42),al.uniform(0,72),(x,y));o.append(p if r<2.5 or al.random()<.5 else U([dedans(p,.4),rot(etoile(x,y,r*.4,5,.42),0,(x,y))]))
    return U(o)
@mod('c_atelier','Plaque d\'atelier','cadres2')
def _():
    W,H=70,44;b=box(-W,-H,W,H).buffer(-9).buffer(9);o=[dedans(b,1.6),dedans(b.buffer(-3),.5)];vi=U([U([Rg(3,.7),rot(box(-2.3,-.45,2.3,.45),a)]) and mv(U([Rg(3,.7),rot(box(-2.3,-.45,2.3,.45),a)]),x,y) for x,y,a in((-W+9,H-9,20),(W-9,H-9,70),(-W+9,-H+9,-35),(W-9,-H+9,110))])
    def en(x,y,r,n):return mv(U([tour(Polygon([(-r*.17,r*.8),(-r*.11,r),(r*.11,r),(r*.17,r*.8)]),n),Rg(r*.68,r*.3),Rg(r*.2,r*.12)]+[rot(box(-r*.05,r*.2,r*.05,r*.6),k*60) for k in range(6)]),x,y)
    e=U([en(-13,H-1,11,12),en(4.6,H-3,8,10),en(17,H+1,6,9)]);f=U([C(-13,H-1,12),C(4.6,H-3,9),C(17,H+1,7)]);cl=[silh('n_cleplate',20,0,0),silh('n_marteau',20,0,0)];c=U([mv(cale(cl[0],17),-5,-H+1),mv(A.scale(cale(cl[1],17),-1,1),5,-H+1)]);kc=c.convex_hull.buffer(1);return U([U(o)-f-kc,vi,e,c])
@mod('c_hexa','Cadre géométrique','cadres2')
def _():
    h=lambda r,a=0:Polygon([(r*math.sin(a+k*pi/3),r*math.cos(a+k*pi/3)) for k in range(6)]);o=[dedans(h(50),1.4),dedans(h(47),.4),dedans(h(33),1),dedans(h(31),.4)]
    for k in range(6):
        for i in range(4):
            a,b=[(40*math.sin(j*pi/3),40*math.cos(j*pi/3)) for j in(k,k+1)];x=a[0]+(b[0]-a[0])*(i+.5)/4;y=a[1]+(b[1]-a[1])*(i+.5)/4;g=lambda r:mv(rot(Polygon([(0,r),(r*.75,0),(0,-r),(-r*.75,0)]),-30-60*k),x,y);o+=[dedans(g(5.4),.5),g(3.4) if i%2 else dedans(g(3.4),.5)]
        a=(40*math.sin(k*pi/3),40*math.cos(k*pi/3));o.append(mv(rot(U([Polygon([(0,6),(2.6,0),(0,-6),(-2.6,0)])]),-60*k),*a))
    return U(o)

for k in('baleinem','p_paon','f_rose'):M.pop(k)
# mandalas retenus
for n,g in zip(NM,'01 06 12 13 16 19 20 22 28 30 33 34 36 41 42 44 45 47 48 52 55 56 57 59'.split()):M['g_'+g]=('Mandala '+n,'mandalas2',M['g_'+g][2])
for k in[k for k in M if M[k][1]=='mandalas_essai']:M.pop(k)
if os.environ.get('SERIE')=='3':
    for k in 'lotus soleil plumes coeurs automne'.split():_MB[k]=M[k][2]()
    for k in _DEJA:M.pop(k,0)
    if os.environ.get('PART'):
        a,b=map(int,os.environ['PART'].split('/'))
        for q,k in enumerate(list(M)):
            if q%b!=a:M.pop(k)
