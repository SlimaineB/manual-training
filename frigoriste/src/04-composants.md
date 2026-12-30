# Module 4 — Composants d'une installation frigorifique

**Durée** : 5 h (reconnaissance des organes, contrôles et exercices guidés) · **Objectif** : nommer et localiser les composants d'une installation, comprendre leur rôle, savoir les contrôler et reconnaître leurs pannes courantes.  
**Prérequis** : modules 1 à 3. Aucun démontage de circuit sous pression ; les exercices se font sur maquettes, plans ou bancs de formation encadrés.

## 4.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Compresseur | Machine qui aspire la vapeur BP et la refoule à la HP en consommant de l'énergie. | Le croire responsable d'un manque de froid alors que la cause est un condenseur encrassé. |
| Condenseur | Échangeur qui rejette la chaleur de condensation vers l'air ou l'eau. | Le confondre avec l'évaporateur sur un groupe extérieur de pompe à chaleur (rôle inversé en chauffage). |
| Évaporateur | Échangeur qui absorbe la chaleur de l'enceinte ou de l'air et évapore le fluide. | Nettoyer la batterie avec un jet trop fort qui couche les ailettes. |
| Détendeur thermostatique | Vanne qui alimente l'évaporateur en liquide et maintient une surchauffe grâce à une capsule sensible. | Régler la vis de surchauffe sans avoir contrôlé la propreté de l'évaporateur et la charge. |
| Détendeur électronique | Vanne à pas (moteur pas à pas) pilotée par un régulateur selon pressions et températures. | Le croire en panne alors que le capteur est mal positionné ou débranché. |
| Filtre déshydrateur | Cartouche qui retient l'humidité, les acides et les particules de la ligne liquide. | Le monter à l'envers ou oublier de le remplacer après une réparation. |
| Voyant liquide | Hublot placé sur la ligne liquide indiquant la présence de bulles ou d'humidité. | Interpréter des bulles comme un manque de charge sans vérifier la température et le sous-refroidissement. |
| Pressostat HP / BP | Interrupteur à pression qui coupe le compresseur en sécurité (HP) ou en régulation/fin de cycle (BP). | Shunter un pressostat HP pour « finir la journée » : risque d'éclatement et de perte de garantie. |
| Électrovanne | Vanne électromagnétique qui ouvre ou ferme le circuit (ligne liquide, départ, dégivrage). | Confondre bobine HS et vanne bloquée sans mesurer la tension et la résistance. |
| Résistance de carter | Résistance chauffante qui maintient l'huile du compresseur chaude à l'arrêt, évitant la migration de liquide. | La laisser débranchée ou la couper trop tôt avant démarrage par temps froid. |
| Accumulateur | Bouteille intercalée sur l'aspiration qui retient le liquide et l'huile avant le compresseur. | Oublier de le purger ou de vérifier son orifice de retour d'huile après une panne. |
| Clixon / protection thermique | Dispositif qui coupe le moteur en cas de surchauffe ou de surintensité. | Remplacer un clixon sans rechercher la cause de la surchauffe (charge, ventilation, roulement). |

Une installation frigorifique comporte quatre organes essentiels — compresseur, condenseur, détendeur, évaporateur — et une série d'organes annexes qui assurent la sécurité, la propreté du fluide et la régulation. Un bon réparateur sait d'abord **localiser** chaque pièce sur le plan et sur la machine, puis **la contrôler** avec l'outil adapté, avant de la remplacer. La plupart des pannes coûtent moins cher à diagnostiquer qu'à réparer : un condenseur sale ou un ventilateur fatigué imitent un compresseur défaillant.

> **Sécurité** : avant tout contrôle électrique, couper l'alimentation, consigner et vérifier l'absence de tension. Avant toute intervention sur le circuit de fluide, récupérer le fluide avec une station agréée. Ne jamais dépasser les pressions maximales de service et ne jamais neutraliser un dispositif de sécurité.

## 4.1 Compresseurs : reconnaître, contrôler, diagnostiquer

| Technologie | Description | Où on la trouve | Points de contrôle |
| --- | --- | --- | --- |
| Piston | Un ou plusieurs pistons, clapets aspirés et refoulés. | Froid commercial, groupes anciens | Clapets claqués, bruit métallique, pression de refoulement faible |
| Scroll | Deux volutes imbriquées, compression continue, peu de pièces. | Climatisation, PAC, petits groupes | Débit et intensité, bruit, ratio de compression excessif |
| Rotatif | Rouleau ou pale excentré, très compact. | Climatiseurs individuels, petits splits | Roulement, démarrage difficile, surchauffe |
| Vis | Deux rotors hélicoïdaux, gros débits. | Froid industriel, groupes d'eau glacée | Huile, roulements, jeux, vibrations |
| Hermétique | Moteur et compresseur dans une même carapace soudée. | Meubles, splits, petits groupes | Non réparable : remplacement complet |
| Semi-hermétique | Carapace vissée, accès aux pistons ou au moteur. | Froid commercial, industrie | Joints, clapets, huile, protection thermique |
| Ouvert | Moteur séparé, entraînement par courroie ou accouplement. | Installations anciennes ou industrielles | Accouplement, courroie, presse-étoupe |
| Inverter | Vitesse variable par variateur de fréquence. | PAC, splits récents, groupes modernes | Module de puissance, sondes, code défaut, tension continue |

