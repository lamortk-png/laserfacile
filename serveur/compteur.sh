#!/usr/bin/env bash
# Compteur de visites de Laser Facile : totaux par jour, sans cookie et sans garder d'adresse.
# Installer : sudo bash /srv/laserfacile/depot/serveur/compteur.sh      Retirer : ... compteur.sh --retirer
set -euo pipefail
NOM=laserfacile; BASE=/srv/$NOM; CONF=/etc/$NOM-nginx.conf; PROG=/usr/local/bin/$NOM-visites; DOS=$BASE/visites
stop(){ echo "ARRET : $*" >&2; exit 1; }
[ "$(id -u)" = 0 ] || stop "lancez la commande avec sudo."
if [ "${1:-}" = --retirer ]; then
  systemctl disable --now $NOM-visites.timer 2>/dev/null || true; rm -f /etc/systemd/system/$NOM-visites.{service,timer} $PROG; systemctl daemon-reload
  echo "Compteur retire. Les totaux restent dans $DOS."; exit 0
fi
command -v python3 >/dev/null || stop "python3 manque."
[ "$(docker inspect -f '{{.State.Running}}' $NOM 2>/dev/null)" = true ] || stop "le conteneur $NOM ne tourne pas."
[ -f $CONF ] || stop "$CONF est introuvable."
install -d -m 755 $DOS
cat > $PROG <<'P'
#!/usr/bin/env python3
# Lit le journal du site et garde seulement des totaux par jour. Aucune adresse n'est ecrite.
import subprocess,re,json,os,sys,datetime as T
F='/srv/laserfacile/visites/visites.json'
BOT=re.compile(r'bot|crawl|spider|slurp|curl|wget|python|scan|headless|preview|monitor|facebookexternal|http-client|go-http|java/|okhttp|axios|node-fetch',re.I)
LI=re.compile(r'^(\S+) \S+ \S+ \[(\d+)/(\w+)/(\d+):[^\]]*\] "GET (\S+) [^"]*" (\d+) \d+ "[^"]*" "([^"]*)" "([^"]*)"')
MO={m:i+1 for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
def lire(flux):
    J={}
    for l in flux:
        m=LI.match(l)
        if not m or m[6] not in('200','304') or not m[7] or m[7]=='-' or BOT.search(m[7]):continue
        j=f'{m[4]}-{MO.get(m[3],0):02d}-{int(m[2]):02d}';u=m[5].split('?')[0];q=(m[8] if m[8] not in('','-') else m[1],m[7]);d=J.setdefault(j,{'vrai':set(),'vues':[]})
        if u.endswith(('/atelier.js','/atelier.css')):d['vrai'].add(q)   # un robot ne charge pas les scripts
        elif (u.endswith('.html') or u.endswith('/')) and 'admin' not in u:d['vues'].append((q,u[:-1]+'/index.html' if u.endswith('/') and u!='/' else u))
    R={}
    for j,d in J.items():
        V=[x for x in d['vues'] if x[0] in d['vrai'] and x[1]!='/'];P={};L={}
        for _,u in V:P[u]=P.get(u,0)+1
        for q in {x[0] for x in V}:
            l=next((u.split('/')[1] for p,u in V if p==q),'');L[l]=L.get(l,0)+1
        R[j]={'v':len({x[0] for x in V}),'p':len(V),'l':{k:n for k,n in L.items() if k in('fr','en','de','nl')},'u':dict(sorted(((u,n) for u,n in P.items() if re.fullmatch(r'/(fr|en|de|nl)/[a-z0-9-]+\.html',u)),key=lambda x:-x[1])[:60])}
    return R
def main():
    try:A=json.load(open(F))
    except Exception:A={'jours':{}}
    if len(sys.argv)>1 and sys.argv[1]=='-':R=lire(sys.stdin)
    else:
        neuf=not A['jours'];a=['docker','logs']+([] if neuf else ['--since',(T.datetime.now(T.timezone.utc)-T.timedelta(days=1)).strftime('%Y-%m-%dT00:00:00Z')])+['laserfacile']
        p=subprocess.Popen(a,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,errors='replace');R=lire(p.stdout);p.wait()
    for j,d in R.items():   # le journal perd ses lignes les plus vieilles : on ne baisse jamais un total
        if d['p']>=A['jours'].get(j,{}).get('p',0) and d['p']:A['jours'][j]=d
    A['jours']=dict(sorted(A['jours'].items())[-800:]);A['maj']=T.datetime.now(T.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    t=F+'.tmp';json.dump(A,open(t,'w'),separators=(',',':'));os.chmod(t,0o644);os.replace(t,F)
    for j,d in list(A['jours'].items())[-14:]:print(f"{j}   {d['v']:5d} visiteurs   {d['p']:6d} pages vues")
main()
P
chmod 755 $PROG; $PROG
# le site montre les totaux a la page d'administration
if ! grep -q 'location = /visites.json' $CONF; then
  cp -a $CONF $CONF.avant; neuf=$(mktemp)
  awk '/^    location \/ \{/&&!f{print "    location = /visites.json { root /srv/laserfacile/visites; add_header Cache-Control no-store always; add_header X-Content-Type-Options nosniff always; }";f=1}{print}' $CONF.avant > "$neuf"
  grep -q visites.json "$neuf" || stop "je ne reconnais pas $CONF. Rien n'a ete change dans le site."
  cat "$neuf" > $CONF; rm -f "$neuf"
  if docker exec $NOM nginx -t 2>/dev/null; then docker exec $NOM nginx -s reload 2>/dev/null; else cat $CONF.avant > $CONF; stop "nginx refuse la modification : je l'ai retiree. Le site n'a pas change."; fi
fi
cat > /etc/systemd/system/$NOM-visites.service <<S
[Unit]
Description=Compte les visites de Laser Facile
[Service]
Type=oneshot
ExecStart=$PROG
S
cat > /etc/systemd/system/$NOM-visites.timer <<S
[Unit]
Description=Compteur de Laser Facile, tous les quarts d'heure
[Timer]
OnCalendar=*:0/15
Persistent=true
[Install]
WantedBy=timers.target
S
systemctl daemon-reload; systemctl enable --now $NOM-visites.timer
sleep 2; docker exec $NOM wget -q -O /dev/null http://127.0.0.1:8080/visites.json || stop "les totaux ne sont pas lisibles par le site. Envoyez ce message a Claude."
echo; echo "Compteur installe. Regardez l'onglet Visites de la page d'administration."
