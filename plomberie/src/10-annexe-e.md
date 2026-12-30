# Annexe E — Corrigés des TP et de l'examen

Corrigés détaillés des six TP et de l'examen final de « Plomberie & sanitaire en pratique ». Les valeurs sont des exemples de référence ou des résultats attendus sur plateau pédagogique ; sur un chantier réel, les DTU, normes, notices et conditions locales priment. Toute manipulation se fait hors pression ou sur plateau encadré, après coupure et dépressurisation.

## E.1 Corrigé du TP 1 — Mesurer pression, débit et vitesse dans un circuit

### Résultats attendus (cuivre Ø 16, diamètre intérieur 14 mm)

| Grandeur | Calcul | Valeur attendue | Tolérance |
| --- | --- | --- | --- |
| Débit à 10 L/min | Q = 10 / 1 000 / 60 | 1,667 × 10⁻⁴ m³/s | ± 5 % |
| Section intérieure (di 14 mm) | S = π × 0,014² / 4 | 1,539 × 10⁻⁴ m² | — |
| Vitesse à 10 L/min | v = Q / S | **1,08 m/s** | ± 10 % |
| Vitesse à 15 L/min | v = 2,5 × 10⁻⁴ / 1,539 × 10⁻⁴ | **1,62 m/s** | ± 10 % |
| Pertes de charge | Δp = P1 − P2 | 0,02 à 0,15 bar selon la longueur | Écart au calcul < 30 % |
| Allure des pertes | Δp(15) / Δp(10) | ≈ (15/10)² = **2,25** | Écart qualifié par écrit |

### Démarche et points clés

1. Banc inspecté, manomètres à zéro, vanne fermée ; mise en eau lente et purge de l'air.
2. P1 et P2 relevées à l'arrêt : valeurs voisines (pas de débit, donc pas de perte).
3. Débit au chrono et au seau : Q (L/min) = 60 × V (L) / t (s) ; deux mesures, moyenne retenue.
4. En fonctionnement : Δp = P1 − P2 en bar, puis × 10,2 pour obtenir des mCE.
5. Diamètre intérieur mesuré au pied à coulisse (ne pas confondre Ø extérieur et Ø intérieur) ; S puis v = Q / S avec Q en m³/s.
6. Comparaison avec les pertes estimées : longueur × perte par mètre + 15 % pour les raccords ; un écart s'explique par les coudes, la longueur réelle, le chronométrage.
7. Essais à 5, 10 et 15 L/min : les pertes suivent la loi v² (débit × 1,5 → pertes × 2,25).
8. Fin : vanne fermée, alimentation coupée, dépressurisation, vidange, essuyage.

### Erreurs fréquentes

- Confondre diamètre extérieur (16 mm) et diamètre intérieur (14 mm).
- Laisser Q en L/min dans v = Q / S sans convertir en m³/s.
- Prendre P1 et P2 à l'arrêt pour calculer une perte de charge (elles sont voisines).
- Ne pas purger l'air : débit irrégulier, mesures faussées.

## E.2 Corrigé du TP 2 — Assembler et éprouver un tronçon cuivre, PER et multicouche

### Points de contrôle corrigés

| Contrôle | Résultat attendu | Critère de réussite |
| --- | --- | --- |
| Coupe et ébavurage | Coupe perpendiculaire, aucun copeau, aucun aplatissement | Contrôle visuel et au gabarit de coupe |
| Brasage cuivre | Cordon continu sur tout le tour, pas de suintement noir, raccord immobile au refroidissement | Contrôle visuel du cordon après essuyage |
| Sertissage PER | Bague dans le bon sens, tube emboîté jusqu'au repère, mâchoire adaptée | Gabarit go/no-go conforme, marquage présent |
| Sertissage multicouche | Calibrage, insertion au repère, bague conforme | Go/no-go conforme, traçabilité |
| Épreuve | 10 bar (ou 1,5 × pression de service), 30 minutes, aucun suintement | Aucune baisse significative après correction de température ; fiche d'essai signée |
| Cotes et présentation | 1 m avec dévoiement de 10 cm, cotes au millimètre | Tronçons propres et fixés |

