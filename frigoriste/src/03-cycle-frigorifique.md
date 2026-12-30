# Module 3 — Le cycle frigorifique

**Durée** : 4 h (théorie, lecture de manifold et TP 2) · **Objectif** : suivre les quatre étapes du cycle, relever un manifold et des températures, calculer surchauffe et sous-refroidissement et repérer un cycle anormal.  
**Prérequis** : modules 1 et 2. TP sur banc de formation encadré uniquement ; aucun réglage de charge sans attestation d'aptitude.

## 3.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Compression | Élévation de pression et de température de la vapeur aspirée par le compresseur. | Croire que le compresseur refroidit ou produit du froid : il élève la pression du fluide. |
| Condensation | Passage de la vapeur à l'état liquide au condenseur, à température presque constante, avec rejet de chaleur. | Confondre température de condensation et température de l'air extérieur : il y a un écart de 10 à 15 K. |
| Détente | Baisse brutale de pression du liquide au détendeur, sans échange de chaleur (enthalpie constante). | S'attendre à ce que le détendeur refroidisse le fluide : il crée surtout un mélange liquide-vapeur froid. |
| Évaporation | Passage du liquide à l'état de vapeur dans l'évaporateur, à température presque constante, avec absorption de chaleur. | Penser que tout le liquide s'évapore avant la sortie : une surchauffe de 4 à 8 K protège le compresseur. |
| HP / BP | Pressions relatives lues côté refoulement-condenseur (HP) et côté aspiration-évaporateur (BP). | Comparer une HP relative à une table en absolu : ajouter 1,013 bar. |
| Température de saturation | Température à laquelle un fluide bout ou se condense pour une pression donnée. | Lire la table avec la mauvaise pression ou le mauvais fluide. |
| Surchauffe (SH) | Écart entre la température réelle d'aspiration et la température de saturation BP : SH = T_asp − T_sat(BP). | Mesurer la température dans l'air ou sur un tube non isolé ; oublier que le R-410A a une saturation quasi unique. |
| Sous-refroidissement (SC) | Écart entre la température de saturation HP et la température du liquide en sortie de condenseur : SC = T_sat(HP) − T_liq. | Mesurer le liquide après une perte de charge ou dans une zone encore en condensation. |
| Fluide zéotrope | Mélange dont la condensation et l'évaporation se font sur une plage de température (glissement). | Utiliser une seule température de saturation : il faut distinguer point de bulle et point de rosée. |
| Glissement | Écart entre point de bulle et point de rosée d'un zéotrope, quelques kelvins. | Le confondre avec la surchauffe ou le sous-refroidissement. |
| Manifold | Ensemble de deux manomètres et de vannes permettant de lire BP et HP et de brancher pompe ou bouteille. | Ouvrir les deux vannes en même temps vers l'installation sans besoin. |
| Cycle réel | Cycle avec pertes de charge, irréversibilités et échanges de chaleur avec l'ambiance. | Le croire identique au cycle théorique du diagramme P-h. |

Le cycle frigorifique est une boucle fermée dans laquelle le fluide revient toujours à son état de départ. Le compresseur aspire la vapeur froide (BP), la comprime et la refoule chaude (HP) vers le condenseur ; le condenseur refroidit cette vapeur jusqu'au liquide ; le détendeur abaisse la pression et envoie un mélange froid dans l'évaporateur ; l'évaporateur extrait la chaleur de l'enceinte et renvoie la vapeur au compresseur. Un cycle se diagnostique d'abord avec deux pressions et quatre températures.

> **Sécurité** : ne jamais ouvrir un circuit sous pression, ne jamais braser sur un circuit contenant du fluide, ne jamais rejeter de fluide à l'atmosphère. Sur un A2L ou A3, supprimer toute source d'ignition et vérifier la ventilation avant de brancher un manifold.

## 3.1 Les quatre étapes et les deux pressions

```text
       CONDENSEUR (rejette la chaleur)
   HP 3 liquide <---------- 2 vapeur chaude
      |                          ^
   DETENDEUR                  COMPRESSEUR
      |                          |
   BP 4 mélange froid -----> 1 vapeur froide
       EVAPORATEUR (absorbe la chaleur)
```

