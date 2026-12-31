# Refait les images du guide complet, une série par langue (commun/guide-<langue>-<n>.png) : node construire.js && python3 outils/captures_guide.py && node construire.js
import json,io;from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/laserfacile';S=json.load(open(R+'/langues/site.json'))['pages']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--no-proxy-server','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for c in('fr','en','de','nl'):
        g=b.new_page(viewport={'width':1200,'height':900})
        def pr(n,x,y,w,h):
            i=Image.open(io.BytesIO(g.screenshot(full_page=True,clip=dict(x=x,y=y,width=w,height=h)))).convert('RGB').quantize(200);i.save(f'{R}/commun/guide-{c}-{n}.png',optimize=True)
        def bo(s):return g.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.x+scrollX,r.y+scrollY,r.width,r.height]}",s)
        g.goto(f'file://{R}/public/{c}/index.html');g.wait_for_timeout(1500);g.click('#mo');g.wait_for_timeout(700);x,y,w,h=bo('#dl');y-=g.evaluate('scrollY');s=g.screenshot();Image.open(io.BytesIO(s)).convert('RGB').crop((int(x),int(y)+70,int(x+w),int(y+h))).quantize(200).save(f'{R}/commun/guide-{c}-1.png',optimize=True);g.click('#ferme')
        g.add_style_tag(content='nav{position:static!important}');g.click('#fil [data-f=noel]');g.evaluate("document.querySelectorAll('#res img').forEach(i=>i.loading='eager')");g.wait_for_timeout(1500);y=bo('#fil')[1];pr(2,20,y-16,1160,760)
        g.goto(f'file://{R}/public/{c}/{S["vase-lamelles"][c]}.html');g.wait_for_timeout(4500);g.add_style_tag(content='nav{position:static!important}');g.wait_for_timeout(300)
        x,y,w,h=bo('.panel');pr(3,x-4,y-4,w+8,560)
        x,y,w,h=bo('#v3');pr(4,x-10,y,w+20,h-52)
        g.evaluate("scrollTo(0,document.querySelector('#plaques').getBoundingClientRect().top+scrollY-80)");g.wait_for_timeout(600);x,y,w,h=bo('#plaques');q=bo('#cpt');pr(5,q[0]-10,q[1]-10,w+20,660)
        x,y,w,h=bo('.fmt');z=bo('.pj');pr(6,x-16,y-10,500,z[1]-y+4)
        g.evaluate("scrollTo(0,document.querySelector('#z_notice').getBoundingClientRect().top+scrollY-10)");g.wait_for_timeout(5000);g.evaluate("scrollBy(0,300)");g.wait_for_timeout(2500);g.evaluate("scrollBy(0,-300)");g.wait_for_timeout(1200);x,y,w,h=bo('#z_notice');pr(7,20,y+4,1160,720)
        print(c)