### Démarche corrigée

1. Tracé identique des trois tronçons, dévoiement de 10 cm ; coupe, ébavurage, calibrage.
2. Cuivre : décapage, emmanchement des coudes et du manchon, brasage tendre, refroidissement, essuyage.
3. PER : bagues en place, emboîtement au repère, sertissage, contrôle go/no-go.
4. Multicouche : cintrage ou coudes, sertissage selon le système, contrôle insertion et bague.
5. Montage de l'ensemble d'épreuve : bouchon d'un côté, pompe et manomètre de l'autre ; remplissage, purge de l'air, montée à 10 bar, relevé heure et pression.
6. Après 30 minutes : relevé de la pression finale, palpation de chaque raccord, recherche de gouttes. Si fuite sur un sertissage : dépressuriser, couper le raccord et le refaire ; jamais de « rattrapage » à la pince.
7. Dépressurisation lente, démontage, vidange au seau, séchage, rangement ; tableau d'essai rempli et signé.

### Erreurs fréquentes

- Tube non calibré ou non ébavuré avant sertissage (bague coupée, fuite).
- Mâchoire ou raccord d'un autre système ; pince mal fermée ; sertissage « repincé ».
- Baguette chauffée directement au lieu du raccord, ou raccord déplacé pendant le refroidissement.
- Ne pas purger l'air : la pression chute à la compression de l'air et fait croire à une fuite.
- Desserrer un raccord sans avoir dépressurisé.

## E.3 Corrigé du TP 3 — Dimensionner et installer une alimentation en eau froide

### Calcul de dimensionnement corrigé

1. **Débit en pointe** : lavabo 12 + douche 15 + WC 10 = **37 L/min**.
2. **Débit probable** : 37 × 0,7 = **25,9 ≈ 26 L/min**.
3. **Tronc commun / nourrice** : PER Ø 20 (di 16 mm, section 2,011 × 10⁻⁴ m², débit max conseillé 24 L/min).
   - À 26 L/min (4,333 × 10⁻⁴ m³/s) : v = 4,333 × 10⁻⁴ / 2,011 × 10⁻⁴ = **2,15 m/s**, légèrement au-dessus de 2 m/s.
   - Solution : retenir le PER Ø 20 en acceptant la pointe très brève (26 L/min approché) **ou** passer le tronc en Ø 25 (di 20 mm : v = 4,333 × 10⁻⁴ / 3,142 × 10⁻⁴ = **1,38 m/s**), solution confortable à justifier.
4. **Départ lavabo** : Ø 16 (di 12 mm) → 12 L/min = 2,0 × 10⁻⁴ m³/s ; v = 2,0 × 10⁻⁴ / 1,131 × 10⁻⁴ = **1,77 m/s** (≤ 2 m/s, limite haute).
5. **Départ douche** : Ø 16 (di 12 mm) → 15 L/min = 2,5 × 10⁻⁴ m³/s ; v = 2,5 × 10⁻⁴ / 1,131 × 10⁻⁴ = **2,21 m/s** (trop rapide) → préférer **PER Ø 20** (di 16 mm) : v = 2,5 × 10⁻⁴ / 2,011 × 10⁻⁴ = **1,24 m/s**.
6. **Départ WC** : Ø 16 (di 12 mm) → 10 L/min = 1,667 × 10⁻⁴ m³/s ; v = **1,47 m/s** (OK).

**Choix retenu (exemple)** : tronc en Ø 25, départs douche en Ø 20, départs lavabo et WC en Ø 16 ; chaque diamètre est justifié par la vitesse et le débit.

### Points de contrôle corrigés

