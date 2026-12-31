# Met les motos de gravures_motos.py et gravures_encre.py sur la page « Beaux modèles à graver ». Lancer : python3 outils/motos_modeles.py
import os,re,json,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,'outils')
exec(compile(open('outils/gravures.py').read().split("if __name__")[0],os.path.abspath('outils/gravures.py'),'exec'))
exec(open('outils/gravures_motos.py').read());exec(open('outils/gravures_encre.py').read())
from PIL import Image,ImageDraw
K=sorted(TOUT,key=lambda k:not k.startswith('g_encre'));L=[]
def plat3(R):
    o=[]
    for r in R:
        a=[];x0=y0=0
        for x,y in r:x,y=round(x*100),round(y*100);a+=[x-x0,y-y0];x0,y0=x,y
        o.append(a)
    return o
for k in K:
    d=TOUT[k];z=U([d.t]+[g for _,g in d.z if g.area>0]);a,b,c,e=z.bounds;q=100/(e-b);mv=lambda g:F.scale(F.translate(g,-(a+c)/2,-(b+e)/2),q,q,origin=(0,0));m='mt_'+k[2:]
    E1=anneaux(mv(d.t.buffer(.02).buffer(-.02)),.03,.08);s=mv(z.buffer(1.2).buffer(-1.2));s=U([Polygon(p.exterior) for p in(s.geoms if hasattr(s,'geoms') else[s]) if p.area>20])
    open(f'commun/md-{m}.js','w').write('(window.MODELES=window.MODELES||{})['+json.dumps(m)+']='+json.dumps([plat3(E1),plat3(anneaux(s,.05,.5))],separators=(',',':'))+';')
    w=(c-a)*q;S4=4;im=Image.new('RGB',(360*S4,270*S4),(241,226,199));D_=ImageDraw.Draw(im);ec=min(336*S4/w,246*S4/100);g=mv(d.t);P=lambda r:[(180*S4+x*ec,135*S4-y*ec) for x,y in r.coords]
    for p in(g.geoms if hasattr(g,'geoms') else[g]):
        ca=Image.new('L',im.size,0);cd=ImageDraw.Draw(ca);cd.polygon(P(p.exterior),fill=255);[cd.polygon(P(i),fill=0) for i in p.interiors if i.length>.3];im.paste((58,33,15),mask=ca)
    im.resize((360,270),Image.LANCZOS).quantize(32).save(f'commun/md-{m}.png');L.append([m,d.l,round(w,1),.3 if 'encre' in k else .5]);print(m,round(w),os.path.getsize(f'commun/md-{m}.js')//1024,'Ko')
p='src/modeles.html';s=open(p).read();s=re.sub(r"\['mt_\w+','(?:[^'\\]|\\.)*',[\d.]+,[\d.]+\],",'',s);a="['Moto et moteurs',[";assert s.count(a)==1
s=s.replace(a,a+''.join("['%s','%s',%s,%s],"%(m,l.replace("'","\\'"),w,f) for m,l,w,f in L));open(p,'w').write(s)
