# Module 1 — Bases pratiques du froid : chaleur, pression et température

**Durée** : 4 h (théorie utile et TP 1) · **Objectif** : lire correctement pressions, températures et vide sur un banc, comprendre les échanges de chaleur et calculer un COP simple.  
**Prérequis** : savoir lire un manomètre et utiliser une calculatrice. TP uniquement sur bancs de formation encadrés.

## 1.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Température | Niveau thermique d'un corps, en °C ou en K, mesuré au contact de la paroi. | Prendre la température de l'air au lieu de celle du tube : 5 à 10 K d'écart facilement. |
| Chaleur | Énergie qui passe d'un corps chaud à un corps froid, en joules ou en kWh. | Croire que le froid « entre » dans une chambre : on extrait de la chaleur. |
| Pression relative | Pression lue au manomètre, zéro = pression atmosphérique. | Oublier que le manifold affiche 0 bar à l'arrêt alors que le circuit est déjà à 1 bar absolu. |
| Pression absolue | Pression mesurée par rapport au vide parfait ; c'est celle des tables de saturation. | Comparer une lecture de manifold à une table en absolu sans ajouter 1,013 bar. |
| Vide | Pression absolue inférieure à l'atmosphère, mesurée en microns ou en millibar au vacuomètre. | Juger le vide au cadran du manifold, qui ne distingue pas 1 000 microns de 100 microns. |
| Chaleur sensible | Chaleur qui change la température sans changer l'état : Q = m × c × ΔT. | L'appliquer pendant une vaporisation, où la température reste constante. |
| Chaleur latente | Chaleur absorbée ou libérée lors d'un changement d'état à température constante : Q = m × L. | Croire que la température du fluide monte pendant qu'il s'évapore. |
| Enthalpie (h) | Énergie par kilogramme lue sur le diagramme P-h, en kJ/kg ; seuls les écarts comptent. | Chercher un sens physique à la valeur absolue de h. |
| Puissance frigorifique | Chaleur extraite de l'enceinte par seconde, en W ou kW. | La confondre avec la puissance électrique absorbée par le compresseur. |
| COP | Rapport effet utile / puissance électrique consommée. | Comparer un COP relevé à 43 °C extérieurs à un COP de catalogue à 35 °C. |
| Diagramme P-h | Graphique pression absolue / enthalpie avec la cloche de saturation. | Lire une échelle logarithmique comme une échelle linéaire. |

Le frigoriste ne fabrique pas de froid : il déplace de la chaleur d'un endroit où on n'en veut pas vers un endroit où on peut la rejeter. Trois idées suffisent pour tout comprendre sur le terrain : la chaleur va du chaud vers le froid, la température de saturation d'un fluide dépend de sa pression, et le compresseur fournit le travail qui force ce transfert. Le manifold, les tables et le diagramme P-h ne sont que des outils pour vérifier ces trois idées.

> **À retenir** : on lit des bars relatifs au manifold et des degrés au thermomètre, mais on convertit en bars absolus dès qu'on utilise une table, un vacuomètre ou un diagramme. Un relevé sans unité, sans endroit de mesure ni heure ne vaut rien.

## 1.1 Température, pression et vide : les bons réflexes de mesure

**Mesurer une température de tube.** Utiliser une sonde à pince ou un thermomètre de contact sur le tube nu, bien serré, isolé par-dessus, et attendre une à deux minutes la stabilisation. Une sonde dans le flux d'air ou sur un tube givré donne une valeur fausse. Noter la valeur, l'unité et le point exact.

```text
T (K) = t (°C) + 273,15
Écart : 1 °C = 1 K (ne jamais ajouter 273,15 à un écart)
P absolue = P relative + 1,013 bar
```

| Grandeur | Égalité utile | Repère de terrain |
| --- | --- | --- |
| 1 bar | 100 kPa = 0,1 MPa | Unité courante des manomètres de service |
| 1 MPa | 10 bar | Plaque de réservoir ou de compresseur |
| 1 psi | 0,068 95 bar | Outils importés, bouteilles de récupération |
| 1 atm | 1,013 25 bar absolu | Zéro des manomètres relatifs au niveau de la mer |
| 1 000 microns | 1,33 mbar | Objectif courant de tirage au vide |
| 500 microns | 0,67 mbar | Objectif de vide poussé avant charge |
| 1 mbar | 100 Pa = 1 hPa | Vide moyen, vacuomètre numérique |

