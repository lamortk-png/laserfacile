# Dessins au trait tirés de la police libre Noto Emoji (Google, licence SIL OFL 1.1) : écrit commun/motifs.js et langues/motifs.txt
# python3 outils/motifs.py chemin/noto-emoji-emoji-600-normal.woff2
import sys,json,os
sys.path.insert(0,os.path.dirname(__file__))
from motifs_liste import L
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,MultiPolygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity
SANS='couple mariee marie ange danseuse casquechantier sirene ogre filante feu'.split()
TE={'noel':'#f4e3d0','x':'#f3e9d6'}
f=TTFont(sys.argv[1]);c=f.getBestCmap();g=f.getGlyphSet()
def anneaux(n):
    p=DecomposingRecordingPen(g);g[n].draw(p);R=[];r=[]
    for o,a in p.value:
        if o=='moveTo':r=[a[0]]
        elif o=='lineTo':r.append(a[0])
        elif o=='qCurveTo':
            a=list(a)
            if a[-1] is None:raise SystemExit('courbe sans point')
            for i in range(len(a)-1):
                q=a[i];e=a[-1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);s=r[-1]
                for k in range(1,9):t=k/8;r.append(((1-t)**2*s[0]+2*t*(1-t)*q[0]+t*t*e[0],(1-t)**2*s[1]+2*t*(1-t)*q[1]+t*t*e[1]))
        elif o in('closePath','endPath'):R.append(r)
    return R
def aire(r):return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))/2
polys=lambda m:[m] if isinstance(m,Polygon) else [p for p in getattr(m,'geoms',[]) if isinstance(p,Polygon)]
def forme(R):
    s=1 if aire(max(R,key=lambda r:abs(aire(r))))>0 else -1;m=Polygon()
    for r in sorted(R,key=lambda r:-abs(aire(r))):
        p=Polygon(r).buffer(0);m=m.union(p) if aire(r)*s>0 else m.difference(p)
    return m
def code(m):
    o=[]
    for p in polys(m):
        p=orient(p)
        for i,r in enumerate([p.exterior,*p.interiors]):
            if abs(Polygon(r).area)<(1.2 if i else .8):continue
            q=[(round(x*10),round(y*10)) for x,y in list(r.coords)[:-1]];d=[];a=(0,0)
            for v in q:
                if v!=a or not d:d+=[v[0]-a[0],v[1]-a[1]]
                a=v
            if len(d)>5:o.append(d)
    return o
O={};T=[]
for k,e,fr,en,de,nl in L:
    if k[2:] in SANS:continue
    m=forme(anneaux(c[ord(e[0])]));b=m.bounds;s=95/(b[3]-b[1]);m=affinity.translate(affinity.scale(m,s,s,origin=(0,0)),-(b[0]+b[2])/2*s,-(b[1]+b[3])/2*s)
    for r in(1.5,3,5,8,12,17,24):
        q=m.buffer(r).buffer(2.4-r)
        if len(polys(q))==1:break
    else:print('en morceaux',k)
    q=unary_union([Polygon(p.exterior) for p in polys(q)]).simplify(.28);w=q.bounds[2]-q.bounds[0];x=(q.bounds[0]+q.bounds[2])/2;y=(q.bounds[1]+q.bounds[3])/2;z=100/(q.bounds[3]-q.bounds[1])
    t=lambda m:affinity.scale(affinity.translate(m,-x,-y),z,z,origin=(0,0))
    O[k]={'l':fr,'w':round(w*z,1),'s':code(t(q)),'e':code(t(m.simplify(.22)))};T.append('|'.join((fr,en,de,nl)))
j=json.dumps(O,ensure_ascii=False,separators=(',',':'))
open('commun/motifs.js','w').write("// Dessins au trait tirés de Noto Emoji, © 2013 Google LLC, licence SIL Open Font License 1.1 (motifs-licence.txt). Fait par outils/motifs.py\n(()=>{const G="+j+";const R=l=>l.map(d=>{const o=[];let x=0,y=0;for(let i=0;i<d.length;i+=2){x+=d[i];y+=d[i+1];o.push([x/10,y/10])}return o});for(const k in G){const a=G[k];let s,e;window.DESSINS[k]={l:a.l,w:a.w,get s(){return s||(s=R(a.s))},get e(){return e||(e=R(a.e))},get z(){return[['#f3e6cf',this.s]]}}}})();\n")
open('langues/motifs.txt','w').write('\n'.join(T)+'\n');print(len(O),'dessins',len(j)//1000,'ko, le plus large',max((v['w'],k) for k,v in O.items()),'le plus lourd',max((len(json.dumps(v)),k) for k,v in O.items()))
