# Module 1 — Bases pratiques de l'eau : pression, débit et sécurité sanitaire

**Durée** : 3 h (dont 1 h 15 de TP) · **Objectif** : lire une pression au manomètre, estimer un débit et une vitesse, choisir un diamètre et protéger l'eau potable.
**Prérequis** : arithmétique simple (proportions, unités de longueur et de volume) ; savoir lire une étiquette de tube.

## 1.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
|---|---|---|
| Pression relative | Pression lue au manomètre par rapport à l'atmosphère : c'est la valeur utile sur le terrain. | La confondre avec la pression absolue (relative + 1 bar) : les notices de vases parlent souvent de pression relative. |
| Bar, kPa, mCE | 1 bar = 100 kPa = 0,1 MPa ≈ 10,2 mCE. 1 mCE = 9,81 kPa ≈ 0,098 bar. | Croire que 1 bar = 10 mCE pile : l'écart de 2 % fausse les additions de hauteur. |
| Débit (Q) | Volume d'eau écoulé par seconde : L/min, L/s ou m³/h. 1 L/s = 60 L/min = 3,6 m³/h. | Confondre débit et pression : 3 bar au ballon ne garantissent pas 15 L/min à la douche. |
| Diamètre intérieur | Diamètre réel du passage de l'eau (di), toujours inférieur au diamètre extérieur (Ø). | Calculer avec le Ø extérieur : un cuivre Ø 14 n'a que 12 mm intérieur. |
| Section (S) | Surface du passage : S = π × D² / 4, avec D en mètres. | Mélanger mm² et m² dans le calcul de vitesse. |
| Vitesse (v) | v = Q / S. En distribution : viser 0,5 à 2 m/s, jamais plus de 2 m/s en usage courant. | Penser qu'une vitesse élevée « améliorera » le débit : elle crée bruit, érosion et pertes. |
| Perte de charge | Baisse de pression due à la longueur du tube et aux raccords. | L'oublier sur 20 m de petit tube : plus de 0,5 bar peuvent disparaître. |
| Coup de bélier | Claquement et surpression brutale quand l'eau s'arrête net (robinet fermé trop vite, pompe arrêtée). | Croire que c'est normal : à répétition, il fissure raccords et ballons. |
| Retour d'eau | Contamination de l'eau potable par reflux ou siphonnage d'un fluide tiers. | Croire qu'un simple clapet protège de tout : une eau usée exige une coupure physique. |
| Potabilité | Qualité d'une eau propre à la consommation (microbiologie, chimie, goût, odeur). | Croire qu'une eau claire est potable : une contamination microbienne est invisible. |

Sur le terrain, trois questions reviennent à chaque intervention : « est-ce que ça coule assez ? », « est-ce que c'est trop fort ? » et « est-ce que je risque de polluer l'eau potable ? ». Ce module donne les repères et les réflexes pour y répondre sans calcul savant, avec un manomètre, un chrono, un seau gradué et un tableau de débits.

> **Sécurité** : l'eau potable est un produit alimentaire. On ne relie jamais un circuit de chauffage, d'arrosage ou une machine à l'eau potable sans dispositif conforme à la NF EN 1717. On ne démonte jamais un raccord sous pression ni un raccord d'eau chaude sans avoir coupé, dépressurisé et vérifié la température.

## 1.1 Pression : les repères du terrain

Un manomètre se branche sur une prise de pression ou sur un raccord prévu. On le lit toujours avec l'eau à l'arrêt (pression statique) puis robinet ouvert (pression dynamique) : l'écart entre les deux correspond aux pertes de charge du circuit.

| Situation | Pression indicative | Conséquence pratique |
|---|---|---|
| Réseau public domestique | 2 à 4 bar en général | Confortable ; au-delà de 4 bar, poser un réducteur |
| Réducteur de pression réglé | 2,5 à 3 bar en aval | Protège ballons, électrovannes et flexibles |
| Minimum souhaité à une douche | 1 à 1,5 bar en dynamique | En dessous : pommeau faible, mitigeur capricieux |
| Minimum pour un lave-linge ou un lave-vaisselle | 1 à 1,5 bar (voir notice) | En dessous : remplissage incomplet, erreur machine |
| Essai d'étanchéité courant | 1,5 fois la pression de service, plafonné par les composants | Se référer à la NF EN 806-4 et au DTU 60.1 en vigueur |

