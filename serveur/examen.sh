#!/usr/bin/env bash
# Regarde comment les sites sont servis par Docker. Lecture seule : ne change rien, n'affiche ni mot de passe ni variable.
set -u
dire(){ printf '\n== %s\n' "$*"; }
[ "$(id -u)" = 0 ] || { echo "Lancez avec sudo."; exit 1; }
dire "Conteneurs"
docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Ports}}'
dire "Reseaux"
docker network ls --format '{{.Name}} ({{.Driver}})'
for c in $(docker ps --format '{{.Names}}'); do
  docker port "$c" 2>/dev/null | grep -Eq '(^|:)(80|443)$' || continue
  dire "Porte d'entree : $c"
  docker inspect "$c" --format 'image : {{.Config.Image}}
redemarrage : {{.HostConfig.RestartPolicy.Name}}
{{range .Mounts}}dossier : {{.Source}} -> {{.Destination}} (ecriture {{.RW}})
{{end}}{{range $k,$v := .NetworkSettings.Networks}}reseau : {{$k}}
{{end}}projet : {{index .Config.Labels "com.docker.compose.project"}}
service : {{index .Config.Labels "com.docker.compose.service"}}
fichiers : {{index .Config.Labels "com.docker.compose.project.config_files"}}'
  docker exec "$c" sh -c 'command -v nginx >/dev/null && nginx -v 2>&1; command -v caddy >/dev/null && caddy version; command -v traefik >/dev/null && traefik version; command -v apache2 httpd 2>/dev/null; true' 2>/dev/null | head -8
  if docker exec "$c" sh -c 'command -v nginx' >/dev/null 2>&1; then
    dire "Sites dans nginx ($c)"
    docker exec "$c" nginx -T 2>/dev/null | grep -E '^# configuration file|^[[:space:]]*(server_name|listen|root|include|return|ssl_certificate|proxy_pass|location)[[:space:]]' | grep -vE 'mime\.types' | cut -c1-150 | head -150
  fi
  if docker exec "$c" sh -c '[ -f /etc/caddy/Caddyfile ]' 2>/dev/null; then
    dire "Sites dans Caddy ($c)"
    docker exec "$c" cat /etc/caddy/Caddyfile | grep -E '^[^[:space:]#].*\{|^[[:space:]]*(reverse_proxy|root|file_server|import|redir)' | cut -c1-150 | head -80
  fi
done
dire "Certificats"
certbot certificates 2>/dev/null | grep -E 'Certificate Name|Domains|Expiry|Path' | head -40
grep -HE '^(authenticator|installer|webroot_path|pre_hook|post_hook|renew_hook)' /etc/letsencrypt/renewal/*.conf 2>/dev/null
systemctl list-timers --all --no-pager 2>/dev/null | grep -i certbot
crontab -l 2>/dev/null | grep -i certbot
dire "Pare-feu"
ufw status 2>/dev/null | head -12
dire "Fin : rien n'a ete modifie"
