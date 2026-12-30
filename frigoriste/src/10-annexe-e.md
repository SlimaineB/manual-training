# Annexe E — Corrigés des TP et de l'examen

Corrigés détaillés des six TP et de l'examen final de « Froid & climatisation en pratique ». Les valeurs sont des exemples de référence ou des résultats attendus sur banc de formation. Les manipulations de fluides s'effectuent uniquement sur banc encadré ou dans le cadre de l'attestation d'aptitude ; aucun rejet à l'atmosphère.

## E.1 Corrigé du TP 1 — Lire un diagramme P-h et calculer un COP

### Exemple de relevé corrigé (banc R-134a, évaporation 5 °C / condensation 40 °C)

| Étape | Valeur | Commentaire |
| --- | --- | --- |
| BP relative | 2,5 bar | Évaporation à 5 °C |
| BP absolue | 2,5 + 1,013 = 3,51 bar | À reporter sur le diagramme |
| HP relative | 9,2 bar | Condensation à 40 °C |
| HP absolue | 9,2 + 1,013 = 10,21 bar | |
| T_aspiration | ≈ 10 °C | Tube nu, isolé |
| T_liq (sortie condenseur) | ≈ 35 °C | |
| Surchauffe SH | 10 − 5 = 5 K | Plage usuelle 4 à 8 K |
| Sous-refroidissement SC | 40 − 35 = 5 K | Plage usuelle 4 à 8 K |
| Tension × intensité compresseur | ex. 230 V × 7,0 A = 1 610 W | P_élec mesurée |

### Lecture sur le diagramme P-h (exemple indicatif)

| Point | Description | Enthalpie lue (kJ/kg) |
| --- | --- | --- |
| 1 | Vapeur saturée BP | h1 ≈ 402 |
| 2 | Vapeur refoulée HP (compression) | h2 ≈ 424 |
| 3 | Liquide saturé HP | h3 ≈ 256 |
| 4 | Mélange liquide-vapeur BP (détente isenthalpique) | h4 = h3 ≈ 256 |

- q_f = h1 − h4 ≈ 402 − 256 = **146 kJ/kg**.
- w = h2 − h1 ≈ 424 − 402 = **22 kJ/kg**.
- q_c = h2 − h3 ≈ 424 − 256 = **168 kJ/kg**.
- Vérification du bilan : q_f + w = 146 + 22 = 168 kJ/kg = q_c. **Bilan cohérent.**
- COP du cycle idéal : q_f / w = 146 / 22 ≈ **6,6**.
- COP mesuré : si Φ_f = 4,5 kW et P_élec = 1,61 kW, COP = 4,5 / 1,61 ≈ **2,8** (exemple). L'écart avec le COP idéal s'explique par : rendement du compresseur (compression non isentropique), pertes du moteur, échangeurs avec approche de température, pertes de charge, chaleur du carter, etc.

### Critères de réussite et erreurs fréquentes

- Conversions relatives → absolues correctes (+ 1,013 bar).
- Enthalpies lues à ± 5 kJ/kg, bilan q_c = q_f + w vérifié.
- SH et SC calculés en K, pas en °C.
- Au moins deux causes concrètes d'écart entre COP du cycle et COP mesuré.
- Erreurs : oublier le + 1,013 bar ; mesurer la température d'aspiration dans l'air au lieu du tube nu ; inverser SH et SC ; aucune unité.

## E.2 Corrigé du TP 2 — Relever les températures et pressions d'un cycle

### Exemple de relevé corrigé (R-410A, mode froid)

| Grandeur | Valeur | Calcul / repère |
| --- | --- | --- |
| BP relative | 8,3 bar | T_sat = 5 °C |
| BP absolue | 9,31 bar | |
| HP relative | 23,3 bar | T_sat = 40 °C |
| HP absolue | 24,31 bar | |
| T_aspiration | 13 °C | SH = 13 − 5 = **8 K** (limite haute de la plage 4–8 K) |
| T_liquide | 35 °C | SC = 40 − 35 = **5 K** (plage 4–8 K) |
| T_air extérieur | 28 °C | T_cond − T_air = 40 − 28 = **12 K** (plage 10–15 K) |
| T_air soufflé | 12 °C | T_air soufflé − T_évap = 12 − 5 = **7 K** (plage 5–8 K) |