| Contrôle | Résultat attendu |
| --- | --- |
| Calcul de débit | Somme 37 L/min, simultanéité 0,7, débit probable ≈ 26 L/min |
| Diamètres | Vitesse ≤ 2 m/s sur le tronc ; départs adaptés aux débits |
| Pose | Tubes sous gaine, colliers réguliers, pas de pli, robinets d'arrêt accessibles, repérage EF |
| Sertissages | Bagues au bon endroit, go/no-go conforme, marquage présent |
| Épreuve | Pression tenue 30 minutes sans baisse significative, aucun suintement, fiche d'essai remplie |
| Mise en service | Chaque départ coule correctement, robinets étanches, étiquettes posées |

**Critères de réussite** : installation étanche à l'épreuve, tableau de dimensionnement et fiche d'essai complets, vitesse du tronc calculée et inférieure à 2 m/s (ou solution en Ø 25 justifiée), plateau propre et dépressurisé.

## E.4 Corrigé du TP 4 — Installer et mettre en service un chauffe-eau électrique

### Contrôles et valeurs attendues

| Contrôle | Résultat attendu |
| --- | --- |
| Remplissage et purge | Ballon plein (robinet d'eau chaude ouvert jusqu'à écoulement continu), aucun coup de bélier, aucune fuite |
| Ordre des organes | EF → groupe de sécurité → ballon → EC → mitigeur thermostatique avec clapets anti-retour |
| Groupe de sécurité | Monté sur l'entrée froide dans le bon sens, vidange dirigée vers un orifice visible et non obstrué |
| Vase d'expansion sanitaire | En place, raccordé, non dégonflé |
| Électricité | Intensité conforme à la plaque à ± 10 % (ex. 2 400 W / 230 V ≈ 10,4 A), terre vérifiée, aucun échauffement |
| Température au ballon | 55 à 60 °C |
| Sortie au mitigeur | ≤ 38 °C, butée antibrûlure réglée |
| Groupe en chauffe | Légère goutte possible à la dilatation ; soupape testée ; vidange libre |
| Panne simulée | Identifiée (ex. thermostat réglé bas → eau tiède ; résistance débranchée → pas de chauffe ; thermostat en sécurité → pas d'eau chaude) et corrigée |
| Remise en état | Alimentation et eau coupées, ballon dépressurisé et vidangé, banc essuyé |

### Démarche corrigée

1. Identification des piquages (EF en bas, EC en haut), plaque (puissance, volume, pression admissible), support vérifié.
2. Montage du groupe de sécurité sur l'entrée d'eau froide, raccordement du vase et de la vidange ; raccordement EF/EC ; mitigeur thermostatique avec clapets anti-retour.
3. Ouverture de l'eau froide et d'un robinet d'eau chaude pour purger l'air ; remplissage complet jusqu'à débit continu ; contrôle de l'étanchéité des raccords.
4. Raccordement électrique vérifié par l'encadrant ; mise sous tension **après** remplissage ; mesure de U, I et P comparée à la plaque.
5. Thermostat à 55–60 °C ; relevé de la température initiale et de l'heure ; après montée en température : température au mitigeur, réglage de la butée à 38 °C, contrôle du groupe et de l'absence de fuite.
6. Panne simulée : observer le symptôme, mesurer (tension, intensité, continuité de la résistance, réglage du thermostat), corriger, revérifier.
7. Coupure, dépressurisation, vidange, rangement ; fiche de mise en service remplie.

### Erreurs fréquentes

- Mettre sous tension avant le remplissage complet (résistance grillée).
- Boucher le groupe de sécurité ou sa vidange ; oublier le vase d'expansion sanitaire.
- Inverser eau froide et eau chaude, ou rétablir l'eau chaude sans clapet anti-retour.
- Régler le ballon à 45 °C (risque de légionelle) ou le mitigeur au-delà de 38 °C.
- Intervenir sur la partie électrique sans coupure ni vérification d'absence de tension.

## E.5 Corrigé du TP 5 — Tracer et assembler une évacuation avec pente et ventilation

### Résultats attendus

| Contrôle | Résultat attendu |
| --- | --- |
| Chute lavabo | 3 m × 2 cm/m = **6 cm** |
| Chute collecteur | 4 m × 1 cm/m = **4 cm** |
| Pente mesurée | Lavabo ≈ 2 cm/m ; collecteur ≈ 1 cm/m (± 0,2 cm/m) |
| Raccordement | Culotte à 45° ou courbe ; aucun té à 90° horizontal ; aucun raccord noyé |
| Siphon | Garde d'eau ≥ 50 mm, démontable, étanche |
| Ventilation primaire | Continue jusqu'en haut, même diamètre, sans réduction ni chicane, non raccordée à la VMC |
| Regard de visite | Au changement de direction important |
| Essai à l'eau | 10 L au lavabo + 6 L au WC : écoulement rapide, aucune fuite, aucun glouglou, aucune odeur |
| Supports | Espacés de 0,5 à 1 m, solides, alignés |

### Démarche corrigée

1. Calcul des chutes (6 cm et 4 cm) et vérification de la hauteur disponible avant tracé.
2. Tracé de la ligne de pente au cordeau ou au laser ; repérage des supports et du regard.
3. Coupe, ébavurage et chanfrein des tubes ; présentation à blanc et numérotation des pièces.
4. Pose du collecteur Ø 100 à 1 cm/m, de la chute, de la courbe de pied et de la culotte à 45°.
5. Départ lavabo Ø 32/40 avec siphon accessible et pente de 2 cm/m raccordé sur la culotte.
6. Montage de la ventilation primaire au sommet de la chute, sans réduction ; regard au changement de direction.
7. Contrôle de la pente en plusieurs points au niveau : aucune contre-pente, aucun point bas.
8. Séchage de la colle selon la notice (≈ 24 h pour le PVC collé) ou contrôle des emboîtements à joint ; essai à l'eau (10 L + 6 L) en observant les raccords.
9. Dépose du bouchon d'essai de la ventilation, contrôle de l'absence de glouglou et d'odeur, nettoyage du siphon, remise en place.
10. Fiche complétée (pentes mesurées, diamètres, observations), plateau nettoyé.

### Erreurs fréquentes

- Contre-pente ou point bas créé par un support mal réglé.
- Té à 90° horizontal sur un départ (retenue, bouchons récurrents).
- Siphon inaccessible ou garde d'eau insuffisante ; siphon supprimé « pour que ça coule mieux ».
- Ventilation primaire réduite, coudée à outrance ou raccordée à la VMC.
- Essai à l'eau avant séchage complet de la colle (fuite aux emboîtements).

## E.6 Corrigé du TP 6 — Localiser une fuite et déboucher une canalisation

### Partie A — Localisation de la fuite

| Étape | Résultat attendu |
| --- | --- |
| Mise en eau | Pression notée (2 à 3 bar), étanchéité apparente vérifiée |
| Fermetures successives | Tronçon fautif identifié : pression stable ou débitmètre arrêté quand la bonne vanne est fermée |
| Confirmation | Papier absorbant séché placé sous chaque jonction : première trace humide localisée |
| Écoute | Stéthoscope/géophone : point le plus sonore repéré, bruits parasites éliminés |
| Inspection | Endoscope si zone cachée : raccord desserré, joint pincé ou tube fissuré identifié |
| Réparation | Resserrement/remplacement du raccord, joint neuf, ou remplacement du tronçon fissuré |
| Vérification | Remise en eau, purge ; pression stable après 15 minutes ; aucun suintement |

### Partie B — Débouchage de la canalisation

| Étape | Résultat attendu |
| --- | --- |
| Constat | 5 L versés : niveau et lenteur notés ; sol et mur protégés |
| Écumage | Grille retirée, eau stagnante écumée, cheveux visibles retirés |
| Ventouse | Orifice secondaire bouché, 5 à 10 pompages fermes, retrait sec ; essai à 5 L |
| Furet manuel | Introduit doucement jusqu'au contact, manivelle, accrochage, retrait avec chiffon ; essai |
| Essai final | 10 L s'évacuent franchement, siphon rempli (garde d'eau), aucun glouglou, aucune fuite |
| Hygiène et traçabilité | Matériel, sol et siphon nettoyés et désinfectés ; grille remise ; fiche d'intervention complète |

