# Version condensée — Électricité en pratique

**Parcours essentiel en 2 à 4 heures.** Aide-mémoire de terrain pour l'opérateur ou le réparateur : gestes, valeurs repères, pannes typiques et bons réflexes. Chaque chapitre renvoie au cours complet pour les explications, les schémas et les TP.

- **Mode d'emploi** : lire un chapitre, retenir l'encadré « À retenir », puis refaire le TP correspondant sur maquette ou banc, hors tension.
- **Règle absolue** : jamais de travail sous tension ; couper, condamner, vérifier l'absence de tension au VAT, porter les EPI.
- **Certification** : ce parcours prépare l'évaluation préalable à l'habilitation NF C 18-510 (B0, BS, BE, BR, B1V, B2V, BC selon le poste). L'habilitation est délivrée par l'employeur après formation théorique et pratique.

> **Sécurité** : ce condensé est un aide-mémoire, pas une autorisation d'intervenir. En cas de doute ou de défaut dans le tableau : on arrête, on sécurise et on appelle un professionnel habilité.

## 1. Sécurité électrique et grandeurs de base
### Seuils et gestes qui sauvent
- Seuils (50 Hz, ordres de grandeur) : perception ≈ 0,5 mA ; tétanisation ≈ 10 mA ; fibrillation dès 20–30 mA ; arrêt cardiaque ≥ 1 A. Peau humide = danger maximal.
- Conduite à tenir : ne pas toucher la victime → couper l'alimentation → alerter (15, 18, 112) → secourir (RCP et DSA si formé).
- Domaines : TBT ≤ 50 V AC / 120 V DC ; BT 50–1000 V AC ; HTA 1–50 kV ; HT > 50 kV. Appareil minimum dans un tableau : CAT III 600 V.
- Consignation : 1 séparer, 2 condamner, 3 identifier, 4 VAT, 5 terre et court-circuit (ou ruban) ; revérifier avant de toucher.
### Formules et mesure
- Loi d'Ohm : U = R × I. Puissance : P = U × I × cos φ en monophasé, P = √3 × U × I × cos φ en triphasé, cos φ = 1 en résistif. Énergie : E (kWh) = P (kW) × t (h).
- Réseau 230/400 V : 230 V phase-neutre, 400 V entre phases (√3 × 230 ≈ 398 V). Exemple : radiateur 2 000 W → I = 2000 / 230 = 8,7 A ; R = 230² / 2000 = 26,5 Ω.
- Tension en parallèle (V~), courant en série ou à la pince, résistance et continuité hors tension et circuit déchargé.

**Pièges** : ampèremètre branché en parallèle sur une prise = court-circuit et arc ; ohmmètre sur un circuit sous tension = appareil détruit ; calibre inférieur à la valeur présumée ; « tournevis néon » qui ne prouve rien.

> **À retenir** : on ne travaille jamais sous tension ; 30 mA est le seuil de protection des personnes ; toute mesure de résistance se fait hors tension ; un multimètre CAT III 600 V minimum est indispensable dans un tableau.