| Étape | Lieu | Ce qui entre | Ce qui sort | Repère de contrôle |
| --- | --- | --- | --- | --- |
| 1 → 2 Compression | Compresseur | Vapeur BP légèrement surchauffée | Vapeur HP très chaude | Température de refoulement, intensité absorbée |
| 2 → 3 Condensation | Condenseur | Vapeur HP | Liquide HP sous-refroidi | T_cond − T_air extérieur ≈ 10 à 15 K |
| 3 → 4 Détente | Détendeur, capillaire | Liquide HP | Mélange BP | Givre ou buée sur la ligne liquide après détendeur |
| 4 → 1 Évaporation | Évaporateur | Mélange BP | Vapeur BP surchauffée | T_air sortie − T_évap ≈ 5 à 8 K |

**Haute et basse pressions.** La HP correspond à la condensation ; elle est imposée par la température du milieu de rejet (air extérieur, eau, air ambiant du local). La BP correspond à l'évaporation ; elle est imposée par la température de l'enceinte refroidie et par l'échangeur. Un compresseur ne « crée » pas la BP : il aspire et laisse le détendeur et l'évaporateur établir l'équilibre.

| Grandeur | Air/air clim résidentiel | Chambre froide positive | Congélateur |
| --- | --- | --- | --- |
| Température d'évaporation | 5 à 10 °C | −10 à 0 °C | −35 à −25 °C |
| Température de condensation | 40 à 50 °C | 35 à 45 °C | 35 à 45 °C |
| Écart BP-HP indicatif | 15 à 18 bar (R-410A) | 6 à 12 bar (R-134a, R-404A) | 12 à 18 bar (R-404A) |
| Surchauffe visée | 4 à 8 K | 4 à 8 K | 4 à 8 K |
| Sous-refroidissement visé | 4 à 8 K | 4 à 8 K | 4 à 8 K |

Ces plages sont des ordres de grandeur de dépannage : les valeurs constructeur et les conditions réelles (température extérieure, charge, type de détendeur) font foi.

## 3.2 Surchauffe et sous-refroidissement : les deux réglages clés

La surchauffe et le sous-refroidissement sont les deux seuls indicateurs fiables de bonne charge et de bon réglage accessibles sans ouvrir le circuit. Ils se calculent avec des températures mesurées au contact du tube et des températures de saturation lues à partir des pressions absolues.

```text
Surchauffe    SH = T_aspiration − T_saturation(BP)
Sous-refroid. SC = T_saturation(HP) − T_liquide
Température de saturation = table du fluide à la pression absolue
```

| Mesure | Plage usuelle | Valeur trop basse | Valeur trop haute |
| --- | --- | --- | --- |
| Surchauffe à l'aspiration | 4 à 8 K | Risque de retour de liquide au compresseur (charge excessive, détendeur trop ouvert) | Manque de charge, détendeur trop fermé, filtre ou capillaire bouché |
| Sous-refroidissement au condenseur | 4 à 8 K | Manque de charge, fuite, condenseur noyé ou trop froid | Charge excessive, encombrement de la ligne liquide, présence d'incondensables |
| Température de refoulement | 60 à 100 °C selon fluide | Retour de liquide, condensation incomplète | Surchauffe excessive, HP trop haute, compresseur fatigué |
| T_cond − T_air_extérieur | 10 à 15 K | Condenseur trop efficace ou sous-chargé | Condenseur encrassé, ventilateur faible, charge excessive |
| T_air_sortie évap − T_évap | 5 à 8 K | Échangeur noyé ou débit d'air trop fort | Évaporateur encrassé, givré, débit d'air faible |

**Mode opératoire de mesure.** Stabiliser le régime (10 à 15 min), fermer portes et fenêtres, enregistrer la température ambiante. Brancher le manifold vannes fermées, purger brièvement les flexibles. Lire BP et HP, ajouter 1,013 bar, lire les températures de saturation dans la table. Poser la sonde à pince sur le tube nu, isoler, attendre la stabilisation. Calculer SH et SC. Toujours croiser deux mesures : une surchauffe haute avec un sous-refroidissement bas confirme un manque de charge ; une surchauffe basse avec un sous-refroidissement haut oriente vers un excès de charge.

