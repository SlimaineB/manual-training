# Annexe D — Aide-mémoire

Synthèse de poche orientée **installation et dépannage de climatisation**. À réviser avant un TP, une intervention ou l'examen final. Les valeurs sont des ordres de grandeur pédagogiques : la plaque, la notice constructeur et la table du fluide font foi.

## D.1 Les réflexes sécurité et conformité

1. **Attestation d'aptitude** personnelle en cours de validité + **attestation de capacité** de l'entreprise ; sinon, pas de manipulation de fluide.
2. **Aucun rejet à l'atmosphère** : récupération obligatoire avant toute ouverture, bouteille agréée (80 % max, pesée, étiquetée, sans mélange), BSD.
3. **Jamais de flamme** sur un circuit chargé ; brasage uniquement après récupération et sur circuit ouvert à l'azote.
4. **Azote sec uniquement** pour l'épreuve et le balayage (jamais d'oxygène ni d'air comprimé), pression ≤ PS.
5. **Vide au vacuomètre** : < 500 microns, maintien 15 à 30 min, remontée faible après isolement.
6. **Charge à la balance** au gramme près ; **jamais de recharge sans recherche de fuite préalable**.
7. **Jamais de shunt** d'un pressostat, d'une protection ou d'une sécurité.
8. **A2L/A3** : supprimer toute source d'ignition, ventiler, détecteur adapté, respecter la charge maximale de la pièce.
9. **Électricité** : consignation avant démontage, vérifier l'absence de tension, terre et serrage, condensateurs déchargés.
10. **EPI** : lunettes, gants (anti-chaleur, cryogéniques), chaussures de sécurité, vêtements couvrants ; extincteur à portée si brasage.

## D.2 Formulaire

```text
P absolue = P relative + 1,013 bar          1 bar = 100 kPa = 0,1 MPa
1 000 microns ≈ 1,33 mbar                    1 MPa = 10 bar
T (K) = t (°C) + 273,15
COP froid = Φ_f / P_élec                     COP chaud = COP froid + 1
EER = COP × 3,412
Φ_condenseur = Φ_f + P_élec
tCO₂eq = charge (kg) × GWP / 1 000
SH = T_aspiration − T_sat(BP)                SC = T_sat(HP) − T_liquide
Épreuve azote : P2_corrigée = P1 × (T2 / T1)  (T en kelvins)
Charge totale = charge plaque + longueur ligne liquide × charge spécifique
Q = m × c × ΔT (sensible)                     Q = m × L (latente)
Écart d'air = T_air entrée − T_air soufflé (froid)
Approche condenseur = T_cond − T_air extérieur
```

## D.3 Repères par fluide

| Fluide | GWP | Classe | P relative à 5 °C | P relative à 40 °C | Remarques |
| --- | --- | --- | --- | --- | --- |
| R-410A | 2 088 | A1 | ≈ 8,3 bar | ≈ 23,3 bar | Mélange quasi azéotrope ; pression élevée |
| R-32 | 675 | A2L | ≈ 8,5 bar | ≈ 23,8 bar | Légèrement inflammable |
| R-134a | 1 430 | A1 | ≈ 2,5 bar | ≈ 9,2 bar | Pression modérée |
| R-404A | 3 922 | A1 | ≈ 6,0 bar | ≈ 17,3 bar | Zéotrope, glissement |
| R-407C | 1 774 | A1 | Selon table | Selon table | Zéotrope, glissement |
| R-290 (propane) | 3 | A3 | ≈ 4,5 bar | ≈ 12,7 bar | Très inflammable, charge limitée |
| R-744 (CO₂) | 1 | A1 | ≈ 39,7 bar absolus (≈ 38,7 bar relatifs) | Point critique 31 °C / 73,8 bar absolus | Très haute pression |
| R-717 (ammoniac) | 0 | B2L | ≈ 4,1 bar | ≈ 14,5 bar | Toxique, spécialistes |

> Les pressions de R-410A, R-32, R-134a et R-404A sont celles rappelées dans le cours (températures de saturation 5 °C et 40 °C). Les autres valeurs sont des ordres de grandeur : pour tout calcul, utiliser la table de saturation du fabricant.

## D.4 Plages de fonctionnement et diagnostic express

| Grandeur | Plage usuelle | Trop bas | Trop haut |
| --- | --- | --- | --- |
| Surchauffe SH | 4 à 8 K | Retour de liquide, excès de charge, détendeur trop ouvert | Manque de charge, fuite, filtre bouché, détendeur fermé |
| Sous-refroidissement SC | 4 à 8 K | Manque de charge, fuite, condenseur froid | Excès de charge, ligne liquide étranglée, incondensables |
| T_cond − T_air extérieur | 10 à 15 K | Condenseur très efficace | Condenseur sale, ventilateur faible, air chaud |
| T_air soufflé − T_évap | 5 à 8 K | Échangeur noyé, débit d'air fort | Évaporateur encrassé, givré, débit faible |
| Écart d'air intérieur (froid) | 8 à 12 K | Débit trop fort, charge faible | Filtre/batterie sale, débit faible, charge anormale |
| Intensité compresseur | Plaque ± 10 % | Alimentation, condensateur | Surcharge, tension basse, mécanique |

