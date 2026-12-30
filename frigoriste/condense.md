# Version condensée — Froid & climatisation en pratique

Cette page est un **aide-mémoire de terrain** : pour chaque module, l'essentiel à retenir, les gestes, les valeurs repères, les pannes typiques et les bons réflexes. Comptez **2 à 4 heures** pour un parcours complet, ou quelques minutes pour réviser un point avant une intervention ou un examen. Elle ne remplace ni le cours complet, ni la notice du constructeur, ni la réglementation en vigueur.

**Mode d'emploi** : lire un module, puis vérifier les gestes sur banc de formation encadré. Les valeurs sont des ordres de grandeur pédagogiques. Aucune manipulation de fluide frigorigène sans attestation d'aptitude ; aucun rejet à l'atmosphère ; tous les TP se font sur bancs de formation encadrés.

## 1. Bases pratiques du froid : chaleur, pression et température

Le froid est une **extraction de chaleur** : le compresseur fournit le travail qui la déplace du froid vers le chaud. Le manifold lit des **bars relatifs** ; tables et diagrammes se lisent en **bars absolus**.

### Conversions et gestes de mesure

```text
T (K) = t (°C) + 273,15        1 °C d'écart = 1 K
P absolue = P relative + 1,013 bar
1 bar = 100 kPa = 0,1 MPa      1 MPa = 10 bar      1 000 microns ≈ 1,33 mbar
COP = Φ_f / P_élec             COP chaud = COP froid + 1        EER = COP × 3,412
```

- Sonde sur le **tube nu**, serrée, isolée, 1 à 2 min de stabilisation ; jamais dans l'air ni sur un tube givré.
- **Vide au vacuomètre** : objectif courant sous 500 microns, maintien 15 à 30 min, remontée faible après isolement.
- **SH** = T_asp − T_sat(BP) ; **SC** = T_sat(HP) − T_liq ; plage usuelle 4 à 8 K pour les deux.
- Bilan d'une enceinte : parois + produits + air neuf et portes + charges internes, puis marge de 10 à 20 %.
- Avant de suspecter un manque de charge : porte, joints, givre, ventilateurs, condenseur, dégivrage.

> **À retenir** : une pression ne veut rien dire sans sa température de saturation ; un COP se compare aux conditions réelles de mesure ; le vide se juge au vacuomètre.