**Contrôles électriques de base.** Sur un compresseur monophasé hermétique, repérer les bornes commune (C), démarrage (S) et marche (R) et mesurer les résistances des enroulements : la somme R_CS ≈ R_CR + R_RS doit être cohérente. Mesurer l'isolement entre chaque borne et la terre (mégohmmètre, seuil constructeur, souvent plusieurs MΩ). Sur un triphasé, vérifier l'équilibre des trois résistances et l'absence de coupure. Contrôler aussi le condensateur de démarrage, le relais de démarrage, le contacteur et le réglage de la protection thermique. Une résistance infinie sur un enroulement signale un bobinage coupé, donc un remplacement ou une réparation lourde.

| Symptôme | Cause probable | Test | Action |
| --- | --- | --- | --- |
| Compresseur ne démarre pas, aucun bruit | Alimentation coupée, protection ou thermostat ouvert | Tension aux bornes, continuité | Rétablir l'alimentation, remplacer la protection ou le thermostat |
| Compresseur ne démarre pas, bourdonnement | Condensateur HS, tension basse, rotor bloqué | Mesurer condensateur et tension, essayer à la main sur banc hors tension | Remplacer le condensateur, vérifier le réseau, déclarer le compresseur bloqué |
| Déclenchement après quelques minutes | Surchauffe, pression trop haute, protection mal calibrée | Intensité, HP, température de carter | Nettoyer le condenseur, vérifier la charge, contrôler la protection |
| Intensité élevée en permanence | HP trop haute, compresseur usé, tension basse | Comparer intensité à la plaque, relever HP | Traiter la cause de HP haute avant de conclure |
| Bruit métallique ou cliquetis | Clapets, roulement, liquide dans le cylindre | Écoute, SH très basse, vibration | Arrêter, récupérer le fluide, faire expertiser |
| Pas de froid, compresseur tourne | Clapets internes usés, charge faible | BP basse, refoulement peu chaud | Confirmer par mesures avant remplacement |

## 4.2 Condenseurs et évaporateurs : entretien et défauts

| Type d'échangeur | Description | Usage | Entretien courant |
| --- | --- | --- | --- |
| Condenseur à air | Batterie de tubes à ailettes ventilée. | Splits, groupes, froid commercial | Nettoyage à l'eau ou au produit mousse, peignage des ailettes, contrôle des ventilateurs |
| Condenseur à eau | Coaxial, calandre ou échangeur à plaques. | Groupes d'eau glacée, refroidisseurs | Détartrage, contrôle du débit d'eau, filtres |
| Condenseur à plaques | Empilement de plaques brasées. | PAC eau/eau, groupes compacts | Qualité de l'eau, encrassement, risque de gel |
| Condenseur évaporatif | Refroidissement par eau ruisselante et air. | Industrie, grosses puissances | Traitement d'eau, buses, éliminateurs de gouttes |
| Évaporateur à air | Batterie ailetée traversée par l'air à refroidir. | Chambres froides, climatisation | Nettoyage, dégivrage, contrôle du débit d'air |
| Évaporateur à plaques | Échangeur compact liquide-frigorigène. | Refroidisseurs de liquide, groupes d'eau glacée | Contrôle des débits et des températures d'entrée/sortie |
| Évaporateur noyé | Tubes immergés dans un réservoir de liquide. | Groupes d'eau glacée, industrie | Niveau de liquide, purge des incondensables |
| Évaporateur sec | Alimentation par détendeur, surchauffe en sortie. | Majorité des installations | Réglage du détendeur, surchauffe |

**Entretien d'une batterie à air.** Couper l'unité, consigner. Dépoussiérer d'abord à l'air comprimé ou à l'aspirateur, puis laver à l'eau douce et à un produit non corrosif, en soufflant de préférence à contre-courant de l'air normal. Rincer abondamment. Redresser les ailettes pliées avec un peigne adapté. Vérifier l'absence de givre persistant, l'évacuation des condensats et le fonctionnement du dégivrage. Un jet haute pression ou une brosse métallique abîme la batterie et crée des fuites.

