# Annexe E — Corrigés des TP et de l'examen

Cette annexe donne les corrigés détaillés des six TP et de l'examen final d'« Électricité en pratique ». Les valeurs sont des résultats attendus ou des exemples de référence : sur un banc réel, les tolérances et les conditions de mesure priment. Toute manipulation décrite ici se fait **hors tension et consignée**, ou sur banc pédagogique sous la surveillance de l'encadrant.

## E.1 Corrigé du TP 1 — Mesurer en sécurité

### Résultats attendus

| Mesure | Position du multimètre | Valeur attendue | Tolérance / remarque |
| --- | --- | --- | --- |
| Tension phase-neutre | V~ 600 V | 230 V | 207 à 253 V (± 10 %) |
| Tension phase-terre | V~ 600 V | ≈ 230 V | Proche de 0 V = terre absente ou défaut |
| Tension neutre-terre | V~ 600 V | < quelques volts | Une valeur élevée signale un défaut de neutre ou de terre |
| Résistance du radiateur 2 000 W | Ω (200 Ω) | ≈ 26,5 Ω à chaud ; ≈ 23–24 Ω à froid | ± 5 à 10 % selon la charge |
| Continuité du câble 2,5 mm² | Ω / continuité | < 1 Ω | |
| Absence de continuité phase-terre (prise correctement câblée) | Ω / continuité | pas de continuité (OL) | Banc hors tension |
| Courant du radiateur | Pince A~ (20 A) | ≈ 8,7 A | 2000 / 230 ; ± 5 à 10 % |

### Démarche et points clés

1. **Contrôle préalable** : cordons non coupés, bonnes bornes, multimètre CAT III 600 V, position V~ 600 V.
2. **Tension** : pointes dans les alvéoles phase et neutre puis phase-terre et neutre-terre ; ne jamais toucher les parties métalliques.
3. **Résistance** : fiche débranchée, banc hors tension, VAT effectué avant ; remise à zéro de l'ohmmètre pointes jointes (< 1 Ω).
4. **Continuité** : entre les deux extrémités du câble (< 1 Ω) ; puis vérification de l'absence de continuité entre phase et terre.
5. **Courant** : la pince entoure **un seul** conducteur (la phase) du radiateur ; radiateur en marche, relevé après stabilisation.
6. **Fiche** : chaque ligne portée avec valeur, calibre, position et écart à la valeur attendue.

### Vérification par la loi d'Ohm

- I = U / R = 230 / 26,5 = 8,68 A ≈ 8,7 A.
- P = U × I = 230 × 8,7 = 2 001 W ≈ 2 000 W. Les trois mesures sont cohérentes.
- À froid, la résistance est plus basse (≈ 24 Ω) : le courant d'appel au démarrage est donc plus élevé, ce qui est normal pour un élément chauffant.

### Erreurs fréquentes et critères de réussite

- Ampèremètre branché en parallèle (court-circuit) : interdit.
- Ohmmètre sur un circuit sous tension : appareil détruit, mesure fausse.
- Calibre inférieur à la valeur présumée ou cordons sur la mauvaise borne.
- « Tournevis néon » utilisé comme preuve d'absence de tension : sans valeur.
- **Réussite** : valeurs dans les tolérances, aucune erreur de branchement, fiche complète, sécurité respectée.

## E.2 Corrigé du TP 2 — Dimensionner un circuit et vérifier la chute de tension

### Exemple de corrigé (prise 16 A dans un garage à 30 m)

**Données** : circuit prises 16 A, L = 30 m (aller simple), câble cuivre 3G2,5, cos φ = 1, ρ = 0,023 Ω·mm²/m, 3 circuits groupés (k = 0,70), température 30 °C.