**La colonne d'eau.** Chaque mètre de hauteur perd environ 0,098 bar, soit 0,1 bar. Un robinet situé 10 m au-dessus du compteur perd donc environ 1 bar de pression statique. Exemple : compteur à 4 bar, troisième étage à 8 m, pertes dynamiques 0,6 bar : pression au robinet ≈ 4 − 0,78 − 0,6 = 2,6 bar. C'est correct.

```text
  compteur 4 bar ---- colonne montante ---- robinet 3e étage (h = 8 m)
                       - 0,1 bar par mètre       4 - 0,78 - 0,6 = 2,6 bar
```

**Diagnostic express d'une pression :**

| Symptôme | Cause probable | Test | Action |
|---|---|---|---|
| Pression faible partout | Réseau bas, filtre colmaté, réducteur déréglé | Manomètre avant et après filtre et réducteur | Nettoyer le filtre, régler le réducteur (2,5–3 bar) |
| Pression forte (> 4 bar) | Absence de réducteur | Manomètre au point d'eau, la nuit | Poser ou remplacer un réducteur |
| Pression chute quand un appareil démarre | Tube trop petit ou pertes trop fortes | Manomètre statique puis dynamique | Augmenter le diamètre du tronçon commun |
| Pression chute quand l'eau est chaude | Groupe de sécurité ou mitigeur encrassé | Comparer avant/après le groupe | Détartrer, vérifier le mousseur |
| Goutte-à-goutte permanent au groupe de sécurité | Soupape qui s'ouvre (chauffe) ou joint usé | Chauffage éteint : la fuite cesse-t-elle ? | Si oui : vase d'expansion à vérifier ; sinon : remplacer le groupe |

## 1.2 Débit, diamètre et vitesse : ce qu'il faut retenir

**Formules à connaître :** Q = v × S et S = π × D² / 4, avec Q en m³/s, v en m/s et D en mètres. Conversions : 1 L/min = 0,06 m³/h ; 1 m³/h = 16,67 L/min ; 1 L/s = 60 L/min. Pour un usage courant, on retient qu'un débit de 12 L/min (0,0002 m³/s) passe à 1,3 m/s dans un cuivre Ø 16 (di 14 mm) et à 1,77 m/s dans un cuivre Ø 14 (di 12 mm).

| Diamètre intérieur | Débit à 1 m/s | Débit à 1,5 m/s | Débit max conseillé (2 m/s) | Usage typique |
|---|---|---|---|---|
| 10 mm (cuivre Ø 12) | 4,7 L/min | 7,1 L/min | 9,4 L/min | Lave-mains, robinet de chasse |
| 12 mm (cuivre Ø 14 ou PER Ø 16) | 6,8 L/min | 10,2 L/min | 13,6 L/min | Lavabo, lave-linge, WC |
| 14 mm (cuivre Ø 16) | 9,2 L/min | 13,9 L/min | 18,5 L/min | Douche, évier, départ appareil |
| 16 mm (PER Ø 20) | 12,1 L/min | 18,1 L/min | 24,1 L/min | Groupe douche, petit collecteur |
| 20 mm (cuivre Ø 22 ou PER Ø 25) | 18,8 L/min | 28,3 L/min | 37,7 L/min | Colonne, nourrice principale |
| 25 mm (cuivre Ø 28) | 29,5 L/min | 44,2 L/min | 58,9 L/min | Colonne d'appartement, collecteur |

**Méthode de choix en 4 gestes :**

1. Additionner les débits des appareils les plus gourmands (voir tableau ci-dessous) sans forcément tous les considérer en même temps.
2. Appliquer un coefficient de simultanéité raisonnable (0,5 à 0,8 pour un logement) et retenir un débit probable.
3. Choisir le diamètre dont le débit max conseillé couvre ce débit probable.
4. Vérifier que la longueur et les coudes n'ajoutent pas plus de 0,3 à 0,5 bar de pertes ; sinon passer au diamètre supérieur.

