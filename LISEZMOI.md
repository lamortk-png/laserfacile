# Laser Facile

Site de modèles à graver et à découper au laser : https://laserfacile.com (français, anglais, allemand, néerlandais).

- `src/` : les pages et les scripts, en français
- `langues/textes.txt` : les traductions, une ligne par texte (`français|anglais|allemand|néerlandais`)
- `langues/conseils.json` : la page de conseils, dans chaque langue
- `langues/site.json` : adresse, contact, noms des pages dans chaque langue
- `commun/` : logo, polices, dessins, bibliothèques
- `public/` : le site fini, fabriqué par `node construire.js`. Ne pas modifier à la main.
- `serveur/installer-docker.sh` : installation sur le serveur (sites derrière un nginx dans Docker), mises à jour automatiques
- `serveur/installer.sh` : variante pour un nginx ou Apache classique
- `outils/essais.py` : vérifie toutes les pages dans les quatre langues

## Changer quelque chose
1. Modifier `src/`, `commun/` ou `langues/`.
2. `cd outils && npm ci && cd ..`, puis `node construire.js`. La commande signale tout texte non traduit.
3. `python3 outils/essais.py`
4. Publier sur la branche `main` : le serveur prend la nouvelle version dans les cinq minutes.

Retour arrière sur le serveur : `sudo bash installer-docker.sh --retour`.

## Page d'administration

`admin/` donne `public/admin.html`. Elle écrit avec une clé GitHub (droit « Contents » sur ce dépôt seulement) dans `catalogue/` et, en même temps, dans `public/`, parce que le serveur ne construit rien.

- `catalogue/catalogue.json` : modèles cachés, ordre des catégories, modèles ajoutés. `catalogue/ajouts/` : leurs fichiers.
- Toujours faire `git pull --rebase` avant `node construire.js` : des changements ont pu arriver depuis la page d'administration.
- Un fichier LightBurn est rangé en `.xml` et un DXF en `.txt`, car le serveur refuse les autres extensions. Le visiteur le reçoit sous son vrai nom.