1. **Courant d'emploi** : Ib = 16 A (calibre de la prise).
2. **Section retenue** : 2,5 mm² pour un circuit de prises.
3. **Courant admissible corrigé** : Iz' = 24 × 0,70 × 1 = 16,8 A. Règle : Ib ≤ In ≤ Iz' → 16 ≤ 16 ≤ 16,8 A. Le disjoncteur 16 A convient (marge faible).
4. **Chute de tension** : ΔU = 2 × 0,023 × 30 × 16 × 1 / 2,5 = 22,08 / 2,5 = **8,83 V**, soit ΔU% = 8,83 / 230 × 100 = **3,84 %**.
5. **Comparaison** : 3,84 % < 5 % (limite pour les prises) → acceptable.
6. **Variantes** :
   - 1,5 mm² : ΔU = 22,08 / 1,5 = 14,72 V = **6,40 %** > 5 % → refusé.
   - 4 mm² : ΔU = 22,08 / 4 = 5,52 V = **2,40 %** → confortable ; Iz' = 32 × 0,70 = 22,4 A.
7. **Mesure** (maquette, sous supervision) : tension au tableau ≈ 230 V, tension à la prise à vide proche de 230 V, en charge légèrement inférieure ; l'écart mesuré est comparé au calcul (les tolérances de la maquette et la tension réelle du réseau expliquent quelques dixièmes de volt).
8. **Fiche** : usage, section, calibre, longueur, ΔU calculée, ΔU mesurée, décision. **Décision** : 2,5 mm² / 16 A acceptable à 30 m ; conseiller 4 mm² si la longueur réelle dépasse 30 m ou si la marge est jugée insuffisante.

### Critères de réussite

- Formule correcte avec le facteur 2 (aller-retour) et les unités.
- Cohérence Ib ≤ In ≤ Iz' et ΔU ≤ 5 % (prises) ou ≤ 3 % (éclairage).
- Section supérieure proposée si l'un des critères échoue, puis recalcul.
- Fiche remplie et schéma du circuit à jour.

## E.3 Corrigé du TP 3 — Vérifier la terre et choisir ses protections

### Résultats attendus

| Contrôle | Méthode | Résultat attendu |
| --- | --- | --- |
| Continuité barrette de terre → masses (prises, carcasse classe I, rail du tableau) | Ohmmètre hors tension | < 1 Ω (quelques ohms maxi selon le formateur) |
| Conducteur PE | Inspection | Continu, vert-jaune, non coupé, non utilisé comme neutre |
| Disjoncteurs de départ | Choix | Éclairage 10 A / 1,5 mm² ; prises 16 A / 2,5 mm² ; circuit spécialisé 32 A / 6 mm² |
| DDR 30 mA | Test au bouton | Déclenchement franc |
| Défaut simulé (dispositif pédagogique) | Appareil de test adapté | Déclenchement du DDR |
| Repérage | Étiquettes | Chaque départ identifié (numéro + usage) |

### Démarche et points clés

1. Repérer la barrette de terre et le conducteur vert-jaune ; vérifier qu'aucun PE n'est coupé ou repris sur un bornier actif.
2. Hors tension, mesurer la continuité entre la barrette et chaque masse métallique accessible.
3. Poser les disjoncteurs en vérifiant la correspondance section / calibre ; le DDR 30 mA est en tête des circuits concernés.
4. Sur maquette alimentée sous supervision : appuyer sur « Test » → le DDR doit déclencher. Simuler un défaut avec le dispositif pédagogique fourni (jamais avec le corps ou un objet humide).
5. Vérifier qu'après déclenchement du DDR, les circuits sont bien coupés.
6. Remplir la fiche : valeurs, calibres, résultat du test, anomalies.

### Erreurs fréquentes

- Confondre continuité de terre (ohmmètre, hors tension) et mesure de la résistance de terre (testeur de terre, barrette ouverte).
- Laisser un DDR déclenché ou le neutraliser parce qu'il « déclenche trop souvent ».
- Associer un 32 A à un 2,5 mm² ou un 10 A à un chauffe-eau.
- **Réussite** : continuité conforme, DDR qui déclenche au test et au défaut simulé, calibres cohérents, fiche complète.

## E.4 Corrigé du TP 4 — Câbler un tableau divisionnaire et ses circuits

### Schéma attendu (unifilaire)

```text
Arrivée (230 V) → AGCP / interrupteur général → DDR 30 mA
   ├── C1 : disjoncteur 10 A → câble 3G1,5 → interrupteur → luminaire (PE au luminaire classe I)
   └── C2 : disjoncteur 16 A → câble 3G2,5 → prise 16 A 2P+T (PE à la prise)
Barrette de terre ← PE de l'arrivée et PE des départs
```