**Conclusion en cinq lignes** : pressions cohérentes avec les températures de saturation ; sous-refroidissement et approches dans les plages usuelles ; surchauffe à la limite haute (8 K) → vérifier la propreté du filtre et l'absence de fuite naissante lors du prochain entretien ; aucun signe de dysfonctionnement majeur, mesures à confirmer à l'état stable.

### Autres cas à savoir interpréter

| Relevé | Interprétation | Suite à donner |
| --- | --- | --- |
| SH = 14 K, SC = 3 K, BP basse | Manque de charge ou fuite | Recherche de fuite, réparation, vide, charge pesée |
| SH = 2 K, SC = 10 K, BP et HP hautes | Excès de charge ou détendeur trop ouvert | Récupérer l'excédent, contrôler le détendeur |
| HP haute, T_cond − T_air = 20 K | Condenseur sale ou ventilateur faible | Nettoyer, vérifier le ventilateur |
| Givre en aval du filtre, BP basse | Restriction | Remplacer le filtre déshydrateur |

### Critères de réussite

- Mesures stabilisées, aux bons endroits (tube nu pour les températures), pressions notées à ± 0,1 bar.
- Conversions et calculs exacts avec unités (bar, °C, K).
- Conclusion appuyée par au moins deux mesures concordantes.
- Flexibles dépressurisés et déconnectés proprement, aucune consigne de sécurité transgressée.

## E.3 Corrigé du TP 3 — Braser, tirer au vide et charger un banc frigorifique

### Points de contrôle corrigés

| Étape | Résultat attendu | Critère de réussite |
| --- | --- | --- |
| Coupe, ébavurage, cintrage | Coupe d'équerre, aucun copeau, cintre sans aplatissement | Rayon ≥ 3 à 5 fois le diamètre, aspect régulier |
| Brasage sous azote | Cordon continu, régulier, sans porosité ni dépôt noir interne | Léger balayage d'azote pendant tout le brasage, chauffe du manchon, baguette fondue par le métal |
| Raccord flare | Cône à 45° régulier, sans fissure | Serrage au couple (6,35 mm ≈ 14–18 N·m ; 9,52 mm ≈ 30–35 N·m ; 12,7 mm ≈ 45–55 N·m) |
| Épreuve azote | P1, T1 puis P2, T2 ; P2_corr = P1 × T2 / T1 | Exemple : 30,0 bar à 293 K, 15 min plus tard 30,6 bar à 298 K → P2_corr = 30,0 × 298/293 = 30,5 bar ; écart 0,1 bar → pas de fuite |
| Tirage au vide | < 500 microns, maintien 15 min, isolement 5 min | Remontée faible (pas de remontée vers la pression atmosphérique) |
| Charge | Masse initiale − masse finale = masse cible ± 5 g | Bouteille sur balance, au gramme près ; exemple : 1,2 kg + 0,24 kg = 1,44 kg pour 12 m de ligne liquide à 20 g/m |
| Mise en service | SH et SC dans la plage 4 à 8 K (ou état initial conforme au banc), intensité conforme | Vannes ouvertes en grand, chapeaux remis, aucun givre anormal |

### Erreurs fréquentes

- Braser sans azote (dépôt noir interne), surchauffer le tube ou déplacer le raccord au refroidissement.
- Flare mal formé, serré « au feeling » ou sur un tube écrasé.
- Confondre la montée en pression due à la température (loi P/T) avec une fuite.
- Se fier au manifold pour le vide au lieu du vacuomètre, ou tirer le vide vannes fermées.
- Charger à la pression au lieu de peser, ou oublier de noter les masses.

## E.4 Corrigé du TP 4 — Diagnostiquer surchauffe, sous-refroidissement et fuite

### Correspondance défaut → signature attendue