### Critères de réussite et erreurs fréquentes

- Fuite localisée sans démontage inutile et réparée durablement.
- Canalisation débouchée avec les seuls outils mécaniques, aucun produit chimique, aucun outil forcé, aucun dégât.
- Fiche complète : constat, tests, actions, pièces, heure, signature ; sol sec et outils rangés.
- Erreurs : desserrer un raccord sous pression ; verser un déboucheur sur un bouchon total ; forcer le furet ; oublier le nettoyage/désinfection ou la fiche.

## E.7 Corrigé de l'examen final

### Partie 1 — Questions courtes (20 points, 2 pts par question)

1. 1 bar ≈ 10,2 mCE, donc 3 bar ≈ **30,6 mCE**. Gagner 10 m de hauteur coûte environ **1 bar** (10 / 10,2 = 0,98 bar).
2. En distribution, on vise **0,5 à 2 m/s**. Trop faible : risque de stagnation, dépôts, développement microbien ; trop élevée : pertes de charge en v², bruit, érosion et coups de bélier.
3. Catégories **1** (aucun risque), **2** (altération du goût, de l'odeur, de la couleur ou de la température), **3** (danger pour la santé), **4** (danger mortel), **5** (risque microbien ou viral grave). Pour la catégorie 5 : **coupure physique** (surverse, écoulement libre, entrée d'air), pas un simple clapet.
4. Parce que le liquide du circuit chauffage (produits de traitement, corrosion, boues) ou de l'arrosage (engrais, pesticides, terre) pourrait être refoulé dans le réseau d'eau potable en cas de contre-pression ou de siphonnage. La protection se choisit selon la catégorie de risque NF EN 1717 : clapet, disconnecteur ou coupure physique.
5. WC : **Ø 100**, pente **1 cm/m** (mini 0,5 à 1 cm/m). La ventilation primaire (chute prolongée en toiture, même diamètre, sans réduction) maintient la pression atmosphérique dans le réseau et évite le désamorçage des siphons et les glouglous.
6. **Garde d'eau de 50 mm minimum**. Il se désamorce par dépression (chute non ventilée), par évaporation ou entraînement lors d'un long arrêt, ou par siphonnage/aspiration mécanique ; il peut aussi être bouché ou supprimé.
7. Couper l'électricité au disjoncteur dédié, vérifier l'absence de tension si l'on intervient sur la partie électrique ; fermer l'eau froide, dépressuriser et vidanger le ballon (attention : eau chaude, brûlures) ; attendre le refroidissement ; ne jamais intervenir sous tension ni remettre sous tension un ballon vide ; remplacer joints et pièces par des pièces adaptées.
8. Stockage ECS **55 à 60 °C (60 °C conseillé)** pour limiter la prolifération de la légionelle (qui se développe entre 25 et 45 °C) et disposer d'un volume suffisant. Sortie mitigeur thermostatique limitée à **38 °C** pour éviter les brûlures.
9. **PER** : craint les UV et le gel, forte dilatation (≈ 70 mm sur 10 m pour 50 K), pose sous gaine obligatoire en encastré. **Multicouche** : sensible aux chocs et au gel, calibrage obligatoire avant sertissage. (Les deux exigent raccord, mâchoire et outillage du même système.)
10. **Cartouche usée ou joints de base** (ou siège entartré). Réparation : fermer l'eau, démonter le levier/cartouche, remplacer la cartouche et les joints, remonter, rouvrir et tester ; si le siège est entartré, le détartrer ou remplacer le corps.

