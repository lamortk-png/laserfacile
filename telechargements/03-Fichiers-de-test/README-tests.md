# Fichiers de test laser — Falcon2 22 W

Sept fichiers de test pour trouver TES bons réglages sur TON MDF et TON contreplaqué 3 mm.
Chaque test existe en deux versions jumelles :

- **.lbrn2** : à ouvrir dans LightBurn. Les calques sont déjà nommés et les réglages déjà
  remplis (vitesse, puissance, passes). Tu n'as rien à régler, juste à lancer.
- **.svg** : le même dessin, au cas où (rouge = découpe, noir = gravure, bleu = tracé léger).
  Si tu importes le SVG, les réglages sont à remettre à la main — préfère le .lbrn2.

Un aperçu **.png** accompagne chaque fichier pour voir le dessin sans ouvrir LightBurn.

**Avant chaque test, toujours :**

1. Pose une chute de la matière du test (MDF 3 mm ou contreplaqué 3 mm), bien à plat.
2. Fais la **mise au point** (la petite cale de focalisation du Falcon2 posée sur la matière).
3. **Air assist allumé** pour les découpes (moins de traces de brûlé, coupe plus nette) ;
   pour la gravure et la photo, air assist éteint ou très faible (il disperse la fumée sur
   la surface et peut pâlir la gravure).
4. Cadre le travail (« Frame » dans LightBurn) pour vérifier que le dessin tient sur ta chute.
5. Ne laisse jamais le laser sans surveillance.

Les étiquettes écrites sur les pièces sont **déjà dessinées en traits** dans les fichiers :
elles sortiront telles quelles, aucune police à installer.

---

## 1. test-decoupe-vitesses — quelle vitesse coupe à 100 % ?

**À quoi ça sert.** Six carrés de 10 × 10 mm, tous à 100 % de puissance en 1 passe,
un seul carré change : la vitesse (100, 200, 300, 400, 500, 700 mm/min).
Tu sauras jusqu'à quelle vitesse ta matière se coupe en une passe.

**Pourquoi DEUX fichiers de découpe (vitesses, puis puissances) ?**
Dans LightBurn, **un calque = un réglage** : tout ce qui est sur le même calque part avec
la même vitesse et la même puissance. On ne peut donc pas faire varier proprement la
vitesse ET la puissance case par case dans un seul fichier. Plutôt qu'un fichier
bancal, il y en a deux simples : un qui fait varier la vitesse à puissance fixe,
un qui fait varier la puissance à vitesse fixe.

**Comment lancer.** MDF 3 mm (refais le même test sur contreplaqué 3 mm si tu veux
ses valeurs à lui). Air assist allumé.

**Quoi observer.** Retourne la plaque : quels carrés se détachent tout seuls ?
Lesquels tiennent encore par un point ? Note aussi l'état des bords (très noirci = lent).

| Vitesse (mm/min) | 100 | 200 | 300 | 400 | 500 | 700 |
|---|---|---|---|---|---|---|
| Coupé net ? (oui / presque / non) | | | | | | |
| Bord propre ? (oui / noir) | | | | | | |

**La valeur gagnante** = la vitesse la plus rapide qui coupe net en 1 passe.

## 2. test-decoupe-puissances — quelle puissance suffit à 300 mm/min ?

**À quoi ça sert.** Quatre carrés de 10 × 10 mm, tous à 300 mm/min en 1 passe,
puissances 40, 60, 80, 100 %. Parfois 80 % suffit : le laser dure plus longtemps
et les bords sont moins brûlés.

**Comment lancer.** MDF 3 mm, air assist allumé.

**Quoi observer.** Le premier carré (en partant de 40 %) qui se détache net.

| Puissance | 40 % | 60 % | 80 % | 100 % |
|---|---|---|---|---|
| Coupé net ? (oui / presque / non) | | | | |

## 3. test-gravure-grille — la plus belle gravure pleine

