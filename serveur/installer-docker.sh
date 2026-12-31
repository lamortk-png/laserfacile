#!/usr/bin/env bash
# Laser Facile sur un serveur dont les sites passent par un conteneur nginx (passerelle).
#   sudo bash installer-docker.sh --installer          met le site en place, sans https
#   sudo bash installer-docker.sh --https MAIL         certificats, une fois le DNS regle
#   sudo bash installer-docker.sh --retour             version precedente du site
#   sudo bash installer-docker.sh --retirer            retire le site, le reste ne change pas
# La configuration de la passerelle est copiee, essayee a part, puis controlee :
# si un autre site repond autrement apres, tout est remis comme avant.
set -euo pipefail
NOM=laserfacile; DOMAINE=laserfacile.com; AUTRES="www.laserfacile.com laserfacile.net www.laserfacile.net"
DEPOT=${DEPOT:-https://github.com/lamortk-png/laserfacile}
PORTE=${PORTE:-kurviger-engine-gateway-1}
BASE=/srv/$NOM; CERT=/etc/letsencrypt/live/$NOM; SAUVE=/root/sauvegardes-$NOM
DEB="# >>> $NOM (ajoute automatiquement, ne pas modifier)"; FIN="# <<< $NOM"
dire(){ printf '\n== %s\n' "$*"; }
stop(){ printf '\nARRET : %s\n' "$*" >&2; exit 1; }
MODE=${1:-}; case $MODE in --installer|--https|--retour|--retirer) ;; *) sed -n '2,8p' "$0"; exit 1;; esac
[ "$(id -u)" = 0 ] || stop "lancez cette commande avec sudo."
cd /

if [ $MODE = --retour ]; then
  [ -L $BASE/precedent ] || stop "aucune version precedente."
  a=$(readlink $BASE/actuel); ln -sfn "$(readlink $BASE/precedent)" $BASE/actuel.tmp; mv -T $BASE/actuel.tmp $BASE/actuel; ln -sfn "$a" $BASE/precedent
  systemctl disable --now $NOM-maj.timer 2>/dev/null || true
  dire "Version precedente remise. Mises a jour en pause."; echo "Pour les reprendre : sudo systemctl enable --now $NOM-maj.timer"; exit 0
fi

command -v docker >/dev/null || stop "Docker est introuvable."
[ "$(docker inspect -f '{{.State.Running}}' "$PORTE" 2>/dev/null)" = true ] || stop "la passerelle $PORTE est introuvable."
CONF=$(docker inspect "$PORTE" -f '{{range .Mounts}}{{if eq .Destination "/etc/nginx/nginx.conf"}}{{.Source}}{{end}}{{end}}')
[ -f "$CONF" ] || stop "configuration de la passerelle introuvable."
RESEAU=$(docker inspect "$PORTE" -f '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}' | awk '{print $1}')
# Le conteneur doit voir le meme fichier que le serveur, sinon une modification resterait sans effet
[ "$(sha256sum < "$CONF")" = "$(docker exec "$PORTE" cat /etc/nginx/nginx.conf | sha256sum)" ] || stop "la passerelle n'utilise pas la derniere version de son fichier. Envoyez ce message a Claude."

