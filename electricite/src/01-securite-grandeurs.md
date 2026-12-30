# Module 1 — Sécurité électrique et grandeurs de base

**Durée** : 4 h · **Objectif** : identifier les risques électriques, se protéger, consigner, mesurer et calculer tension, courant, résistance, puissance et énergie.
**Prérequis** : aucun. Savoir lire un tableau et manipuler les unités (V, A, Ω, W, kWh).

## 1.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Électrisation | Passage du courant dans le corps sans entraîner la mort | On la croit bénigne : les lésions internes et les séquelles sont souvent invisibles |
| Électrocution | Électrisation mortelle | Ce n'est pas un synonyme d'électrisation |
| Tension (U) | Différence de potentiel entre deux points, en volts (V) | Une tension ne circule pas : c'est le courant qui circule |
| Intensité (I) | Débit de charges dans un conducteur, en ampères (A) | Le corps humain réagit au courant (mA), pas à la tension seule |
| Résistance (R) | Obstacle au passage du courant, en ohms (Ω) | Le corps n'a pas une résistance fixe : peau humide = résistance effondrée |
| Puissance (P) | Énergie consommée par seconde, en watts (W) | Confondre watts et voltampères : en alternatif, P = U × I × cos φ |
| Énergie (E) | Puissance pendant une durée, en kilowattheures (kWh) | 1 kWh = 1000 W pendant 1 h, pas 1000 W par heure |
| Alternatif (AC) | Tension/courant qui change de sens (50 Hz en France) | Un multimètre en position DC lira 0 ou une valeur fausse sur le 230 V |
| Continu (DC) | Tension/courant à sens constant (piles, batteries, sorties alim) | Certains appareils sont sensibles au sens : respecter + et − |
| Domaine de tension | Classification des tensions (TBT, BT, HTA, HT) | La TBT peut tuer en milieu humide ou en cas de forte intensité |
| Consignation | Procédure en 5 étapes pour travailler hors tension en sécurité | Couper au disjoncteur ne suffit pas : il faut condamner et vérifier |
| DDR | Dispositif différentiel résiduel qui coupe en cas de fuite à la terre | Un DDR ne protège ni des surcharges ni des courts-circuits phase/neutre |

Le courant électrique n'est dangereux que lorsqu'il circule dans le corps ou qu'il provoque un arc. La tension du réseau domestique (230 V) est largement suffisante pour tuer en quelques fractions de seconde : on ne travaille donc jamais sous tension, et chaque geste est précédé d'une coupure, d'une condamnation et d'une vérification d'absence de tension.

> **Sécurité** : une installation « qui marche » n'est pas forcément sûre. Un fil dénudé, une terre absente, un différentiel ponté ou un disjoncteur surdimensionné peuvent rester invisibles pendant des années. En cas de doute : on coupe, on consigne et on fait contrôler par un professionnel habilité.

## 1.1 Dangers du courant : seuils et gestes qui sauvent

| Courant (50 Hz, ordre de grandeur) | Effet sur l'organisme |
| --- | --- |
| 0,5 à 1 mA | Perception : picotement |
| 8 à 10 mA | Tétanisation : impossible de lâcher le conducteur |
| 20 à 30 mA | Paralysie respiratoire, fibrillation possible |
| 75 mA | Fibrillation cardiaque très probable |
| 1 A et plus | Arrêt cardiaque, brûlures internes graves |

Le seuil de déclenchement des DDR domestiques (30 mA) est choisi juste sous le seuil de fibrillation. La durée du contact compte autant que l'intensité : plus le contact dure, plus les lésions sont graves. La peau mouillée divise la résistance du corps par un facteur considérable : une salle de bain ou un chantier humide sont des zones à risque majeur.

Autres dangers : **brûlures** par contact avec un conducteur chaud ou par effet Joule ; **arc électrique** lors d'un court-circuit (température de plusieurs milliers de degrés, projection de métal fondu, brûlures du visage et des mains, flash) ; **chute** consécutive à une réaction de recul ; **incendie** sur un contact mal serré ou un câble surchargé.

