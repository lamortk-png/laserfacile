# Note ce que chaque page montre au départ (dessins et écritures) dans vues/besoins.json : COMPLET=1 node construire.js, python3 outils/besoins.py, node construire.js
from playwright.sync_api import sync_playwright
import json,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));C=json.load(open(R+'/langues/site.json'))['pages'];O={};seul=set(sys.argv[1:]);f=R+'/vues/besoins.json'
# ces pages ont leur propre éditeur ou gardent les tracés en mémoire : elles chargent tout
TOUT={'animal','boules-noel','calques','construire','enseigne','fetes','libre','lueur','medaillons','meuble','mobilier','modeles','monument','presentoir','vehicule'}
if seul and os.path.exists(f):O=json.load(open(f))
for k in TOUT:O.pop(k,None)
LOG="""window.LOGD=new Set();window.LOGP=new Set();window.VIG=0;for(const k in DESSINS){const d=DESSINS[k];for(const p of['s','e','z']){const o=Object.getOwnPropertyDescriptor(d,p);if(!o)continue;Object.defineProperty(d,p,{enumerable:true,configurable:true,get(){LOGD.add(k);return o.get?o.get.call(this):o.value},set(v){Object.defineProperty(d,p,{value:v,writable:true,enumerable:true,configurable:true})}})}}{const P=POLICES;window.POLICES=new Proxy(P,{get(t,k){if(typeof k==='string'&&k in t)LOGP.add(k);return t[k]}})}
"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--no-proxy-server','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for k,n in C.items():
        if k in TOUT or k in('infos','conseils','telechargements') or seul and k not in seul:continue
        D,P=set(),set()
        for c in('fr',):
            g=b.new_context(locale=c).new_page();src=open(f'{R}/public/{c}/atelier.js').read();g.route('**/atelier.js*',lambda r:r.fulfill(body=LOG+src,content_type='text/javascript'));g.on('pageerror',lambda e:print('ERREUR',k,str(e)[:160]))
            g.goto(f'file://{R}/public/{c}/{n[c]}.html');g.wait_for_timeout(260);D|=set(g.evaluate('[...LOGD]'));P|=set(g.evaluate('[...LOGP]'));g.context.close()
        if 'A.photo(' in open(f'{R}/src/{k}.html').read() if os.path.exists(f'{R}/src/{k}.html') else False:D.add('noel')
        O[k]={'d':sorted(D),'p':sorted(P|{'ronde'})}
json.dump(O,open(f,'w'),indent=0,sort_keys=True);v=sorted(((len(x['d']),k) for k,x in O.items()),reverse=True);print(len(O),'pages. Les plus chargées :',v[:14])
