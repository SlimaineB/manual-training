# Module 8 — Mesure, dépannage et mise en service

**Durée** : 4 h · **Objectif** : utiliser les instruments de mesure avec méthode, diagnostiquer une panne par élimination, réaliser les vérifications de mise en service, situer son champ d'intervention selon l'habilitation NF C 18-510 et rédiger un rapport.
**Prérequis** : modules 1 à 7.

## 8.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Multimètre | Instrument de mesure de tensions, courants, résistances, continuité | Oublier la catégorie ou brancher l'ampèremètre en parallèle |
| Pince ampèremétrique | Mesure le courant sans ouvrir le circuit, par champ magnétique | Entourer plusieurs conducteurs à la fois (le champ s'annule) |
| Mégohmmètre | Applique une tension continue (500 V) et mesure la résistance d'isolement | L'utiliser sur un circuit sous tension ou avec de l'électronique raccordée |
| Testeur de terre | Mesure la résistance de la prise de terre (3 piquets ou pinces) | Oublier de débrancher la barrette de terre |
| VAT | Vérificateur d'absence de tension | Le remplacer par un multimètre ou un tournevis néon |
| Testeur de prise / de DDR | Vérifie le câblage d'une prise et le déclenchement d'un DDR | Croire que le bouton Test suffit à prouver la terre |
| Court-circuit | Liaison franche entre deux conducteurs actifs | Confondre avec un défaut d'isolement résistif |
| Défaut d'isolement | Passage indésirable de courant entre un actif et la terre | Le chercher avec un simple ohmmètre : il faut souvent un mégohmmètre |
| Faux contact | Liaison électrique intermittente (borne desserrée, fil pincé) | Remplacer l'appareil alors que le défaut est dans la borne |
| Mise en service | Ensemble des vérifications et essais avant remise à l'usage | Remettre sous tension sans avoir mesuré l'isolement et la terre |
| Habilitation NF C 18-510 | Reconnaissance par l'employeur d'une aptitude à opérer selon un symbole | La croire définitive ou valable pour tous les travaux |

Un dépannage réussi repose sur une démarche, pas sur la chance : **observer, sécuriser, formuler des hypothèses, tester du plus simple au plus complexe, réparer, vérifier, tracer**. Chaque mesure répond à une question précise et se compare à une valeur attendue ou à une mesure de référence. Un appareil remplacé « au cas où » sans mesure ne démontre rien et peut masquer la vraie cause.

> **Sécurité** : mesurer ne dispense pas de consigner. Les mesures de résistance, de continuité, d'isolement et de terre se font **hors tension** ; les mesures de tension et de courant sous tension se font uniquement avec un appareil de catégorie adaptée, sur instruction et sous contrôle d'une personne habilitée, avec les EPI. Un multimètre en position ohmmètre ou ampèremètre sur une installation sous tension peut exploser.

## 8.1 Les instruments du dépanneur

| Instrument | Ce qu'il mesure | Bon usage | Précaution |
| --- | --- | --- | --- |
| Multimètre CAT III 600 V | Tensions AC/DC, résistance, continuité, fréquence | Vérifier la position et le calibre avant chaque mesure | Jamais en position A ou Ω sur un circuit sous tension |
| Pince ampèremétrique | Courant AC/DC sans coupure | Entourer **un seul** conducteur | Calibre adapté, zéro effectué en DC, ouverture des mâchoires suffisante |
| Pince de fuite (mA) | Courant différentiel résiduel | Repérer les fuites à la terre sur un départ | Mesure les fuites cumulées, pas un défaut franc |
| Mégohmmètre 500 V | Résistance d'isolement (MΩ, GΩ) | Circuit consigné, récepteurs sensibles déconnectés | Décharger après mesure ; ne jamais toucher les pointes pendant l'essai |
| Testeur de terre | Résistance de prise de terre (Ω) | Barrette ouverte, piquets plantés selon la notice | Rebrancher et serrer la barrette après mesure |
| VAT | Présence ou absence de tension | Tester sur source connue avant et après | Appareil conforme à la norme, pointes et cordons en bon état |
| Testeur de prise / DDR | Câblage de prise, déclenchement et temps du DDR | Comparer phase/neutre/terre, tester le DDR | Ne remplace pas une mesure d'isolement ni une mesure de terre |
| Contrôleur d'installation | Terre, isolement, boucle, DDR, continuité | Vérifications complètes de mise en service | Suivre la notice, consigner tension, calibre et date |
| Caméra thermique | Points chauds (bornes, disjoncteurs) | Comparer les départs en charge | Ne pas ouvrir un tableau sous tension pour « mieux voir » |

## 8.2 Méthode de diagnostic par élimination et pannes fréquentes

```text
1. QUESTIONNER  : depuis quand ? quel appareil ? quel circuit ? déclenchement immédiat ou différé ?
2. SÉCURISER    : couper, condamner, VAT ; protéger le sol et les tiers ; EPI
3. OBSERVER     : odeur, trace de brûlure, isolation fondue, serrage, humidité, voyants, disjoncteur
4. HYPOTHÈSES   : lister 2 à 3 causes probables, de la plus simple à la plus coûteuse
5. TESTER       : une mesure par hypothèse, du plus simple au plus complexe ; noter les valeurs
6. RÉPARER      : remplacer ou refaire le défaut identifié, pas l'appareil entier par défaut
7. VÉRIFIER     : continuité, isolement, essai fonctionnel, absence d'échauffement
8. TRACER       : décrire la panne, la cause, la mesure, la réparation et les essais
```

**Règles d'or** : ne jamais réarmer un disjoncteur sans hypothèse ; ne changer qu'une chose à la fois ; noter les valeurs ; comparer avec un circuit sain ; si le défaut est dans le tableau ou sur l'arrivée, **arrêter et appeler un électricien habilité**.

| Symptôme | Cause probable | Test | Réparation / action |
| --- | --- | --- | --- |
| Le disjoncteur déclenche dès la remise en marche | Court-circuit franc ou défaut d'isolement | Couper le circuit, débrancher les récepteurs, mesurer l'isolement et la continuité | Localiser le tronçon ou l'appareil en défaut, remplacer |
| Le disjoncteur déclenche après quelques minutes | Surcharge (trop d'appareils, moteur bloqué) | Mesurer le courant à la pince, comparer au calibre | Réduire la charge, répartir les circuits, vérifier le moteur |
| Le différentiel déclenche | Fuite à la terre, humidité, cumul de fuites, appareil défectueux | Débrancher les appareils un par un, mesurer l'isolement et la fuite | Supprimer l'appareil ou l'humidité, vérifier le type de DDR |
| Absence de tension sur une prise ou un luminaire | Coupure de phase, de neutre, borne desserrée, disjoncteur ouvert | VAT en amont et en aval, continuité hors tension | Réparer la liaison ou remplacer l'appareil |
| Courts déclenchements intermittents | Faux contact, fil pincé, borne desserrée, vibration | Inspection, mesure de continuité en remuant légèrement le faisceau hors tension | Refaire la connexion, remplacer le câble pincé |
| Odeur de brûlé, trace noire sur une prise | Serrage insuffisant, surcharge, section trop faible | Couper, inspecter les bornes et l'isolant, mesurer le courant | Remplacer prise et câble abîmés, corriger la charge |
| Le moteur ne démarre pas | Fusible, thermique, bobine, bouton, alimentation | Mesurer la tension aux bornes de la bobine et la continuité des contacts | Réarmer, remplacer le composant défectueux |
| Le moteur chauffe ou disjoncte | Surcharge, couplage incorrect, tension déséquilibrée, roulements | Courants par phase, tension entre phases, contrôle du couplage | Corriger le couplage, alléger la charge, réparer le moteur |
| L'éclairage LED clignote | Variateur incompatible, driver, faux contact | Essai sur douille fixe, contrôle du variateur | Remplacer la lampe ou le variateur, resserrer |
| Le DDR ne déclenche pas au bouton Test | DDR défectueux ou mal alimenté | Contrôle de l'alimentation et du bouton | Faire remplacer le DDR (électricien) |
| La terre est absente sur une prise | PE non raccordé, borne arrachée, câble sans PE | Continuité PE jusqu'au bornier, VAT hors tension | Rétablir le PE, remplacer le câble si nécessaire |

## 8.3 Isolement, continuité, terre et DDR : protocoles et seuils

| Mesure | Protocole | Valeur attendue | Seuil ou remarque |
| --- | --- | --- | --- |
| Continuité du PE | Circuit hors tension, ohmmètre entre borne PE de la prise et bornier de terre | Ordre de quelques dixièmes d'ohm | **< 1 Ω** en pratique ; une valeur élevée signale un serrage ou une coupure |
| Isolement phase-terre | Consigner, débrancher les récepteurs et l'électronique sensible, mégohmmètre 500 V entre L et PE | Plusieurs MΩ sur un circuit sain | Seuil minimal : **0,5 MΩ** (NF C 15-100) ; viser **≥ 1 MΩ** ; se référer à la version en vigueur |
| Isolement neutre-terre | Même méthode, entre N et PE | Plusieurs MΩ | À faire aussi entre phase et neutre, appareils déconnectés |
| Résistance de terre Ra | Barrette ouverte, testeur 3 piquets (ou pince selon méthode) | Souvent quelques dizaines d'ohms | Condition **Ra ≤ 50 / IΔn** ; pour 30 mA : ≤ 1 667 Ω théorique, viser **< 100 Ω** |
| DDR 30 mA | Bouton Test + contrôleur de DDR (courant et temps) | Déclenchement à ≈ 30 mA en **< 300 ms** | Tester aussi le bouton ; un DDR muet se remplace |
| Tension réseau | Multimètre V~ sur prise, catégorie III | 230 V ± 10 % (207 à 253 V) | En triphasé : ≈ 400 V entre phases, ≈ 230 V entre phase et neutre |

**Protocole d'isolement** : couper et consigner ; débrancher les appareils électroniques (ils seraient détruits par les 500 V et fausseraient la mesure) ; relier éventuellement phase et neutre ; appliquer 500 V entre les actifs et la terre ; lire la valeur, attendre la décharge ; si la valeur est basse, diviser le circuit en tronçons pour localiser le défaut. Ne jamais mesurer l'isolement d'un circuit sous tension ou d'un appareil encore alimenté par un condensateur chargé.

**Protocole de terre** : localiser la barrette de terre, la photographier avant, l'ouvrir, planter les piquets auxiliaires (piquet intermédiaire à environ 62 % de la distance), mesurer, noter, **rebrancher et serrer la barrette**, vérifier la continuité du PE. Une terre laissée ouverte est plus dangereuse qu'une terre médiocre.

## 8.4 Habilitation NF C 18-510, mise en service et rapport

L'habilitation est **délivrée par l'employeur** après une formation théorique et pratique, une évaluation et un avis favorable. Elle est limitée à un domaine de tension et à un type d'opérations ; elle doit être entretenue par un recyclage périodique. Le tableau ci-dessous reprend les symboles utiles à un opérateur ou réparateur en basse tension :

| Symbole | Intitulé | Ce que le titulaire est autorisé à faire | Limites |
| --- | --- | --- | --- |
| B0 | Opérations d'ordre non électrique (exécutant ou chargé de chantier) | Travaux non électriques (peinture, maçonnerie, nettoyage) à proximité d'installations | Aucune opération d'ordre électrique, aucun réarmement |
| BS | Chargé d'intervention BT élémentaire | Remplacement à l'identique de fusibles BT, lampes, socles, interrupteurs ; raccordement d'appareils sur circuit en attente ; réarmement | Circuits terminaux **≤ 400 V et ≤ 32 A** ; pas de recherche de panne générale |
| BE + attribut | Chargé d'opérations spécifiques (Essai, Vérification, Mesurage, Manœuvre) | Essais, vérifications, mesurages ou manœuvres précisés par l'attribut (ex. BE Manœuvre pour réarmer) | Uniquement les opérations de l'attribut, pas de travaux |
| BR | Chargé d'intervention BT générale | Dépannage, recherche de panne, mesurages, remplacement de matériels, raccordement ; **peut consigner pour son propre compte** | BT uniquement ; ne vaut pas pour les travaux neufs |
| B1V | Exécutant de travaux électriques au voisinage renforcé | Travaux d'ordre électrique (hors tension ou au voisinage) sous la direction d'un chargé de travaux | Ne dirige pas les travaux, ne consigne pas |
| B2V | Chargé de travaux électriques au voisinage renforcé | Direction effective des travaux, autorisations de travail, réception de l'attestation de consignation | Ne consigne pas lui-même (rôle du BC) |
| BC | Chargé de consignation BT | Réalise la consignation et la déconsignation pour des tiers | Uniquement ces opérations ; ne fait pas les travaux |

*Symboles équivalents en haute tension : H0, H1, H1V, H2, H2V, HC, HE. Se référer à la NF C 18-510 en vigueur et au titre d'habilitation délivré par l'employeur.*

**Ce qu'un opérateur non habilité ne fait pas** : ouvrir un tableau, remplacer un disjoncteur ou un câble, intervenir sur une installation sous tension ou au voisinage de pièces nues, modifier une installation fixe. En logement, un particulier peut changer une lampe ou réarmer un disjoncteur après avoir coupé, mais toute intervention sur le tableau ou les circuits fixes relève d'un professionnel.

**Checklist de mise en service** (avant remise sous tension) :

1. Vérification visuelle : tableau propre, bornes serrées, repérage conforme, pas de conducteur dénudé, capots en place.
2. Continuité du PE et des liaisons équipotentielles ; terre mesurée et barrette rebranchée.
3. Isolement mesuré (L-PE, N-PE, L-N), récepteurs sensibles déconnectés ; valeurs notées.
4. DDR testé (bouton et contrôleur) ; disjoncteurs calibrés et courbes adaptées ; repérage vérifié.
5. Mise sous tension progressive, essai fonctionnel de chaque circuit, mesure de la tension aux points d'utilisation, contrôle d'absence d'échauffement après quelques minutes.
6. Consignation levée, zone rangée, utilisateur informé, rapport remis.

**Rapport d'intervention** : identité du client et du site, date et heure, motif de l'appel, description de l'installation (tableau, protections, terre), observations et mesures avec valeurs et unités, cause identifiée, travaux réalisés et pièces remplacées, essais effectués et résultats, réserves ou limites, signature de l'intervenant et du client. Un bon rapport est compréhensible par un autre technicien six mois plus tard.

## 8.5 TP 6 — Diagnostiquer une panne électrique par élimination

**Objectif** : localiser et réparer des pannes injectées sur une maquette d'installation domestique, en appliquant la méthode d'élimination et en rédigeant un rapport d'intervention.

**Matériel** : maquette didactique avec tableau (DDR 30 mA, disjoncteurs 10/16/20 A), circuits éclairage, prises et circuit spécialisé, récepteurs d'essai, boîte à pannes (fils coupés, bornes desserrées, récepteur défectueux, résistance de fuite, DDR débranché), multimètre CAT III, pince ampèremétrique, VAT, mégohmmètre 500 V, contrôleur de DDR, outillage isolé, fiche de diagnostic et modèle de rapport.

**Sécurité** : toute recherche de continuité, d'isolement ou de résistance se fait maquette hors tension et consignée. Les mesures de tension sous tension sont réalisées uniquement avec l'encadrant, sur la maquette protégée par DDR, sans toucher les bornes. Ne jamais court-circuiter volontairement deux points d'un circuit sous tension. Signaler immédiatement toute odeur, étincelle ou échauffement.

1. Lire la fiche d'appel : « le circuit prises du séjour ne fonctionne plus ; le disjoncteur tient ». Noter les faits, poser 2 à 3 questions à l'encadrant (depuis quand, appareil branché, travaux récents).
2. Sécuriser : couper le disjoncteur concerné, condamner, VAT.
3. Observer la maquette : bornes, repérages, traces, récepteurs.
4. Formuler les hypothèses : coupure de phase, coupure de neutre, borne desserrée, prise défectueuse, disjoncteur ouvert en interne.
5. Tester par élimination, hors tension : continuité entre la sortie du disjoncteur et la borne L de la prise, puis entre le bornier neutre et la borne N ; identifier le conducteur ouvert. Si tout est continu, mesurer l'isolement pour éliminer un défaut à la terre.
6. Sous surveillance, mesurer la tension à la sortie du disjoncteur puis à la prise, pour confirmer la localisation.
7. Réparer : refaire la borne ou remplacer le conducteur ou la prise défectueuse ; une seule modification à la fois.
8. Revérifier : continuité, isolement, essai fonctionnel du circuit et des circuits voisins, absence d'échauffement. Rédiger le rapport : symptôme, hypothèse, mesures, cause, réparation, essais.
9. L'encadrant injecte une deuxième panne (par exemple fuite à la terre ou DDR neutralisé) : recommencer la démarche et vérifier que le circuit reste hors tension avant toute manipulation. Faire valider le rapport.

**Résultat attendu** : panne localisée avec au moins une mesure à l'appui, réparation fonctionnelle, aucun défaut résiduel, rapport clair et complet (valeurs, unités, conclusion). **Critères de réussite** : respect total des règles de sécurité, démarche structurée, une hypothèse testée à la fois, essais de remise en service concluants.

**Corrigé détaillé : annexe E.**

## 8.6 À retenir

- Chaque instrument a un usage précis : multimètre CAT III pour tensions et continuité, pince pour le courant, mégohmmètre 500 V pour l'isolement, testeur de terre pour Ra, VAT pour l'absence de tension.
- Méthode : questionner, sécuriser, observer, hypothèses, tester par élimination, réparer, vérifier, tracer.
- Seuils pratiques : continuité PE < 1 Ω ; isolement ≥ 0,5 MΩ (viser ≥ 1 MΩ, se référer à la version en vigueur) ; terre Ra ≤ 50 / IΔn et viser < 100 Ω ; DDR 30 mA < 300 ms.
- Toute mesure d'isolement, de continuité ou de terre se fait hors tension, barrette rebranchée ensuite, récepteurs sensibles déconnectés.
- Habilitation : B0 = non-électricien ; BS = remplacements élémentaires ≤ 400 V / 32 A ; BE + attribut = opérations spécifiques ; BR = intervention BT générale et consignation pour soi ; B1V/B2V = travaux au voisinage ; BC = consignation pour tiers.
- L'habilitation est délivrée par l'employeur après formation et évaluation ; elle ne dispense jamais des EPI, de la consignation et des procédures.
- Le rapport d'intervention fait partie du travail : mesures, cause, réparation, essais, réserves.