**Exemples de lecture.** Un manifold indique 8,3 bar en BP et 23,3 bar en HP sur un R-410A : en absolu 9,3 bar et 24,3 bar, soit environ 5 °C et 40 °C de saturation. Un manifold à −0,8 bar correspond à 0,21 bar absolu, soit 213 mbar ou 160 000 microns : le circuit est en sous-pression, pas en vide poussé.

**Repères du manifold.** Côté BP (bleu) sur l'aspiration, côté HP (rouge) sur le refoulement ou la ligne liquide. Flexibles propres, joints en bon état, jamais deux fluides dans le même manifold sans nettoyage adapté. Le vide se contrôle au vacuomètre sur un port non utilisé : descendre sous 500 microns, pompe en marche 15 à 30 min selon le volume, puis isoler et vérifier une remontée faible (moins de 100 à 200 microns en quelques minutes). Une remontée rapide signale une fuite, un flexible poreux ou de l'humidité.

**Bons réflexes.** Identifier les tuyaux (refoulement, liquide, aspiration) par traçage avant toute conclusion. Ne jamais toucher un tube susceptible d'être à −26 °C sans gants cryogéniques. Les essais de pression se font à l'azote sec avec détendeur, jamais à l'oxygène, à l'air comprimé ou au fluide seul, et sans dépasser la pression maximale de service (PS) de la plaque.

## 1.2 Chaleur sensible, latente et lecture du P-h

Dans l'évaporateur, le fluide bout à température presque constante en absorbant de la chaleur latente, puis se surchauffe légèrement avant de partir au compresseur. Dans le condenseur, la vapeur se condense à température constante, puis le liquide se refroidit un peu (sous-refroidissement). La chaleur sensible et la chaleur latente se calculent simplement :

```text
Chaleur sensible : Q = m × c × ΔT      1 kWh = 3 600 kJ
Chaleur latente  : Q = m × L
```

| Corps | c indicatif | L indicatif | Remarque de terrain |
| --- | --- | --- | --- |
| Eau | 4,18 kJ/(kg·K) | 2 257 kJ/kg à 100 °C | Calculs d'ECS et de dégivrage |
| Glace | 2,1 kJ/(kg·K) | 334 kJ/kg à 0 °C | La fusion consomme beaucoup d'énergie |
| Air sec | 1,005 kJ/(kg·K) | — | Renouvellements d'air |
| Légumes | 3,5 à 3,9 kJ/(kg·K) | — | Refroidir vite après récolte |
| R-134a | — | environ 200 kJ/kg à −10 °C | Effet frigorifique par kg |
| R-410A | — | environ 275 kJ/kg à 5 °C | Fluide très « latitudes » de changement d'état |

**Exemple — refroidir des produits.** 200 kg de légumes passent de 20 °C à 2 °C en 12 h : Q = 200 × 3,8 × 18 = 13 680 kJ, soit 3,8 kWh, donc 0,32 kW en moyenne. Ajouter la respiration, les caisses et les ouvertures de porte.

**Exemple — effet frigorifique.** 1 kg de R-134a qui s'évapore à −10 °C absorbe environ 200 kJ, soit 0,055 kWh. Avec 0,02 kg/s, la puissance frigorifique est 0,02 × 200 = 4 kW.

**Lire le P-h en cinq gestes.**

1. Relever BP et HP relatives, ajouter 1,013 bar pour obtenir les pressions absolues.
2. Lire les températures de saturation dans la table du fluide et les noter.
3. Tracer les deux horizontales BP et HP, repérer la cloche de saturation.
4. Placer les points : 1 aspiration (droite de la cloche, à BP), 2 refoulement (vapeur, à HP, plus à droite), 3 sortie condenseur (à gauche ou sur la cloche, à HP), 4 après détente (sous la cloche, à BP, même enthalpie que 3).
5. Lire h1, h2, h3 = h4 et calculer q_f = h1 − h4, w = h2 − h1, q_c = h2 − h3 ; vérifier q_c ≈ q_f + w.