| Défaut préparé | SH | SC | Pressions | Autre indice | Action proposée |
| --- | --- | --- | --- | --- | --- |
| Charge insuffisante / fuite | Élevée (> 8–12 K) | Bas | BP basse, HP basse | Trace d'huile, givre naissant, détecteur qui réagit | Localiser la fuite, réparer, épreuve, vide, charge pesée |
| Filtre partiellement colmaté | Élevée en aval | Normale ou basse | BP basse côté filtre | Givre ou froid en aval du filtre, ΔT important | Remplacer le filtre après récupération, vide, charge |
| Excès de charge | Basse | Élevé | BP haute, HP haute | Intensité élevée, condenseur chaud | Récupérer l'excédent en bouteille agréée, contrôler la charge |
| Détendeur trop ouvert | Basse | Variable | BP haute | Retour de liquide possible | Vérifier le bulbe et le réglage, corriger par quart de tour |
| Condenseur encrassé | Variable | Élevé | HP haute | T_cond − T_air > 15 K | Nettoyer le condenseur, vérifier le ventilateur |

### Démarche corrigée

1. Lire la fiche d'incident, noter les faits sans interprétation.
2. Inspecter : propreté, givre, traces d'huile, flexibles, vannes.
3. Mettre en régime stable, relever BP/HP, températures, calculer SH, SC et approches.
4. Formuler deux hypothèses classées par probabilité et choisir le test le moins coûteux.
5. Rechercher la fuite au détecteur électronique (vérifié en air propre), balayage lent, sonde au plus près des flares, vannes, brasures, collecteurs ; confirmer au produit moussant.
6. Conclure : point de fuite localisé, cause retenue, action (réparation, remplacement du filtre, récupération, vide, charge pesée), vérifications après réparation.

### Critères de réussite

- Fuite localisée à l'endroit préparé, confirmation par deux méthodes.
- SH et SC justes, conclusion appuyée par au moins deux mesures concordantes.
- Aucune intervention non autorisée (pas de recharge, pas de rejet, pas de réparation sans accord du formateur).

## E.5 Corrigé du TP 5 — Mettre en service et régler une climatisation ou une PAC

### Contrôles et valeurs attendues (mode froid)

| Contrôle | Valeur attendue |
| --- | --- |
| Vannes de service | Ouvertes en grand, chapeaux remis et serrés |
| Étanchéité | Aucune fuite au détecteur, raccords de service étanches |
| Écart d'air entrée/sortie unité intérieure | 8 à 12 K |
| BP / HP | Cohérentes avec les températures de saturation du fluide |
| SH / SC | 4 à 8 K |
| Intensité | Conforme à la plaque (± 10 %) |
| Condensats | Évacuation libre, pas de débordement, siphon fonctionnel |
| Bruit / vibrations | Absence de bruit anormal, supports stables |
| Mode chauffage (si réversible) | Écart d'air 8 à 12 K, givre extérieur normal, dégivrage bref et périodique, pas de glace persistante |
| PAC air/eau | Loi d'eau conforme à la notice (ex. −5 °C → 35 °C ; 10 °C → 28 °C), températures départ/retour, pression hydraulique |

### Interprétations utiles

- Écart d'air faible (< 6–7 K) : débit trop fort, filtre encrassé, charge anormale, sonde, ou unité surdimensionnée.
- Écart d'air élevé (> 13–15 K) : filtre ou batterie sale, débit d'air réduit, manque de charge.
- Givre persistant à l'extérieur en chauffage : sonde de dégivrage déplacée, débit d'air insuffisant, charge anormale, paramètre ; suivre la notice.
- Si la régulation ou le dégivrage ne se comporte pas comme prévu : ne pas modifier les paramètres constructeur sans consigne ; signaler.

### Critères de réussite

- Protocole respecté : étanchéité, vide ou vérification, vannes, serrage électrique, stabilisation 15 à 30 min.
- Mesures stables reportées avec unités dans la fiche de mise en service.
- Modes froid et chaud testés, condensats vérifiés, client informé.

## E.6 Corrigé du TP 6 — Maintenance préventive et contrôle d'étanchéité

### Contenu attendu de la visite