Conduite à tenir si une personne est électrisée :

1. **Ne pas la toucher** tant qu'elle est en contact avec un conducteur sous tension.
2. **Couper l'alimentation** au disjoncteur ou au sectionneur le plus proche ; si c'est impossible, dégager la victime avec un objet isolant sec (manche en bois, planche) sans jamais toucher le métal.
3. **Alerter** : 15 (SAMU), 18 (pompiers) ou 112 ; décrire l'état, l'âge, le lieu.
4. **Secourir** : si la victime ne respire pas, débuter la réanimation cardio-pulmonaire si l'on est formé et installer un défibrillateur (DSA) dès que possible.
5. **Rester** auprès de la victime jusqu'à l'arrivée des secours ; ne pas lui donner à boire ni la déplacer sans nécessité.

## 1.2 Domaines de tension, EPI et catégories d'appareils

| Domaine | Tension alternative | Tension continue | Exemple courant |
| --- | --- | --- | --- |
| TBT | ≤ 50 V | ≤ 120 V | Sonnette, éclairage 12 V, batterie |
| BT | 50 à 1000 V | 120 à 1500 V | Réseau domestique 230/400 V |
| HTA | 1000 à 50 000 V | 1500 à 75 000 V | Réseau de distribution, poste |
| HT | > 50 000 V | > 75 000 V | Transport très haute tension |

*Ordres de grandeur usuels (NF C 18-510) : se référer à la version en vigueur.*