- [Approfondir : dangers du courant et gestes qui sauvent](cours-complet.html#11-dangers-du-courant-seuils-et-gestes-qui-sauvent) · [Approfondir : consignation en 5 étapes](cours-complet.html#13-consignation-en-5-etapes-et-verification-dabsence-de-tension) · [Approfondir : grandeurs, puissance et mesure](cours-complet.html#14-grandeurs-loi-dohm-puissance-energie-et-mesure)

## 2. Schémas, symboles et lecture d'un plan
### Symboles et couleurs
- Unifilaire = départs, calibres, sections ; multifilaire = chaque conducteur ; développé = logique source → protection → commande → récepteur.
- Couleurs : phases brun (L1), noir (L2), gris (L3) ; neutre bleu ; PE vert-jaune exclusivement ; navettes d'une autre couleur (souvent orange ou violet).
- Un circuit = un disjoncteur = un repère (ex. 1.1 Éclairage séjour). Toute commande coupe la phase, jamais le neutre.
### Lire un plan et métrer
- Ordre de lecture : cartouche et échelle (1/50 → 1 cm = 50 cm) → pièces → points → cheminements → circuits → contrôles.
- Hauteurs usuelles : prises 0,30 m ; plan de travail 1,10–1,30 m ; interrupteurs 0,90–1,30 m ; tableau 0,90–1,80 m ; applique 1,80–2,00 m.
- Métré : cheminement + chutes verticales + 10 à 15 % de pertes, puis arrondi à la longueur commerciale supérieure. Exemple : 12 + 4 × 1,2 = 16,8 m ; × 1,10 = 18,5 m → commander 20 m.

**Pièges** : se fier à une couleur sans mesurer ; oublier les chutes verticales et les pertes de coupe ; confondre « prise » et « socle » ; mélanger courants forts et faibles dans une même gaine.

> **À retenir** : le plan dit où passent les câbles, l'unifilaire dit comment c'est protégé. Vert-jaune = terre, bleu = neutre, jamais en navette. Le métré se fait toujours avec les chutes et une marge de coupe.

- [Approfondir : symboles et repères de terrain](cours-complet.html#22-symboles-et-reperes-de-terrain) · [Approfondir : du plan architectural au schéma de câblage](cours-complet.html#23-du-plan-architectural-au-schema-de-cablage) · [Approfondir : lire un petit schéma](cours-complet.html#24-exercice-guide-lire-un-petit-schema)

## 3. Câbles, calibres et chute de tension
### Sections et calibres
- Repères (cuivre, logement) : éclairage 1,5 mm² / 10–16 A (8 points max) ; prises 1,5 mm² / 16 A (8 socles) ou 2,5 mm² / 20 A (12 socles) ; circuits spécialisés 2,5 mm² / 20 A ; cuisson mono 6 mm² / 32 A ; IRVE 10 mm² / 40 A.
- Câbles : H07V-K souple ou fil rigide sous conduit ; U1000 R2V 3G avec PE ; 3G1,5 en ICTA 16/20 ; 3G2,5 en ICTA 20.
- Iz corrigé = Iz × k_température × k_groupement ; vérifier **Ib ≤ In ≤ Iz corrigé**. Le disjoncteur est calibré sur la section du câble, jamais sur l'appareil.
- Exemple : 2,5 mm² (24 A), 40 °C (0,87), 3 circuits groupés (0,70) → 24 × 0,87 × 0,70 = 14,6 A → disjoncteur 16 A refusé ; passer à 4 mm² (32 × 0,87 × 0,70 = 19,5 A).
### Chute de tension
- u = 2 × 0,023 × L × I × cos φ / S en monophasé ; u = 1,732 × 0,023 × L × I × cos φ / S en triphasé ; ΔU % = 100 × u / U (U = 230 V ou 400 V).
- Limites usuelles (réseau public BT) : 3 % éclairage (6,9 V à 230 V), 5 % autres usages (11,5 V à 230 V). Vérifier la version en vigueur et le type de raccordement.
- Longueurs maximales indicatives (cos φ = 1) : 1,5 mm² / 10 A ≈ 22 m à 3 % ; 2,5 mm² / 16 A ≈ 39 m à 5 % ; 6 mm² / 32 A ≈ 46 m à 5 %.
- Exemples : 2,5 mm², 25 m, 16 A → 7,36 V = 3,20 % (OK prises) ; 1,5 mm², 30 m, 10 A → 9,20 V = 4,00 % (NOK éclairage) → 2,5 mm² : 5,52 V = 2,40 % (OK).

**Pièges** : un câble conforme en courant admissible peut être insuffisant en chute de tension ; un câble court mais groupé dans un local chaud peut voir son Iz corrigé tomber sous le calibre ; le PE a la même section que les actifs jusqu'à 16 mm².

> **À retenir** : Ib → In → section → Iz corrigé → chute de tension → conclusion écrite. Jamais 20 A sur 1,5 mm² ni 32 A sur 2,5 mm². En cas de doute sur la longueur, augmenter la section.

- [Approfondir : chute de tension, formule et exemples](cours-complet.html#32-chute-de-tension-formule-de-terrain-et-exemples) · [Approfondir : dimensionner un circuit en 5 étapes](cours-complet.html#33-methode-de-dimensionnement-dun-circuit-en-5-etapes) · [Approfondir : TP 2, dimensionner et vérifier la chute de tension](cours-complet.html#34-tp-2-dimensionner-un-circuit-et-verifier-la-chute-de-tension)

## 4. Protections et mise à la terre
### Protéger les câbles et les personnes
- Disjoncteur magnéto-thermique : thermique pour la surcharge, magnétique pour le court-circuit. Courbes : B 3–5 In (résistif), C 5–10 In (usage général), D 10–20 In (moteurs, transformateurs).
- Pouvoir de coupure ≥ courant de court-circuit présumé (souvent quelques kA en logement ; se référer aux données du distributeur). Fusible : même calibre, même type, jamais de surcalibre.
- DDR : 30 mA pour les personnes, 300 mA pour l'incendie. Types AC (alternatif seul), A (+ continu pulsé), F (+ continu lisse et HF), B (+ continu lisse). Le DDR ne coupe ni surcharge ni court-circuit.
- Test du DDR au bouton (mécanisme) et au contrôleur de DDR (courant et temps : ≈ 30 mA, < 300 ms). Deux DDR 30 mA en série sans étude déclenchent ensemble.
### Terre et diagnostic
- Logement en schéma TT : I_f = 230 / (Ra + Rb) ; condition **Ra ≤ 50 / IΔn** (≈ 1 667 Ω pour 30 mA) ; viser en pratique **moins de 100 Ω**. Exemple : Ra = 80 Ω, Rb = 10 Ω → I_f = 2,56 A, le DDR coupe, pas le disjoncteur C16.
- Mesure de terre : barrette ouverte, 3 piquets (intermédiaire à ≈ 62 %), puis **rebrancher et serrer la barrette**. Liaisons équipotentielles principales + liaison supplémentaire en salle d'eau (2,5 à 4 mm² selon protection).
- Parafoudre type 2 au tableau avec disjoncteur dédié et terre courte ; vérifier le témoin de fin de vie.

**Pièges** : réarmer sans hypothèse ; confondre DDR et disjoncteur ; mesurer la terre sans ouvrir la barrette ; oublier de la rebrancher ; croire qu'un DDR protège d'un contact direct.

> **À retenir** : disjoncteur = câbles, DDR 30 mA = personnes, terre et liaisons équipotentielles = défaut. Un déclenchement est une information : on mesure avant de réarmer.

- [Approfondir : le différentiel 30 mA, protecteur des personnes](cours-complet.html#42-le-differentiel-30-ma-protecteur-des-personnes) · [Approfondir : terre, schémas de liaison et équipotentialité](cours-complet.html#43-terre-schemas-de-liaison-et-equipotentialite) · [Approfondir : TP 3, vérifier la terre et choisir ses protections](cours-complet.html#44-tp-3-verifier-la-terre-et-choisir-ses-protections)

## 5. Installation domestique et tableau électrique
### Tableau et circuits
- Chaîne : arrivée → comptage → AGCP → DDR → peigne → disjoncteurs → circuits. GTL ≈ 0,6 × 0,2 m ; prévoir ≈ 20 % de modules libres ; tableau entre 0,90 et 1,80 m.
- Circuits usuels : éclairage 1,5 mm² / 10–16 A ; prises 2,5 mm² / 16–20 A ; spécialisés 2,5 mm² / 20 A ; cuisson mono 6 mm² / 32 A ; chauffe-eau 2,5 mm² / 20 A ; IRVE 10 mm² / 40 A.
- Nombre de socles par circuit limité (8 ou 12 selon version et section ; 5 dans l'ancienne pratique 2,5/16 A). Un circuit spécialisé (cuisson, lave-linge, chauffe-eau, IRVE) a son propre disjoncteur et ne sert qu'à lui.
- Repérage : chaque départ étiqueté (numéro + usage), plan de repérage affiché près du tableau.
### Pose et salles d'eau
- Gaines : ICTA 16 pour un 3G1,5, ICTA 20 pour un 3G2,5, ICTA 25 pour plusieurs circuits ; boîtes accessibles, non noyées ; 10 à 20 cm de réserve ; jamais courants forts et faibles dans la même gaine.
- Salle d'eau : volume 0 = intérieur du bac (IPX7, TBTS 12 V seulement) ; volume 1 = au-dessus jusqu'à 2,25 m (IPX4, aucun appareillage 230 V) ; volume 2 = 60 cm autour (IPX4, prise rasoir 20–50 VA à transformateur de séparation admise) ; hors volume = règles normales. Volume 3 supprimé depuis 2015.
- Tous les circuits de la salle d'eau en DDR 30 mA + liaison équipotentielle supplémentaire ; jamais de boîte de dérivation sous la baignoire ou le receveur.
- Rénovation : **mise en sécurité ≠ conformité**. Traiter AGCP, DDR 30 mA, terre, tableau vétuste, conducteurs dégradés, salle d'eau ; signaler les réserves par écrit.

**Pièges** : remplacer un tableau sans vérifier l'état des câbles et la terre ; mettre une prise ou un interrupteur dans un volume ; confondre tableau principal et tableau divisionnaire.

> **À retenir** : un circuit = un disjoncteur = un repère ; le DDR 30 mA et la terre sont indissociables ; en salle d'eau, dans le doute, on place l'appareillage hors volume.

- [Approfondir : les circuits d'un logement](cours-complet.html#52-les-circuits-dun-logement-reperes-de-terrain) · [Approfondir : règles de pose et zones sensibles](cours-complet.html#53-regles-de-pose-et-zones-sensibles) · [Approfondir : TP 4, câbler un tableau divisionnaire et ses circuits](cours-complet.html#54-tp-4-cabler-un-tableau-divisionnaire-et-ses-circuits)

## 6. Éclairage, prises et appareillage
### Luminaires et commandes
- Choisir une LED en lumens, IRC (≥ 80 en logement), température de couleur (2700–3000 K chaud, 4000 K neutre) et efficacité (lm/W). Équivalence : 60 W incandescence ≈ 700–800 lm → LED 8–10 W.
- Repères d'éclairement : couloir 50–100 lx ; séjour et chambre 100–200 lx ; cuisine, salle de bain, bureau 200–500 lx. Estimation : n = E × S / (Φ × U) avec U ≈ 0,5 ; exemple 12 m² à 100 lx avec 800 lm → 3 luminaires.
- Va-et-vient : phase au commun C du 1er interrupteur ; deux navettes entre 1-1 et 2-2 ; commun du 2e au retour de la lampe ; neutre direct à la lampe ; PE continu.
- Télérupteur : boutons-poussoirs en parallèle ; minuterie : 3 fils (alimentation, commande, sortie) ; détecteur : le plus souvent 3 fils (L, N, retour), à régler en portée, lux et temporisation.
### Pannes et contrôle
- Contrôle hors tension d'un va-et-vient : sur chaque interrupteur, C-1 continu dans une position et C-2 dans l'autre.
- Prises : bornes L, N, PE, serrage contrôlé, section du circuit respectée ; une prise noircie ou ayant chauffé se remplace avec le câble abîmé.
- Télérupteur qui reste allumé : contact soudé ou bouton coincé. Détecteur qui s'allume seul : chaleur, courant d'air, portée trop grande. LED qui clignote : variateur incompatible, driver ou faux contact.

**Pièges** : une LED qui clignote n'est pas forcément défectueuse ; un interrupteur se câble sur la phase, jamais sur le neutre ; les appareils connectés exigent souvent le neutre et une charge minimale.

> **À retenir** : on choisit une LED par ses lumens, son IRC et sa teinte ; toute commande coupe la phase ; on teste la lampe avant de démonter l'appareillage.

- [Approfondir : choisir un éclairage sans se tromper](cours-complet.html#61-choisir-un-eclairage-sans-se-tromper) · [Approfondir : les montages d'éclairage à maîtriser](cours-complet.html#62-trois-montages-declairage-a-maitriser) · [Approfondir : remplacer un interrupteur par un va-et-vient](cours-complet.html#64-exercice-guide-remplacer-un-interrupteur-par-un-va-et-vient)

## 7. Moteurs et circuits de commande : câblage et dépannage
### Moteur et couplage
- Vitesse de synchronisme : ns = 60 × f / p ; à 50 Hz : 3 000, 1 500 ou 1 000 tr/min ; le rotor tourne un peu moins vite (glissement de quelques %). Exemple : 4 pôles → 1 440 tr/min.
- Courant nominal : I = P / (√3 × U × cos φ × η) ; exemple 3 kW, 400 V, cos φ 0,8, η 0,85 → I = 6,4 A, valeur à régler sur le relais thermique.
- Plaque 230/400 V : **étoile sur 400 V, triangle sur 230 V**. Étoile = barrettes W2-U2-V2 ; triangle = barrettes verticales W2-U1, U2-V1, V2-W1 ; alimentation sur U1, V1, W1.
### Démarrage direct et dépannage
- Puissance : sectionneur porte-fusible → contacteur KM1 → relais thermique F1 → moteur M1. Commande : S1 NC arrêt en série, S2 NO marche, bobine A1, contact thermique 95-96 NC ; auto-maintien 13-14 en parallèle sur S2.
- Étoile-triangle : démarrage en étoile (courant et couple divisés par ≈ 3), passage en triangle après 3 à 7 s, verrouillage mécanique et électrique des contacteurs.
- Inverseur : permutation de deux phases par deux contacteurs verrouillés ; arrêt avant inversion. Variateur : paramétrer selon la plaque, câble moteur blindé, terre soignée ; condensateurs chargés après coupure.
- Capteurs et API : entrées 24 V DC (PNP/NPN), sorties relais ou transistor ; protecteurs et arrêt d'urgence jamais neutralisés ; l'arrêt d'urgence ne remplace pas la consignation.

**Pièges** : régler le thermique au-dessus du courant plaque supprime la protection ; un mauvais couplage détruit le moteur en quelques secondes ; un contacteur qui retombe quand on relâche S2 = auto-maintien absent ou contact 13-14 HS.

> **À retenir** : lire la plaque avant de coupler ; S1 NC en série, S2 NO, auto-maintien 13-14 en parallèle, thermique 95-96 en série ; moteur qui tourne à l'envers = deux phases à permuter, hors tension.

- [Approfondir : lire la plaque et coupler le moteur](cours-complet.html#71-lire-la-plaque-et-coupler-le-moteur) · [Approfondir : démarrage direct avec auto-maintien](cours-complet.html#72-demarrage-direct-avec-auto-maintien-schema-type) · [Approfondir : étoile-triangle, inverseur, variateur et automatismes](cours-complet.html#73-etoile-triangle-inverseur-variateur-et-automatismes)

## 8. Mesure, dépannage et mise en service
### Mesurer et diagnostiquer
- Instruments : multimètre CAT III (tensions, continuité), pince ampèremétrique (courant sans coupure, un seul conducteur), mégohmmètre 500 V (isolement, hors tension), testeur de terre (barrette ouverte), VAT (source connue avant et après), contrôleur de DDR.
- Méthode : questionner → sécuriser → observer → hypothèses → tester par élimination (une mesure par hypothèse) → réparer → vérifier → tracer.
- Seuils pratiques : continuité PE < 1 Ω ; isolement 500 V ≥ 0,5 MΩ (viser ≥ 1 MΩ ; se référer à la version en vigueur) ; terre Ra ≤ 50 / IΔn et viser < 100 Ω ; DDR 30 mA < 300 ms ; réseau 230 V ± 10 %.
- Isolement : débrancher les récepteurs sensibles, mesurer L-PE, N-PE et L-N, décharger après l'essai ; si la valeur est basse, diviser le circuit en tronçons.
### Habilitation et mise en service
**Habilitation NF C 18-510** : délivrée par l'employeur après formation théorique et pratique, évaluation et avis favorable ; limitée à un domaine et à un type d'opérations, avec recyclage périodique.

| Symbole | Ce que le titulaire peut faire |
| --- | --- |
| B0 | Opérations d'ordre non électrique à proximité d'installations ; aucune opération électrique |
| BS | Remplacements à l'identique (fusibles, lampes, socles, interrupteurs), raccordements sur circuit en attente, réarmement ; circuits terminaux ≤ 400 V et ≤ 32 A |
| BE + attribut | Opérations spécifiques : Essai, Vérification, Mesurage ou Manœuvre, selon l'attribut |
| BR | Intervention BT générale : dépannage, mesures, remplacement, raccordement ; consignation pour son propre compte |
| B1V | Exécutant de travaux BT au voisinage renforcé, sous la direction d'un chargé de travaux |
| B2V | Chargé de travaux BT au voisinage renforcé : dirige les travaux, reçoit l'attestation de consignation |
| BC | Chargé de consignation BT : consigne et déconsigne pour des tiers, uniquement |

- Non habilité : pas d'ouverture de tableau, pas de remplacement de disjoncteur ou de câble, pas de travail sous tension ni au voisinage de pièces nues.
- Mise en service : contrôle visuel, continuité PE et terre (barrette rebranchée), isolement, test du DDR, calibres et repérage, essais fonctionnels, contrôle d'absence d'échauffement, rapport écrit.

**Pièges** : réarmer sans hypothèse ; mesurer l'isolement avec l'électronique raccordée ; oublier de rebrancher la barrette de terre ; confondre BS (remplacement à l'identique) et BR (dépannage) ; croire qu'un bouton Test de DDR prouve la terre.

> **À retenir** : une panne se diagnostique par élimination, avec des mesures notées et comparées. Toute intervention sur le tableau ou l'installation fixe relève d'une habilitation adaptée ; dans le doute, on arrête, on sécurise et on appelle un professionnel.

- [Approfondir : méthode de diagnostic et pannes fréquentes](cours-complet.html#82-methode-de-diagnostic-par-elimination-et-pannes-frequentes) · [Approfondir : isolement, continuité, terre et DDR](cours-complet.html#83-isolement-continuite-terre-et-ddr-protocoles-et-seuils) · [Approfondir : habilitation, mise en service et rapport](cours-complet.html#84-habilitation-nf-c-18-510-mise-en-service-et-rapport)