sites(){ sed "/^$DEB/,/^$FIN/d" "$CONF" | sed 's/#.*//' | grep -oE 'server_name[[:space:]][^;]*' | sed 's/server_name//' | tr ' ' '\n' | grep -E '^[a-z0-9.-]+\.[a-z]+$' | sort -u; }
etat(){ local d; for d in $(sites); do
  printf '%s http:%s https:%s\n' "$d" \
   "$(curl -s --noproxy '*' -m 15 -o /dev/null -w '%{http_code}' --resolve "$d:80:127.0.0.1" "http://$d/" || true)" \
   "$(curl -sk --noproxy '*' -m 15 -o /dev/null -w '%{http_code}' --resolve "$d:443:127.0.0.1" "https://$d/" || true)"; done; }

# $1 : bloc a mettre dans la passerelle (vide = retirer)
poser(){
  local neuf avant apres copie; neuf=$(mktemp); mkdir -p "$SAUVE"; copie="$SAUVE/nginx.conf.$(date +%Y%m%d-%H%M%S)"
  BLOC=$1 DEB=$DEB FIN=$FIN python3 - "$CONF" > "$neuf" <<'P'
import os,re,sys
s=open(sys.argv[1]).read();d,f,b=os.environ['DEB'],os.environ['FIN'],os.environ['BLOC']
s=re.sub(r'\n?'+re.escape(d)+r'.*?'+re.escape(f)+r'\n','',s,flags=re.S)
if b:
    # derniere accolade hors commentaire : la fin du bloc http
    i=max(m.start() for m in re.finditer(r'^[^#\n]*\}',s,re.M));i=s.rindex('}',i,s.index('\n',i) if '\n' in s[i:] else len(s))
    s=s[:i].rstrip(' ')+'\n'+d+'\n'+b.strip('\n')+'\n'+f+'\n'+s[i:]
sys.stdout.write(s)
P
  if cmp -s "$neuf" "$CONF"; then echo "configuration deja a jour"; rm -f "$neuf"; return 0; fi
  dire "Essai de la configuration, a part"
  docker exec -i "$PORTE" sh -c "cat > /etc/nginx/$NOM-essai.conf" < "$neuf"
  if ! docker exec "$PORTE" nginx -t -c /etc/nginx/$NOM-essai.conf; then docker exec "$PORTE" rm -f /etc/nginx/$NOM-essai.conf; rm -f "$neuf"; stop "nginx refuse cette configuration. Rien n'a ete modifie."; fi
  docker exec "$PORTE" rm -f /etc/nginx/$NOM-essai.conf
  dire "Vos autres sites, avant"; avant=$(etat); [ -n "$avant" ] || { rm -f "$neuf"; stop "je ne trouve pas vos autres sites, je ne peux donc pas les controler. Rien n'a ete modifie."; }; echo "$avant"
  cp -p "$CONF" "$copie"
  # ecriture dans le meme fichier : le remplacer couperait le lien avec le conteneur
  cat "$neuf" > "$CONF"; rm -f "$neuf"
  docker exec "$PORTE" nginx -s reload 2>/dev/null; sleep 3
  dire "Vos autres sites, apres"; apres=$(etat); [ "$avant" = "$apres" ] || { sleep 8; apres=$(etat); }; echo "$apres"
  if [ "$avant" != "$apres" ]; then cat "$copie" > "$CONF"; docker exec "$PORTE" nginx -s reload 2>/dev/null; stop "un autre site repond differemment : j'ai remis l'ancienne configuration. Envoyez ce texte a Claude."; fi
  echo "identiques. Copie de l'ancienne configuration : $copie"
}
VERS='        resolver 127.0.0.11 valid=30s;
        set $lf_site laserfacile;'
PROXY='proxy_pass http://$lf_site:8080; proxy_set_header Host $host; proxy_set_header X-Forwarded-For $remote_addr;'
acme="        location /.well-known/acme-challenge/ { $PROXY }"
bloc_http(){ cat <<B
    server {
        listen 80;
        server_name $DOMAINE $AUTRES;
$VERS
$acme
        location / { $PROXY }
    }
B
}
bloc_https(){ local red=${1:-}; cat <<B
    server {
        listen 80;
        server_name $DOMAINE $AUTRES;
$VERS
$acme
        location / { return 301 https://$DOMAINE\$request_uri; }
    }
    server {
        listen 443 ssl;
        server_name $DOMAINE;
        ssl_certificate $CERT/fullchain.pem;
        ssl_certificate_key $CERT/privkey.pem;
$VERS
        location / { $PROXY }
    }
B
[ -z "$red" ] || cat <<B
    server {
        listen 443 ssl;
        server_name $red;
        ssl_certificate $CERT/fullchain.pem;
        ssl_certificate_key $CERT/privkey.pem;
        return 301 https://$DOMAINE\$request_uri;
    }
B
}

if [ $MODE = --retirer ]; then
  poser ""; systemctl disable --now $NOM-maj.timer 2>/dev/null || true; docker rm -f $NOM >/dev/null 2>&1 || true
  dire "Laser Facile est retire. Ses fichiers restent dans $BASE."; exit 0
fi

if [ $MODE = --https ]; then
  MAIL=${2:-}; [[ $MAIL == *@*.* ]] || stop "ajoutez votre adresse e-mail : --https adresse@mail"
  command -v certbot >/dev/null || stop "certbot est introuvable."
  [ -d $BASE/acme ] || stop "lancez d'abord --installer."
  D=(); RED=""; J=essai-$RANDOM; mkdir -p $BASE/acme/.well-known/acme-challenge; echo ok > $BASE/acme/.well-known/acme-challenge/$J; chmod -R a+rX $BASE/acme
  for d in $DOMAINE $AUTRES; do
    if [ "$(curl -s -m 15 "http://$d/.well-known/acme-challenge/$J" || true)" = ok ]; then D+=(-d "$d"); [ "$d" = $DOMAINE ] || RED="$RED $d"; echo "$d : pret"; else echo "$d : ne mene pas encore ici, laisse de cote"; [ "$d" != $DOMAINE ] || NON=1; fi
  done; rm -f $BASE/acme/.well-known/acme-challenge/$J
  [ -z "${NON:-}" ] || stop "$DOMAINE ne mene pas encore a ce serveur. Attendez un peu apres le reglage chez OVH, puis recommencez."
  dire "Certificat"
# Meme methode que les autres certificats de ce serveur : la passerelle s'arrete quelques secondes,
  # certbot repond a sa place. Elle est relancee dans tous les cas.
  echo "vos sites s'arretent quelques secondes..."; OK=1
  certbot certonly --standalone --non-interactive --agree-tos -m "$MAIL" --cert-name $NOM --expand "${D[@]}" --pre-hook "docker stop $PORTE" --post-hook "docker start $PORTE" || OK=0
  docker start "$PORTE" >/dev/null; sleep 4
  [ $OK = 1 ] || stop "le certificat a ete refuse. Vos sites sont relances, rien d'autre n'a change. Envoyez ce texte a Claude."
  docker exec "$PORTE" test -r $CERT/fullchain.pem || stop "la passerelle ne voit pas le certificat."
  poser "$(bloc_https "${RED# }")"
  dire "Verification"; curl -s -o /dev/null -w "https://$DOMAINE/fr/ : %{http_code}\n" "https://$DOMAINE/fr/" || true
  dire "Laser Facile est en ligne : https://$DOMAINE"; exit 0
fi

command -v git >/dev/null || stop "git est introuvable."
dire "Compte et dossiers"
id $NOM >/dev/null 2>&1 || useradd --system --home-dir $BASE --shell /usr/sbin/nologin $NOM
install -d -o $NOM -g $NOM -m 755 $BASE $BASE/versions; install -d -m 755 $BASE/acme
printf 'DEPOT=%s\n' "$DEPOT" > /etc/$NOM.conf
# Mise a jour : copie seulement des fichiers de site, n'execute rien de ce qui est telecharge
cat > /usr/local/bin/$NOM-maj <<'M'
#!/usr/bin/env bash
set -euo pipefail
BASE=/srv/laserfacile; . /etc/laserfacile.conf; export GIT_TERMINAL_PROMPT=0 HOME=$BASE
if [ -d $BASE/depot/.git ]; then git -C $BASE/depot fetch -q --depth 1 origin main; git -C $BASE/depot reset -q --hard FETCH_HEAD; else git clone -q --depth 1 -b main "$DEPOT" $BASE/depot; fi
SRC=$BASE/depot/public; V=$(cat "$SRC/version.txt"); [[ $V =~ ^[0-9a-f]{8}$ ]] || { echo "version illisible" >&2; exit 1; }
[ "$(readlink $BASE/actuel 2>/dev/null || true)" != "$BASE/versions/$V" ] || exit 0
for f in index.html fr/index.html en/index.html de/index.html nl/index.html commun/atelier.css fr/atelier.js; do [ -s "$SRC/$f" ] || { echo "fichier manquant : $f" >&2; exit 1; }; done
if find "$SRC" -type l | grep -q . || find "$SRC" -type f | grep -vE '\.(html|js|css|svg|png|woff2|txt|xml)$' | grep -q .; then echo "fichier inattendu dans le site" >&2; exit 1; fi
T="$BASE/versions/$V.tmp"; rm -rf "$T"; cp -r "$SRC" "$T"; chmod -R u=rwX,go=rX "$T"; rm -rf "$BASE/versions/$V"; mv "$T" "$BASE/versions/$V"
[ ! -L $BASE/actuel ] || ln -sfn "$(readlink $BASE/actuel)" $BASE/precedent
ln -sfn "$BASE/versions/$V" $BASE/actuel.tmp; mv -T $BASE/actuel.tmp $BASE/actuel
ls -1dt $BASE/versions/*/ | tail -n +6 | while read -r d; do d=${d%/}; [ "$d" = "$(readlink $BASE/actuel)" ] || [ "$d" = "$(readlink $BASE/precedent 2>/dev/null || true)" ] || rm -rf "$d"; done
echo "Laser Facile : version $V en ligne"
M
chmod 755 /usr/local/bin/$NOM-maj
runuser -u $NOM -- /usr/local/bin/$NOM-maj
[ -f $BASE/actuel/index.html ] || stop "le site n'a pas pu etre copie."

dire "Conteneur du site"
cat > /etc/$NOM-nginx.conf <<'N'
server {
    listen 8080;
    root /srv/laserfacile/actuel;
    index index.html;
    error_page 404 /404.html;
    absolute_redirect off;
    charset utf-8;
    server_tokens off;
    gzip on;
    gzip_proxied any;
    gzip_types text/css application/javascript text/javascript image/svg+xml application/xml text/plain;
    add_header X-Content-Type-Options nosniff always;
    add_header X-Frame-Options SAMEORIGIN always;
    add_header Referrer-Policy strict-origin-when-cross-origin always;
    add_header Cache-Control no-cache always;
    location /.well-known/acme-challenge/ { root /srv/laserfacile/acme; default_type text/plain; }
    location = /visites.json { root /srv/laserfacile/visites; add_header Cache-Control no-store always; add_header X-Content-Type-Options nosniff always; }
    location / { try_files $uri $uri/ =404; }
}
N
chmod 644 /etc/$NOM-nginx.conf; docker rm -f $NOM >/dev/null 2>&1 || true
docker run -d --name $NOM --restart unless-stopped --network "$RESEAU" --read-only --tmpfs /var/cache/nginx --tmpfs /run --memory 128m \
  --log-opt max-size=10m --log-opt max-file=3 -v $BASE:/srv/$NOM:ro -v /etc/$NOM-nginx.conf:/etc/nginx/conf.d/default.conf:ro nginx:alpine >/dev/null
sleep 2; docker exec $NOM wget -q -O /dev/null http://127.0.0.1:8080/fr/ || { docker logs --tail 20 $NOM; docker rm -f $NOM >/dev/null; stop "le conteneur du site ne repond pas. Vos autres sites n'ont pas ete touches."; }
echo "le site repond dans son conteneur"

if [ -f $CERT/fullchain.pem ]; then echo "https deja en place : bloc conserve"; else poser "$(bloc_http)"; fi

dire "Mises a jour automatiques, toutes les 5 minutes"
cat > /etc/systemd/system/$NOM-maj.service <<S
[Unit]
Description=Mise a jour de Laser Facile
After=network-online.target
[Service]
Type=oneshot
User=$NOM
ExecStart=/usr/local/bin/$NOM-maj
ProtectSystem=strict
ReadWritePaths=$BASE
ProtectHome=yes
PrivateTmp=yes
NoNewPrivileges=yes
S
cat > /etc/systemd/system/$NOM-maj.timer <<S
[Unit]
Description=Verifie les mises a jour de Laser Facile
[Timer]
OnBootSec=2min
OnUnitActiveSec=5min
RandomizedDelaySec=30
[Install]
WantedBy=timers.target
S
systemctl daemon-reload; systemctl enable --now $NOM-maj.timer

dire "Verification"
curl -s --noproxy '*' -o /dev/null -w 'Laser Facile : %{http_code}\n' --resolve $DOMAINE:80:127.0.0.1 "http://$DOMAINE/fr/"
echo "version $(cat $BASE/actuel/version.txt)"
dire "Renouvellement des certificats existants"
ls /etc/letsencrypt/renewal-hooks/pre /etc/letsencrypt/renewal-hooks/post /etc/letsencrypt/renewal-hooks/deploy 2>/dev/null || true
dire "Termine. Il reste le DNS, puis --https."