**Exemple chiffré (R-134a).** À 2,0 bar absolus en évaporation et 10,2 bar absolus en condensation : h1 = 392, h2 = 424, h3 = h4 = 256 kJ/kg. q_f = 136 kJ/kg, w = 32 kJ/kg, q_c = 168 kJ/kg, COP = q_f / w = 4,25. Le bilan 168 = 136 + 32 est vérifié.

**Pièges.** Lire des bars relatifs sur un diagramme en absolu ; confondre les branches liquide et vapeur de la cloche ; placer le point 2 à la température de condensation au lieu de la température réelle de refoulement ; oublier que le cycle réel consomme plus que le cycle théorique.

## 1.3 Puissances, COP et bilan simplifié d'une enceinte

Sur le terrain, on distingue la puissance frigorifique Φ_f (effet utile), la puissance électrique P_élec (mesurée à la pince) et la puissance rejetée au condenseur Φ_c = Φ_f + P_élec.

```text
COP froid = Φ_f / P_élec       COP chaud = Φ_c / P_élec = COP froid + 1
EER = COP × 3,412              P_élec mono ≈ U × I × cos φ
P_élec triphasé ≈ 1,732 × U × I × cos φ
```

**Exemple — split 3,5 kW.** 3,5 kW de froid pour 1,1 kW électriques : COP = 3,18 ; puissance rejetée 4,6 kW ; COP chaud 4,18 ; EER = 10,85.

**Exemple — mesure sur le terrain.** Compresseur triphasé 400 V, 4,2 A par phase, cos φ 0,85 : P_élec = 1,732 × 400 × 4,2 × 0,85 = 2 472 W. Pour 7,5 kW de froid estimés, COP mesuré = 3,04. Toujours comparer aux conditions réelles (température extérieure, propreté du condenseur) et non au catalogue.

| Machine indicative | COP froid | COP chaud | À retenir |
| --- | --- | --- | --- |
| Split air/air résidentiel | 2,5 à 4,0 | 3,0 à 4,5 | Varie avec la température extérieure |
| Groupe d'eau glacée | 2,5 à 3,5 | 3,0 à 4,0 | Dépend de l'eau produite |
| PAC eau/eau ou géothermique | 4,0 à 6,0 | 4,0 à 6,0 | Bon COP, installation lourde |
| Meuble frigorifique | 1,5 à 3,0 | — | Condenseur proche de l'évaporateur |

Un COP de 2,2 sur un split annoncé à 3,2 n'est pas une preuve de malfaçon : c'est d'abord un signal pour contrôler le condenseur, la charge et le débit d'air. La limite théorique de Carnot, COP_max = T_f / (T_c − T_f) en kelvins (soit 5,26 entre −10 °C et 40 °C), sert seulement à repérer une anomalie grossière.

**Bilan simplifié d'une enceinte.** Additionner les postes, puis ajouter 10 à 20 % de marge.

| Poste | Calcul ou repère | Erreur fréquente |
| --- | --- | --- |
| Parois | Φ = U × A × ΔT, U = 1 / R | Oublier porte, ponts thermiques et passages de tuyaux |
| Produits | m × c × ΔT / temps | Oublier la respiration et les emballages |
| Air neuf, portes | Débit × 1,2 kg/m³ × 1,0 kJ/(kg·K) × ΔT, + chaleur latente | Sous-estimer les ouvertures répétées |
| Charges internes | Éclairage, ventilateurs, dégivrage | Oublier les résistances de dégivrage |
| Marge | 10 à 20 % | Prendre 100 % et dégrader la régulation |