**Cas des zéotropes.** Pour un mélange comme le R-407C, le R-404A, le R-448A ou le R-449A, la condensation commence au point de rosée et s'achève au point de bulle, avec un glissement de quelques kelvins (souvent 4 à 7 K). La surchauffe se calcule avec la température de rosée à la BP ; le sous-refroidissement avec la température de bulle à la HP. En pratique, on utilise la température moyenne de saturation fournie par les applications et les tables, et on se réfère au constructeur. Le R-410A est quasi azéotrope (glissement inférieur à 0,2 K) : on le traite comme un fluide à saturation unique.

**Pièges.** Confondre surchauffe et écart avec la température ambiante ; mesurer la température de liquide avant le condenseur ; utiliser un manifold analogique dont l'erreur de 0,5 bar équivaut à 1 K environ ; oublier que sur un A2L/A3 la charge et le débit d'air modifient fortement la surchauffe ; régler un détendeur thermostatique sans avoir vérifié l'encrassement de l'évaporateur.

## 3.3 Pressions saturantes, manifold et diagnostic par les températures

| Fluide | P_abs à 5 °C | P_rel à 5 °C | P_abs à 40 °C | P_rel à 40 °C | Glissement indicatif |
| --- | --- | --- | --- | --- | --- |
| R-410A | 9,3 bar | 8,3 bar | 24,3 bar | 23,3 bar | < 0,2 K |
| R-32 | 9,5 bar | 8,5 bar | 24,8 bar | 23,8 bar | ≈ 0 K |
| R-134a | 3,5 bar | 2,5 bar | 10,2 bar | 9,2 bar | 0 K |
| R-404A | 7,0 bar | 6,0 bar | 18,3 bar | 17,3 bar | ≈ 5 K |
| R-407C | 5,6 bar | 4,6 bar | 16,5 bar | 15,5 bar | ≈ 5 à 7 K |
| R-290 | 5,5 bar | 4,5 bar | 13,7 bar | 12,7 bar | 0 K |
| R-744 | 39,7 bar | 38,7 bar | au-delà du critique | — | 0 K |

*Valeurs indicatives arrondies ; se référer aux tables constructeur et à l'étiquette de la machine. Le R-744 passe en transcritique dès que la condensation dépasse environ 31 °C.*

**Table de lecture rapide du R-410A au manifold (bar relatifs).**

| T_sat | 0 °C | 5 °C | 10 °C | 40 °C | 45 °C |
| --- | --- | --- | --- | --- | --- |
| P relative | 7,0 bar | 8,3 bar | 9,8 bar | 23,3 bar | 25,4 bar |

**Lire le manifold.** Côté BP (bleu) : aspiration, vanne de service ; côté HP (rouge) : refoulement, vanne de service. Les vannes du manifold permettent de mettre en relation l'installation, la pompe à vide, la bouteille de charge ou l'azote. Ne jamais laisser les deux vannes ouvertes sans nécessité. Les manomètres analogiques ont une précision de l'ordre de ±0,5 bar ; pour un diagnostic fin, préférer un manifold numérique à sonde de température intégrée, en sélectionnant le bon fluide.

**Diagnostic par les pressions et températures (à compléter avec le module 6).**

| Observation | Piste principale | Première vérification |
| --- | --- | --- |
| HP haute, SC élevé | Charge excessive, incondensables | Purger l'installation ? Non : récupérer, peser, contrôler la charge |
| HP haute, SC normal ou bas | Condenseur encrassé, ventilateur faible, air chaud | Nettoyer la batterie, contrôler le débit d'air |
| BP basse, SH élevée, SC bas | Manque de charge ou fuite | Rechercher la fuite, ne pas recharger à l'aveugle |
| BP basse, SH normale | Évaporateur froid, débit d'air faible, givre | Vérifier ventilateur, filtre, dégivrage |
| BP haute, SH basse | Charge excessive, détendeur trop ouvert | Contrôler la charge et le réglage du détendeur |
| BP haute, SH élevée | Surcharge thermique du local, porte ouverte, détendeur surdimensionné | Vérifier l'usage réel et le débit d'air |