### Tableau express « la clim ne refroidit pas »

| Observation | Hypothèse principale | Test / action |
| --- | --- | --- |
| BP basse, HP basse, SH > 12 K, SC bas | Manque de charge / fuite | Recherche de fuite, réparation, épreuve, vide, recharge pesée |
| BP haute, HP haute, SH basse, SC élevé | Excès de charge ou détendeur trop ouvert | Récupérer l'excédent, vérifier le détendeur |
| HP haute, T_cond − T_air > 15 K | Condenseur sale, ventilateur faible, air chaud | Nettoyer, vérifier le ventilateur, l'implantation |
| BP basse, givre en aval du filtre ou du détendeur | Restriction | Remplacer le filtre déshydrateur ou le détendeur |
| Givre sur l'évaporateur intérieur | Filtre colmaté, débit d'air faible | Nettoyer ou remplacer le filtre, vérifier le ventilateur |
| Tout va bien côté pressions mais souffle tiède | Filtre, débit d'air, sonde, réglage | Nettoyer, vérifier la consigne, le mode, les sondes |
| Eau à l'unité intérieure | Condensats | Nettoyer le bac, rétablir la pente, vérifier le siphon |
| Compresseur qui bourdonne sans démarrer | Condensateur, rotor bloqué, alimentation | Mesurer la capacité, la tension, les enroulements |

## D.5 Installation d'un split : l'ordre qui fait gagner du temps

```text
1. Repérer et faire valider les emplacements (intérieur, extérieur, liaison, condensats, électricité)
2. Poser la plaque intérieure (niveau) et les supports extérieurs (silentblocs, dégagements)
3. Percer, passer la gaine avec pente extérieure, poser les liaisons et les condensats
4. Couper, ébavurer, flareter au couple, isoler les liaisons
5. Câbler l'alimentation (protection dédiée, DDR, terre) — consigné
6. Épreuve à l'azote (≤ PS, correction thermique) + détecteur + produit moussant
7. Tirage au vide (< 500 microns, maintien 15–30 min, remontée faible)
8. Ouvrir les vannes en grand, remettre les chapeaux
9. Charge complémentaire pesée si la liaison dépasse la longueur préchargée
10. Mise en service (froid puis chaud), stabilisation 15 min, relevés SH/SC, écart d'air, intensité
11. Remise au client : filtres, télécommande, fiche de mise en service, notices
```

## D.6 Valeurs de serrage et de vide

| Grandeur | Valeur repère |
| --- | --- |
| Couple flare 6,35 mm | ≈ 14–18 N·m |
| Couple flare 9,52 mm | ≈ 30–35 N·m |
| Couple flare 12,7 mm | ≈ 45–55 N·m |
| Vide objectif | < 500 microns |
| Maintien du vide | 15 à 30 min |
| Bouteille de récupération | 80 % maximum, pesée, étiquetée |
| Charge complémentaire | Selon constructeur (ex. 20 g/m en ligne liquide 9,52 mm) |
| Épreuve azote | Pression ≤ PS, azote sec, P2 = P1 × T2 / T1 |

## D.7 Périodicités et obligations

| Charge en tCO₂eq | Contrôle d'étanchéité | Avec détection permanente |
| --- | --- | --- |
| < 5 tCO₂eq | Pas de contrôle périodique réglementaire (contrôle volontaire recommandé) | — |
| ≥ 5 t | 12 mois | 24 mois |
| ≥ 50 t | 6 mois | 12 mois |
| ≥ 500 t | 3 mois | 6 mois |

- **Catégories d'attestation** : A1 (toutes charges, fluorés et hydrocarbures) ; A2 (< 3 kg, ou < 6 kg si hermétiquement scellé et étiqueté) ; B (CO₂) ; C (ammoniac) ; D, E, V. Anciennes catégories I à IV valables jusqu'au 12 mars 2029.
- **Registre** : identifier l'équipement, le fluide, la charge, les contrôles, les interventions, les quantités récupérées et ajoutées, le BSD.
- **Maintenance** : filtres tous les 1 à 3 mois ; condenseur et ailettes 1 à 2 fois par an avant l'été ; sécurités et étanchéité au moins annuellement ou selon la réglementation.
- **PAC** : avant l'hiver, vérifier le dégivrage, le circuit hydraulique, la pression, l'antigel et les appoints.