| Appareil | Débit indicatif | Appareil | Débit indicatif |
|---|---|---|---|
| Lavabo | 10 à 12 L/min | Évier | 12 L/min |
| Lave-mains | 8 à 10 L/min | Lave-vaisselle | 10 à 12 L/min |
| Douche | 12 à 15 L/min | Lave-linge | 10 à 12 L/min |
| Baignoire | 20 à 24 L/min | WC (réservoir) | 8 à 10 L/min pendant le remplissage |
| Robinet de jardin | 15 à 18 L/min | Mitigeur thermostatique | selon notice, souvent 12 à 15 L/min |

**Repères de pertes de charge.** Elles augmentent comme le carré de la vitesse : doubler le débit multiplie les pertes par quatre. Dans un tube neuf de Ø 16, compter 0,08 à 0,10 bar par 10 m à 1 m/s, 0,18 à 0,22 bar par 10 m à 1,5 m/s, 0,32 à 0,38 bar par 10 m à 2 m/s. Les coudes, tés, vannes, clapets, filtres et réducteurs ajoutent 10 à 20 % du total pour un logement, davantage sur un réseau tortueux. Exemple : 20 m de cuivre Ø 14 à 12 L/min (1,77 m/s) ≈ 0,65 bar de linéaire + 0,10 bar de raccords = 0,75 bar ; en Ø 16, on tombe à 0,30 + 0,05 = 0,35 bar.

**Coup de bélier.** Un claquement sourd à la fermeture d'un robinet ou à l'arrêt d'une machine signale une onde de pression. Prévention : vitesse inférieure à 2 m/s, robinets à fermeture progressive, purge de l'air, fixation des tubes, pose d'un anti-bélier près de la vanne ou de la pompe, vase d'expansion correctement gonflé. Si le bruit persiste après purge et fixation, mesurer la pression dynamique et vérifier le réducteur et le clapet anti-retour.

## 1.3 Sécurité sanitaire : eau potable et retour d'eau

**Les 5 réflexes qui protègent l'eau potable :**

1. Utiliser uniquement des tubes, raccords, joints et colles aptes au contact de l'eau potable (marquage sanitaire, notice du fabricant).
2. Ne jamais plonger un tuyau, une douchette ou un flexible dans un liquide non potable.
3. Supprimer les canalisations d'alimentation plongeant dans une cuve (ancienne chasse d'eau à robinet, bac de lavage) et les remplacer par un remplissage à entrée d'air.
4. Isoler les circuits de chauffage, d'arrosage, d'adoucisseur, de piscine et de machine par un dispositif adapté au risque.
5. Après travaux : rincer à l'eau froide, robinets ouverts, jusqu'à disparition de toute turbidité, puis désinfecter si le réseau a été ouvert longuement ou souillé.

**Catégories de risques et protections (NF EN 1717, ordres de grandeur) :**

| Catégorie | Risque | Exemples de chantier | Protection typique |
|---|---|---|---|
| 1 | Aucun | Eau potable utilisée directement | Aucune |
| 2 | Goût, odeur, couleur ou température altérés | Eau tiède d'un échangeur propre | Clapet anti-retour vérifiable (AA) |
| 3 | Danger pour la santé | Eau savonneuse, eau de chauffage, lave-linge | Disconnecteur à pression réduite (BA ou CA) |
| 4 | Danger mortel | Produits phytosanitaires, solvants | Disconnecteur BA contrôlable ou coupure totale |
| 5 | Risque microbien ou viral grave | Eaux usées, eaux-vannes, égout, arrosage par immersion | Coupure physique : écoulement libre, surverse, entrée d'air (DA, DB, HA à HE) |