| Défaut | Effet sur le cycle | Vérification | Action |
| --- | --- | --- | --- |
| Condenseur encrassé | HP et T_cond élevées, COP dégradé | Écart T_cond − T_air > 15 K | Nettoyage, contrôle du ventilateur |
| Ventilateur HS ou pale cassée | HP haute, débit d'air nul | Tension au moteur, rotation libre | Remplacer moteur ou pale |
| Évaporateur givré | BP basse, débit d'air réduit | Aspect de la batterie, cycle de dégivrage | Dégivrer, contrôler sonde et résistance de dégivrage |
| Filtre à air colmaté | Débit d'air faible, évaporateur froid | Perte de charge, propreté | Nettoyer ou remplacer le filtre |
| Échangeur à plaques bouché | Mauvais échange, pressions anormales | Écarts de température entrée/sortie | Détartrage ou nettoyage par un spécialiste |
| Fuite de fluide sur batterie | Manque de charge chronique, trace d'huile | Détecteur, trace d'huile, azote | Localiser, réparer ou remplacer la batterie |

## 4.3 Détendeurs et organes annexes

| Organe | Rôle | Bon fonctionnement | Panne typique et signe |
| --- | --- | --- | --- |
| Détendeur thermostatique | Injecte le liquide en fonction de la surchauffe. | Surchauffe 4 à 8 K, pas de givre au bulbe. | Bulbe déchargé ou mal fixé : surchauffe très haute, BP basse ; soupape bloquée ouverte : SH nulle, retour de liquide. |
| Détendeur électronique | Régule la surchauffe ou la température par moteur pas à pas. | Position pilotée, SH stable. | Moteur débranché, sonde déplacée, vanne bloquée par des impuretés : alarme, givre, SH anormale. |
| Capillaire | Tube calibré, détente par perte de charge. | Longueur et diamètre d'origine respectés. | Cassé, pincé ou encrassé : plus de froid, BP très basse. |
| Flotteur | Régule le niveau de liquide dans un évaporateur noyé. | Niveau stable, pas de retour de liquide. | Flotteur percé ou bloqué : noyage ou manque d'alimentation. |
| Filtre déshydrateur | Retient eau, acides, particules. | Corps non givré, pas de perte de charge anormale. | Colmaté : givre ou froid en aval, BP basse, surchauffe haute ; à remplacer après réparation. |
| Voyant liquide | Contrôle visuel de la ligne liquide. | Transparent, sans bulles, indicateur d'humidité vert. | Bulles : manque de charge, sous-refroidissement faible ou détente ; indicateur jaune : humidité. |
| Électrovanne | Ouvre ou ferme le circuit. | Claquement net à l'ouverture, passage libre. | Bobine coupée : vanne fermée ; corps bloqué : passage permanent. |
| Clapet anti-retour | Autorise un seul sens de circulation. | Fermeture étanche au retour. | Clapet interne cassé : retour de liquide, bruit, dysfonctionnement du cycle. |
| Pressostat HP | Coupe le compresseur en surpression. | Réglage constructeur, réarmement manuel. | Déclenchements répétés : traiter la cause (condenseur, charge, incondensables). |
| Pressostat BP | Coupe ou régule en pression trop basse. | Réglage constructeur. | Déclenchements : manque de charge, filtre bouché, débit d'air faible. |
| Soupape ou disque de sécurité | Protège contre une surpression extrême. | Non percée, non peinte, non obstruée. | Fuite permanente : remplacement obligatoire, jamais de bouchon. |
| Résistance de carter | Chauffe l'huile à l'arrêt. | Consommation mesurée, carter tiède. | Coupée : démarrage difficile, dilution de l'huile, bruit. |
| Accumulateur d'aspiration | Retient le liquide avant le compresseur. | Orifice de retour d'huile libre. | Bouché : retour d'huile insuffisant, usure du compresseur. |
| Séparateur d'huile | Renvoie l'huile au carter. | Retour d'huile régulier, pas de bruit. | Flotteur bloqué : huile piégée, manque dans le carter. |
| Ventilateurs | Brasser l'air sur les échangeurs. | Débit et rotation corrects. | Moteur HS, condensateur HS, pale cassée : HP ou BP anormale. |
| Vanne de service | Isoler une partie du circuit pour intervention. | Obturateur mobile, chapeau étanche. | Fuite au chapeau ou à la tige : resserrer ou remplacer le joint. |

**Régler un détendeur thermostatique.** Ne jamais modifier le réglage sans avoir contrôlé la charge, la propreté de l'évaporateur, le débit d'air et le bon positionnement du bulbe. Le bulbe se fixe sur la conduite d'aspiration, à l'horizontale, serré et isolé, à une distance suffisante du compresseur et loin des perturbations de température. Visser la vis dans le sens horaire ferme le détendeur et augmente la surchauffe ; dévisser l'ouvre et la diminue. Avancer par quart de tour, attendre la stabilisation (10 à 15 min) et noter la valeur avant et après.

