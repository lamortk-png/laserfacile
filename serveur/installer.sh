#!/usr/bin/env bash
# Laser Facile : installation sur un serveur Ubuntu ou Debian.
#   sudo bash installer.sh --depot https://github.com/COMPTE/laserfacile
#   sudo bash installer.sh --dossier /chemin/vers/public      (sans GitHub)
#   sudo bash installer.sh --diagnostic                       (regarde, ne change rien)
#   sudo bash installer.sh --https adresse@mail               (après le réglage du DNS)
#   sudo bash installer.sh --retour                           (revient à la version précédente)
# Ne modifie aucun autre site : ajoute seulement ses propres fichiers.
set -euo pipefail
NOM=laserfacile; DOMAINE=${DOMAINE:-laserfacile.com}; ALIAS=${ALIAS:-"www.laserfacile.com laserfacile.net www.laserfacile.net"}
BASE=/srv/$NOM; CONF=/etc/$NOM.conf
dire(){ printf '\n== %s\n' "$*"; }
stop(){ printf '\nARRET : %s\n' "$*" >&2; exit 1; }

port80(){ ss -Hltnp 'sport = :80' 2>/dev/null | grep -o 'users:(("[^"]*' | sed 's/.*"//' | sort -u | tr '\n' ' ' || true; }
diagnostic(){
  dire "Systeme"; . /etc/os-release; echo "$PRETTY_NAME, $(uname -m), espace libre $(df -h / | awk 'NR==2{print $4}')"
  dire "Programme sur le port 80"; port80; echo
  for p in nginx apache2 caddy docker certbot git; do command -v $p >/dev/null && echo "$p : present" || echo "$p : absent"; done
  dire "Sites nginx"; ls /etc/nginx/sites-enabled 2>/dev/null || true
  dire "Sites Apache"; ls /etc/apache2/sites-enabled 2>/dev/null || true
  dire "Adresse du serveur"; hostname -I | awk '{print $1}'
}
[ $# -gt 0 ] || { sed -n '2,8p' "$0"; exit 1; }
[ "$1" = --diagnostic ] && { diagnostic; exit 0; }
[ "$(id -u)" = 0 ] || stop "lancez cette commande avec sudo."

serveur_web(){
  local p; p=$(port80)
  case "$p" in *nginx*) echo nginx;; *apache2*) echo apache2;; "") echo aucun;; *) echo "autre:$p";; esac
}

if [ "$1" = --retour ]; then
  [ -L $BASE/precedent ] || stop "aucune version precedente."
  a=$(readlink $BASE/actuel); ln -sfn "$(readlink $BASE/precedent)" $BASE/actuel.tmp; mv -T $BASE/actuel.tmp $BASE/actuel; ln -sfn "$a" $BASE/precedent
  systemctl disable --now $NOM-maj.timer 2>/dev/null || true
  dire "Version precedente remise. Les mises a jour automatiques sont en pause."; echo "Pour les reprendre : sudo systemctl enable --now $NOM-maj.timer"; exit 0
fi

