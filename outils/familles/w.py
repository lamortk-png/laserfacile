import re
TP=open('/home/claude/laserfacile/src/atelier-noel.html').read().split('<script>\n{')[0]
def page(id,titre,js,extra=''):
    h=TP.replace('Atelier du Père Noël',titre)
    if extra:h=h.replace('<script src="lasers.js">',extra+'<script src="lasers.js">')
    open(f'/home/claude/laserfacile/src/{id}.html','w').write(h+'<script>\n{\n'+js+'\n}\n</script></body></html>\n')
DEB="const{rr,circ,ell,rect,box2,heart,star,text,dessin,diff,union,inter,offset,trait,area,bb,move,rot,eo,draw,svg}=A,PL=VUE3D.plan,EX=[1,0,0],EY=[0,1,0],EZ=[0,0,1],pos=r=>area(r)<0?[...r].reverse():r,alea=g=>()=>{g=(g*1103515245+12345)%2147483648;return g/2147483648},grand=(c,m=0)=>{const g=c.filter(q=>area(q)>0).sort((a,b)=>area(b)-area(a))[0];return g?c.filter(q=>q===g||(area(q)<0&&-area(q)>m&&inter([[...q].reverse()],[g]).length)):[]};\n"
