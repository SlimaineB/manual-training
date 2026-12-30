# Annexe B — Checklists, formulaires et abaques

Cette annexe regroupe les outils à imprimer ou à recopier dans un carnet de terrain : checklists de sécurité, formulaires de mesure et de calcul, abaques de choix et modèle de rapport. Les valeurs sont des repères pédagogiques à confronter à la NF C 15-100 en vigueur et aux notices des matériels.

## B.1 Checklist « avant toute intervention »

- [ ] Habilitation ou autorisation vérifiée (symbole adapté à l'opération : BS, BR, B1V, BE…).
- [ ] Périmètre balisé, zone signalée, tiers écartés ; EPI portés (gants isolants, lunettes, chaussures, vêtements).
- [ ] Outillage isolé et conforme, multimètre **CAT III 600 V minimum**, cordons en bon état, VAT testé sur source connue.
- [ ] Circuit ou appareil identifié (repère du tableau, plan, étiquettes).
- [ ] Coupure effectuée au bon appareil, **condamnation** posée, cadenas et étiquette « ne pas manœuvrer ».
- [ ] **VAT** réalisé sur tous les conducteurs actifs ; absence de tension confirmée.
- [ ] Présence éventuelle de sources d'énergie résiduelles : condensateurs (variateur, ballast), générateur, onduleur, alimentation photovoltaïque, secours.
- [ ] Zone de travail éclairée, sèche, dégagée ; sol non glissant.
- [ ] Consignes de remise en service et personne prévenue ; numéro d'urgence connu (18 / 112).

## B.2 Checklist « consignation en 5 étapes »

| Étape | Action | Point de contrôle |
| --- | --- | --- |
| 1. Séparer | Ouvrir tous les appareils de coupure en amont. | Toutes les sources d'alimentation sont identifiées et coupées. |
| 2. Condamner | Verrouiller en position ouverte (cadenas, condamnation). | Personne ne peut refermer ; étiquette manuscrite posée. |
| 3. Identifier | Vérifier que l'on est bien sur le bon circuit / la bonne installation. | Étiquettes, repères et plan concordent. |
| 4. VAT | Vérifier l'absence de tension sur tous les conducteurs actifs. | VAT testé avant et après sur une source connue. |
| 5. Terre et court-circuit (ou ruban) | Mettre à la terre et en court-circuit, ou poser un ruban de signalisation si impossible. | Mise à la terre adaptée au niveau de tension ; jamais sur un organe non prévu. |

> **Rappel** : ces cinq étapes concernent les opérations sur installation fixe. Pour le remplacement d'un appareil à l'identique par un personnel BS, on suit la procédure simplifiée prévue pour son champ d'habilitation (coupure, condamnation, VAT, remise en état).

## B.3 Checklist « remplacer une prise ou un interrupteur »

- [ ] Disjoncteur du circuit coupé et condamné ; absence de tension au VAT.
- [ ] Photo de l'ancien câblage prise avant démontage.
- [ ] Conducteurs identifiés : phase, neutre, terre (ou navettes et commun pour un va-et-vient).
- [ ] Fils dénudés sur la longueur exacte de la borne, sans cuivre apparent ni blessure.
- [ ] Bornes serrées ; léger test de traction sur chaque fil.
- [ ] Appareil neuf de même calibre (16 A, 20 A…) et adapté à l'usage.
- [ ] Boîte ouverte refermée proprement, appareil d'aplomb, aucun fil pincé.
- [ ] Sous tension : essai de fonctionnement, contrôle de la phase coupée quand l'éclairage est éteint, absence d'échauffement après quelques minutes.
- [ ] Repérage et plan du tableau à jour.

## B.4 Checklist « tableau et mise en service »

- [ ] Conformité au schéma unifilaire : AGCP, DDR 30 mA, disjoncteurs de départ, repérage.
- [ ] Sections et calibres cohérents (voir abaque B.8) ; chute de tension vérifiée.
- [ ] Dénudage correct, bornes serrées, aucun cuivre nu en dehors des bornes.
- [ ] Conducteurs rangés dans les peignes, passage des câbles propre, réserve de longueur suffisante.
- [ ] Barrette de terre raccordée et **rebranchée** ; continuité PE vérifiée sur chaque départ.
- [ ] Aucun court-circuit : contrôle de continuité phase-neutre, phase-terre, neutre-terre **hors tension**.
- [ ] Isolement ≥ 0,5 MΩ (viser ≥ 1 MΩ) par circuit, récepteurs sensibles déconnectés.
- [ ] Test du DDR au bouton (et au contrôleur de DDR si disponible).
- [ ] Mise sous tension : essais fonctionnels de chaque circuit, absence d'échauffement, absence de bourdonnement anormal.
- [ ] Plan de tableau à jour, étiquettes lisibles, réserve d'emplacements libres, compte rendu signé.

## B.5 Fiche de mesure — tensions, courant, continuité

| Mesure | Appareil / fonction | Calibre | Point de mesure | Valeur mesurée | Valeur attendue | Écart / observation |
| --- | --- | --- | --- | --- | --- | --- |
| Tension phase-neutre | Multimètre V~ | 600 V~ | Prise de banc | | 230 V ± 10 % (207–253 V) | |
| Tension phase-terre | Multimètre V~ | 600 V~ | Prise de banc | | ≈ 230 V | 0 V = terre absente ou défaut |
| Tension neutre-terre | Multimètre V~ | 600 V~ | Prise de banc | | < quelques volts | |
| Résistance radiateur 2 000 W | Ohmmètre | 200 Ω | Bornes du radiateur, hors tension | | ≈ 26 Ω à chaud | À froid ≈ 23–24 Ω |
| Continuité câble 2,5 mm² | Ohmmètre / continuité | 200 Ω | Extrémités du câble | | < 1 Ω | |
| Courant radiateur | Pince A~ | 20 A~ | Un seul conducteur | | ≈ 8,7 A | ± 5 à 10 % |
| Continuité PE tableau → prise | Ohmmètre | 200 Ω | Barrette terre → broche PE | | < 1 Ω | |
| Isolement circuit | Mégohmmètre 500 V | 500 V | L-PE, N-PE, L-N, hors tension | | ≥ 0,5 MΩ (viser ≥ 1 MΩ) | Récepteurs sensibles débranchés |
| Terre Ra | Testeur de terre | selon appareil | Barrette ouverte, piquets | | ≤ 50 / IΔn ; viser < 100 Ω | Rebrancher la barrette ensuite |
| Déclenchement DDR 30 mA | Contrôleur de DDR | 30 mA | Circuit | | < 300 ms | Bouton test : mécanisme seul |

## B.6 Formulaire de calcul électricité

| Grandeur | Formule | Unités | Exemple |
| --- | --- | --- | --- |
| Loi d'Ohm | U = R × I | V, Ω, A | 230 V = 26,5 Ω × 8,7 A |
| Puissance monophasée | P = U × I × cos φ | W | 2 000 W = 230 × 8,7 × 1 |
| Puissance triphasée | P = √3 × U × I × cos φ | W | U entre phases |
| Courant monophasé | I = P / (U × cos φ) | A | 2 000 / 230 = 8,7 A |
| Courant triphasé | I = P / (√3 × U × cos φ × η) | A | 3 000 / (1,732 × 400 × 0,8 × 0,85) = 6,4 A |
| Résistance d'un élément chauffant | R = U² / P | Ω | 230² / 2 000 = 26,5 Ω |
| Énergie | E = P × t | Wh ou kWh | 2 kW × 5 h = 10 kWh |
| Chute de tension monophasée | ΔU = 2 × ρ × L × I × cos φ / S | V | ρ cuivre ≈ 0,023 Ω·mm²/m |
| Chute de tension triphasée | ΔU = √3 × ρ × L × I × cos φ / S | V | L = longueur aller simple (m) |
| Chute de tension en % | ΔU% = 100 × ΔU / U | % | U = 230 V ou 400 V |
| Courant admissible corrigé | Iz' = Iz × k_température × k_groupement | A | 24 × 0,87 × 0,70 = 14,6 A |
| Règle du disjoncteur | Ib ≤ In ≤ Iz' | A | In = calibre du disjoncteur |
| Vitesse de synchronisme | ns = 60 × f / p | tr/min | 50 Hz, 4 pôles (2 paires) = 1 500 tr/min |
| Courant de défaut (schéma TT) | I_f = U / (Ra + Rb) | A | 230 / (80 + 10) = 2,56 A |
| Condition de protection (TT) | Ra ≤ 50 / IΔn | Ω | 50 / 0,030 = 1 667 Ω (viser < 100 Ω) |

## B.7 Abaques de choix rapide

### Sections, calibres et usages (logement, repères indicatifs)

| Usage | Section cuivre | Calibre indicatif | Remarque |
| --- | --- | --- | --- |
| Éclairage | 1,5 mm² | 10 A (16 A possible selon circuit) | 8 points lumineux max (repère usuel) |
| Prises | 1,5 mm² / 16 A ou 2,5 mm² / 16–20 A | 16 A ou 20 A | Nombre de socles limité par la norme (8 ou 12 selon version) |
| Circuit spécialisé (lave-linge, chauffe-eau, four…) | 2,5 mm² | 20 A | Un seul appareil par départ |
| Cuisson monophasée | 6 mm² | 32 A | Circuit spécialisé dédié |
| IRVE (borne de recharge) | 10 mm² (repère) | 40 A | Étude spécifique ; protection différentielle adaptée |
| Raccordement d'abonné | 10 à 16 mm² et plus | selon abonnement | Réservé au distributeur / électricien habilité |

### Longueurs maximales indicatives (cos φ = 1, ρ = 0,023)

| Section / calibre | Chute 3 % (éclairage) | Chute 5 % (autres usages) |
| --- | --- | --- |
| 1,5 mm² / 10 A | ≈ 22 m | ≈ 37 m |
| 2,5 mm² / 16 A | ≈ 23 m | ≈ 39 m |
| 2,5 mm² / 20 A | ≈ 19 m | ≈ 31 m |
| 6 mm² / 32 A | ≈ 27 m | ≈ 46 m |
| 10 mm² / 40 A | ≈ 28 m | ≈ 47 m |

> Ces longueurs se calculent avec L = ΔU × S / (2 × ρ × I). Elles ne remplacent pas la vérification du courant admissible corrigé.

### Coefficients de correction (ordres de grandeur)

| Température ambiante (PVC) | k | Nombre de circuits groupés | k |
| --- | --- | --- | --- |
| 30 °C | 1,00 | 1 | 1,00 |
| 35 °C | 0,94 | 2 | 0,80 |
| 40 °C | 0,87 | 3 | 0,70 |
| 45 °C | 0,79 | 4 | 0,65 |

### Courbes de disjoncteur

| Courbe | Déclenchement magnétique | Usage typique |
| --- | --- | --- |
| B | 3 à 5 In | Circuits résistifs, prises, éclairage |
| C | 5 à 10 In | Usage général, petits moteurs, transformateurs |
| D | 10 à 20 In | Moteurs à fort courant d'appel, primaires de transformateurs |

### Seuils et valeurs de contrôle

| Contrôle | Valeur repère |
| --- | --- |
| Réseau monophasé | 230 V ± 10 % (207–253 V) |
| Continuité PE | < 1 Ω |
| Isolement (500 V) | ≥ 0,5 MΩ (viser ≥ 1 MΩ) |
| Terre (schéma TT) | Ra ≤ 50 / IΔn ; viser < 100 Ω |
| DDR 30 mA | Déclenchement < 300 ms |
| Relais thermique | Réglé au courant nominal plaque (± 5 %) |
| Déséquilibre de courant triphasé | Quelques % ; au-delà, vérifier l'alimentation et le moteur |

### Symboles d'habilitation (NF C 18-510) — repères

| Symbole | Champ typique |
| --- | --- |
| B0 | Opérations d'ordre non électrique à proximité d'installations ; aucune opération électrique |
| BS | Remplacements à l'identique (fusibles, lampes, socles, interrupteurs), raccordement sur circuit en attente, réarmement ; circuits terminaux ≤ 400 V et ≤ 32 A |
| BE + attribut | Opérations spécifiques : Essai, Vérification, Mesurage, Manœuvre |
| BR | Intervention BT générale : dépannage, mesures, remplacement, raccordement ; consignation pour son propre compte |
| B1V | Exécutant de travaux BT au voisinage renforcé, sous la direction d'un chargé de travaux |
| B2V | Chargé de travaux BT au voisinage renforcé ; dirige les travaux et reçoit l'attestation de consignation |
| BC | Chargé de consignation BT : consigne et déconsigne pour des tiers |

> L'habilitation est délivrée par l'employeur après formation théorique et pratique, avis du formateur et aptitude médicale. Un cours ou un examen blanc ne donne pas l'habilitation.

## B.8 Modèle de rapport d'intervention

```text
RAPPORT D'INTERVENTION — ÉLECTRICITÉ
Date / heure : ...............   Intervenant (nom, habilitation) : ...............
Client / site : ...............   Adresse : ...............
Nature de la demande : ...............
Q1. Constat (faits observés, sans interprétation) :
    - ...............
    - ...............
Q2. Sécurisation réalisée : coupure ...............  condamnation ...............  VAT ...............
Q3. Mesures (valeurs, unités, conditions) :
    - ...............
Q4. Hypothèses testées / écartées :
    - ...............
Q5. Cause retenue :
Q6. Intervention réalisée (pièces, références) :
Q7. Essais de remise en service (continuité, isolement, DDR, fonctionnel) :
Q8. Anomalies restantes et réserves :
Q9. Recommandations et prochaine échéance :
Signature intervenant : ...............   Signature client : ...............
```