### Partie 2 — Exercices et calculs (40 points)

#### Exercice 1 — Débit, section et vitesse (10 points)

1. 12 L/min = 12 × 10⁻³ / 60 = **2,0 × 10⁻⁴ m³/s**.
2. S = π × D² / 4 = π × 0,014² / 4 = **1,539 × 10⁻⁴ m²**.
3. v = Q / S = 2,0 × 10⁻⁴ / 1,539 × 10⁻⁴ = **1,30 m/s**. C'est dans la plage recommandée **0,5 à 2 m/s** (confortable).
4. Di = 12 mm : S = π × 0,012² / 4 = 1,131 × 10⁻⁴ m² ; v = 2,0 × 10⁻⁴ / 1,131 × 10⁻⁴ = **1,77 m/s**. Acceptable mais proche de la limite de 2 m/s ; une longueur importante ou des coudes rendraient la solution limite.
5. 24 L/min = 4,0 × 10⁻⁴ m³/s ; v = 4,0 × 10⁻⁴ / 1,539 × 10⁻⁴ = **2,60 m/s** > 2 m/s. Il faut **augmenter le diamètre** (ex. di 16 mm : v = 4,0 × 10⁻⁴ / 2,011 × 10⁻⁴ = 1,99 m/s, ou Ø supérieur) ou **réduire le débit** ; sinon pertes de charge, bruit et usure.