| Étape | Action | Contrôle / critère |
| --- | --- | --- |
| Préparation | Lire la fiche d'équipement et le registre ; identifier fluide, charge, classe ; EPI et matériel | Confirmation de l'attestation et du matériel |
| État des lieux | Propreté, filtres, givre, traces d'huile, corrosion, supports, isolation, condensats, bruit | Liste des anomalies avant intervention |
| Consignation | Couper, consigner, VAT avant démontage des capots | Protections remises avant toute mise sous tension |
| Nettoyage | Batterie extérieure, ailettes peignées, filtres nettoyés ou remplacés, bac et siphon des condensats | Poussières et feuilles éliminées, écoulement libre |
| Organes | Ventilateurs (rotation, jeu, bruit), courroie, résistance de carter, flexibles, chapeaux | Aucun jeu anormal, aucune trace de fuite |
| Mesures après remise en service | Stabilisation 15 min : BP, HP, températures, SH, SC, intensité, écart d'air | SH et SC 4 à 8 K, écart d'air 8 à 12 K, intensité plaque ± 10 % |
| Étanchéité | Détecteur électronique sur tous les raccords, vannes, brasures, collecteurs ; produit moussant sur les points suspects | Aucun point de fuite manqué parmi ceux préparés par le formateur |
| Sécurités | Test du pressostat ou de la sécurité selon la procédure, sans dépasser la PS | Déclenchement conforme ; jamais de shunt |
| Clôture | Compte rendu et registre : constats, mesures avant/après, actions, fluide récupéré/ajouté, anomalies, recommandations | Fiche complète, datée, signée, avec unités |

### Points de vigilance

- Consigner électriquement avant d'ouvrir un capot ; attention aux ailettes coupantes et aux condensateurs chargés.
- Ne jamais ouvrir un circuit sous fluide ni rejeter de fluide.
- Ne pas confondre « pas de fuite détectée » et « étanchéité prouvée » : en cas de doute, épreuve à l'azote et vide.
- **Réussite** : banc nettoyé, aucun point de fuite manqué, valeurs cohérentes, compte rendu exploitable.

## E.7 Corrigé de l'examen final

### Partie 1 — Questions courtes (20 points, 2 pts par question)

1. 8,3 bar relatifs + 1,013 = **9,313 bar absolus ≈ 9,31 bar abs**, soit **931 kPa** environ.
2. **SH** = T_aspiration − T_sat(BP) ; **SC** = T_sat(HP) − T_liquide. Plage usuelle : **4 à 8 K** pour les deux.
3. Sans azote, l'oxygène de l'air brûle avec le cuivre et l'huile : formation d'un **dépôt noir d'oxyde de cuivre** à l'intérieur du tube qui bouche les filtres, le capillaire et le détendeur et détruit le compresseur. L'azote est inerte et chasse l'air.
4. **Catégories** : A1 (toutes charges, fluorés et hydrocarbures), A2 (< 3 kg, ou < 6 kg si hermétiquement scellé et étiqueté), B (CO₂), C (ammoniac), D, E, V. Pour un équipement hermétiquement scellé de moins de 3 kg, **A2** suffit. L'attestation est délivrée par l'**organisme évaluateur certifié COFRAC** après examen théorique et pratique.
5. tCO₂eq = 2 × 675 / 1 000 = **1,35 tCO₂eq**.
6. Le **sous-refroidissement** est l'écart entre la température de saturation HP et la température du liquide en sortie de condenseur. Un **SC bas** révèle un manque de charge, une fuite ou un condenseur froid (sous-refroidissement insuffisant).
7. Le **détendeur thermostatique** détend le liquide HP en BP et règle le débit pour maintenir la surchauffe à la sortie de l'évaporateur. Son **bulbe** est fixé sur la conduite d'aspiration, à la sortie de l'évaporateur, nu, serré et isolé.
8. 20 tCO₂eq ≥ 5 t et < 50 t → contrôle **tous les 12 mois**. Avec détection permanente, l'intervalle est **doublé, soit 24 mois**.
9. Trois vérifications parmi : propreté des filtres et des échangeurs ; bon fonctionnement des ventilateurs et débit d'air ; portes/joints ; absence de givre anormal et dégivrage ; état du condenseur ; traces d'huile ; vents chauds ou débit d'air.
10. **Manque de charge / fuite** (ou alimentation en liquide insuffisante, filtre/détendeur en restriction). Il faut **rechercher la fuite** avant toute recharge, la réparer, refaire l'épreuve et le vide, puis recharger par pesée.

