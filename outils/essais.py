# Vérifie toutes les pages dans les quatre langues : erreurs, débordement sur téléphone, fichier créé, texte français oublié
from playwright.sync_api import sync_playwright
import json,re,os,sys,xml.dom.minidom as X
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));C=json.load(open(R+'/langues/site.json'));S='/tmp/s'
FR=re.compile(r"\b(les|une|des|vous|votre|vos|pour|avec|dans|sur|largeur|hauteur|épaisseur|matière|gravure|découpe|plaque|pièce|choisissez|et|du|de la|le)\b",re.I)
bad=0;SEUL=set(sys.argv[1:])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for c in('fr','en','de','nl'):
        x=b.new_context(viewport={'width':1180,'height':860},accept_downloads=True,locale=c);g=x.new_page()
        g.on('pageerror',lambda e:print('ERREUR',g.url[-40:],str(e)[:200]));g.on('requestfailed',lambda r:print('MANQUE',r.url[-60:]) if 'commun' in r.url or '.js' in r.url else 0)
        for k,n in C['pages'].items():
            if SEUL and k not in SEUL:continue
            g.set_viewport_size({'width':1180,'height':860});g.goto(f'file://{R}/public/{c}/{n[c]}.html');g.wait_for_timeout(250)
            assert g.evaluate('document.documentElement.lang')==c
            t=g.evaluate("document.body.innerText+' '+[...document.querySelectorAll('option,[placeholder],[aria-label],textarea,input')].map(e=>(e.placeholder||'')+' '+(e.getAttribute('aria-label')||'')+' '+(e.tagName=='OPTION'?e.textContent:e.type=='text'||e.tagName=='TEXTAREA'?e.value:'')).join(' ')")
            if c!='fr':
                f=[t[max(0,m.start()-25):m.end()+25].replace('\n',' ') for m in FR.finditer(t)]
                f=[y for y in f if not(c=='nl' and re.search(r'\b(et|sur|de la)\b',y) is None and False)]
                if f:print(c,k,f[:4])
            g.wait_for_timeout(1500) if g.query_selector('#i-ma') else 0;go=g.query_selector('#go')
            if go and not go.is_disabled():
                with g.expect_download() as d:go.click()
                q=f'{S}/{c}-{d.value.suggested_filename}';d.value.save_as(q);b_=open(q,'rb').read() if q.endswith('.stl') else None;assert b_ is None or len(b_)>484 and len(b_)==84+50*int.from_bytes(b_[80:84],'little'),q;Z=__import__('zipfile').ZipFile(q) if q.endswith('.zip') else None;assert Z is None or Z.testzip() is None and all(len(y)==84+50*int.from_bytes(y[80:84],'little')>484 for y in map(Z.read,Z.namelist())),q;b_ or Z or X.parse(q)
                if k in('photo','boites','boules-noel'):print('  ',c,d.value.suggested_filename,re.findall('<name Value="([^"]*)"',open(q).read())[:3],'|',g.inner_text('#cpt,#count'))
            elif go:print('BLOQUÉ',c,k,g.inner_text('#warn'))
            g.screenshot(path=f'{S}/p-{c}-{k}.png')
            g.set_viewport_size({'width':390,'height':800});g.wait_for_timeout(60);w=g.evaluate('document.documentElement.scrollWidth')
            if w>390:print('DÉBORDE',c,k,w)
            if c=='de' and k in('index','boites'):g.screenshot(path=f'{S}/m-{c}-{k}.png')
        x.close()
    # changement de langue : réglages gardés, textes d'exemple traduits
    g=b.new_page(viewport={'width':1180,'height':860});g.goto(f'file://{R}/public/fr/index.html#laser');g.wait_for_timeout(400);g.select_option('#l-ma','xTool');g.select_option('#l-mo','xp2s');g.select_option('#b-mat','Verre');g.goto(f'file://{R}/public/fr/plaque-de-maison.html');g.fill('#num','99')
    g.select_option('.lg','de');g.wait_for_timeout(400);print(g.url[-22:],g.inner_text('#mat'),g.input_value('#num'),g.input_value('#nom'))
    g.goto(f'file://{R}/public/index.html');g.wait_for_timeout(400);print('racine ->',g.url[-14:])
    b.close()
print('ok' if not bad else 'À CORRIGER')
