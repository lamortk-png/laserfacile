# Fabrique les images des résultats (vues/<langue>/<outil>.png) et les temps estimés : node construire.js, python3 outils/vues.py, node construire.js
from playwright.sync_api import sync_playwright
from PIL import Image
import json,os,io,sys,time,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));C=json.load(open(R+'/langues/site.json'))['pages'];SANS={'index','infos','conseils','grille-test'};DU={}
PLAT={'modeles','mesures','passages','decalage','dessous','trace-gpx','puzzle','photo','porte-cles','marque-places','plaque-maison','ajustement'}
seul=set(sys.argv[1:]);f=R+'/vues/duree.json'
if seul and os.path.exists(f):DU=json.load(open(f))
# pour les filtres de l'accueil : nombre de plaques, étapes de montage, minute d'arrivée du modèle
IN=json.load(open(R+'/vues/infos.json')) if os.path.exists(R+'/vues/infos.json') else {}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for c in('fr','en','de','nl'):
        os.makedirs(f'{R}/vues/{c}',exist_ok=True);g=b.new_context(viewport={'width':1500,'height':900},locale=c).new_page()
        PG=json.load(open(R+'/langues/pages.json'));SANS|=set(PG);AN={'pg-'+m[0]+'-'+re.sub('^#(des|th)=','',m[1]).split('&')[0]:(m[0],m[1]) for q in PG.values() for s_ in q[c]['s'] if s_[3]=='modeles' for m in s_[4] if m[1]}
        for k,n in[*C.items(),('souvenirs',C['boites']),*[(k,C[v[0]]) for k,v in AN.items()]]:
            if k in SANS or seul and k not in seul and not('pages' in seul and k in AN):continue
            g.evaluate("()=>{try{localStorage.clear()}catch{}}") if k in AN and g.url.startswith('file') else 0
            g.goto('about:blank');g.goto(f'file://{R}/public/{c}/{n[c]}.html'+('#souvenir' if k=='souvenirs' else AN[k][1] if k in AN else ''));g.add_style_tag(content=':root{--red:#ece7dc!important}.fir{visibility:hidden}body,.hero{background:#ece7dc!important}.v3b,.v3n,nav,.mat,.barre{display:none!important}');g.wait_for_timeout(600)
            if g.is_visible('#v3o'):g.eval_on_selector('#v3o input','(x,v)=>{x.value=v;x.dispatchEvent(new Event("input"))}',.35 if k in('boites','morpion','dominos','tangram','coulisse','dents') else 0)
            el=g.query_selector('#v3 canvas')
            if not el or not el.is_visible():el=g.query_selector('#vue svg') or g.query_selector('#big')
            g.wait_for_timeout(300);im=Image.open(io.BytesIO(el.screenshot())).convert('RGB')
            # recadre sur la pièce, puis format 4/3
            from PIL import ImageChops
            bx=ImageChops.difference(im,Image.new('RGB',im.size,'#ece7dc')).convert('L').point(lambda x:255 if x>10 else 0).getbbox() or (0,0,*im.size)
            w,h=bx[2]-bx[0],bx[3]-bx[1];s=min(436/w,316/h);im=im.crop(bx).resize((max(1,round(w*s)),max(1,round(h*s))),Image.LANCZOS);o=Image.new('RGB',(480,360),'#ece7dc');o.paste(im,((480-im.width)//2,(360-im.height)//2));o.quantize(200,dither=Image.Dither.NONE).save(f'{R}/vues/{c}/{k}.png',optimize=True)
            if c=='fr' and k not in AN:
                g.wait_for_timeout(600)
                DU[k]=round(g.evaluate('window.DUREE_S||0'));n_=g.evaluate("[+((document.querySelector('#cpt')?.textContent||'').match(/(\\d+) \\S+$/)||[0,0])[1],document.querySelectorAll('#z_ntl>li').length]")
                IN[k]=n_+[IN.get(k,[0,0,0])[2] or int(time.time()//60)]
json.dump(DU,open(f,'w'),indent=0);json.dump(IN,open(R+'/vues/infos.json','w'),separators=(',',':'));print(DU)