### Partie 2 — Exercices et calculs (40 points)

#### Exercice 1 — COP, bilan et F-Gas (10 points)

1. COP froid = Φ_f / P_élec = 4,5 / 1,6 = **2,81**.
2. COP chaud = 2,81 + 1 = **3,81** ; EER = 2,8125 × 3,412 = **9,60**.
3. Φ_condenseur = Φ_f + P_élec = 4,5 + 1,6 = **6,1 kW**.
4. tCO₂eq = 4,0 × 2 088 / 1 000 = **8,35 tCO₂eq**.
5. 8,35 t ≥ 5 t et < 50 t → contrôle d'étanchéité **tous les 12 mois** ; avec détection permanente : **24 mois**.

#### Exercice 2 — Relevés et diagnostic sur un split (10 points)

1. BP absolue = 8,3 + 1,013 = **9,31 bar abs** ; HP absolue = 23,3 + 1,013 = **24,31 bar abs**.
2. SH = T_aspiration − T_sat(BP) = 17 − 5 = **12 K**.
3. SC = T_sat(HP) − T_liquide = 40 − 35 = **5 K**.
4. Approche condenseur = T_cond − T_air extérieur = 40 − 28 = **12 K** (plage usuelle 10 à 15 K → conforme) ; écart d'air évaporateur = T_air soufflé − T_évap = 12 − 5 = **7 K** (plage 5 à 8 K → conforme).
5. **SH = 12 K est au-dessus de la plage 4–8 K** ; SC = 5 K est dans la plage mais proche de la borne basse. Hypothèse principale : **manque de charge / fuite naissante** (ou restriction). Test : **recherche de fuite** au détecteur électronique puis confirmation au produit moussant, après contrôle de la propreté des échangeurs, des filtres et du débit d'air. Ne pas recharger avant d'avoir localisé et réparé la fuite ; ensuite épreuve, vide et charge pesée.
6. Condenseur encrassé : la température de condensation et la **HP augmentent**, le **SC a tendance à augmenter** (sous-refroidissement insuffisant), la puissance absorbée ET le risque de coupure HP augmentent, le **COP se dégrade** ; T_cond − T_air dépasse alors souvent 15 K.

#### Exercice 3 — Épreuve azote, vide et charge (10 points)

1. P2_corr = 30,0 × 298 / 293 = **30,51 bar** (températures en kelvins). La pression mesurée (30,6 bar) est à 0,09–0,1 bar de la valeur corrigée : **l'écart est négligeable, pas de fuite détectable** (l'augmentation de pression s'explique par la hausse de température).
2. Objectif courant : **moins de 500 microns**, maintien 15 à 30 min et faible remontée après isolement. À 1 000 microns, il reste trop d'humidité : formation d'acides avec l'huile (surtout POE), risque de gel/bouchon au détendeur ou au capillaire, corrosion et destruction du compresseur.
3. Complément = 12 m × 20 g/m = **240 g = 0,24 kg** ; charge totale = 1,2 + 0,24 = **1,44 kg (1 440 g)**. Méthode : bouteille sur balance, tare, charge en phase liquide par le port de service, arrêt à la masse cible, noter masse initiale et finale, refermer ; le résultat se vérifie ensuite par SH et SC.
4. Pour un flare de 9,52 mm : **≈ 30–35 N·m**. Contrôles avant serrage : cône à 45° régulier, sans fissure ni bavure ; tube bien inséré, propre et sans copeau ; dimension du collet conforme au gabarit ; portée non griffée.

#### Exercice 4 — Pannes et sécurité (10 points)

