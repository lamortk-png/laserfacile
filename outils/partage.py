# Une image de partage (Facebook, WhatsApp...) par modèle : python3 outils/partage.py [ids]   ->  partage/<id>.png
import sys,os,io,json
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));os.makedirs('partage',exist_ok=True)
ids=sys.argv[1:] or [f[:-4] for f in sorted(os.listdir('vues/fr')) if f.endswith('.png')]
W,H,G=800,420,240
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--no-proxy-server']);g=b.new_page(viewport={'width':G,'height':H})
    s=open('commun/icone.svg').read();t=open('commun/logo-clair.svg').read()
    import base64;u=lambda x:'data:image/svg+xml;base64,'+base64.b64encode(x.encode()).decode()
    g.set_content(f'<body style="margin:0;height:{H}px;background:#1d4a78;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px"><img src="{u(s)}" width="104"><img src="{u(t)}" width="204">');g.wait_for_timeout(400)
    bande=Image.open(io.BytesIO(g.screenshot())).convert('RGB');b.close()
for k in ids:
    f=f'vues/fr/{k}.png'
    if not os.path.exists(f):continue
    v=Image.open(f).convert('RGB').resize((W-G,H),Image.LANCZOS);I=Image.new('RGB',(W,H));I.paste(bande,(0,0));I.paste(v,(G,0))
    I.quantize(200,Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).save(f'partage/{k}.png',optimize=True)
print(len(ids),'images')