**Repère sur les pressostats.** Exemple sur un circuit au R-134a : pressostat HP coupure 24 bar, réenclenchement manuel, différentiel 3 bar ; pressostat BP coupure 1,5 bar, réenclenchement automatique. Ces valeurs sont indicatives : celles de la plaque, du constructeur et de la version en vigueur priment. Un pressostat HP à réarmement manuel ne se remet en service qu'après avoir trouvé la cause du déclenchement.

## 4.4 Protections électriques, pannes typiques et exercices guidés

| Protection | Ce qu'elle protège | Contrôle simple | Défaut typique |
| --- | --- | --- | --- |
| Disjoncteur ou fusible | Câblage et installation | Continuité, calibre | Déclenchement : court-circuit, moteur bloqué |
| Contacteur | Mise sous tension du compresseur | Tension en bobine, contacts | Contacts collés ou charbonnés : compresseur bloqué en marche |
| Relais thermique | Moteur contre les surcharges | Réglage, continuité | Déclenchement : cause mécanique ou électrique à chercher |
| Condensateur | Démarrage et marche des moteurs monophasés | Capacité au capacimètre | Gonflé, fuyant : pas de démarrage |
| Clixon / bilame | Surchauffe du moteur | Continuité à froid, remise | Ouvert : laisser refroidir puis chercher la cause |
| Sonde de température | Régulation et dégivrage | Valeur ohmique à température connue | Valeur aberrante : régulation ou dégivrage bloqué |
| Protection de phase | Absence ou inversion de phase (triphasé) | Relais, tension par phase | Coupure sur une phase : moteur ne démarre pas |
| Variateur inverter | Moteur, vitesse, courants | Code défaut, tensions, dissipateur | Module en défaut : diagnostic constructeur |

**Exercices guidés.**

1. **Identifier un organe.** Sur un plan de principe, repérer le filtre déshydrateur, le voyant liquide, l'électrovanne, le détendeur et le pressostat HP. *Réponse attendue* : filtre et voyant sur la ligne liquide avant le détendeur ; électrovanne sur la ligne liquide ; pressostat HP relié au refoulement ou au collecteur HP ; détendeur entre la ligne liquide et l'évaporateur.
2. **Diagnostiquer un compresseur qui ne démarre pas.** Le contacteur colle, aucun bourdonnement, tension présente aux bornes. *Piste* : protection thermique ouverte, enroulement coupé, thermostat ouvert. *Démarche* : mesures de continuité et d'isolement, puis décision.
3. **Voyant avec bulles et SC de 1 K.** *Interprétation* : sous-refroidissement insuffisant, charge faible ou détente anormale. *Vérification* : relever SH, contrôler l'absence de fuite, ne pas ajouter de fluide avant recherche.
4. **Détendeur givré et BP très basse.** *Pistes* : filtre colmaté, capillaire bouché, détendeur bloqué fermé, manque de charge. *Démarche* : mesurer la température avant et après le filtre, le givre sur la ligne, la SH ; ne remplacer qu'après localisation.
5. **Pressostat HP déclenché à répétition.** *Pistes* : condenseur sale, ventilateur faible, charge excessive, incondensables. *Démarche* : nettoyer, vérifier le débit d'air, relever HP et T_cond − T_air, puis contrôler la charge par pesée.
6. **Choix d'un détendeur de remplacement.** *Critères* : fluide, plage de températures, puissance frigorifique, raccordements, sens de circulation, homologation constructeur. *Erreur à éviter* : monter un détendeur de puissance très supérieure et créer un retour de liquide.

## 4.5 À retenir

- Quatre organes essentiels : compresseur, condenseur, détendeur, évaporateur ; le reste assure propreté, sécurité et régulation.
- Compresseur : contrôler alimentation, protections, enroulements, isolement, condensateur et intensité avant de conclure à son remplacement.
- Hermétique : pas de réparation interne ; semi-hermétique : accès aux clapets, joints et protections.
- Condenseur : T_cond − T_air extérieur de 10 à 15 K ; au-delà, nettoyer la batterie et vérifier le ventilateur.
- Évaporateur : givre persistant, ventilateur faible ou filtre colmaté imitent un manque de charge.
- Détendeur thermostatique : ne se règle qu'après contrôle de la charge, de la propreté et du débit d'air ; bulbe bien fixé et isolé.
- Voyant avec bulles + SC bas = sous-refroidissement insuffisant ; SH très haute = détendeur ou alimentation en défaut.
- Ne jamais shunter un pressostat de sécurité, une protection thermique ou une soupape ; récupérer le fluide avant toute ouverture.
