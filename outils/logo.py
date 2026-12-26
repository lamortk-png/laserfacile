from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import math,sys
F=TTFont('outils/ronde.ttf')
if 'fvar' in F:
    from fontTools.varLib.instancer import instantiateVariableFont as iv;F=iv(F,{'wght':700})
gs=F.getGlyphSet();cm=F.getBestCmap();hm=F['hmtx'];U=F['head'].unitsPerEm
def mot(t,x,y,h):
    k=h/U;d=''
    for c in t:
        g=cm[ord(c)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'));gs[g].draw(TransformPen(p,(k,0,0,-k,x,y)));d+=p.getCommands();x+=hm[g][0]*k
    return d,x
def etoile(x,y,R,r,n=8):
    return 'M'+'L'.join(f'{x+(R if i%2==0 else r)*math.sin(i*math.pi/n):.2f} {y-(R if i%2==0 else r)*math.cos(i*math.pi/n):.2f}' for i in range(2*n))+'Z'
# Le i de « facile » est le faisceau ; il découpe la ligne sous le mot
J='#ffb93b'
def et(x,y,R1):return f'<path fill="{J}" d="{etoile(x,y,R1,R1*.42)}"/><path fill="#fff" d="{etoile(x,y,R1*.5,R1*.24)}"/>'
def lig(d,c,w):return f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" d="{d}"/>'
def w(n,s):open('commun/'+n,'w').write(s)
def logo(c1,c2,r):
    a,x1=mot('laser',4,66,64);b,x2=mot('fac',x1,66,64);i=hm[cm[ord('i')]][0]*64/U;c,x3=mot('le',x2+i,66,64);xi=x2+i/2
    return f'<path fill="{c1}" d="{a}"/><path fill="{c2}" d="{b}{c}"/>'+lig(f'M6 84H{xi:.1f}',c1,5)+lig(f'M{xi:.1f} 6V84',r,7)+et(xi,84,14),x3+4,xi
for n,c1,c2,r in[('logo.svg','#14263a','#d92b26','#e3322d'),('logo-clair.svg','#ffffff','#ffc861','#ff5a4f')]:
    g,W,xi=logo(c1,c2,r);w(n,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 100" role="img" aria-label="Laser Facile">{g}</svg>')
w('icone.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect x="2" y="2" width="96" height="96" rx="22" fill="#14263a"/>'+lig('M18 80H50','#fff',8)+lig('M50 14V80','#ff5a4f',11)+et(50,80,19)+'</svg>')
g,W,xi=logo('#ffffff','#ffc861','#ff5a4f')
w('partage.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#1d4a78"/><g transform="translate({600-W*1.5:.1f} 165) scale(3)">{g}</g></svg>')
import cairosvg
for n,o,l in[('icone','icone-180',180),('icone','icone-512',512),('icone','favicon-32',32),('partage','partage',1200)]:cairosvg.svg2png(url='commun/'+n+'.svg',write_to='commun/'+o+'.png',output_width=l)
