import pickle,json,numpy as np,sys;sys.path.insert(0,'/home/claude/laserfacile/outils')
from scipy.signal import fftconvolve;from PIL import Image,ImageDraw;from shapely import affinity as A
P=pickle.load(open('/tmp/di/p.pkl','rb'));W,H=390,395;K=2;G=1.3
def ras(g,plein=False):
    b=g.buffer(G).simplify(.1);x0,y0,x1,y1=b.bounds;w,h=int((x1-x0)*K)+2,int((y1-y0)*K)+2;im=Image.new('1',(w,h));d=ImageDraw.Draw(im)
    for q in getattr(b,'geoms',[b]):
        d.polygon([((x-x0)*K,(y-y0)*K) for x,y in q.exterior.coords],fill=1)
        for i in q.interiors:d.polygon([((x-x0)*K,(y-y0)*K) for x,y in i.coords],fill=0)
    return np.array(im,dtype=np.float32),x0,y0
ordre=sorted(range(len(P)),key=lambda i:-(P[i]['g'].envelope.area));S=[];pose=[]
NW,NH=int(W*K),int(H*K)
for i in ordre:
    best=None
    for s in range(len(S)+1):
        if s==len(S):S.append(np.zeros((NH,NW),np.float32))
        for a in(0,180,90,270):
            g=A.rotate(P[i]['g'],a,origin=(0,0));m,x0,y0=ras(g)
            bx=g.bounds
            if m.shape[0]>NH+4*G*K or m.shape[1]>NW+4*G*K:continue
            m=m[:NH,:NW] if m.shape[1]>NW or m.shape[0]>NH else m
            f=fftconvolve(S[s],m[::-1,::-1],mode='valid')<.5
            y,x=np.nonzero(f)
            if len(y):
                k=np.argmin(y*1.0+x*.02);c=(y[k]+m.shape[0]*.5,x[k],y[k],a,x0,y0,m)
                if best is None or c[0]<best[0]:best=c
        if best:
            _,x,y,a,x0,y0,m=best;S[s][y:y+m.shape[0],x:x+m.shape[1]]+=m;pose.append((i,s,a,x/K-x0,y/K-y0));break
R=lambda a,p:[p,[-p[1],p[0]],[-p[0],-p[1]],[p[1],-p[0]]][a//90]
F=[[] for _ in S];J=json.load(open('/tmp/di/p.json'))
for i,s,a,dx,dy in pose:
    q=J[i];t=lambda L:[[R(a,p) for p in r] for r in L];F[s].append(dict(p=dict(n=q['n'],cut=t(q['cut']),eng=t(q['eng']),line=t(q['line'])),x=dx,y=dy))
json.dump(F,open('/tmp/di/plaques.json','w'));print(len(S),'plaques',[len(f) for f in F],[round(float(x.mean()),2) for x in S],sum(map(len,F)))