### Points de contrôle

| Contrôle | Critère |
| --- | --- |
| Ordre des appareils | Arrivée → AGCP → DDR → disjoncteurs de départ |
| Calibres et sections | C1 : 10 A / 1,5 mm² ; C2 : 16 A / 2,5 mm² |
| Dénudage | Longueur adaptée à la borne, aucun cuivre nu, aucun brin coupé |
| Serrage | Bornes serrées, test de traction léger sur chaque fil |
| PE | Continu de la barrette aux appareils classe I ; jamais coupé |
| Repérage | C1 « Éclairage », C2 « Prises », repère sur chaque conducteur |
| Contrôle hors tension | Pas de court-circuit phase-neutre, phase-terre, neutre-terre ; continuité des départs |
| Essais sous supervision | Éclairage commute, prise alimentée, DDR déclenche au bouton |
| Échauffement | Aucun point chaud ni odeur après quelques minutes de fonctionnement |

### Erreurs fréquentes

- Inverser phase et neutre ou supprimer le PE du luminaire.
- Mettre deux circuits sur un même disjoncteur « parce que c'est la même pièce ».
- Serrer un fil sur son isolant ou laisser un cuivre apparent.
- Oublier de repérer les départs.
- **Réussite** : tableau conforme au schéma, contrôles hors tension satisfaisants, essais fonctionnels concluants, plan de tableau rempli.

## E.5 Corrigé du TP 5 — Câbler et dépanner un démarrage direct de moteur

### Schéma de commande attendu

```text
Phase commande → 95-96 (NC relais thermique) → arrêt d'urgence (NC) → S0 arrêt (NC)
   → [ S2 marche (NO) || 13-14 KM1 (NO) ] → A1 bobine KM1 → A2 neutre (ou autre phase)
Puissance : L1-L2-L3 → Q1 → KM1 (1-2, 3-4, 5-6) → F1 → moteur U1-V1-W1 ; PE à la carcasse.
```

### Résultats attendus

| Contrôle | Résultat attendu |
| --- | --- |
| Plaque moteur | Tension, couplage, puissance, courant nominal, vitesse relevés |
| Couplage | Étoile sur 400 V (réseau 230/400 V) selon la plaque |
| Relais thermique | Réglé au courant nominal de la plaque (ex. 6,4 A pour 3 kW, 400 V, cos φ 0,8, η 0,85) |
| Auto-maintien | Le moteur reste en marche quand on relâche S2 ; s'arrête sur S0 ou l'arrêt d'urgence |
| Courants de ligne | Équilibrés, proches du courant nominal (± 5 à 10 %) |
| Sens de rotation | Conforme ; sinon deux phases permutées hors tension |
| Déclenchement thermique | Se produit si l'on simule une surcharge ou un mauvais réglage, selon la consigne |

### Pannes injectées typiques et diagnostic

| Panne injectée | Indice | Test | Réparation |
| --- | --- | --- | --- |
| Fil coupé dans la commande | Le contacteur ne colle pas | Continuité de la boucle de commande, hors tension | Rétablir le fil ou la borne |
| Contact NC du thermique ouvert ou mal réglé | Pas de commande ; voyant éteint | Continuité 95-96 ; vérifier le réglage | Réarmer / régler au courant plaque |
| Contact d'auto-maintien 13-14 absent ou HS | Le moteur s'arrête au relâchement de S2 | Relâcher S2 et mesurer la continuité 13-14 | Câbler ou remplacer le contact |
| Bobine HS | Aucun collage, aucun bruit | Mesurer la résistance de la bobine A1-A2 | Remplacer le contacteur |
| Mauvais couplage | Moteur faible, chauffe, déclenche | Lire la plaque et les barrettes | Refaire le couplage étoile ou triangle correct |
| Surcharge mécanique | Courant élevé, thermique déclenche | Comparer courant à la plaque, vérifier la charge | Supprimer la surcharge, ne pas ponter le thermique |

- **Réussite** : le moteur démarre, s'arrête et se maintient ; courant équilibré ; panne identifiée avec une preuve mesurée ; compte rendu rédigé.