**Exemple.** Chambre de 3 × 2 × 2,5 m (31 m², 15 m³) à 2 °C dans un local à 30 °C, panneaux de 100 mm de polyuréthane (λ = 0,025) : U = 0,25 W/(m²·K) ; parois 0,25 × 31 × 28 = 217 W, portées à 240 W avec la porte. Produits 317 W, air et humidité 80 W, charges internes 200 W : total 837 W, soit 0,96 kW avec 15 % de marge. La machine doit fournir cette puissance aux conditions réelles.

**Checklist « l'enceinte ne tient pas le froid ».** Contrôler d'abord : fermeture et joints de porte, glace sur l'évaporateur, débit des ventilateurs, propreté du condenseur, produits chauds ou portes ouvertes, consigne réelle, cycle de dégivrage. La charge en fluide ne vient qu'après.

## 1.4 TP 1 — Lire un diagramme P-h et calculer un COP

**Objectif** : relever pressions et températures sur un banc en fonctionnement, tracer les points sur le diagramme P-h du fluide, calculer q_f, w, q_c et le COP, puis comparer au COP mesuré à l'électricité.

**Matériel** : banc de formation R-134a ou R-410A, manifold deux voies et flexibles adaptés, thermomètre à pince, pince ampèremétrique, multimètre, diagramme P-h et table de saturation, fiche de relevé, calculatrice. EPI : lunettes, gants adaptés, chaussures de sécurité.

**Sécurité** : banc de formation encadré par le formateur uniquement. Aucune ouverture du circuit, aucune récupération, aucun rejet à l'atmosphère, aucun réglage de charge. Vérifier flexibles et joints avant branchement. Ne pas dépasser la pression de service. Signaler toute odeur, fuite ou bruit anormal.

**Déroulé.**

1. Faire valider par le formateur un régime stable (ventilateurs en marche, porte fermée) et noter la température ambiante.
2. Brancher le manifold : BP sur l'aspiration, HP sur le refoulement, vannes fermées ; purger les flexibles selon la procédure du formateur.
3. Relever BP et HP relatives, les convertir en bar absolus, puis relever les températures d'aspiration, de refoulement, de liquide et d'évaporation.
4. Lire les températures de saturation et calculer surchauffe (T_aspiration − T_sat BP) et sous-refroidissement (T_sat HP − T_liquide).
5. Mesurer tension et courant du compresseur, puis calculer P_élec.
6. Tracer BP et HP sur le diagramme, placer les points 1 à 4 et lire h1, h2, h3 = h4.
7. Calculer q_f, w, q_c et le COP du cycle ; si la puissance frigorifique du banc est connue, calculer le COP mesuré et comparer.
8. Rédiger la conclusion : surchauffe et sous-refroidissement obtenus, cohérence du bilan, causes probables de l'écart entre les deux COP.

**Résultat attendu** : fiche complète avec pressions absolues, températures, enthalpies, q_f, w, q_c en kJ/kg, COP du cycle, COP mesuré, surchauffe et sous-refroidissement en K. Critères de réussite : conversions correctes, lectures d'enthalpie à ±5 kJ/kg, bilan q_c = q_f + w vérifié, écart entre COP expliqué par au moins deux causes concrètes, aucune consigne de sécurité transgressée.

**Corrigé détaillé : annexe E.**

## 1.5 À retenir

- Le froid est une extraction de chaleur : le compresseur fournit le travail qui la déplace du froid vers le chaud.
- Le manifold lit des bars relatifs ; tables et diagrammes se lisent en bars absolus : ajouter 1,013 bar.
- Le vide se contrôle au vacuomètre : objectif courant sous 500 microns, maintien 15 à 30 min, remontée faible après isolement.
- Chaleur sensible : Q = m × c × ΔT ; chaleur latente : Q = m × L, à température constante.
- COP = Φ_f / P_élec ; COP chaud = COP froid + 1 ; EER = COP × 3,412 ; toujours comparer aux conditions réelles.
- Sur le P-h : évaporation horizontale vers la droite, condensation vers la gauche, détente verticale à enthalpie constante.
- Avant de suspecter un manque de charge : porte, joints, givre, ventilateurs, condenseur, dégivrage.
- Manipulation des fluides réservée aux titulaires de l'attestation d'aptitude ; récupération obligatoire, aucun rejet à l'atmosphère.