if [ "$1" = --https ]; then
  MAIL=${2:-}; [ -n "$MAIL" ] || stop "ajoutez votre adresse e-mail : --https adresse@mail"
  W=$(serveur_web); case $W in nginx|apache2) ;; *) stop "nginx ou Apache est necessaire.";; esac
  apt-get update -qq; if [ $W = nginx ]; then apt-get install -y -qq certbot python3-certbot-nginx; M=--nginx; else apt-get install -y -qq certbot python3-certbot-apache; M=--apache; fi
  ICI=$(hostname -I | tr ' ' '\n' | sed '/^$/d'); D=()
  for d in $DOMAINE $ALIAS; do ip=$(getent ahostsv4 "$d" | awk '{print $1; exit}' || true); if [ -n "$ip" ] && grep -qx "$ip" <<<"$ICI"; then D+=(-d "$d"); else echo "$d ne pointe pas encore ici, je le laisse de cote (${ip:-aucune adresse})"; fi; done
  [ ${#D[@]} -gt 0 ] || stop "aucun nom ne pointe vers ce serveur. Reglez le DNS, attendez un peu, recommencez."
  certbot $M --non-interactive --agree-tos -m "$MAIL" --redirect --cert-name $NOM --expand "${D[@]}"
  dire "HTTPS en place."; exit 0
fi

DEPOT=; DOSSIER=
case "$1" in --depot) DEPOT=${2:-}; [[ $DEPOT =~ ^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || stop "adresse GitHub attendue.";; --dossier) DOSSIER=${2:-}; [ -f "$DOSSIER/index.html" ] || stop "dossier du site introuvable.";; *) stop "option inconnue : $1";; esac

W=$(serveur_web)
case $W in autre:*) diagnostic; stop "le port 80 est tenu par ${W#autre:}. Je ne touche a rien. Envoyez ce texte a Claude.";; esac
dire "Serveur web : $W"
apt-get update -qq; apt-get install -y -qq git rsync curl >/dev/null
[ $W != aucun ] || { apt-get install -y -qq nginx >/dev/null; systemctl enable --now nginx; W=nginx; }

dire "Compte et dossiers"
id $NOM >/dev/null 2>&1 || useradd --system --home-dir $BASE --shell /usr/sbin/nologin $NOM
install -d -o $NOM -g $NOM -m 755 $BASE $BASE/versions
printf 'DEPOT=%s\n' "$DEPOT" > $CONF

# Mise a jour : copie seulement des fichiers de site ; rien de ce qui est telecharge n'est execute
cat > /usr/local/bin/$NOM-maj <<'M'
#!/usr/bin/env bash
set -euo pipefail
BASE=/srv/laserfacile; . /etc/laserfacile.conf
SRC=${1:-}
if [ -z "$SRC" ]; then
  [ -n "$DEPOT" ] || exit 0
  export GIT_TERMINAL_PROMPT=0
  if [ -d $BASE/depot/.git ]; then git -C $BASE/depot fetch -q --depth 1 origin main; git -C $BASE/depot reset -q --hard FETCH_HEAD; else git clone -q --depth 1 -b main "$DEPOT" $BASE/depot; fi
  SRC=$BASE/depot/public