1. Trois causes parmi : **condensateur de démarrage HS** (mesurer la capacité, remplacer) ; **absence ou sous-tension** (mesurer la tension) ; **rotor bloqué / compresseur grippé** (vérifier l'intensité, expertiser) ; **enroulements coupés ou protection ouverte** (mesurer résistances et continuité) ; **relais/PTC de démarrage défectueux** (tester, remplacer).
2. **Débit d'air insuffisant au condenseur** (ventilateur faible, condenseur sale) : la HP et la température de condensation montent. Action : consigner, **nettoyer le condenseur**, vérifier l'alimentation et le fonctionnement du ventilateur (rotation, condensateur), le remplacer si nécessaire ; ne pas toucher à la charge tant que l'échangeur n'est pas propre.
3. **Manque de charge / fuite** : BP et HP basses, SH très élevée, SC bas.
4. Shunter le pressostat supprime la protection contre les surpressions : risque d'éclatement, de projection et de rejet de fluide. Recharger sans recherche de fuite entretient la fuite, provoque des rejets à l'atmosphère et masque la panne : il faut localiser, réparer, éprouver, tirer au vide et recharger par pesée.
5. **Récupérer la totalité du fluide** dans une bouteille agréée (station de récupération, bouteille pesée, remplie à 80 % max, étiquetée, sans mélange) avec BSD ; aucun rejet à l'atmosphère.

### Partie 3 — Cas pratiques (40 points)

#### Cas 1 — Fuite sur un split au R-32 (20 points)

1. **Conditions et matériel (4 pts)** : attestation d'aptitude personnelle en cours de validité couvrant l'A2L (A2 suffit pour 1,1 kg de R-32 ; A1 convient aussi) ; attestation de capacité de l'entreprise ; autorisation du client ; vérification de la plaque et de l'étiquette (fluide, charge, classe A2L) ; outillage : manifold et flexibles avec joints neufs, détecteur de fuite adapté, pompe à vide et vacuomètre, balance, station et bouteille de récupération agréée vide et pesée, azote avec détendeur, clés dynamométriques, produit moussant compatible, EPI ; ventilation du local et suppression de toute flamme ou étincelle (A2L) ; consignation électrique si ouverture de capot.
2. **Diagnostic et localisation (4 pts)** : questionner (depuis quand, perte de froid progressive) ; inspecter propreté, givre et traces d'huile (le flare suspect est repéré) ; mettre en régime stable 15 min ; relever BP/HP, températures, SH/SC et intensité → BP basse, SH élevée, SC bas = manque de charge ; **recherche de fuite** au détecteur électronique en balayant lentement tous les raccords, en commençant par les flares et le point d'huile, puis confirmation au produit moussant ; conclure sur le point de fuite avant toute recharge.
3. **Réparation et remise en service (6 pts)** : récupérer la charge restante dans la bouteille agréée (station, pesée, 80 % max, étiquetage) ; réparer le flare (recouper si besoin, ébavurer, refaire le cône à 45°, serrer au couple ≈ 30–35 N·m pour 9,52 mm, ou remplacer le raccord) ; remplacer le filtre déshydrateur si le circuit a été ouvert ; **épreuve à l'azote sec** (≤ PS, correction thermique P2 = P1 × T2/T1) + détecteur + moussant ; **tirage au vide** < 500 microns, maintien 15–30 min, faible remontée ; **charge pesée** à la masse plaque (1,1 kg, ou selon longueur de liaison et notice), vannes ouvertes en grand, chapeaux remis ; mise en route, stabilisation 15 min, contrôle SH/SC (4–8 K), écart d'air (8–12 K), intensité, condensats, absence de givre anormal ; fiche de mise en service.
4. **tCO₂eq (3 pts)** : 1,1 × 675 / 1 000 = **0,7425 ≈ 0,74 tCO₂eq**. En dessous de 5 t, **aucun contrôle d'étanchéité périodique réglementaire n'est imposé** par les seuils F-Gas (un contrôle volontaire reste recommandé) ; l'équipement reste soumis à l'interdiction de rejet, à l'obligation de récupération, à la traçabilité et à l'étiquetage, et la fuite constatée devait être réparée.
5. **Compte rendu et registre (3 pts)** : identification de l'équipement et du client, fluide (R-32), charge (1,1 kg) et tCO₂eq (0,74), date et nature de l'intervention (fuite sur flare, réparation), fluide récupéré (kg), fluide ajouté (kg), n° de BSD, résultats des essais (épreuve, vide, SH/SC, écart d'air, intensité), pièces remplacées, anomalies restantes et recommandations datées, signatures.

#### Cas 2 — Installation et mise en service d'un split (20 points)

1. **Contrôles et choix avant la pose (4 pts)** : accord écrit du client sur les emplacements ; unité intérieure : hauteur et dégagements conformes à la notice, soufflage non dirigé sur les occupants, accès aux filtres, support adapté au mur, cheminement de la liaison ; unité extérieure : supports solides, silentblocs, dégagements d'air (10–30 cm arrière, 30 cm côtés, 50 cm face), absence de source de chaleur ou de projection d'eau, bruit et voisinage, accès aux vannes ; condensats : pente de 1 à 2 %, siphon selon notice, évacuation libre ; électricité : alimentation dédiée avec protection et DDR conformes à la notice et à la norme, section, terre ; vérification des réseaux cachés avant perçage ; longueur de liaison (12 m) compatible avec la notice.
2. **Raccordement frigorifique (5 pts)** : coupe d'équerre au coupe-tube, ébavurage intérieur et extérieur, cône flare à 45° régulier, serrage au couple (9,52 mm ≈ 30–35 N·m), isolation continue des deux liaisons ; raccordement sur les unités ; **épreuve à l'azote sec** via le manifold (pression ≤ PS et prescrite par la notice), relevé P1/T1 puis P2/T2, correction P2 = P1 × T2/T1, confirmation au détecteur et au produit moussant sur les flares et raccords de service ; **tirage au vide** avec pompe deux étages et vacuomètre : < 500 microns, maintien 15 à 30 min, isolement et contrôle de la remontée.
3. **Charge (4 pts)** : complément = 12 × 20 = **240 g = 0,24 kg** ; charge totale = 1,2 + 0,24 = **1,44 kg (1 440 g)**. Méthode : bouteille sur balance, tare, charge en phase liquide par le port de service (vannes d'unité encore fermées ou selon la procédure constructeur), arrêt à la masse cible au gramme près, masse initiale et finale notées ; ne jamais charger à la pression ni « au feeling ». Ensuite ouvrir les vannes de service en grand et remettre les chapeaux.
4. **Contrôles de mise en service en mode froid (4 pts)** : consigne ≈ 25 °C, laisser stabiliser 15 min ; relever la température d'air à l'entrée et à la sortie de l'unité intérieure → **écart de 8 à 12 K** ; BP et HP et températures de saturation → **SH et SC entre 4 et 8 K** ; intensité du compresseur conforme à la plaque (± 10 %) ; tension ≈ 230 V ± 10 % ; écoulement des condensats libre ; absence de bruit ou vibration anormale, aucun givre anormal ; essai du mode chaud si réversible (écart d'air 8–12 K) ; consigner tous les réglages.
5. **Obligations et compte rendu (3 pts)** : attestation d'aptitude personnelle (A2 suffit pour 1,44 kg de R-32 ; A1 convient aussi) et attestation de capacité de l'entreprise ; récupération et BSD si du fluide est manipulé ; étiquetage et registre ; compte rendu : identification, fluide R-32, charge 1,44 kg, **tCO₂eq = 1,44 × 675 / 1 000 = 0,972 ≈ 0,97 t** (donc < 5 t, pas de contrôle périodique obligatoire), valeurs relevées (SH, SC, écart d'air, intensité, pressions), tests effectués, réglages, conseils d'entretien (filtres) et signatures.

### Barème de réussite

| Partie | Points | Seuil indicatif |
| --- | --- | --- |
| Questions courtes | 20 | ≥ 14 |
| Exercices et calculs | 40 | ≥ 28 |
| Cas pratiques | 40 | ≥ 28 |
| **Total** | **100** | **≥ 70** |

En dessous de 70/100, reprendre les modules correspondant aux points perdus et refaire les TP concernés avant de se représenter.