## 3.4 TP 2 — Relever les températures et pressions d'un cycle en fonctionnement

**Objectif** : réaliser un relevé complet sur banc (BP, HP, quatre températures, ambiante), calculer les températures de saturation, la surchauffe et le sous-refroidissement, puis conclure sur l'état du cycle.

**Matériel** : banc frigorifique de formation (R-134a ou R-410A), manifold deux voies avec flexibles et joints neufs, thermomètre à pince avec deux sondes de contact, chiffon isolant, fiche de relevé, table de saturation et diagramme P-h du fluide. EPI : lunettes, gants adaptés, chaussures de sécurité.

**Sécurité** : manipulation uniquement sur banc de formation encadré par le formateur. Aucune ouverture du circuit, aucune récupération, aucun rejet à l'atmosphère. Ne pas laisser le manifold branché sans surveillance. Ne pas dépasser la pression maximale de service. Signaler toute fuite ou bruit anormal.

**Déroulé.**

1. Faire confirmer par le formateur que le banc est en régime stable ; noter la température ambiante et la consigne.
2. Identifier les ports : aspiration (BP, bleu), refoulement (HP, rouge). Vérifier l'état des joints et des flexibles.
3. Fermer les vannes du manifold, brancher les flexibles sur les ports de service, puis purger brièvement chaque flexible selon la procédure du formateur.
4. Ouvrir les vannes de service du banc et lire BP et HP relatives ; noter les valeurs à ±0,1 bar.
5. Relever successivement : température d'aspiration (tube nu, isolé), température de refoulement, température du liquide en sortie de condenseur, température de l'air à l'entrée et à la sortie de l'évaporateur.
6. Convertir BP et HP en bar absolus, lire les températures de saturation, calculer SH, SC, T_cond − T_air_extérieur et T_air_sortie − T_évap.
7. Reporter les valeurs dans le tableau, comparer aux plages usuelles (SH et SC 4 à 8 K, approche condenseur 10 à 15 K) et identifier au moins une anomalie éventuelle sans intervenir.
8. Fermer les vannes du manifold, dépressuriser les flexibles selon la procédure, les déconnecter, ranger le matériel et rédiger la conclusion.

**Résultat attendu** : fiche de relevé complète avec pressions relatives et absolues, températures de saturation, SH et SC en K, écarts d'approche des échangeurs, capture d'écran ou photo du manifold si disponible, et conclusion en cinq lignes. Critères de réussite : mesures prises au bon endroit et stabilisées, conversions exactes, valeurs de SH et SC cohérentes avec les plages usuelles, anomalie éventuelle argumentée par au moins deux mesures, aucune consigne de sécurité transgressée.

**Corrigé détaillé : annexe E.**

## 3.5 À retenir

- Cycle : compression (BP → HP), condensation (vapeur → liquide), détente (HP → BP à enthalpie constante), évaporation (liquide → vapeur à BP).
- La HP dépend du milieu de rejet, la BP de l'enceinte refroidie : on ne règle pas une pression, on agit sur un échangeur, un débit d'air ou une charge.
- Surchauffe SH = T_asp − T_sat(BP), usuellement 4 à 8 K ; sous-refroidissement SC = T_sat(HP) − T_liq, usuellement 4 à 8 K.
- Manifold : bars relatifs ; tables : bars absolus ; ajouter 1,013 bar avant toute lecture de saturation.
- Repères R-410A : 5 °C ≈ 8,3 bar relatifs, 40 °C ≈ 23,3 bar relatifs ; R-134a : 5 °C ≈ 2,5 bar, 40 °C ≈ 9,2 bar.
- Zéotropes (R-404A, R-407C, R-448A, R-449A) : glissement de quelques kelvins, distinguer point de bulle et point de rosée.
- Diagnostic : croiser toujours pressions, SH, SC et températures d'échangeurs ; une mesure isolée ne prouve rien.
- Aucune ouverture de circuit, aucun appoint de charge et aucun rejet à l'atmosphère hors cadre réglementaire et attestation d'aptitude.