fi
V=$(cat "$SRC/version.txt"); [[ $V =~ ^[0-9a-f]{8}$ ]] || { echo "version illisible" >&2; exit 1; }
[ "$(readlink $BASE/actuel 2>/dev/null || true)" != "$BASE/versions/$V" ] || exit 0
for f in index.html fr/index.html en/index.html de/index.html nl/index.html commun/atelier.css fr/atelier.js; do [ -s "$SRC/$f" ] || { echo "fichier manquant : $f" >&2; exit 1; }; done
if find "$SRC" -type l | grep -q . || find "$SRC" -type f | grep -vE '\.(html|js|css|svg|png|woff2|txt|xml)$' | grep -q .; then echo "fichier inattendu dans le site" >&2; exit 1; fi
rm -rf "$BASE/versions/$V.tmp"; rsync -r --chmod=D755,F644 "$SRC/" "$BASE/versions/$V.tmp/"; rm -rf "$BASE/versions/$V"; mv "$BASE/versions/$V.tmp" "$BASE/versions/$V"
[ ! -L $BASE/actuel ] || ln -sfn "$(readlink $BASE/actuel)" $BASE/precedent
ln -sfn "$BASE/versions/$V" $BASE/actuel.tmp; mv -T $BASE/actuel.tmp $BASE/actuel
# garde les cinq dernieres versions
ls -1dt $BASE/versions/*/ | tail -n +6 | while read -r d; do d=${d%/}; [ "$d" = "$(readlink $BASE/actuel)" ] || [ "$d" = "$(readlink $BASE/precedent 2>/dev/null || true)" ] || rm -rf "$d"; done
echo "Laser Facile : version $V en ligne"
M
chmod 755 /usr/local/bin/$NOM-maj
if [ -n "$DOSSIER" ]; then T=$(mktemp -d); cp -r "$DOSSIER/." "$T/"; chmod -R a+rX "$T"; runuser -u $NOM -- /usr/local/bin/$NOM-maj "$T"; rm -rf "$T"; else runuser -u $NOM -- /usr/local/bin/$NOM-maj; fi
[ -f $BASE/actuel/index.html ] || stop "le site n'a pas pu etre copie."

dire "Configuration du site"
if [ $W = nginx ]; then
  F=/etc/nginx/sites-available/$NOM; [ -d /etc/nginx/sites-available ] || F=/etc/nginx/conf.d/$NOM.conf
  if [ -f $F ] && grep -q ssl_certificate $F; then echo "configuration https deja en place, conservee"; else
  V6=; [ ! -s /proc/net/if_inet6 ] || V6=$'    listen [::]:80;\n'
  cat > $F <<N
server {
    listen 80;
$V6    server_name $DOMAINE $ALIAS;
    if (\$host != $DOMAINE) { return 301 \$scheme://$DOMAINE\$request_uri; }
    root $BASE/actuel;
    index index.html;
    error_page 404 /404.html;
    charset utf-8;
    gzip on;
    gzip_types text/css application/javascript text/javascript image/svg+xml application/xml text/plain;
    add_header X-Content-Type-Options nosniff always;
    add_header X-Frame-Options SAMEORIGIN always;
    add_header Referrer-Policy strict-origin-when-cross-origin always;
    add_header Cache-Control "no-cache" always;
    location / { try_files \$uri \$uri/ =404; }
}
N
  [ ! -d /etc/nginx/sites-enabled ] || ln -sfn $F /etc/nginx/sites-enabled/$NOM; fi
  if ! nginx -t; then rm -f /etc/nginx/sites-enabled/$NOM; [ -d /etc/nginx/sites-enabled ] || rm -f $F; stop "nginx refuse la configuration : je l'ai retiree, vos autres sites ne changent pas."; fi
  systemctl reload nginx
else
  F=/etc/apache2/sites-available/$NOM.conf; a2enmod -q headers rewrite >/dev/null
  cat > $F <<N
<VirtualHost *:80>
    ServerName $DOMAINE
    ServerAlias $ALIAS
    DocumentRoot $BASE/actuel
    ErrorDocument 404 /404.html
    AddDefaultCharset utf-8
    RewriteEngine On
    RewriteCond %{HTTP_HOST} !^$DOMAINE\$ [NC]
    RewriteRule ^(.*)\$ %{REQUEST_SCHEME}://$DOMAINE\$1 [R=301,L]
    <Directory $BASE>
        Options FollowSymLinks
        AllowOverride None
        Require all granted
    </Directory>
    Header always set X-Content-Type-Options nosniff
    Header always set X-Frame-Options SAMEORIGIN
    Header always set Referrer-Policy strict-origin-when-cross-origin
    Header always set Cache-Control "no-cache"
</VirtualHost>
N
  a2ensite -q $NOM >/dev/null
  if ! apache2ctl configtest; then a2dissite -q $NOM >/dev/null; stop "Apache refuse la configuration : je l'ai retiree, vos autres sites ne changent pas."; fi
  systemctl reload apache2
fi

if [ -n "$DEPOT" ]; then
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
fi
dire "Verification"; sleep 2
curl -s -o /dev/null -w 'Page francaise : %{http_code}\n' -H "Host: $DOMAINE" http://127.0.0.1/fr/
echo; echo "Installe : version $(cat $BASE/actuel/version.txt)."
echo "Adresse du serveur a mettre dans la zone DNS : $(hostname -I | awk '{print $1}')"
echo "Quand le DNS est pret : sudo bash installer.sh --https votre@adresse"
