# Module 2 — Fluides frigorigènes et réglementation

**Durée** : 5 h (théorie, lecture d'étiquettes et exercices) · **Objectif** : identifier un fluide, lire son étiquette, calculer sa charge en tonnes équivalent CO₂ et appliquer les obligations de récupération et de contrôle d'étanchéité.  
**Prérequis** : module 1. Aucune manipulation de fluide sans attestation d'aptitude en vigueur et sans encadrement.

## 2.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Fluide frigorigène | Composé qui s'évapore et se condense à des températures adaptées, en transportant de la chaleur. | Parler de « gaz » pour un fluide qui est liquide sous pression dans une bouteille ou une ligne liquide. |
| GWP / PRP | Pouvoir de réchauffement global à 100 ans, comparé au CO₂ (GWP du CO₂ = 1). | Utiliser un GWP « récent » alors que la réglementation F-Gas se réfère à une valeur réglementaire précise : vérifier la table applicable. |
| ODP | Potentiel d'appauvrissement de la couche d'ozone (R-11 = 1). | Croire que tous les HFC sont sans effet sur le climat parce qu'ils ont un ODP nul. |
| Classe ASHRAE | Deux caractères : A ou B (toxicité), 1, 2L, 2 ou 3 (inflammabilité). | Traiter un A2L comme un A1 : le R-32 est légèrement inflammable et impose des précautions. |
| tCO₂eq | Charge en kg × GWP / 1 000, en tonnes équivalent CO₂. | Oublier de diviser par 1 000 et annoncer des kg au lieu de tonnes. |
| Récupération | Transfert du fluide d'un circuit vers une bouteille de récupération agréée, sans rejet à l'atmosphère. | Récupérer plusieurs fluides dans la même bouteille : mélange irrécupérable. |
| Recyclage | Nettoyage du fluide sur site (filtration, déshydratation) pour réutilisation dans le même équipement. | Confondre recyclage sur site et régénération en usine. |
| Régénération | Retraitement industriel du fluide pour retrouver les spécifications d'un fluide neuf. | Croire qu'un fluide récupéré est automatiquement régénéré. |
| Huile POE | Huile polyolester hygroscopique, utilisée avec les HFC et HFO. | Laisser un bidon ouvert : elle absorbe l'humidité et forme des acides. |
| Attestation d'aptitude | Document personnel obligatoire autorisant la manipulation des fluides frigorigènes, par catégorie (A1, A2, B, C, D, E, V depuis l'arrêté du 21 novembre 2025). | Confondre l'attestation d'aptitude du technicien avec l'attestation de capacité de l'entreprise. |
| Étiquette | Plaque ou autocollant indiquant le fluide, la charge, les tCO₂eq et les consignes. | Se fier à la couleur des bouteilles sans lire la désignation. |

Un fluide frigorigène est choisi pour ses propriétés thermiques, mais aussi pour sa sécurité, son impact environnemental et sa compatibilité avec l'huile et les matériaux. Le cadre réglementaire européen encadre strictement sa manipulation : seul un opérateur titulaire de l'attestation d'aptitude en vigueur peut intervenir sur un circuit, et l'entreprise doit détenir une attestation de capacité. La règle de base tient en une phrase : **on récupère tout, on ne rejette jamais rien à l'atmosphère**.

