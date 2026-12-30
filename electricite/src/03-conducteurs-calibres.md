# Module 3 — Câbles, calibres et chute de tension

**Durée** : 3 h · **Objectif** : choisir le bon câble, le bon disjoncteur et vérifier la chute de tension sans faire de calcul d'ingénieur.
**Prérequis** : module 1 (loi d'Ohm, puissance) et module 2 (schémas, repères).

## 3.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Section | Surface du conducteur en mm² (1,5 ; 2,5 ; 4 ; 6…). | Croire qu'un câble plus gros chauffe moins sans vérifier le disjoncteur associé. |
| Courant admissible (Iz) | Courant maximal que le câble supporte en continu sans dépasser sa température limite. | Lire Iz dans un tableau sans appliquer les facteurs de pose et de groupement. |
| Facteur de correction | Coefficient qui réduit Iz selon la pose (gaine, isolation, température, nombre de circuits). | Poser 5 circuits dans une même gaine et croire que chaque câble garde son courant nominal. |
| Calibre | Courant assigné du disjoncteur ou du fusible (10, 16, 20, 25, 32 A…). | Mettre un disjoncteur 32 A sur du 2,5 mm² : le câble devient le point faible. |
| Chute de tension | Baisse de tension entre l'origine et l'appareil due à la résistance des conducteurs. | La mesurer seulement à vide : il faut la vérifier en charge ou la calculer. |
| Longueur de circuit | Longueur réelle de câble entre le tableau et le récepteur (aller simple pour le calcul). | Oublier l'aller-retour du câble : la formule monophasée multiplie par 2. |

**Règle de terrain** : le câble protège l'installation contre l'échauffement, le disjoncteur protège le câble. On choisit d'abord la section selon l'usage et la pose, puis on vérifie que le disjoncteur ne dépasse pas le courant admissible corrigé, puis on contrôle la chute de tension.

## 3.1 Sections et calibres usuels (repères de terrain)

| Usage | Section cuivre | Disjoncteur indicatif | Remarques |
| --- | --- | --- | --- |
| Éclairage | 1,5 mm² | 10 A (16 A possible selon circuit) | Chute de tension souvent critique sur grande longueur. |
| Prises de courant | 2,5 mm² | 16 A (ou 20 A) | 16 A = usage courant ; 20 A réservé à certains circuits. |
| Circuit spécialisé cuisine | 6 mm² | 32 A | Dédié à la plaque ou à la cuisson. |
| Chauffe-eau | 2,5 mm² | 20 A dédié | Protection différentielle et section à vérifier selon la puissance. |
| Lave-linge / lave-vaisselle | 2,5 mm² | 20 A dédié | Prise dédiée ou raccordement fixe. |
| Raccordement d'abonné | 10 à 16 mm² et plus | Selon abonnement | À réserver au distributeur ou à un électricien habilité. |

Les sections normalisées courantes sont : **1,5 – 2,5 – 4 – 6 – 10 – 16 – 25 – 35 mm²**. Le cuivre est le matériau de référence en logement ; l'aluminium demande des raccords et des sections spécifiques.

**Désignations utiles** :

| Désignation | Ce qu'elle signifie | Emploi typique |
| --- | --- | --- |
| H07V-K / H07V-U | Fil souple (K) ou rigide (U), 450/750 V | Fils d'appareillage dans gaines et tableaux. |
| R2V / U1000 R2V | Câble rigide à isolation et gaine PVC, 1000 V | Alimentations fixes, circuits encastrés ou apparents. |
| Câble souple H05VV-F | Câble souple sous gaine | Rallonges, appareils mobiles. |

En rénovation, **sucer la gaine** ou passer un câble souple dans une gaine existante est acceptable seulement si la section, la gaine et le repérage le permettent. Ne jamais remplacer un câble par un fil nu ou un câble de section inférieure.

## 3.2 Chute de tension : formule de terrain et exemples

En monophasé (230 V), on utilise la formule simplifiée :

**ΔU (V) ≈ 2 × ρ × L × I / S**

avec ρ ≈ 0,0172 Ω·mm²/m pour le cuivre (20 °C), L en mètres (longueur aller simple), I en ampères, S en mm². En triphasé équilibré : **ΔU ≈ √3 × ρ × L × I / S** (ou avec cos φ si le circuit est inductif).

Exemple : une prise 16 A au bout de 25 m de câble 2,5 mm².

- ΔU ≈ 2 × 0,0172 × 25 × 16 / 2,5 ≈ **5,5 V**, soit **2,4 %** de 230 V.
- La limite usuelle est de **5 %** pour les autres usages et **3 %** pour l'éclairage (à confirmer selon la norme et l'origine de l'installation). Ici c'est acceptable.

Contre-exemple : une pompe ou un portail à 80 m en 2,5 mm² pour 16 A.

- ΔU ≈ 2 × 0,0172 × 80 × 16 / 2,5 ≈ **17,6 V**, soit **7,6 %** : trop élevé.
- Solutions : augmenter la section (6 mm² → ΔU ≈ 7,3 V, 3,2 %), rapprocher le tableau, ou réduire le courant.

> **Astuce terrain** : retenir qu'en 2,5 mm² / 16 A, chaque tranche de 20 m coûte environ 4,4 V, soit ≈ 2 %. Au-delà de 40–50 m, doubler la section ou recalculer.

## 3.3 Méthode de dimensionnement d'un circuit en 5 étapes

1. **Identifier l'usage et le courant** : puissance de l'appareil ou calibre de la prise (P/U en monophasé, P/(√3×U×cos φ) en triphasé).
2. **Choisir la section minimale** selon l'usage (éclairage 1,5 mm², prises 2,5 mm², etc.).
3. **Vérifier le courant admissible corrigé** : Iz × facteurs de pose ≥ courant d'emploi ; sinon monter en section.
4. **Choisir le disjoncteur** : calibre ≤ Iz corrigé et adapté au récepteur ; courbe B pour usage résistif, C pour moteurs et transformateurs, D pour forts appels de courant.
5. **Vérifier la chute de tension** et la compatibilité de la protection différentielle. Noter le résultat sur le schéma et l'étiquette du tableau.

## 3.4 TP 2 — Dimensionner un circuit et vérifier la chute de tension

**Objectif** : choisir câble et disjoncteur pour un circuit réel, puis vérifier la chute de tension par le calcul et par la mesure.

**Matériel** : mètre ruban, calculatrice, fiche de calcul, maquette ou circuit existant hors tension, multimètre, pince ampèremétrique, étiquettes.

**Sécurité** : travail hors tension pour la pose et les raccordements ; contrôle par une personne habilitée avant toute mise sous tension.

**Étapes** :
1. Choisir un circuit : par exemple une prise 16 A dans un garage à 30 m du tableau.
2. Relever la longueur réelle (aller simple) et la section du câble existant ou à poser.
3. Calculer le courant d'emploi et vérifier le disjoncteur adapté.
4. Calculer ΔU avec la formule monophasée et comparer aux limites 3 % / 5 %.
5. Si ΔU dépasse, proposer une section supérieure et recalculer.
6. Sur maquette, mesurer la tension au tableau puis à l'extrémité du circuit à vide et en charge (charge résistive adaptée, sous supervision). Comparer mesure et calcul.
7. Remplir la fiche : usage, section, calibre, longueur, ΔU calculée, ΔU mesurée, décision.

**Résultat attendu** : fiche complète et cohérente, disjoncteur ≤ courant admissible, chute de tension inférieure aux limites, schéma du circuit à jour.

## 3.5 À retenir

- Le disjoncteur protège le câble : son calibre ne doit jamais dépasser le courant admissible corrigé.
- Sections de base : 1,5 mm² éclairage, 2,5 mm² prises, 6 mm² circuit spécialisé cuisine.
- La chute de tension se calcule avec l'aller-retour du câble en monophasé.
- Limites usuelles : 3 % éclairage, 5 % autres usages (vérifier la norme en vigueur).
- Un circuit long en petite section est la première cause de « ça éclaire faible » ou « le moteur peine ».
- Toujours vérifier la section ET le calibre : l'un sans l'autre ne prouve rien.
