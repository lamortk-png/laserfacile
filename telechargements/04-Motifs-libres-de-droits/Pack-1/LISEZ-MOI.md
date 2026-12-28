# Motifs pour la Bibliothèque de dessins LightBurn — Laser Facile

Pack de motifs vectoriels originaux, dessinés par coordonnées spécialement pour ce pack.
Aucun motif n'est copié d'une banque existante, et aucun ne contient de texte.

## Contenu du pack — 25 motifs SVG

### Cadres/ (6)
- `cadre-rectangle-arrondi.svg` — rectangle aux coins arrondis (100 × 70 mm)
- `cadre-rectangle-double-filet.svg` — rectangle à double filet (100 × 70 mm)
- `cadre-ovale.svg` — ovale double filet (100 × 70 mm)
- `etiquette-a-trou.svg` — étiquette style étiquette bagage, avec trou de fixation (90 × 45 mm)
- `cadre-festonne.svg` — cadre festonné / scallop (100 × 70 mm)
- `cadre-coin-ornemental.svg` — rectangle avec petit ornement dans chaque coin (100 × 70 mm)

### Formes/ (12)
- `etoile-5-branches.svg`, `coeur.svg`, `feuille.svg`, `flocon-de-neige.svg`,
  `sapin.svg`, `oeuf-de-paques.svg`, `citrouille.svg`, `soleil.svg`,
  `lune-croissant.svg`, `nuage.svg`, `goutte.svg`, `fleche-courbee.svg`

### Separateurs/ (3)
- `separateur-losange.svg` — ligne, losange central et deux points (120 × 20 mm)
- `separateur-vague.svg` — ligne en vague (120 × 24 mm)
- `separateur-branches-feuilles.svg` — ligne avec feuilles stylisées et médaillon central (120 × 30 mm)

### Moto-route/ (4)
- `route-sinueuse.svg` — route en S, double ligne avec ligne centrale en pointillés
- `col-de-montagne.svg` — silhouette de cols avec route en lacets
- `silhouette-moto.svg` — moto très schématique : deux roues et quelques lignes de cadre
- `panneau-virages.svg` — triangle de signalisation avec ligne sinueuse, sans texte

Chaque fichier contient un seul motif centré, à taille réelle en millimètres
(`viewBox` en mm), sur fond transparent, en trait noir fin (0,3 mm).
Dans LightBurn, assignez simplement le motif au calque de découpe ou de gravure de votre choix.

## À propos du format .lbart — important

Ce pack ne contient **pas** de fichier `.lbart`, et c'est un choix délibéré :

- Le format `.lbart` (bibliothèque de dessins / Art Library de LightBurn) est un
  **format binaire propriétaire, non documenté publiquement**.
- La documentation officielle LightBurn décrit l'usage des bibliothèques
  (créer, charger, importer), mais pas la structure interne du fichier.
- Sur le forum officiel, l'équipe LightBurn indique elle-même que les données
  sont stockées en format binaire « fixe », pensé pour la vitesse, sans moyen
  simple de générer ou de fusionner ces fichiers en dehors de LightBurn,
  et qu'il n'existe pas de visionneuse indépendante.

Fabriquer un `.lbart` « à la main » produirait donc un fichier bancal, impossible
à valider sans LightBurn, et qui risquerait de ne pas s'ouvrir chez l'utilisateur.
Le pack SVG ci-dessous s'importe en quelques clics dans la Bibliothèque de
dessins (voir ci-dessous) et donne exactement le même résultat.

Sources consultées :
- Documentation LightBurn, « Art Library » : https://docs.lightburnsoftware.com/2.0/Reference/ArtLibrary/
- FileInfo, extension LBART (« proprietary binary format ») : https://fileinfo.com/extension/lbart
- Forum LightBurn, « Merge lbart as in material library » (format binaire fixe) :
  https://forum.lightburnsoftware.com/t/merge-lbart-as-in-material-library/179313/4
- Forum LightBurn, « Is there an independent lbart file viewer? » (données en binaire, pas de visionneuse) :
  https://forum.lightburnsoftware.com/t/is-there-an-independent-lbart-file-viewer/185324
- Forum LightBurn, « Lbart File Conversion » (format binaire propriétaire) :
  https://forum.lightburnsoftware.com/t/lbart-file-conversion/192883

## Utiliser les motifs dans LightBurn

### 1. Ouvrir la Bibliothèque de dessins
Dans LightBurn, menu **Fenêtre → Bibliothèque de dessins** (Art Library).
Le panneau s'ouvre, en général à gauche ou en bas de l'espace de travail.
Il n'est pas toujours visible par défaut.

### 2. Créer votre bibliothèque (une seule fois)
Dans le panneau Bibliothèque de dessins, cliquez sur **Nouveau** (New) et
enregistrez une bibliothèque, par exemple `motifs-laser-facile`.
LightBurn crée alors son propre fichier `.lbart` — c'est lui qui stockera vos motifs.

### 3. Ajouter les motifs à la bibliothèque — deux méthodes

**Méthode A — bouton Importer de la bibliothèque (la plus directe, selon version)**
Dans le panneau Bibliothèque de dessins, cliquez sur **Importer** (Import),
sélectionnez un ou plusieurs fichiers SVG du pack (vous pouvez les sélectionner
tous d'un coup dans un dossier) : chacun devient une entrée de la bibliothèque.

**Méthode B — passer par le projet**
1. **Fichier → Importer** (ou glissez-déposez le SVG dans la fenêtre LightBurn).
2. Sélectionnez le motif dans l'espace de travail.
3. Clic droit sur le motif → **« Ajouter à la bibliothèque de dessins »**
   (Add to Art Library), ou bouton équivalent du panneau selon votre version.

> Les libellés exacts des menus peuvent varier légèrement selon la version de
> LightBurn et la langue de l'interface ; la démarche reste la même :
> importer le SVG, puis l'ajouter à la bibliothèque.

Répétez pour chaque dossier du pack, ou importez les SVG par lot.

### 4. Organiser
- Créez une bibliothèque par thème si vous le souhaitez (par exemple une pour
  les Cadres, une pour Moto-route) : bouton **Nouveau** pour chacune, puis
  importez les SVG correspondants.
- Renommez une entrée par clic droit sur sa vignette → **Renommer**.
- Pour réutiliser un motif : glissez sa vignette dans le projet, ou
  sélectionnez-la puis cliquez sur **Ajouter le graphique au projet**.

### Si vous recevez un jour un vrai fichier .lbart
Dans l'onglet **Bibliothèque de dessins**, cliquez sur **Charger** (Load),
choisissez le fichier `.lbart`, et la bibliothèque apparaît dans la liste,
prête à l'emploi. **Décharger** (Unload) la retire de la liste sans supprimer le fichier.

## Licence

Motifs originaux offerts par Laser Facile.
Usage libre, y compris commercial, pour les objets que vous fabriquez
(découpe, gravure, objets vendus). Bonne création !