## E.6 Corrigé du TP 6 — Diagnostiquer une panne électrique par élimination

### Cas type 1 : « le circuit prises du séjour ne fonctionne plus, le disjoncteur tient »

| Étape | Contenu attendu |
| --- | --- |
| Questionner | Depuis quand ? Appareil branché au moment de la panne ? Travaux récents ? Autres prises touchées ? |
| Sécuriser | Couper le disjoncteur concerné, condamner, VAT. |
| Observer | Bornes, repérages, traces de chauffe, état des prises, récepteurs d'essai. |
| Hypothèses | Coupure de phase, coupure de neutre, borne desserrée, prise défectueuse, disjoncteur ouvert en interne. |
| Tester (hors tension) | Continuité sortie disjoncteur → borne L de la prise, puis bornier neutre → borne N ; la discontinuité localise le conducteur ouvert. Si tout est continu : mesurer l'isolement pour éliminer un défaut à la terre. |
| Confirmer (sous surveillance) | Tension en sortie de disjoncteur puis à la prise : présente côté tableau, absente à la prise → coupure sur le trajet. |
| Réparer | Refaire la borne ou remplacer le conducteur / la prise défectueuse ; une seule modification à la fois. |
| Revérifier | Continuité, isolement, essai fonctionnel des prises et des circuits voisins, absence d'échauffement. |
| Tracer | Rapport : symptôme, hypothèses, mesures, cause, réparation, essais. |

### Cas type 2 : « fuite à la terre ou DDR neutralisé »

| Panne injectée | Indice | Test | Action |
| --- | --- | --- | --- |
| Résistance de fuite phase-terre | DDR déclenche ou devrait déclencher ; isolement effondré | Mégohmmètre 500 V : L-PE, N-PE (récepteurs débranchés) ; diviser le circuit en tronçons | Localiser le tronçon ou l'appareil fuyard, remplacer |
| DDR débranché ou HS | Le test au bouton ne déclenche pas | Contrôler l'alimentation du DDR, le bouton test, le contrôleur de DDR | Rebrancher / remplacer le DDR ; ne jamais le laisser neutralisé |
| Borne desserrée | Échauffement local, tension instable en charge | Inspection, serrage, mesure en charge | Couper, remplacer la borne ou l'appareil marqué, resserrer |

### Critères de réussite

- Respect total des règles de sécurité (coupure, condamnation, VAT, pas de court-circuit volontaire).
- Démarche structurée : une hypothèse testée à la fois, avec la mesure à l'appui.
- Panne localisée, réparation fonctionnelle, aucun défaut résiduel.
- Rapport complet : valeurs avec unités, cause, action, essais, réserves.

## E.7 Corrigé de l'examen final

### Partie 1 — Questions courtes (20 points, 2 pts par question)