[Approfondir : pression, vide et prises de mesure](cours-complet.html#11-temperature-pression-et-vide-les-bons-reflexes-de-mesure) · [Approfondir : puissances, COP et bilan](cours-complet.html#13-puissances-cop-et-bilan-simplifie-dune-enceinte) · [Approfondir : TP 1](cours-complet.html#14-tp-1-lire-un-diagramme-p-h-et-calculer-un-cop)

## 2. Fluides frigorigènes et réglementation

### Classes de sécurité et charge en tCO₂eq

| Classe | Signification | Fluides | Réflexe |
| --- | --- | --- | --- |
| A1 | Faible toxicité, incombustible | R-410A, R-134a, R-404A, R-744 | Ventilation, EPI, détecteur adapté |
| A2L | Légèrement inflammable | R-32, R-1234yf, R-454B | Pas de flamme ni d'étincelle, détecteur A2L |
| A3 | Très inflammable | R-290, R-600a | Zone ATEX, charge limitée, outils antistatiques |
| B2L | Toxique et légèrement inflammable | R-717 (ammoniac) | Spécialistes uniquement, ARI, détecteur NH₃ |

```text
tCO₂eq = charge (kg) × GWP / 1 000          3 kg de R-410A = 3 × 2 088 / 1 000 = 6,26 tCO₂eq
```

GWP indicatifs : R-410A 2 088 ; R-32 675 ; R-134a 1 430 ; R-404A 3 922 ; R-407C 1 774 ; R-1234yf 4 ; R-290 et R-600a 3 ; R-717 0 ; R-744 1. Contrôles d'étanchéité : ≥ 5 t → 12 mois, ≥ 50 t → 6 mois, ≥ 500 t → 3 mois ; intervalles doublés avec détection permanente. Seuils et exemptions évoluent avec le règlement F-Gas (UE 2024/573) : vérifier la version en vigueur.

### Récupération, catégories et examen

- **Récupération obligatoire** avant toute ouverture : bouteille agréée pesée, remplie à 80 % maximum, étiquetée, sans mélange ; fluide usagé remis en régénération avec BSD.
- Huiles : MO pour R-22, POE hygroscopique pour HFC/HFO, PAG en automobile, PVE pour CO₂ ; jamais de mélange, bidons refermés.
- **Arrêté du 21 novembre 2025** : catégories **A1** (toutes charges, fluorés et hydrocarbures), **A2** (charge < 3 kg, ou < 6 kg si hermétiquement scellé et étiqueté), **B** (CO₂), **C** (ammoniac), **D, E, V**, obligatoires au 1er janvier 2027 ; anciennes I à IV valables jusqu'au 12 mars 2029 avec remise à niveau.
- Examen : QCM + pratique sur équipement (ordre de grandeur A1/A2 : 1 h + 2 h 30), organisé par un organisme évaluateur certifié COFRAC, seul à délivrer l'attestation. Ce cours ne délivre pas l'attestation.

> **À retenir** : A2 suffit pour les petits équipements de moins de 3 kg, A1 pour toutes charges. On récupère tout, on ne rejette rien. Attestation d'aptitude personnelle et attestation de capacité de l'entreprise sont obligatoires.

[Approfondir : familles, classes et fluides du marché](cours-complet.html#21-familles-de-fluides-classes-de-securite-et-fluides-du-marche) · [Approfondir : F-Gas et contrôles d'étanchéité](cours-complet.html#22-reglementation-f-gas-etiquetage-et-controles-detancheite) · [Approfondir : récupération, huiles et bouteilles](cours-complet.html#23-recuperation-huiles-bouteilles-et-bonnes-pratiques)

## 3. Le cycle frigorifique

Compression (BP → HP) → condensation (vapeur → liquide, rejette la chaleur) → détente (HP → BP, enthalpie constante) → évaporation (liquide → vapeur, absorbe la chaleur). La HP dépend du milieu de rejet, la BP de l'enceinte refroidie.

### Surchauffe, sous-refroidissement et pressions repères

| Grandeur | Plage usuelle | Trop bas | Trop haut |
| --- | --- | --- | --- |
| Surchauffe SH | 4 à 8 K | Retour de liquide, excès de charge, détendeur trop ouvert | Manque de charge, fuite, filtre bouché, détendeur fermé |
| Sous-refroidissement SC | 4 à 8 K | Manque de charge, fuite, condenseur froid | Excès de charge, ligne liquide étranglée, incondensables |
| T_cond − T_air extérieur | 10 à 15 K | Condenseur très efficace | Condenseur sale, ventilateur faible, air chaud |
| T_air sortie évap − T_évap | 5 à 8 K | Échangeur noyé, débit d'air fort | Évaporateur encrassé, givré, débit faible |

Pressions relatives indicatives à 5 °C / 40 °C : R-410A 8,3 / 23,3 bar ; R-32 8,5 / 23,8 bar ; R-134a 2,5 / 9,2 bar ; R-404A 6,0 / 17,3 bar. R-744 : environ 39,7 bar absolus à 5 °C, point critique à 31 °C et 73,8 bar. Zéotropes (R-404A, R-407C, R-448A, R-449A) : glissement de quelques kelvins, distinguer point de bulle et point de rosée.

> **À retenir** : on ne règle pas une pression, on agit sur un échangeur, un débit d'air ou une charge. Toujours croiser pressions, SH, SC et températures des échangeurs.

[Approfondir : les quatre étapes et les deux pressions](cours-complet.html#31-les-quatre-etapes-et-les-deux-pressions) · [Approfondir : surchauffe et sous-refroidissement](cours-complet.html#32-surchauffe-et-sous-refroidissement-les-deux-reglages-cles) · [Approfondir : pressions saturantes et manifold](cours-complet.html#33-pressions-saturantes-manifold-et-diagnostic-par-les-temperatures)

## 4. Composants d'une installation frigorifique

### Organes et pannes typiques

| Organe | Panne fréquente | Signe observable | Action |
| --- | --- | --- | --- |
| Compresseur | Condensateur HS, rotor bloqué, clapets usés | Bourdonnement sans démarrage, intensité anormale | Mesurer, remplacer le condensateur ou expertiser |
| Condenseur | Encrassement, ventilateur faible | HP haute, T_cond − T_air > 15 K | Nettoyer, remplacer le ventilateur |
| Évaporateur | Givre, filtre colmaté, ventilateur HS | BP basse, débit d'air faible | Dégivrer, nettoyer, contrôler sonde et dégivrage |
| Détendeur thermostatique | Bulbe déchargé, soupape bloquée | SH très haute ou nulle, givre | Contrôler le bulbe, remplacer si nécessaire |
| Filtre déshydrateur | Colmatage, humidité | Givre en aval, BP basse, voyant jaune | Remplacer après récupération et tirage au vide |
| Pressostat HP | Déclenchements répétés | Coupure et réarmement manuel | Traiter la cause, jamais shunter |

- Compresseur : contrôler alimentation, protections, condensateur, enroulements et isolement avant de conclure au remplacement ; hermétique = non réparable.
- Détendeur thermostatique : ne régler qu'après contrôle de la charge, de la propreté et du débit d'air ; avancer par quart de tour, attendre 10 à 15 min.
- Voyant avec bulles + SC bas = sous-refroidissement insuffisant ; SH très haute = alimentation en défaut. Ne jamais neutraliser une sécurité.

> **À retenir** : la plupart des « pannes de compresseur » sont des défauts de condenseur, de charge ou de ventilation. Localiser, mesurer, puis remplacer.

[Approfondir : compresseurs](cours-complet.html#41-compresseurs-reconnaitre-controler-diagnostiquer) · [Approfondir : condenseurs et évaporateurs](cours-complet.html#42-condenseurs-et-evaporateurs-entretien-et-defauts) · [Approfondir : détendeurs et organes annexes](cours-complet.html#43-detendeurs-et-organes-annexes)

## 5. Tuyauterie, brasage et mise en service

### Préparer, braser, contrôler

- Coupe d'équerre au coupe-tube, ébavurage intérieur et extérieur, dégraissage ; rayon de cintrage d'au moins 3 à 5 fois le diamètre.
- Flare : collerette à 45° sans fissure, serrage au couple (6,35 mm ≈ 14–18 N·m ; 9,52 mm ≈ 30–35 N·m ; 12,7 mm ≈ 45–55 N·m).
- Brasage **capillaire** : cuivre-phosphore auto-fluxant sur cuivre, argent + flux sur laiton ou acier, jeu 0,05 à 0,15 mm, chauffer le manchon, baguette fondue par le métal.
- **Balayage à l'azote** obligatoire pendant le brasage : sans lui, dépôt noir interne qui bouche filtres et capillaire.

```text
Épreuve azote : P2_corrigée = P1 × (T2 / T1), T en kelvins
P1 = 30 bar, T1 = 293 K, T2 = 298 K → 30 × 298 / 293 = 30,5 bar
Charge totale = charge plaque + longueur ligne liquide × charge spécifique
Exemple d'école : 15 m × 20 g/m = 300 g (ligne 9,52 mm)
```

- Azote sec uniquement avec détendeur, pression ≤ PS ; jamais d'oxygène ni d'air comprimé.
- Vide : pompe deux étages, vacuomètre, **moins de 500 microns**, maintien 15 à 30 min, remontée faible après isolement.
- Charge à la **balance**, au gramme près, bouteille sur balance ; récupération préalable obligatoire vers bouteille agréée (80 % maximum).
- Mise en service : étanchéité, serrage électrique, ouverture des vannes, débit d'air, condensats, stabilisation 15 min, relevé de SH et SC.

> **À retenir** : un joint réussi est propre, régulier et sans dépôt noir à l'intérieur. Un circuit humide détruit le compresseur : le vide se mesure, il ne se devine pas.

[Approfondir : coupe, cintrage et flare](cours-complet.html#51-coupe-cintrage-et-raccords-flare) · [Approfondir : brasage sous azote](cours-complet.html#52-brasage-sous-balayage-dazote) · [Approfondir : vide, épreuve et charge](cours-complet.html#53-tirage-au-vide-epreuve-a-lazote-et-charge)

## 6. Diagnostic et dépannage

### Méthode et tableau express

Écouter → observer → sécuriser et mesurer à l'état stable → calculer (SH, SC, approches) → comparer et formuler une hypothèse → tester, réparer, vérifier, tracer. Toujours croiser **deux mesures** et ne changer qu'une chose à la fois.

| Symptôme | Cause probable | Vérification | Action |
| --- | --- | --- | --- |
| HP haute | Condenseur sale, ventilateur faible, charge excessive, incondensables | T_cond − T_air, SC, propreté | Nettoyer, vérifier le ventilateur, contrôler la charge par pesée |
| HP basse | Manque de charge, fuite, compresseur usé | BP, SC, recherche de fuite | Réparer la fuite, vide, recharge pesée |
| BP haute | Charge excessive, détendeur trop ouvert, porte ouverte | SH basse, SC élevé | Récupérer l'excédent, corriger le détendeur ou l'usage |
| BP basse | Manque de charge, fuite, filtre bouché, givre | SH haute, givre, ΔT avant/après filtre | Réparer, remplacer le filtre ou le détendeur |
| SH > 12 K et SC bas | Manque de charge, fuite, alimentation insuffisante | Détecteur de fuite, état du filtre | Localiser et réparer avant toute recharge |
| Givre sur l'aspiration | Retour de liquide, charge excessive | SH nulle, SC élevé | Arrêter, récupérer l'excédent, corriger le détendeur |

- Outils : manifold, thermomètre à pince, pince ampèremétrique, mégohmmètre, détecteur de fuite vérifié en air propre, vacuomètre, caméra thermique.
- Fuite : chercher du plus probable au moins probable (flares, vannes, brasures, collecteurs), balayage lent, sonde vers les points bas, confirmation au produit moussant.
- Jamais de recharge sans recherche de fuite, jamais de shunt d'une sécurité, récupération obligatoire avant ouverture.

> **À retenir** : un bon diagnostic commence par des mesures stables et se termine par un compte rendu chiffré. Remplacer une pièce sans mesure coûte cher et ne prouve rien.

[Approfondir : méthode et outillage](cours-complet.html#61-methode-de-diagnostic-et-outillage) · [Approfondir : tableau de diagnostic](cours-complet.html#62-tableau-de-diagnostic-pressions-surchauffe-et-sous-refroidissement) · [Approfondir : pannes électriques et contamination](cours-complet.html#63-pannes-electriques-mecaniques-bruit-et-contamination)

## 7. Climatisation, pompes à chaleur et réglages

### Systèmes, dégivrage et réglages

- Splits et multi-splits : filtres, batteries, condensats, SH/SC, charge globale. DRV/VRV : codes défaut, EEV, longueurs de ligne. Groupe d'eau glacée : températures d'eau (souvent 7/12 °C), débit, propreté.
- En chauffage, la **vanne 4 voies** inverse le cycle : l'échangeur extérieur devient évaporateur et givre, l'échangeur intérieur devient condenseur.
- **Dégivrage** automatique, bref et périodique ; trop fréquent ou glace persistante = sonde, charge, débit d'air ou paramètre à contrôler.
- Thermostat : hystérésis 1 à 2 K ; inverter : fréquence modulée ; EEV : pilotage automatique ; loi d'eau : température d'eau adaptée à l'extérieur (exemple −5 °C → 35 °C ; 10 °C → 28 °C).
- Dimensionnement indicatif chauffage : Φ = G × V × ΔT (G de 0,4 à 2,5 W/(m³·K) selon l'isolation) ; froid : ordre de 80 à 120 W/m² pour une pièce bien isolée.
- Implantation : dégagements d'air d'environ 10 à 30 cm à l'arrière, 30 cm sur les côtés, 50 cm devant ; supports stables, silentblocs, ni source de chaleur ni feuilles.
- Condensats : pente 1 à 2 %, siphon, évacuation libre ; l'unité extérieure d'une PAC produit aussi de l'eau de dégivrage.
- Mise en service : étanchéité, vide, ouverture des vannes, serrage électrique, stabilisation 15 à 30 min, écart d'air de 8 à 12 K, relevé des pressions et de SH/SC.

### Installer un split : l'ordre des gestes

1. Valider les emplacements (intérieur : hauteur, dégagement, accès filtres ; extérieur : supports, dégagements d'air, bruit, accès vannes) et le tracé de la liaison.
2. Poser la plaque intérieure de niveau et les supports extérieurs avec silentblocs ; percer, fourreau, pente vers l'extérieur.
3. Liaisons : coupe d'équerre, ébavurage, flare à 45° au couple (6,35 mm ≈ 14–18 N·m ; 9,52 mm ≈ 30–35 N·m ; 12,7 mm ≈ 45–55 N·m), isolation continue.
4. Condensats : pente 1 à 2 %, siphon selon notice, essai à l'eau avant fermeture.
5. Électricité : alimentation dédiée protégée, câblage selon le schéma constructeur, terre, serrage, repérage.
6. Épreuve azote sec (≤ PS, P2 = P1 × T2/T1) + détecteur + produit moussant ; puis vide < 500 microns, maintien 15–30 min, remontée faible.
7. Ouvrir les vannes en grand, remettre les chapeaux ; charge complémentaire pesée seulement si la liaison dépasse la longueur préchargée (ex. 20 g/m en 9,52 mm).
8. Mettre en service (froid puis chaud), stabiliser 15 min, relever écart d'air, BP/HP, SH/SC, intensité, condensats ; former le client aux filtres.

> **À retenir** : en climatisation comme en PAC, le même cycle fonctionne dans deux sens. La propreté des échangeurs, le débit d'air et la régulation expliquent la majorité des écarts de performance.

[Approfondir : splits, multi-splits et DRV](cours-complet.html#71-splits-multi-splits-drvvrv-et-groupes-deau-glacee) · [Approfondir : pompes à chaleur et dégivrage](cours-complet.html#72-pompes-a-chaleur-types-inversion-de-cycle-et-degivrage) · [Approfondir : régulation et mise en service](cours-complet.html#73-regulation-dimensionnement-indicatif-et-mise-en-service)

## 8. Sécurité, maintenance et obligations

### EPI, urgence et maintenance

- EPI : lunettes, gants cryogéniques ou anti-chaleur, chaussures de sécurité, vêtements couvrants ; protection auditive et harnais selon la tâche.
- Consignation avant tout travail électrique ; ventilation et détection en espace confiné ; suppression des sources d'ignition pour les A2L/A3.
- Urgence : évacuer, ventiler, alerter le 18 ou le 112 ; brûlure par le froid : rincer à l'eau tiède sans frotter ; projection oculaire : rincer 15 min et consulter.
- Maintenance : condenseur et ailettes 1 à 2 fois par an avant l'été (T_cond − T_air < 15 K) ; filtres à air tous les 1 à 3 mois ; essai des sécurités 1 fois par an ; condensats et ventilateurs à chaque visite.
- Contrôle d'étanchéité : selon la charge, 5 / 50 / 500 tCO₂eq → 12 / 6 / 3 mois, intervalles doublés avec détection permanente ; vérifier la version en vigueur du F-Gas.
- PAC : avant la saison froide, contrôler le dégivrage, le circuit hydraulique, la pression, l'antigel et les appoints.
- Registre : identification, fluide, charge en kg et tCO₂eq, contrôles, interventions, quantités ajoutées et récupérées, opérateur.
- Compte rendu : constats, mesures avec unités et conditions, actions, fluide récupéré et ajouté, BSD, anomalies restantes, recommandations datées, signatures.

> **À retenir** : sécurité, propreté et traçabilité ne sont pas des options. Un compte rendu précis protège le client, le technicien et l'environnement.

[Approfondir : risques, EPI et urgences](cours-complet.html#81-risques-epi-et-procedures-durgence) · [Approfondir : maintenance et périodicités](cours-complet.html#82-maintenance-preventive-et-periodicites) · [Approfondir : registre et compte rendu](cours-complet.html#83-registre-tracabilite-et-compte-rendu)