**Reconnaître les dispositifs :** le clapet anti-retour (AA, AB) s'ouvre dans un seul sens et ne protège pas d'un siphonnage ; il doit rester accessible. Le disconnecteur à pression réduite (BA) possède un orifice de fuite qui évacue l'eau vers l'extérieur : il se pose hors gel, au-dessus d'une évacuation visible, et se contrôle périodiquement. Le disconnecteur à écoulement libre (DA, DB) ou la surverse créent une coupure d'air physique, infranchissable par aspiration.

**Cas à connaître :**

- **Tuyau d'arrosage dans une bassine ou une piscine** : risque de siphonnage majeur. Utiliser un robinet avec disconnecteur et ne jamais laisser le tuyau immergé.
- **Remplissage de chaudière** : jamais de raccord vissé permanent sur l'eau potable ; utiliser un ensemble de remplissage à rupture ou un disconnecteur, et débrancher après usage.
- **Lave-linge** : le tuyau d'alimentation d'origine intègre une entrée d'air ; un montage avec tuyau plongé dans une cuve supprime cette sécurité.
- **Adoucisseur** : respecter la notice (clapet ou disconnecteur, surverse de la saumure, vidange visible).
- **Eau stagnante** : un ballon ou un tronçon inutilisé depuis longtemps peut contenir des germes ; purger, désinfecter ou remplacer avant remise en service.

> **Sécurité** : en cas de doute sur une contamination, couper l'eau, ne pas consommer, faire analyser ou désinfecter par un professionnel (chloration, temps de contact, rinçage, contrôle). Aucun clapet ne remplace une coupure physique face à une eau usée ou à un produit chimique.

## 1.4 Sécurité du chantier : électricité, gaz, produits, EPI

**Électricité et eau.** Couper au disjoncteur le circuit concerné, vérifier l'absence de tension, consigner si l'intervention dure. Les outils électroportatifs se branchent derrière un disjoncteur différentiel 30 mA, avec rallonge déroulée et hors des flaques. Dans une salle de bains, ne jamais démonter une liaison équipotentielle ni remplacer la terre par un tuyau (NF C 15-100). Un chauffe-eau, une pompe ou un broyeur se coupent et se consignent avant intervention. Seul un électricien habilité intervient sous tension.

**Gaz : on s'arrête et on appelle.** Toute intervention sur une tuyauterie ou un appareil gaz est réservée à un professionnel qualifié gaz (certification en vigueur). En cas d'odeur de gaz : ne pas actionner d'interrupteur ni de sonnette, ne pas téléphoner dans la zone, ouvrir les fenêtres, couper la vanne du compteur si c'est sans risque, évacuer et appeler le service d'urgence du distributeur ou le 112. Jamais de recherche de fuite à la flamme ; jamais de raccord gaz « au cas où ».

**Produits et brasage.** Le chalumeau expose aux brûlures, à l'incendie et aux fumées de flux : zone dégagée, lunettes, gants cuir, extincteur, ventilation. Colles PVC et primaires : inflammables, irritants, à utiliser gantés et ventilés, loin de toute flamme. Déboucheurs : jamais de mélange soude + acide ni soude + eau de Javel (dégagement de chlore). Lire la fiche de données de sécurité avant usage.

| Tâche | Risques | EPI et précautions |
|---|---|---|
| Prise de pression, ouverture de vanne | Projection, eau chaude | Lunettes, gants, contrôler la température |
| Coupe de tube, ébavurage | Coupures, copeaux | Gants, lunettes, rangement des chutes |
| Brasage cuivre | Brûlure, incendie, fumées | Lunettes, gants cuir, extincteur, ventilation |
| Sertissage | Écrasement | Gants, mâchoires conformes, main à distance |
| Débouchage, hydrocurage | Produits corrosifs, germes | Visière, gants étanches, masque, bâches |
| Manutention d'un ballon | Chute, écrasement | Diable, aide, gants, chaussures de sécurité |

**Checklist avant de commencer (6 points) :** local et voisins prévenus ; eau coupée et dépressurisée ; électricité coupée si besoin ; sol protégé et zone balisée ; EPI en place ; chemin d'évacuation et seau de récupération prêts. En fin de chantier : essais, essuyage, évacuation des déchets, photos, remise en service expliquée à l'occupant.