**À quoi ça sert.** Vingt rectangles pleins de 15 × 10 mm : en colonnes les vitesses
(2000, 4000, 6000, 8000 mm/min), en lignes les puissances (10, 30, 50, 70, 90 %),
intervalle 0,1 mm. Chaque rectangle a son propre calque, nommé par exemple
« G 4000-50% » — dans LightBurn, le nom du calque te dit le réglage de la case.

**Comment lancer.** MDF ou contreplaqué 3 mm, air assist éteint ou faible.
Le test prend un peu de temps : c'est normal, il y a 20 cases.

**Quoi observer.** Une belle case = foncée, régulière, sans lignes visibles ni
zones brûlées/crues. Trop pâle = pas assez de puissance ou trop rapide ;
noir charbon et baveux = trop de puissance ou trop lent.

| | 2000 | 4000 | 6000 | 8000 |
|---|---|---|---|---|
| **10 %** | | | | |
| **30 %** | | | | |
| **50 %** | | | | |
| **70 %** | | | | |
| **90 %** | | | | |

Note chaque case de 1 à 5, puis entoure ta préférée : c'est TON réglage de gravure.

## 4. test-kerf — la largeur de fente qui emboîte juste bien

**À quoi ça sert.** Le laser ne coupe pas « à zéro » : il enlève une petite largeur
de matière (le *kerf*, environ 0,1 à 0,2 mm). Pour des pièces qui s'emboîtent,
il faut savoir quelle largeur de fente dessinée donne un assemblage ni trop lâche
ni impossible. La plaquette contient 11 fentes de 2,80 à 3,40 mm (profondeur 15 mm),
11 tenons en T de mêmes largeurs à essayer dedans, et une règle graduée de
0 à 100 mm gravée en tracé léger pour contrôler tes longueurs.
Réglage de découpe : celui de ton MDF 3 mm habituel (300 mm/min, 100 %, 2 passes).

**Comment lancer.** Découpe la plaquette ET les tenons dans la même matière 3 mm,
air assist allumé. Détache les tenons.

**Quoi observer.** Essaie chaque tenon dans la fente de même largeur (l'étiquette
est écrite sous chaque fente). Le bon couple = le tenon entre avec une petite
résistance et tient sans jeu quand on secoue doucement.

| Largeur essayée (mm) | 2,80 | 2,85 | 2,90 | 2,95 | 3,00 | 3,05 | 3,10 | 3,15 | 3,20 | 3,30 | 3,40 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Résultat (lâche / juste / impossible) | | | | | | | | | | | |

**La valeur gagnante** = la largeur de fente à dessiner pour emboîter du 3 mm.
Retiens-la : c'est elle que tu utiliseras dans tes dessins d'assemblage.

## 5. test-assemblage-croix — le bon jeu pour une croix qui tient

**À quoi ça sert.** Six paires de pièces de 60 × 30 mm à fente centrale.
Les deux pièces d'une paire se croisent (une fente vers le bas, une vers le haut)
et forment une croix sur une base de 60 × 60 mm. Seul le **jeu** change d'une paire
à l'autre : 0 / 0,05 / 0,10 / 0,15 / 0,20 / 0,30 mm de chaque côté
(largeur de fente dessinée = 3 mm + 2 × jeu). Le jeu est tracé en bleu sur chaque pièce.
Même réglage de découpe que le test kerf.

**Comment lancer.** MDF ou contreplaqué 3 mm, air assist allumé. Détache les
12 pièces, assemble chaque paire (les deux pièces portent le même jeu).

**Quoi observer.** Jeu 0 : souvent impossible à emboîter ou ça force et ça fend.
Trop de jeu : la croix branle. Le bon jeu = ça s'emboîte à la main, sans marteau,
et la croix reste droite.

| Jeu (mm) | 0 | 0,05 | 0,10 | 0,15 | 0,20 | 0,30 |
|---|---|---|---|---|---|---|
| Résultat (impossible / juste / branlant) | | | | | | |

## 6. test-photo-paliers — les gris pour graver une photo

