# Carte du monde simplifiée pour la page « monde » : python3 outils/monde.py countries-50m.json land... Source : Natural Earth (domaine public), par le paquet npm world-atlas (Copyright 2013-2019 Michael Bostock, licence ISC)
import json,sys,math
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union as U
from shapely import set_precision,affinity as F
J=json.load(open(sys.argv[1]));T=J['transform'];A=[]
for a in J['arcs']:
    x=y=0;o=[]
    for dx,dy in a:x+=dx;y+=dy;o.append((x*T['scale'][0]+T['translate'][0],y*T['scale'][1]+T['translate'][1]))
    A.append(o)
def ring(r):
    o=[]
    for i in r:q=A[i] if i>=0 else A[~i][::-1];o+=q if not o else q[1:]
    return o
# projection Robinson
RT=[(1,0),(.9986,.062),(.9954,.124),(.99,.186),(.9822,.248),(.973,.31),(.96,.372),(.9427,.434),(.9216,.4958),(.8962,.5571),(.8679,.6176),(.835,.6769),(.7986,.7346),(.7597,.7903),(.7186,.8435),(.6732,.8936),(.6213,.9394),(.5722,.9761),(.5322,1)]
L0=11
def pj(lo,la):
    lo=(lo-L0+540)%360-180;a=min(abs(la),89.9)/5;i=int(a);f=a-i;x=RT[i][0]+(RT[i+1][0]-RT[i][0])*f;y=RT[i][1]+(RT[i+1][1]-RT[i][1])*f
    return(.8487*x*math.radians(lo)*100,1.3523*y*100*(1 if la>=0 else -1))
cut=L0-180
def deroule(r):
    o=[r[0]]
    for x,y in r[1:]:
        while x-o[-1][0]>180:x-=360
        while x-o[-1][0]<-180:x+=360
        o.append((x,y))
    return o
def geo(g):
    o=[]
    for p in(g['arcs'] if g['type']=='MultiPolygon' else[g['arcs']]):
        q=Polygon(deroule(ring(p[0])),[deroule(ring(r)) for r in p[1:]]).buffer(0)
        for d in(-360,0,360):
            k=F.translate(q,d,0).intersection(box(L0-179.99,-90,L0+179.99,90))
            for a in getattr(k,'geoms',[k]):
                if a.geom_type=='Polygon' and not a.is_empty:o.append(Polygon([pj(*c) for c in a.exterior.coords],[[pj(*c) for c in r.coords] for r in a.interiors]).buffer(0))
    return U(o)
CO={'eu':"Russia Ukraine France Spain Sweden Norway Germany Finland Poland Italy United_Kingdom Romania Belarus Greece Bulgaria Iceland Hungary Portugal Austria Czechia Serbia Ireland Lithuania Latvia Croatia Bosnia_and_Herz. Slovakia Estonia Denmark Netherlands Switzerland Moldova Belgium Albania Macedonia Slovenia Montenegro Kosovo Luxembourg Cyprus N._Cyprus Malta",'am':"Greenland Canada United_States_of_America Mexico Guatemala Honduras Nicaragua Cuba Panama Costa_Rica Dominican_Rep. Haiti Belize El_Salvador Jamaica Puerto_Rico Bahamas Trinidad_and_Tobago",'as2':"Brazil Argentina Peru Colombia Bolivia Venezuela Chile Paraguay Ecuador Guyana Uruguay Suriname Falkland_Is.",'oc':"Australia Papua_New_Guinea New_Zealand New_Caledonia Fiji Solomon_Is. Vanuatu",'af':"Algeria Dem._Rep._Congo Sudan Libya South_Africa Mali Chad Angola Niger Ethiopia Mauritania Egypt Tanzania Nigeria Namibia Mozambique Zambia Morocco S._Sudan Central_African_Rep. Madagascar Botswana Kenya Somalia Cameroon Zimbabwe Congo Côte_d'Ivoire Burkina_Faso Gabon Guinea Uganda Ghana Senegal Tunisia Somaliland Malawi Benin Liberia Sierra_Leone Togo Lesotho Guinea-Bissau Burundi Rwanda Eq._Guinea Djibouti eSwatini Gambia W._Sahara Eritrea"}
CT={n.replace('_',' '):k for k,l in CO.items() for n in l.split()}
FR=json.load(open(sys.argv[2])) # noms : anglais -> [fr,de,nl,continent]
O=[]
for g in J['objects']['countries']['geometries']:
    n=g['properties']['name']
    if n in('Antarctica','Siachen Glacier','Fr. S. Antarctic Lands','S. Geo. and the Is.'):continue
    q=geo(g);q=set_precision(q.simplify(.16),.02).buffer(0);a=[p for p in(q.geoms if hasattr(q,'geoms') else[q]) if p.geom_type=='Polygon' and p.area>.5]
    if not a:continue
    O.append((n,a))
R=[]
for n,a in O:
    from shapely.geometry.polygon import orient
    a=sorted([orient(p) for p in a],key=lambda p:-p.area);R.append([n,CT.get(n,'as'),[[[round(x,1),round(y,1)] for x,y in list(r.coords)[:-1]] for p in a for r in[p.exterior,*[i for i in p.interiors if Polygon(i).area>.6]]]])
R.sort(key=lambda x:-Polygon(x[2][0]).area);t=json.dumps(R,ensure_ascii=False,separators=(',',':'))
open('commun/monde.js','w').write('// Pays du monde, projection Robinson. Données : Natural Earth (domaine public), par world-atlas, Copyright 2013-2019 Michael Bostock, licence ISC\nwindow.MONDE='+t+';\n')
print(len(R),len(t)//1024,'Ko');print([n for n,c,a in R if c=='as'])