## 1.5 TP 1 — Mesurer pression, débit et vitesse dans un circuit

**Objectif** : mesurer la pression amont et aval d'un tronçon, déterminer le débit au chrono et au seau, calculer la vitesse et vérifier l'allure des pertes de charge.

**Matériel** : banc hydraulique en circuit fermé, deux manomètres 0 à 6 bar, vanne de réglage, tube cuivre Ø 16 (di 14 mm) ou PER Ø 16 (di 12 mm), chronomètre, seau gradué de 10 L, pied à coulisse, thermomètre, chiffons, seau de vidange.

**Sécurité** : eau froide uniquement (moins de 25 °C), pression limitée à 3 bar, aucun outil électrique près de l'eau, sol essuyé, dépressurisation avant tout démontage. TP sur plateau pédagogique, sous supervision.

**Étapes**

1. Inspecter le banc : manomètres à zéro, raccords serrés, vanne fermée, tuyau de vidange dans le seau.
2. Mettre en eau lentement, purger l'air par le point haut, puis fermer la vanne.
3. Relever P1 et P2 à l'arrêt : les deux pressions doivent être voisines. Noter la température.
4. Ouvrir la vanne progressivement pour obtenir environ 10 L/min ; attendre 15 s la stabilisation.
5. Chronométrer le remplissage de 10 L, calculer Q = 60 × V / t en L/min ; refaire une mesure et retenir la moyenne.
6. Relever P1 et P2 en fonctionnement, calculer Δp = P1 − P2 en bar, puis en mCE (× 10,2).
7. Mesurer le diamètre intérieur au pied à coulisse, calculer S = π × D² / 4, puis v = Q / S avec Q en m³/s.
8. Comparer Δp mesurée aux pertes estimées (longueur × perte par mètre + 15 % pour les raccords).
9. Refaire les mesures à 5 L/min puis 15 L/min et remplir le tableau.
10. Fermer la vanne, couper l'alimentation, dépressuriser, vidanger, essuyer et ranger.

**Résultats attendus et critères de réussite**

| Grandeur | Attendu (cuivre Ø 16, di 14 mm) | Tolérance ou critère |
|---|---|---|
| Débit | 10 L/min, soit 1,667 × 10⁻⁴ m³/s | ± 5 % |
| Vitesse à 10 L/min | 1,08 m/s | ± 10 % |
| Vitesse à 15 L/min | 1,62 m/s | ± 10 % |
| Pertes de charge | 0,02 à 0,15 bar selon la longueur du banc | Écart au calcul inférieur à 30 % |
| Allure | Δp à 15 L/min ≈ 2,25 × Δp à 10 L/min | Écart qualifié par écrit |

Réussite : tableau complet, unités justes, calcul de vitesse exact, allure quadratique vérifiée, écarts expliqués (coudes, longueur réelle, chrono), banc propre et dépressurisé. Corrigé détaillé : annexe E.

## 1.6 À retenir

- 1 bar = 100 kPa ≈ 10,2 mCE ; chaque mètre de hauteur coûte environ 0,1 bar ; on convertit tout en bar ou en mCE avant d'additionner.
- Lire la pression à l'arrêt puis en débit : l'écart mesure les pertes de charge du circuit.
- Q = v × S avec le diamètre intérieur ; viser 0,5 à 2 m/s et retenir le diamètre dont le débit max conseillé couvre le débit probable.
- Les pertes varient au carré de la vitesse : passer au diamètre supérieur est souvent plus efficace que d'ajouter une pompe.
- Coup de bélier : purge de l'air, fixation, fermeture progressive, anti-bélier ; si le bruit persiste, contrôler réducteur et clapet.
- Eau potable : matériaux sanitaires, pas de tuyau plongé, pas de liaison permanente avec un circuit tiers ; appliquer la NF EN 1717 (catégories 1 à 5).
- Sécurité : consigner l'électricité, ne jamais intervenir sur le gaz sans qualification, ventiler et porter les EPI, protéger et nettoyer le chantier.
- En cas de doute sur une contamination ou une pression anormale : arrêter, isoler, mesurer et appeler un professionnel.