**À quoi ça sert.** Dix carrés gravés à 6000 mm/min, intervalle 0,1 mm,
avec des puissances de 5 % à 50 % par pas de 5 % : tu vois quel dégradé de gris
ta matière donne vraiment, du plus pâle au plus foncé. C'est la base pour régler
une gravure photo (le gris d'une photo sortira entre ces paliers).
En dessous, une **mire de lignes fines** : des traits de 0,2 à 3,0 mm d'épaisseur
en tracé bleu, pour voir à partir de quelle finesse un détail reste lisible.

**Comment lancer.** Contreplaqué clair 3 mm de préférence (les gris se voient mieux),
air assist éteint. 

**Quoi observer.** À quel palier le gris devient-il visible ? À quel palier
devient-il trop noir (les paliers se confondent) ? Sur la mire, quelle est la
ligne la plus fine encore nette ?

| Palier (puissance) | 5 % | 10 % | 15 % | 20 % | 25 % | 30 % | 35 % | 40 % | 45 % | 50 % |
|---|---|---|---|---|---|---|---|---|---|---|
| Gris vu (invisible / pâle / moyen / foncé / noir) | | | | | | | | | | |

| Ligne la plus fine encore nette (mm) | |
|---|---|

## 7. test-charniere-vivante — plier le bois sans le casser

**À quoi ça sert.** Une bande d'essai de 120 × 40 mm avec le même motif de fentes
verticales alternées (tous les 6 mm) que le panneau de la lampe à charnière vivante.
Découpée, la bande devient souple et se plie comme une charnière.
Réglage : 550 mm/min, 100 %, 1 passe.

**Matière conseillée : contreplaqué tilleul 3 mm** (beaucoup plus souple que le MDF ;
le MDF casse souvent au pliage — tu peux essayer, mais attends-toi à une casse).

**Comment lancer.** Air assist allumé. Après découpe, plie la bande **doucement**,
un peu plus à chaque essai, en la tenant près des fentes.

**Quoi observer.** Jusqu'à quel angle ça plie sans craquer ? Des fentes qui
s'ouvrent en craquant = plier plus lentement, ou matière trop rigide.

| Angle atteint sans casse (à peu près) | |
|---|---|
| Craquements ? (non / un peu / casse) | |
| Matière essayée | |

---

## Reporter la valeur gagnante dans ta bibliothèque LightBurn (.clb)

Quand un test t'a donné TON réglage, mets-le dans ta bibliothèque de matériaux
pour le retrouver en un clic :

1. Ouvre le fichier de test dans LightBurn et clique sur le **calque gagnant**
   (dans la liste des calques, en bas à droite) : ses réglages s'affichent.
2. Ouvre la **Bibliothèque** (menu Fenêtre → Bibliothèque si elle n'est pas visible).
3. Sélectionne l'entrée à mettre à jour (par exemple « MDF — 3 mm — Découpe »).
4. Clique sur **« Modifier le calque »** (le bouton qui copie le réglage du calque
   sélectionné dans l'entrée de la bibliothèque — selon la version, il s'appelle
   « Modifier le calque » / « Edit Layer »).
5. Vérifie que la vitesse, la puissance et les passes affichées sont bien celles
   du test gagnant.
6. **Enregistre la bibliothèque** (bouton Enregistrer / Save) — sans ça, le
   changement est perdu à la fermeture.

Astuce : si tu préfères ne pas toucher à une entrée qui marche, crée d'abord une
**nouvelle entrée** (« Nouveau » dans la bibliothèque), nomme-la par exemple
« MDF 3 mm — Découpe (mon test) », puis fais les étapes 4 à 6 sur elle.

---

## Ce qu'il faut savoir sur ces fichiers

- Les réglages sont des **points de départ raisonnables** pour un Falcon2 22 W,
  pas des valeurs garanties : c'est justement le but des tests de trouver les tiennes.
- Tous les textes sont **dessinés en traits vectoriels** dans les fichiers :
  rien ne dépend d'une police de l'ordinateur.
- Tailles réelles en millimètres, dessinées à l'échelle 1:1.
- Générés pour LightBurn Pro (format .lbrn2 classique) et vérifiés fichier par
  fichier : calques, vitesses (stockées en mm/s dans le fichier), puissances et
  passes relus après génération.