| EPI ou matériel | Usage | Point de contrôle |
| --- | --- | --- |
| Gants isolants (classe 0 : 1000 V AC max) | Travaux BT, remplacement d'appareillage | Vérifier la date, l'étanchéité (test de gonflage), l'absence de coupure ; gants en cuir par-dessus |
| Chaussures isolantes, tapis isolant | Protection des pieds, du sol | Secs, propres, non percés |
| Écran facial, vêtements anti-arc | Risque d'arc (tableaux, jeux de barres) | Adapter à l'analyse de risques ; pas de vêtement synthétique |
| Outils isolés 1000 V | Outillage manuel | Contrôle visuel de l'isolant avant chaque usage |
| VAT (vérificateur d'absence de tension) | Preuve d'absence de tension | Tester sur une source connue avant et après la mesure |
| Cadenas, pince de consignation, pancarte | Empêcher tout réarmement | Un cadenas par intervenant, clé conservée sur soi |
| Casque, lunettes | Chute d'objets, projections | Port systématique en chantier |

| Catégorie | Environnement d'emploi | Exemple de multimètre |
| --- | --- | --- |
| CAT II | Appareils brancés sur une prise, circuits terminaux | Usage domestique occasionnel |
| CAT III | Tableau de distribution, circuits fixes | Multimètre CAT III 600 V : minimum pour l'électricien |
| CAT IV | Arrivée de branchement, compteur, extérieur | CAT IV 300 V ou plus, pour intervenir à l'origine |

Un multimètre CAT II utilisé dans un tableau n'est pas conforme : la catégorie garantit la tenue aux surtensions transitoires. Vérifier aussi la tension assignée (600 V minimum pour du 230/400 V) et l'état des cordons.

## 1.3 Consignation en 5 étapes et vérification d'absence de tension

| Étape | Geste concret | Erreur à éviter |
| --- | --- | --- |
| 1. Séparer | Couper tous les conducteurs actifs : disjoncteur, sectionneur, fusibles retirés | Couper le neutre seul ou compter sur un interrupteur |
| 2. Condamner | Bloquer la commande par cadenas, pince ou boîtier verrouillé ; poser la pancarte « Ne pas manœuvrer » | Laisser le tableau accessible à un tiers |
| 3. Identifier | Vérifier le circuit, l'ouvrage et le repérage sur le plan ou l'étiquette | Se fier à une étiquette douteuse |
| 4. Vérifier l'absence de tension | VAT aux bornes de chaque conducteur actif, entre phase/neutre, phase/PE et neutre/PE | Tester avec un simple tournevis néon ou un multimètre en position Ω |
| 5. Mettre à la terre et en court-circuit | Obligatoire en HT ; en BT, selon le risque et la section (ou ruban signalétique) | Oublier de retirer terre et court-circuit avant remise sous tension |

**Méthode VAT** : tester l'appareil sur une source connue sous tension (prise de contrôle ou borne repérée), vérifier chaque conducteur du circuit à consigner, puis retester l'appareil sur la source connue pour s'assurer qu'il fonctionne toujours. Pour un circuit monophasé : phase/neutre, phase/terre, neutre/terre. En triphasé : toutes les combinaisons entre phases, neutre et terre.

**Le réflexe** : après toute coupure, avant de poser la main sur un conducteur, **on revérifie l'absence de tension**. Un voisin, un automatisme ou un réarmement imprévu peut remettre le circuit sous tension.

## 1.4 Grandeurs, loi d'Ohm, puissance, énergie et mesure

**Loi d'Ohm** : U = R × I (U en V, R en Ω, I en A), d'où I = U / R et R = U / I.

Exemple : un conducteur de 23 Ω est soumis à 230 V → I = 230 / 23 = **10 A**.
Radiateur de 2000 W en 230 V : R = U² / P = 230² / 2000 = 52 900 / 2000 = **26,5 Ω** ; I = P / U = 2000 / 230 = **8,7 A**.

**Puissances** :

| Formule | Régime | Exemple chiffré |
| --- | --- | --- |
| P = U × I | Continu ou alternatif résistif (cos φ = 1) | 230 V × 16 A = 3 680 W |
| P = U × I × cos φ | Monophasé alternatif | 230 × 16 × 0,8 = 2 944 W |
| P = √3 × U × I × cos φ | Triphasé équilibré (U entre phases) | 1,732 × 400 × 16 × 0,8 = 8 868 W ≈ 8,9 kW |
| P = U × I | Triphasé, par phase (U phase = 230 V) | 230 × 16 × 0,8 = 2 944 W par phase |

Le réseau 230/400 V : la tension entre phase et neutre vaut 230 V, entre deux phases √3 × 230 ≈ **400 V**. Un appareil monophasé se branche entre phase et neutre ; un appareil triphasé sur les trois phases.

**Énergie** : E = P × t (P en kW, t en h, E en kWh). Un radiateur de 2 kW fonctionnant 3 h consomme 2 × 3 = **6 kWh**. À 0,25 €/kWh (prix indicatif), cela coûte 6 × 0,25 = **1,50 €**. Le cos φ ne s'applique pas à l'énergie facturée au compteur domestique, qui mesure des kWh (pour les gros consommateurs professionnels, une partie de la facture dépend de la puissance réactive).

| Mesure | Position multimètre | Branchement | Précaution |
| --- | --- | --- | --- |
| Tension AC | V~ (AC), calibre 600 V | En parallèle sur les deux points | Calibre supérieur à la valeur présumée ; mains sur les poignées, pas sur les pointes |
| Tension DC | V⎓ (DC) | En parallèle, respecter + et − | Position AC sur du continu donne 0 |
| Courant | A~ ou A⎓, borne 10 A | En série dans le circuit, ou pince ampèremétrique | Jamais en parallèle sur une source : court-circuit et arc |
| Résistance / continuité | Ω ou symbole sonore | Sur le composant isolé | Uniquement hors tension et circuit déchargé |
| Absence de tension | VAT dédié | Aux bornes actives | Ne pas confondre avec le multimètre en position V |

> **À retenir** : le multimètre en position ampèremètre branché en parallèle sur une prise déclenche un court-circuit violent. Pour mesurer un courant, on utilise une pince ou on ouvre le circuit pour insérer l'appareil en série. L'ohmmètre ne se branche que sur un circuit **hors tension**.

## 1.5 TP 1 — Mesurer en sécurité : tension, courant et résistance

**Objectif** : réaliser trois mesures de base sur un banc didactique, avec le bon calibre, la bonne position et les bonnes précautions, puis consigner les résultats.

**Matériel** : multimètre CAT III 600 V avec cordons conformes, pince ampèremétrique, VAT, radiateur ou résistance chauffante 2000 W (ou charge équivalente), lampe 230 V, câble de section 2,5 mm² avec extrémités dénudées, prise de courant de banc protégée par DDR 30 mA, fiche de résultats, chiffon sec.

**Sécurité** : toutes les manipulations de résistance et de continuité se font **hors tension**. Les mesures de tension et de courant se font uniquement sur le banc encadré, protégé par un DDR 30 mA, avec l'accord et sous la surveillance de l'encadrant. Ne jamais toucher les parties métalliques des pointes, ne jamais brancher le multimètre en position A en parallèle, ne jamais ouvrir le boîtier de la prise.

1. Contrôler l'état du multimètre : cordons non coupés, rotation des cordons sur les bornes, catégorie CAT III, position sur V~ 600 V.
2. Mesurer la tension du banc : insérer les pointes dans les alvéoles phase et neutre de la prise de banc. Relever la valeur (attendu : **230 V ± 10 %**, soit environ 207 à 253 V).
3. Mesurer la tension phase-terre et neutre-terre avec la même méthode. Noter les valeurs et comparer : une phase-terre proche de 0 V signale une terre absente ou un défaut.
4. Régler le multimètre sur Ω et vérifier sa remise à zéro en touchant les deux pointes ensemble (valeur attendue < 1 Ω).
5. Banc hors tension et fiche débranchée de la prise : mesurer la résistance du radiateur entre phase et neutre (attendu : environ **26 Ω** pour 2000 W ; noter que la résistance à chaud est plus élevée).
6. Contrôler la continuité d'un câble 2,5 mm² : mesurer entre les deux extrémités (attendu : **< 1 Ω**). Vérifier aussi l'absence de continuité entre phase et terre sur une prise correctement câblée, banc hors tension.
7. Installer la pince ampèremétrique autour d'un seul conducteur (phase) du radiateur, régler sur A~, mettre le radiateur en marche et relever le courant (attendu : **environ 8,7 A**, soit 2000 / 230).
8. Remplir la fiche : valeurs mesurées, calibre utilisé, position, écart avec la valeur attendue, signature de l'encadrant.

**Résultat attendu** : tension réseau notée dans la plage 207–253 V ; résistance ≈ 26 Ω ; courant ≈ 8,7 A (écart admissible ± 5 à 10 % selon la charge) ; continuité < 1 Ω ; absence de tension vérifiée au VAT avant chaque mesure de résistance. **Critères de réussite** : aucune erreur de branchement, calibres adaptés, valeurs cohérentes avec la loi d'Ohm, fiche complétée.

**Corrigé détaillé : annexe E.**

## 1.6 À retenir

- Les seuils à connaître : perception ≈ 0,5 mA ; tétanisation ≈ 10 mA ; fibrillation à partir de 20–30 mA ; le DDR domestique coupe à 30 mA.
- Une tension ne circule pas : c'est le courant qui traverse le corps. Peau humide = danger maximal.
- Avant tout contact : couper, condamner, identifier, vérifier l'absence de tension au VAT ; jamais de travail sous tension.
- EPI minimum et appareil adapté : gants isolants, outils isolés, multimètre CAT III 600 V minimum dans un tableau.
- Formules de terrain : U = R × I ; P = U × I (× cos φ en alternatif) ; P = √3 × U × I × cos φ en triphasé ; E = P × t.
- Le multimètre mesure une tension en parallèle, un courant en série (ou à la pince), une résistance **hors tension**.
- En cas d'accident : ne pas toucher la victime, couper, alerter (15, 18, 112), secourir.