1. **Consignation** : 1) séparer, 2) condamner, 3) identifier, 4) VAT, 5) mettre à la terre et en court-circuit (ou poser un ruban). La vérification d'absence de tension (étape 4) se fait au VAT, testé avant et après sur une source connue.
2. **Seuil** : fibrillation cardiaque dès 20 à 30 mA (50 Hz). **DDR 30 mA** : il compare le courant entrant (phase) et le courant sortant (neutre) ; une fuite de 30 mA environ crée un déséquilibre qui le fait couper en moins de 300 ms, avant le seuil létal.
3. **CAT III 600 V** : catégorie de mesure pour circuits fixes et tableaux, avec tenue aux surtensions transitoires jusqu'à 600 V. Dans un tableau, les transitoires sont fréquents : un appareil de catégorie inférieure peut être détruit et blesser l'utilisateur.
4. **(a) VAT** : vérifier l'absence de tension ; **(b) mégohmmètre** : mesurer la résistance d'isolement sous 500 V ; **(c) pince ampèremétrique** : mesurer le courant sans couper le circuit ; **(d) testeur de terre** : mesurer la résistance de la prise de terre, barrette ouverte.
5. **Disjoncteur** : protège les câbles contre les surcharges et les courts-circuits. **DDR** : protège les personnes en détectant les courants de fuite vers la terre. Les deux sont complémentaires.
6. **C16** : courbe C (déclenchement magnétique de 5 à 10 In) et calibre 16 A. Il assure la protection contre les surcharges (bilame thermique) et contre les courts-circuits (déclencheur magnétique).
7. **Contact 13-14** : contact auxiliaire NO d'auto-maintien, placé en parallèle sur le bouton marche S2, entre la commande et la bobine. Il maintient la bobine alimentée après relâchement de S2 et s'ouvre à l'arrêt ou au déclenchement du thermique.
8. **Éclairage** : 1,5 mm², disjoncteur 10 A (16 A possible selon circuit). Un disjoncteur 20 A est supérieur au courant admissible d'un 1,5 mm² (de l'ordre de 14 à 16 A selon la pose) : le câble n'est plus protégé contre la surcharge, d'où échauffement et risque d'incendie.
9. **Gestes** : dénuder sur la bonne longueur, serrer les bornes (tournevis adapté), tirer légèrement sur chaque fil pour vérifier le maintien, respecter sections et calibres, ne pas surcharger les peignes. **Signe d'arrêt** : odeur de brûlé, noircissement, déformation, échauffement anormal, déclenchements répétés.
10. **Conduite** : 1) ne pas réarmer une nouvelle fois ; couper le disjoncteur du chauffe-eau (ou l'AGCP) et condamner ; 2) mettre l'appareil hors service, vérifier l'absence de tension avant toute manipulation et faire contrôler la prise/le câble ; 3) rechercher la cause (isolement du chauffe-eau, humidité, prise desserrée), remplacer la pièce en défaut et ne jamais supprimer le DDR.

### Partie 2 — Exercices et calculs (40 points)

#### Exercice 1 — Radiateur 2 000 W (10 points)

1. I = P / U = 2 000 / 230 = **8,70 A**.
2. R = U² / P = 230² / 2 000 = 52 900 / 2 000 = **26,45 Ω ≈ 26,5 Ω** à chaud ; à froid ≈ 0,9 × 26,5 = **23,8 Ω**.
3. Circuit dédié : **2,5 mm² avec disjoncteur 16 A** (In = 16 A ≥ Ib = 8,7 A ; section adaptée et chute de tension à vérifier). Un **1,5 mm² / 16 A dédié** est également acceptable pour un appareil de chauffage fixe si la longueur et les conditions de pose le permettent ; toute réponse justifiée par Ib ≤ In ≤ Iz et ΔU est admise.
4. E = P × t = 2 kW × 5 h = **10 kWh**.
5. **Causes** : borne ou connexion desserrée (mauvais contact), prise ou câble sous-dimensionné, surcharge (autre appareil sur la prise), appareil défectueux. **Action** : couper, ne pas réarmer, remplacer la prise et tout câble abîmé, supprimer la cause, faire vérifier par un électricien habilité.

#### Exercice 2 — Chute de tension (10 points)

1. **ΔU = 2 × ρ × L × I × cos φ / S** : le 2 correspond à l'aller-retour des deux conducteurs ; ρ = résistivité en Ω·mm²/m ; L = longueur aller simple en m ; I = courant en A ; S = section en mm² ; ΔU en volts.
2. ΔU = 2 × 0,023 × 32 × 16 × 1 / 2,5 = 23,552 / 2,5 = **9,42 V** ; ΔU% = 100 × 9,42 / 230 = **4,10 %**.
3. **Oui** pour une prise : la limite usuelle est de 5 % (4,10 % < 5 %). La marge reste faible.
4. En 1,5 mm² : ΔU = 23,552 / 1,5 = **15,70 V** → **6,83 %** > 5 % → **non acceptable**.
5. En 4 mm² : ΔU = 23,552 / 4 = **5,89 V** → **2,56 %** → très confortable ; à retenir pour disposer d'une marge ou si la longueur réelle est supérieure.
6. **Autres cas** : éclairage sur grande longueur (limite 3 %), portail ou pompe de piscine, garage/dépendance éloignés, borne de recharge IRVE.

#### Exercice 3 — Câble groupé en local chaud (10 points)

1. Iz' = 24 × 0,70 × 0,87 = **14,6 A**.
2. **Non** : In = 20 A > Iz' = 14,6 A ; la relation In ≤ Iz' n'est pas respectée, le câble n'est pas protégé.
3. **Non** : 16 A > 14,6 A ; même un disjoncteur 16 A est trop fort pour ce câble dans ces conditions.
4. **Solution** : passer en **4 mm²** → Iz' = 32 × 0,70 × 0,87 = **19,5 A**. Un disjoncteur **16 A** convient (16 ≤ 19,5) ; un 20 A reste à peine trop fort (20 > 19,5). Autre solution : réduire le groupement (séparer les circuits) ou améliorer la ventilation du local.
5. Le disjoncteur protège **le câble** contre les surcharges et les courts-circuits. Avec 20 A sur un 2,5 mm² groupé à 40 °C, le câble fonctionne au-delà de son courant admissible : échauffement, vieillissement accéléré de l'isolant, risque de court-circuit et d'incendie.

#### Exercice 4 — Moteur asynchrone (10 points)

1. I = P / (√3 × U × cos φ × η) = 3 000 / (1,732 × 400 × 0,8 × 0,85) = 3 000 / 471,1 = **6,37 A ≈ 6,4 A**.
2. Relais thermique réglé à **≈ 6,4 A** (courant nominal de la plaque).
3. **Couplage étoile (Y)** : sur un réseau 230/400 V, chaque enroulement reçoit 400 / √3 = 230 V, ce qui correspond à la plaque « 400 V Y ».
4. **Auto-maintien absent ou défectueux** : contact auxiliaire NO 13-14 non câblé, mal repéré ou hors service. Vérifier et câbler 13-14 en parallèle sur le bouton marche S2 ; remplacer le contact ou le contacteur s'il est défaillant.
5. **Permuter deux phases** d'alimentation (par exemple L1 et L2), **hors tension et après consignation**, puis vérifier le sens de rotation. Jamais de permutation sous tension.
6. **Causes probables** : surcharge mécanique (pompe, ventilateur grippé), ventilation obstruée ou encrassée, déséquilibre de tension, réglage du thermique trop bas, roulement ou enroulement défaillant, couplage incorrect.

### Partie 3 — Cas pratiques (40 points)

#### Cas 1 — Chauffe-eau (20 points)

1. **Conduite immédiate (4 pts)** : ne pas réarmer une quatrième fois ; couper le disjoncteur dédié au chauffe-eau (ou, à défaut, l'AGCP) ; condamner et interdire l'usage de l'appareil ; éloigner les personnes et aérer ; ne pas toucher l'appareil ni la prise tant qu'une partie active est suspectée ; en cas de fumée ou de feu, évacuer, appeler le 18 ou le 112 et n'utiliser un extincteur adapté (CO₂ ou poudre) que sans risque ; avant toute intervention, consigner et vérifier l'absence de tension au VAT.
2. **Hypothèses (3 pts)** : (a) résistance ou thermostat du chauffe-eau défectueux (défaut d'isolement, court-circuit) ; (b) humidité ou entrée d'eau dans le boîtier de raccordement ou la prise (joint, flexible) ; (c) connexion desserrée/oxydée ou prise et câble sous-dimensionnés → échauffement et défaut ; (d) DDR défectueux ; (e) surcharge du circuit par un autre appareil (circuit non dédié).
3. **Mesures et inspections (5 pts)** : après coupure, condamnation et VAT : inspection visuelle (noircissement, isolant fondu, traces d'eau) ; déconnecter le chauffe-eau ; mesurer l'isolement au mégohmmètre 500 V entre phase/neutre et PE (une valeur effondrée, très inférieure à 0,5 MΩ, confirme le défaut) ; vérifier la continuité du PE et l'état des bornes ; tester le DDR au bouton et au contrôleur de DDR si disponible ; contrôler la terre ; ne pas remettre sous tension avant réparation. Le couple odeur de brûlé + déclenchements répétés oriente d'abord vers la prise/le raccordement, puis vers le chauffe-eau.
4. **Champ de l'opérateur (4 pts)** : un opérateur non habilité (ou BS dans son strict champ) peut couper l'alimentation, sécuriser, constater, alerter et, s'il y est autorisé, remplacer un accessoire ou une prise à l'identique sur circuit terminal. Il ne peut **pas** ouvrir le tableau, remplacer un disjoncteur ou un DDR, intervenir sur le câble fixe ou le raccordement du chauffe-eau, ni mesurer sous tension dans le tableau. Ici, l'odeur de brûlé impose l'arrêt et l'appel à un électricien habilité (BR ou supérieur) ; le remplacement de l'appareil ou du câble relève d'un professionnel qualifié.
5. **Conclusion du rapport (4 pts)** — exemple : « Le DDR 30 mA déclenche à chaque mise en chauffe du chauffe-eau et une odeur de brûlé est constatée à la prise d'alimentation. Les mesures effectuées hors tension montrent un isolement du chauffe-eau de … MΩ et une connexion de prise noircie ; le DDR déclenche au test. Le circuit a été mis hors service, la prise et le raccordement ont été remplacés par un électricien habilité, puis l'isolement, la continuité du PE et le test du DDR ont été validés avant remise en service. »

#### Cas 2 — Prise de garage (20 points)

1. **Schéma unifilaire (2 pts)** : tableau → DDR 30 mA → disjoncteur 16 A → câble 3G (section retenue) sous gaine → prise 16 A 2P+T ; conducteur PE relié à la barrette de terre du tableau et à la broche de terre de la prise.
2. **Chute de tension en 2,5 mm² (4 pts)** : ΔU = 2 × 0,023 × 35 × 16 / 2,5 = 25,76 / 2,5 = **10,30 V**, soit **4,48 %** de 230 V. C'est inférieur à 5 % (limite pour les prises) : acceptable, mais proche de la limite, avec une marge faible.
3. **Courant admissible (4 pts)** : en 2,5 mm² : Iz' = 24 × 0,70 = **16,8 A** → le 16 A passe de justesse (16 ≤ 16,8) ; en 4 mm² : Iz' = 32 × 0,70 = **22,4 A** → 16 A confortable (et 20 A possible). **Choix retenu : 4 mm² avec disjoncteur 16 A** : ΔU = 25,76 / 4 = **6,44 V = 2,80 %**, Iz' = 22,4 A, soit deux marges confortables. Le 2,5 mm² / 16 A reste réglementairement acceptable mais cumule deux marges très faibles.
4. **Étapes de l'intervention (6 pts)** : vérifier l'autorisation et le plan ; repérer la gaine et la place dans le tableau (réserve de modules, gaine non saturée) ; couper, consigner, VAT ; tirer le câble dans la gaine sans blesser l'isolant ; poser la boîte et la prise ; raccorder au tableau (DDR → disjoncteur → phase/neutre, PE sur la barrette) ; dénuder, serrer, tirer sur chaque fil ; repérer le départ ; contrôles hors tension (continuité, absence de court-circuit, isolement ≥ 0,5 MΩ, continuité PE) ; remettre sous tension, tester la prise (tension, pince, appareil d'essai) et le DDR ; vérifier l'absence d'échauffement ; mettre à jour le plan de tableau et remplir la fiche de contrôle.
5. **Limites et appel à un professionnel (4 pts)** : un opérateur non habilité ne peut pas ouvrir le tableau ni raccorder un départ fixe ; un BS se limite aux remplacements à l'identique sur circuit terminal ; un raccordement au tableau relève d'un BR (ou d'un B1V/B2V en travaux). Faire appel à un électricien habilité si : absence de terre, gaine saturée ou dégradée, tableau vétuste ou sans réserve, câbles existants abîmés, DDR absent, doute sur la section, ou si l'opérateur n'a pas l'habilitation requise.

### Barème de réussite

| Partie | Points | Seuil indicatif |
| --- | --- | --- |
| Questions courtes | 20 | ≥ 14 |
| Exercices et calculs | 40 | ≥ 28 |
| Cas pratiques | 40 | ≥ 28 |
| **Total** | **100** | **≥ 70** |

En dessous de 70/100, reprendre les modules correspondant aux points perdus et refaire les TP concernés avant de se représenter.