> **Sécurité** : un fluide frigorigène peut être asphyxiant (plus dense que l'air), provoquer des brûlures par le froid et, pour les classes A2L, A3 ou B2L, s'enflammer ou empoisonner. Ne jamais pénétrer dans une fosse ou un local sans ventilation ni détecteur adapté.

## 2.1 Familles de fluides, classes de sécurité et fluides du marché

| Famille | Exemples | Points clés | Statut actuel |
| --- | --- | --- | --- |
| CFC | R-12, R-11 | ODP élevé, GWP très élevé | Interdits (protocole de Montréal) |
| HCFC | R-22 | ODP faible mais réel, GWP élevé | Interdits à la commercialisation, encore présents en maintenance |
| HFC | R-410A, R-32, R-134a, R-404A, R-407C | ODP nul, GWP de 675 à 4 000 environ | Encadrés par le F-Gas, quotas et interdictions progressives |
| HFO | R-1234yf, R-1234ze | GWP très faible, souvent A2L | Solution en développement, prix élevé |
| Naturels | R-744 (CO₂), R-717 (ammoniac), R-290 (propane), R-600a (isobutane) | GWP 0 à 3, propriétés très différentes | Encouragés, mais toxicité ou inflammabilité à maîtriser |

**Classes de sécurité ASHRAE.** La première lettre désigne la toxicité : A = faible, B = élevée. Le chiffre désigne l'inflammabilité : 1 = incombustible, 2 = inflammabilité faible, 2L = inflammabilité faible avec vitesse de combustion lente, 3 = inflammabilité élevée. Exemples : R-410A et R-134a sont A1 ; R-32 et R-1234yf sont A2L ; R-290 et R-600a sont A3 ; l'ammoniac R-717 est B2L.

| Classe | Signification | Fluides concernés | Réflexes |
| --- | --- | --- | --- |
| A1 | Faible toxicité, incombustible | R-410A, R-134a, R-404A, R-744 | Ventilation, EPI, détecteur d'oxygène en point bas pour le CO₂ |
| A2L | Faible toxicité, légèrement inflammable | R-32, R-1234yf, R-454B | Pas de flamme ni d'étincelle, ventilation, détecteur A2L, charge limitée |
| A3 | Faible toxicité, très inflammable | R-290, R-600a | Zone ATEX, pas de source d'ignition, outils antistatiques, charge strictement limitée |
| B1 | Toxicité élevée, incombustible | R-123, R-245fa | AEP, détecteur de gaz, protection respiratoire |
| B2L | Toxicité élevée, légèrement inflammable | R-717 (ammoniac) | Spécialistes uniquement, ARI, détecteur NH₃, procédure d'urgence |
| B3 | Toxicité élevée, très inflammable | — (rare en froid) | Interdiction ou encadrement très strict |

| Fluide | Famille | GWP indicatif | Classe | ODP | P_abs à 0 °C | P_abs à 40 °C |
| --- | --- | --- | --- | --- | --- | --- |
| R-410A | HFC (mélange quasi azéotrope) | 2 088 | A1 | 0 | 8,0 bar | 24,3 bar |
| R-32 | HFC | 675 | A2L | 0 | 8,1 bar | 24,8 bar |
| R-134a | HFC | 1 430 | A1 | 0 | 2,93 bar | 10,2 bar |
| R-404A | HFC (mélange zéotrope) | 3 922 | A1 | 0 | 6,2 bar | 18,3 bar |
| R-407C | HFC (mélange zéotrope) | 1 774 | A1 | 0 | 4,7 bar | 16,5 bar |
| R-1234yf | HFO | 4 | A2L | 0 | 3,2 bar | 10,2 bar |
| R-290 | Naturel (propane) | 3 | A3 | 0 | 4,74 bar | 13,7 bar |
| R-600a | Naturel (isobutane) | 3 | A3 | 0 | 1,60 bar | 5,30 bar |
| R-717 | Naturel (ammoniac) | 0 | B2L | 0 | 4,29 bar | 15,5 bar |
| R-744 | Naturel (CO₂) | 1 | A1 | 0 | 34,9 bar | critique à 31 °C |
| R-22 | HCFC | 1 810 | A1 | 0,055 | 5,0 bar | 15,3 bar |

*Valeurs indicatives, arrondies, à vérifier dans la table du constructeur et dans la version en vigueur de la réglementation. Le R-744 n'a pas de condensation possible à 40 °C : son point critique est à environ 31 °C et 73,8 bar.*

**Choix du fluide sur le terrain.** On part de l'application (froid commercial, climatisation, pompe à chaleur, industrie), de la plage de températures, de la charge admissible et de la classe de sécurité du local. Un split résidentiel récent utilise souvent du R-32 (A2L) ; un meuble hermétique utilise du R-600a ou du R-290 (A3) ; le froid industriel de forte puissance reste le domaine du R-717 ou du R-744, réservé à des spécialistes. Ne jamais remplacer un fluide par un autre sans vérifier la compatibilité de l'huile, des joints, du compresseur et la réglementation applicable.

## 2.2 Réglementation F-Gas, étiquetage et contrôles d'étanchéité

Le règlement européen dit « F-Gas » (règlement UE 517/2014, remplacé et modifié par le règlement UE 2024/573) organise la réduction progressive des HFC, les interdictions de mise sur le marché, les contrôles d'étanchéité et la traçabilité. En France, le code de l'environnement reprend ces obligations. Les valeurs, seuils et échéances évoluent : **toujours se référer à la version en vigueur et aux textes d'application**.

**Trois obligations à connaître.**

1. **Attestation d'aptitude** : tout opérateur qui manipule des fluides frigorigènes doit détenir une attestation valide, délivrée par catégorie selon les actes autorisés. L'entreprise doit détenir une attestation de capacité.
2. **Étiquetage** : l'équipement porte une étiquette indiquant le fluide, sa charge en kg, les tCO₂eq, la classe de sécurité et les périodicités de contrôle. L'étiquette doit rester lisible et à jour après toute intervention.
3. **Contrôles d'étanchéité périodiques** : la fréquence dépend de la charge en tCO₂eq. Un système permanent de détection de fuites permet de doubler les intervalles. Les résultats et les réparations sont consignés dans le registre de l'équipement.

**Nouvelles catégories d'attestation (arrêté du 21 novembre 2025).** Les catégories A1, A2, B, C, D, E et V remplacent progressivement les anciennes catégories I à IV. Elles sont obligatoires au 1er janvier 2027 ; les attestations I à IV restent valables jusqu'au 12 mars 2029, avec une formation de remise à niveau ponctuelle. L'examen comprend une épreuve théorique (QCM) et une épreuve pratique sur équipement (ordre de grandeur pour A1/A2 : 1 h de théorie et 2 h 30 de pratique). Il est organisé par un organisme évaluateur certifié COFRAC, seul habilité à délivrer l'attestation.

| Catégorie | Périmètre indicatif | Remarque |
| --- | --- | --- |
| A1 | Toutes charges, fluorés et hydrocarbures | Cible du parcours complet de cette formation |
| A2 | Charge < 3 kg, ou < 6 kg si équipement hermétiquement scellé et étiqueté | Suffit pour les petits équipements |
| B | CO₂ (R-744) | Fluide à haute pression, matériel et formation spécifiques |
| C | Ammoniac (R-717) | Fluide toxique et inflammable, risques spécifiques |
| D, E, V | Autres catégories prévues par l'arrêté | Se référer au texte en vigueur |

```text
tCO₂eq = charge (kg) × GWP / 1 000
Exemple : 3 kg de R-410A = 3 × 2 088 / 1 000 = 6,26 tCO₂eq
```

| Charge en tCO₂eq (repère F-Gas) | Contrôle d'étanchéité indicatif | Avec détection permanente de fuites | Exemple de charge |
| --- | --- | --- | --- |
| ≥ 5 t et < 50 t | Au moins tous les 12 mois | Au moins tous les 24 mois | 3 kg de R-410A (6,26 t) |
| ≥ 50 t et < 500 t | Au moins tous les 6 mois | Au moins tous les 12 mois | 30 kg de R-404A (117,7 t) |
| ≥ 500 t | Au moins tous les 3 mois | Au moins tous les 6 mois | 600 kg de R-134a (858 t) |
| Moins de 5 t | Pas de contrôle périodique imposé | — | 0,5 kg de R-1234yf (0,002 t) |

*Ordres de grandeur usuels ; certaines exemptions existent (équipements hermétiques de faible charge, par exemple) et le régime a évolué avec le règlement 2024/573 : vérifier la version en vigueur avant de planifier un contrôle.*

**Exercices guidés — calculs de tCO₂eq et périodicités.**

| Cas | Calcul | tCO₂eq | Contrôle indicatif |
| --- | --- | --- | --- |
| Split 3 kg de R-410A | 3 × 2 088 / 1 000 | 6,26 t | 12 mois |
| Split 4 kg de R-32 | 4 × 675 / 1 000 | 2,70 t | Non soumis au seuil de 5 t |
| Chambre froide 25 kg de R-134a | 25 × 1 430 / 1 000 | 35,75 t | 12 mois |
| Entrepôt 30 kg de R-404A | 30 × 3 922 / 1 000 | 117,7 t | 6 mois |
| Groupe 40 kg de R-407C | 40 × 1 774 / 1 000 | 70,96 t | 6 mois |
| Meuble 0,12 kg de R-600a | 0,12 × 3 / 1 000 | 0,000 36 t | Non soumis |
| Climatisation auto 0,5 kg de R-1234yf | 0,5 × 4 / 1 000 | 0,002 t | Non soumis |

**Exercice — lecture d'étiquette.** Une étiquette porte : « R-410A — 2,8 kg — 5,85 tCO₂eq — A1 ». Vérification : 2,8 × 2 088 / 1 000 = 5,846 t, arrondi à 5,85 t : l'étiquette est cohérente. À une charge de 5,85 t, le seuil de 5 t est franchi : un contrôle d'étanchéité périodique est à programmer (sauf exemption applicable, notamment équipement hermétique de moins de 10 t sous le régime de 517/2014). Si l'étiquette indique « 2,8 kg » sans tCO₂eq, la compléter après calcul.

**Exercice — choix de fluide.** Pour remplacer un R-410A sur un split résidentiel neuf, on s'oriente vers un fluide à GWP plus faible, par exemple du R-32 (A2L), à condition que le matériel soit certifié pour ce fluide et que la charge respecte les limites du local. Pour un meuble frigorifique de vente, le R-290 (A3) est performant mais impose une charge limitée et une conception sans source d'ignition. Pour une installation industrielle de 500 kg, le R-717 ou le R-744 sont étudiés par des bureau d'études spécialisés ; un technicien de maintenance n'intervient qu'après formation et autorisation spécifiques.

## 2.3 Récupération, huiles, bouteilles et bonnes pratiques

**Récupération obligatoire.** Avant toute ouverture d'un circuit, le fluide est soutiré avec une station de récupération vers une bouteille de récupération agréée, pesée en continu. On ne dépasse jamais 80 % de la capacité en eau de la bouteille ni la masse maximale autorisée. La bouteille est étiquetée (fluide, date, masse, opérateur), fermée, bouchonnée, et le fluide n'est jamais mélangé avec un autre. Le fluide récupéré est un déchet : il est remis à une filière de régénération avec traçabilité (bordereau de suivi de déchets en France).

| Opération | Ce qui est fait | Ce qui est interdit |
| --- | --- | --- |
| Récupération | Soutirage vers bouteille agréée, pesée, étiquetage | Rejeter à l'atmosphère, remplir une bouteille non agréée |
| Recyclage | Filtration, séparation d'huile, déshydratation sur site | Réutiliser un fluide dans un autre équipement sans analyse |
| Régénération | Retraitement en usine, analyse et certification | Recharger avec un fluide dont l'origine est inconnue |
| Contrôle d'étanchéité | Détecteur électronique, bulles, azote, contrôle visuel | Souder ou braser sur un circuit encore sous fluide |

**Huiles et compatibilité.** L'huile minérale (MO) accompagne les HCFC comme le R-22 ; les HFC et HFO (R-410A, R-32, R-134a, R-1234yf) utilisent des huiles polyolester (POE), très hygroscopiques ; les circuits automobiles utilisent des PAG, et le CO₂ du PVE. Ne jamais mélanger deux huiles ni verser une huile inadaptée : le mélange peut former des dépôts, des boues et des acides. Un bidon d'huile POE se referme immédiatement après usage, se stocke debout et à l'abri de l'humidité.

**Bouteilles de fluide et d'azote.**

- Lire la désignation et la classe de sécurité sur le chapeau ou le collet ; ne jamais identifier un fluide à la seule couleur.
- Stocker debout, arrimé, dans un local ventilé, à l'abri du soleil et de toute source de chaleur, sans flamme ni cigarette.
- Transporter dans un véhicule ventilé, bouteilles arrimées, chapeaux vissés, en respectant la réglementation de transport (ADR) pour les quantités concernées.
- Ne jamais chauffer une bouteille à la flamme ni la remplir au-delà de sa masse maximale autorisée ; les bouteilles non rechargeables ne sont jamais rechargées.
- Pour l'azote : détendeur obligatoire, jamais de raccord direct sur une bouteille haute pression ; ne jamais utiliser d'oxygène pour les essais.

**Bonnes pratiques de manipulation.** Travailler avec lunettes, gants cryogéniques, chaussures et vêtements couvrants ; ventiler le local ; éviter les points bas où les fluides lourds s'accumulent ; ne pas fumer ; contrôler l'absence de fuite avant et après intervention ; consigner quantités récupérées et ajoutées dans le compte rendu. En présence d'un A2L ou A3, supprimer toute source d'ignition, utiliser un détecteur adapté et respecter la charge maximale par local.

## 2.4 À retenir

- Familles : CFC et HCFC interdits ou en retrait, HFC encadrés par le F-Gas, HFO à faible GWP, naturels à privilégier selon l'application et la sécurité.
- Classes ASHRAE : A1 incombustible, A2L légèrement inflammable (R-32, R-1234yf), A3 très inflammable (R-290, R-600a), B2L toxique et inflammable (R-717).
- tCO₂eq = kg × GWP / 1 000 ; exemples : 3 kg R-410A = 6,26 t ; 30 kg R-404A = 117,7 t ; 0,12 kg R-600a = 0,000 36 t.
- Seuils indicatifs de contrôle d'étanchéité : 5 t → 12 mois, 50 t → 6 mois, 500 t → 3 mois ; détection permanente : intervalles doublés.
- Attestations : nouvelles catégories A1, A2, B, C, D, E, V (arrêté du 21 novembre 2025) obligatoires au 1er janvier 2027 ; I à IV valables jusqu'au 12 mars 2029. L'attestation d'aptitude est personnelle, l'attestation de capacité est celle de l'entreprise ; l'examen (QCM + pratique, organisme certifié COFRAC) est seul à délivrer l'attestation.
- Récupération obligatoire avant toute ouverture, bouteille agréée étiquetée, remplissage limité à 80 %, aucun mélange, aucun rejet à l'atmosphère.
- Huiles : MO pour R-22, POE hygroscopique pour HFC/HFO, PAG en automobile, jamais de mélange.
- Bouteilles : lire la désignation, stocker debout et ventilé, jamais de flamme, jamais de recharge d'une bouteille à usage unique.
