# Bibliothèques de matériaux LightBurn — Lasers CO2

Pack **Laser Facile** : bibliothèques de matériaux au format LightBurn (`.clb`) pour lasers **CO2**.

## Contenu du pack

| Fichier | Machine visée |
|---|---|
| `co2-40w-k40.clb` | CO2 40 W (type K40) |
| `co2-55w-p2.clb` | CO2 55 W (type xTool P2) |
| `co2-80w-omtech.clb` | CO2 80 W (type OMTech) |

Chaque bibliothèque contient les mêmes 10 matières (26 réglages par fichier) :

- **Acrylique** (transparent et coloré — en CO2, même réglage) : découpe 3, 5 et 10 mm + gravure
- **MDF** : découpe 3 et 6 mm + gravure
- **Contreplaqué tilleul** : découpe 3 et 5 mm + gravure
- **Cuir véritable** 2 mm : découpe + gravure
- **Verre** : gravure de surface uniquement
- **Miroir** : gravure de surface, **par l'arrière, côté tain**
- **Tissu (coton)** : découpe + gravure légère
- **Carton ondulé** 3 mm : découpe + tracé
- **Caoutchouc pour tampons** 2,5 mm : gravure profonde (intervalle 0,08 mm) + découpe
- **Papier** 0,2 mm : découpe + gravure, sans air assist

Les réglages sont affichés en clair dans LightBurn (mm/min, %, passes). Dans les fichiers, les vitesses sont stockées en mm/s, comme l'exige le format LightBurn.

## ⚠️ Toutes les valeurs sont des ESTIMATIONS

Chaque réglage est marqué « (estimation) ». Ce sont des points de départ pour des machines génériques : la puissance réelle d'un tube CO2 varie selon son âge, son alignement, la focale et l'état des miroirs et de la lentille.

**Avant tout travail réel, validez chaque matière avec une grille de test** (petits carrés à puissances et vitesses croissantes) sur une chute du même matériau, et corrigez la bibliothèque avec vos valeurs éprouvées.

## Compatibilité — à lire avant tout

- Ce pack vise les lasers CO2 **compatibles LightBurn** (contrôleurs GRBL, Ruida, etc.).
- **Glowforge n'utilise PAS LightBurn** : c'est un logiciel fermé, propriétaire, qui ne peut pas importer de fichiers `.clb`. Ce pack ne sert donc à rien sur une Glowforge.
- Vérifiez le réglage **S-value** (et, selon la machine, le type de contrôleur déclaré dans LightBurn) : une échelle de puissance mal configurée fausse tous les pourcentages de la bibliothèque.

## CO2 ou diode : ce qui change

- **Acrylique transparent** : un laser diode (450 nm, lumière visible) le traverse sans le marquer ; un CO2 (10 600 nm) le **découpe et le grave** sans problème, transparent ou coloré.
- **Verre et miroir** : gravure de surface possible en CO2 (le verre ne se découpe pas).
- **Métal** : il reste **hors de portée en gravure directe**, en CO2 comme en diode de cette gamme — pas de gravure dans le métal sans revêtement ou produit de marquage adapté.

## Charger une bibliothèque dans LightBurn

1. Ouvrez LightBurn.
2. Ouvrez la fenêtre **Bibliothèque** (menu Fenêtre → Bibliothèque, si elle n'est pas affichée).
3. Cliquez sur **Charger** et sélectionnez le fichier `.clb` de votre machine.
4. Pour appliquer un réglage : sélectionnez un matériau et une épaisseur, puis cliquez sur **Assigner au calque** (ou glissez le réglage sur le calque voulu).
5. Après vos tests, enregistrez vos corrections avec **Enregistrer** pour conserver votre version personnalisée.

## ⚠️ Avertissements de sécurité CO2 — à lire en entier

- **Ne laissez JAMAIS la machine sans surveillance** pendant une découpe ou une gravure. Un départ de feu est toujours possible, surtout avec le bois, le carton, le papier, le tissu et l'acrylique.
- **Extraction des fumées obligatoire** : travaillez avec une extraction efficace vers l'extérieur. Les fumées de découpe sont nocives même pour les matériaux « autorisés ».
- **Lunettes de protection adaptées au CO2** : le faisceau CO2 est à **10 600 nm** (infrarouge, invisible). Portez uniquement des lunettes certifiées pour cette longueur d'onde. **Les lunettes pour laser diode (450 nm) ne protègent PAS contre un CO2.**
- **Matériaux INTERDITS — ne les découpez et ne les gravez jamais :**
  - **PVC et vinyle** : ils dégagent des **gaz chlorés mortels** et corrodent l'intérieur de la machine.
  - **Similicuir** (souvent à base de PVC), **polycarbonate**, **ABS**, **téflon (PTFE)**, **néoprène**, **résines époxy**, et **tout plastique inconnu** : fumées toxiques et/ou découpe dangereuse ou impossible.
  - En cas de doute sur la composition d'un matériau : **ne le mettez pas dans la machine**.
- Le cuir doit être du **cuir véritable** (le similicuir est interdit, voir ci-dessus).
- Gardez un extincteur adapté à portée de main et la machine fermée pendant le travail, chaque fois que sa conception le permet.

---

*Pack Laser Facile — valeurs de départ estimées, à valider par vos propres tests.*