#### Exercice 2 — Pression et pertes de charge (10 points)

1. Δp = 3,0 − 2,7 = **0,3 bar** = **30 kPa** ; en mCE : 0,3 × 10,2 = **3,06 mCE**.
2. Par mètre : 0,3 / 20 = **0,015 bar/m** ; pour 10 m : **0,15 bar**.
3. Les pertes varient comme le carré de la vitesse (donc du débit) : débit doublé → pertes **× 4**, soit 0,3 × 4 = **1,2 bar** sur le tronçon. Pression en bout ≈ 3,0 − 1,2 = **1,8 bar** (en supposant la pression amont maintenue ; en réalité la courbe de la pompe ou du réseau peut faire varier l'amont).
4. Trois causes parmi : filtre à tamis encrassé ; mousseur ou aérateur entartré ; flexible plié ou écrasé ; robinet d'arrêt partiellement fermé ; réducteur de pression réglé trop bas ou défaillant ; diamètre de tube insuffisant ou longueur excessive ; clapet anti-retour grippé ; pompe ou surpresseur faible.
5. Pression minimale souhaitée à une douche : **1 à 1,5 bar** (selon le mitigeur et la pomme de douche).

#### Exercice 3 — Chauffe-eau et eau chaude sanitaire (10 points)

1. V_ch = 150 × (38 − 12) / (60 − 12) = 150 × 26 / 48 = **81,25 L** (≈ 81 L d'eau à 60 °C + 69 L d'eau froide).
2. E = m × c × ΔT = 150 × 4,18 × (55 − 15) = 150 × 4,18 × 40 = **25 080 kJ** = 25 080 / 3 600 = **6,97 kWh**.
3. Durée = E / P = 6 966,7 / 2 400 = **2,90 h** (environ 2 h 54 min).
4. Parce que la légionelle prolifère entre **25 et 45 °C** : un ballon stocké à 45 °C est dans la zone de prolifération et ne dispose d'aucune marge de sécurité sanitaire ; il faut stocker à 55–60 °C et limiter la température à la sortie par un mitigeur thermostatique.
5. Cause probable : **vase d'expansion sanitaire dégonflé ou percé** (ou membrane morte), ou soupape entartrée/défectueuse. Action : contrôler le vase (pression de gonflage, membrane), le regonfler ou le remplacer ; vérifier/détartrer ou remplacer la soupape ; ne jamais boucher la vidange du groupe.

#### Exercice 4 — Évacuation et ventilation (10 points)

1. Lavabo : 3 m × 2 cm/m = **6 cm** de chute ; collecteur : 4 m × 1 cm/m = **4 cm**.
2. Un té à 90° horizontal freine brutalement l'écoulement, crée une rétention et un dépôt de matières ; il favorise les bouchons. On utilise une **culotte à 45°** ou une **courbe à 45°** orientée dans le sens du flux.
3. La ventilation primaire est le prolongement de la chute jusqu'en toiture, au **même diamètre**, sans réduction ni chicane, non raccordée à la VMC. Elle équilibre les pressions dans le réseau : lors d'une chasse ou d'un écoulement, elle évite la dépression qui viderait les siphons (désiphonnage) et les surpressions.
4. **Siphon désamorcé ou dépression due à une ventilation insuffisante ou bouchée** (glouglou = passage d'air par le siphon). Actions : nettoyer le siphon et le remplir, vérifier la garde d'eau, contrôler/rétablir la ventilation primaire ou secondaire, vérifier l'absence de bouchon partiel en aval.
5. **Siphon absent, sec, ou joint de cuvette/raccord défectueux** permettant le passage direct des odeurs (sans mouvement d'air important).

### Partie 3 — Cas pratiques (40 points)

#### Cas 1 — Fuite sous l'évier et dégât des eaux (20 points)

1. **Conduite immédiate (4 pts)** : couper l'eau au compteur ou à la vanne générale (le robinet sous l'évier étant manifestement inefficace) ; couper l'électricité au tableau si la zone est proche ou humide ; protéger le meuble, le sol et les objets, éponger et limiter la propagation ; ouvrir le meuble et identifier visuellement l'origine ; sécuriser la zone (sol glissant) ; vérifier si d'autres appareils sont touchés ; prévenir le client et, si besoin, l'assurance ; appeler un professionnel si la fuite est en amont ou dans un mur.
2. **Hypothèses (3 pts)** : (a) robinet d'arrêt sous l'évier qui ne ferme pas (presse-étoupe, clapet usé, fuite interne) ; (b) flexible ou raccord d'alimentation fissuré/desserré **en amont** du robinet ; (c) joint de siphon écrasé/manquant, siphon fendu, bonde desserrée ou tuyau d'évacuation mal emboîté (fuite d'eaux usées) ; (d) fuite au niveau de l'arrivée d'eau de l'évier (raccord, joint) ; (e) fêlure de la cuve ou de la bonde.
3. **Méthode de localisation sans casser (5 pts)** : sécher les raccords et placer du papier absorbant sous chacun ; remettre l'eau progressivement et observer la première trace humide ; si le robinet est fermé et que l'eau continue, fermer le compteur puis rouvrir un point d'eau pour dépressuriser et vérifier si la fuite cesse (fuite en amont) ; ouvrir l'eau chaude/le mitigeur pour localiser côté EF ou EC ; observer, écouter (écoulement, sifflement), palper les jonctions ; si la fuite est dans un mur ou un plancher, utiliser un endoscope ou une caméra thermique pour l'eau chaude ; ne pas percer au hasard.
4. **Réparation et essais (4 pts)** : sur l'évacuation : remplacer joints et siphon, remboîter à fond, serrer à la main ; sur l'alimentation : remplacer le flexible ou le raccord, remettre un joint neuf, resserrer modérément (deux clés) ; remplacer le robinet d'arrêt s'il ne ferme plus. Puis rouvrir l'eau progressivement, purger, essuyer, tester sous pression plusieurs minutes (et tirer de l'eau au robinet et à la chasse pour tester l'évacuation) ; vérifier l'absence de nouvelle trace, assécher le meuble et recommander son remplacement s'il est gonflé.
5. **Conclusion du rapport (4 pts)** — exemple : « Fuite localisée sous l'évier au niveau du flexible d'arrivée d'eau froide et du robinet d'arrêt qui ne fermait plus. L'eau a coulé alors que le robinet était fermé, ce qui a motivé la coupure au compteur. Le flexible et le robinet d'arrêt ont été remplacés, joints neufs, et l'étanchéité contrôlée sous pression pendant 15 minutes sans suintement. Le meuble sous évier présente un gonflement en partie basse ; son remplacement est recommandé. Chantier essuyé, fiche de contrôle remise au client. »

#### Cas 2 — Rénovation d'une salle de bains : douche et WC suspendu (20 points)

1. **Vérifications préalables (4 pts)** : nature et portance du mur (mur porteur ou renfort pour le bâti-support), état du sol et de la dalle (charge du WC suspendu), réseaux existants (alimentation EF/EC, évacuation Ø 100, électricité, VMC, chauffage) repérés au détecteur avant perçage ; cheminement et pente possible de l'évacuation de la douche jusqu'au collecteur ; diamètre et encombrement du bâti-support ; autorisation du client, plan validé, carrelage/étanchéité à reprendre ; accès à la trappe de visite prévu ; conformité électrique de la salle de bains (volumes, liaisons, DDR 30 mA).
2. **Alimentation en eau froide de la douche (4 pts)** : débit indicatif 12 à 15 L/min ; diamètre adapté (cuivre Ø 14–16 ou PER Ø 16–20) pour rester ≤ 2 m/s ; départ depuis la nourrice ou le tronc avec robinet d'arrêt accessible ; alimentation chaude et froide vers le mitigeur thermostatique avec clapets anti-retour ; passage sous gaine hors gel, colliers réguliers ; raccords à sertir contrôlés go/no-go ou brasage soigné ; **épreuve d'étanchéité à l'eau** (≈ 1,5 × pression de service, ≥ 30 min) avant fermeture ; repérage EF/EC.
3. **Évacuation de la douche (4 pts)** : tube **Ø 40 (ou 50)**, pente **1 à 2 cm/m** régulière, sans point bas ; siphon de douche démontable avec **garde d'eau ≥ 50 mm** accessible par la grille ; raccordement au collecteur Ø 100 par **culotte à 45°**, jamais par un té à 90° horizontal ; ventilation primaire en place (ou ventilation secondaire si le départ est éloigné) ; supports tous les 0,5 à 1 m ; essai à l'eau avant carrelage ; étanchéité périphérique au silicone sanitaire sur surface propre et sèche.
4. **WC suspendu sur bâti-support (4 pts)** : bâti-support fixé solidement au mur porteur et au sol (tiges, chevilles adaptées, platine), de niveau ; hauteur d'assise 40–43 cm ; évacuation Ø 100 avec pente ≈ 1 cm/m ou selon la notice ; adaptation de la sortie au collecteur (courbe, raccord) ; mécanisme de chasse et robinet d'arrêt accessibles par la **trappe de visite** ; charge admissible respectée ; fixation de la cuvette sur le bâti avec les kits et entretoises fournis, sans serrer excessivement ni casser la céramique ; joint contre le mur et silicone sanitaire ; essai de stabilité et de chasse avant fermeture.
5. **Épreuves et compte rendu (4 pts)** : épreuve d'étanchéité de l'alimentation avant fermeture ; essai de la douche (débit, température ≤ 38 °C au thermostatique, absence de fuite, bon écoulement, pas de glouglou, pas d'odeur, siphon plein) ; essai de chasse, contrôle de l'évacuation Ø 100 et de l'absence de fuite à la base du bâti ; essai de la trappe et accès aux robinets. Compte rendu : identification du chantier, plans et cotes, matériaux et références installés, résultats de l'épreuve (pression, durée), valeurs relevées (débit, température), points de contrôle, anomalies/réserves, photos, recommandations d'entretien, signatures.

### Barème de réussite

| Partie | Points | Seuil indicatif |
| --- | --- | --- |
| Questions courtes | 20 | ≥ 14 |
| Exercices et calculs | 40 | ≥ 28 |
| Cas pratiques | 40 | ≥ 28 |
| **Total** | **100** | **≥ 70** |

En dessous de 70/100, reprendre les modules correspondant aux points perdus et refaire les TP concernés avant de se représenter.
