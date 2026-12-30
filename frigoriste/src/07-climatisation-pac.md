# Module 7 — Climatisation, pompes à chaleur et réglages

**Durée** : 6 h (systèmes, réglages et TP 5) · **Objectif** : reconnaître les principaux systèmes de climatisation et de pompes à chaleur, comprendre leur régulation, implanter et mettre en service une unité, puis régler les paramètres de base.  
**Prérequis** : modules 1 à 6. TP sur banc ou installation de formation encadrés ; raccordement électrique par personne habilitée.

## 7.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Split | Ensemble d'une unité intérieure et d'une unité extérieure reliées par deux liaisons frigorifiques. | Oublier que la liaison liquide porte la charge additionnelle et que la longueur maximale est limitée. |
| Multi-split | Une unité extérieure reliée à plusieurs unités intérieures indépendantes. | Mettre en service toutes les unités en même temps sans vérifier la puissance totale disponible. |
| DRV / VRV | Système à débit de fluide variable : une unité extérieure modulante alimente de nombreuses unités intérieures par détendeurs électroniques. | Le traiter comme un multi-split simple : la sélection, la longueur de tuyauterie et les paramètres sont spécifiques. |
| Groupe d'eau glacée | Machine produisant de l'eau froide (souvent 7 °C départ, 12 °C retour) envoyée vers des ventilo-convecteurs, dalles ou centrales. | Confondre température d'eau et température d'évaporation du fluide. |
| PAC air/air | Pompe à chaleur qui prélève de la chaleur dans l'air extérieur et la restitue dans l'air intérieur. | Croire qu'elle fonctionne encore correctement par grand froid sans dégivrage ni appoint. |
| PAC air/eau | Pompe à chaleur qui produit de l'eau chaude pour radiateurs, plancher chauffant ou ballon. | Dépasser la température d'eau maximale autorisée par le compresseur. |
| PAC eau/eau ou géothermique | Pompe à chaleur qui prélève la chaleur dans une nappe, un captage horizontal ou des sondes verticales. | Négliger le débit et la qualité de l'eau ou du fluide caloporteur. |
| Vanne 4 voies | Vanne qui inverse le sens de circulation du fluide pour passer du froid au chauffage. | La confondre avec une vanne de service ou une électrovanne de dégivrage. |
| Dégivrage | Séquence qui fait fondre le givre de l'évaporateur extérieur en inversant le cycle ou par gaz chaud. | Le déclencher manuellement sans comprendre pourquoi il s'enclenche trop souvent. |
| Loi d'eau | Courbe qui relie la température de départ d'eau à la température extérieure. | Régler une pente trop forte : surconsommation et inconfort. |
| Thermostat | Régulateur tout ou rien qui coupe et relance la machine selon une consigne et une hystérésis. | Régler une hystérésis trop faible : courts cycles et usure. |
| Inverter | Variation de la vitesse du compresseur pour adapter la puissance à la demande. | Interpréter une fréquence basse comme une panne : c'est souvent la régulation. |

La climatisation et la pompe à chaleur reposent sur le même cycle frigorifique. Ce qui change, c'est le sens du transfert de chaleur : en froid, l'unité intérieure évapore et l'unité extérieure condense ; en chaud, la vanne 4 voies inverse les rôles, l'unité extérieure évapore et l'unité intérieure condense. Le technicien de maintenance travaille surtout sur quatre leviers : la propreté des échangeurs, le débit d'air, la charge de fluide et les paramètres de régulation.

> **Sécurité** : intervention électrique réservée à une personne habilitée, après consignation et contrôle d'absence de tension. Ne jamais toucher au circuit frigorifique d'un A2L/A3 sans supprimer les sources d'ignition et vérifier la ventilation. Ne jamais dépasser la pression ou la température d'eau maximale de l'équipement.

## 7.1 Splits, multi-splits, DRV/VRV et groupes d'eau glacée

| Système | Composition | Usage typique | Points de contrôle en maintenance |
| --- | --- | --- | --- |
| Split mural | Unité intérieure murale + unité extérieure | Appartement, bureau, commerce | Filtre à air, batterie, condensats, propreté extérieure, SH/SC |
| Split gainable | Unité intérieure dans les combles ou faux plafond | Maison, local tertiaire | Filtres, courroie ou moteur si présent, gaines, condensats |
| Multi-split | Une extérieure, 2 à 5 intérieures | Logement, petits locaux | Charge globale, répartition, propreté de toutes les batteries |
| DRV / VRV | Une ou plusieurs extérieures, nombreuses intérieures, EEV | Tertiaire, hôtellerie | Codes défaut, communication, EEV, longueurs de tuyauterie |
| Groupe d'eau glacée | Compresseur(s), condenseur, évaporateur à plaques ou noyé, pompes | Climatisation centralisée, process | Températures d'eau, débit, propreté du condenseur, traitements d'eau |
| Ventilo-convecteurs | Batterie eau + ventilateur | Diffusion de l'eau glacée | Filtre, purge, vanne, condensats |
| Centrale de traitement d'air | Batteries eau ou froid direct, ventilateurs | Grands volumes, hôtels, industries | Filtres, débits, batteries, régulation |

**Critères d'implantation de l'unité extérieure.** Prévoir un dégagement suffisant pour l'air : ordre de grandeur 10 à 30 cm à l'arrière, 30 cm sur les côtés, 50 cm devant, et pas d'obstacle au-dessus du flux. Éviter l'exposition plein sud-ouest, les sources de chaleur (hotte, mur sombre), les feuilles, la neige, les projections d'eau et les zones de passage. Poser sur supports ou équerres avec silentblocs, à l'abri des vibrations de mur, en respectant les distances de sécurité électrique et les règles d'urbanisme et de bruit applicable. Pour un A2L/A3, respecter la charge maximale et les distances de sécurité définies par le constructeur.

**Évacuation des condensats.** La ligne doit avoir une pente régulière d'au moins 1 à 2 % vers l'évacuation, avec un siphon pour éviter les remontées d'air et les odeurs. Un tube qui remonte ou une pente insuffisante provoque un débordement. Prêter une attention particulière aux unités intérieures posées en faux plafond : un bac ou un détecteur de fuite est un plus. En pompe à chaleur, l'unité extérieure produit aussi des condensats et de l'eau de dégivrage : prévoir un écoulement libre et, en zone givrante, éviter que la glace ne bloque le support.

**Entretien courant d'un split.** Nettoyer ou remplacer les filtres toutes les 1 à 3 mois en usage normal, laver la batterie intérieure à l'eau douce et produit adapté, vérifier l'évacuation des condensats, aspirer ou peigner la batterie extérieure une à deux fois par an, contrôler les supports, les fixations, les liaisons électriques et l'isolation des liaisons frigorifiques. Un filtre colmaté fait baisser le débit d'air, givre l'évaporateur et fait monter la consommation.

## 7.2 Pompes à chaleur : types, inversion de cycle et dégivrage

| Type de PAC | Source de chaleur | Émetteur | COP chaud indicatif | Contraintes |
| --- | --- | --- | --- | --- |
| Air/air | Air extérieur | Soufflage d'air chaud | 3,0 à 4,5 | Rendement variable avec la température extérieure |
| Air/eau | Air extérieur | Plancher chauffant, radiateurs, ventilo-convecteurs | 2,8 à 4,2 | Limiter la température d'eau, gérer le dégivrage |
| Eau/eau | Nappe ou réseau d'eau | Plancher, radiateurs, ventilo-convecteurs | 4,0 à 5,5 | Qualité et débit d'eau, réglementation de prélèvement |
| Géothermique | Sol (captage horizontal ou sondes verticales) | Plancher chauffant, ventilo-convecteurs | 4,0 à 6,0 | Coût du captage, antigel, pression du circuit |
| Air/air réversible | Air extérieur | Soufflage été et hiver | 3,0 à 4,5 | Même unité pour chaud et froid, vanne 4 voies |

**Inversion de cycle.** En mode chauffage, la vanne 4 voies dirige la vapeur refoulée vers l'échangeur intérieur, qui devient condenseur, tandis que l'échangeur extérieur devient évaporateur. L'air soufflé à l'intérieur est chauffé ; l'air rejeté à l'extérieur est refroidi. Le rendement baisse quand l'écart de température augmente : par temps très froid, une résistance d'appoint ou un appoint hydraulique prend le relais. Le COP chaud vaut environ le COP froid + 1, ce qui explique qu'une PAC chauffage soit plus performante qu'un chauffage électrique direct.

**Dégivrage.** Par temps humide et froid (souvent entre −5 °C et 5 °C), l'humidité givre l'échangeur extérieur, qui devient évaporateur. Le régulateur déclenche périodiquement un dégivrage : arrêt ou inversion de cycle, ventilateur extérieur arrêté, vanne 4 voies commutée, éventuellement gaz chaud, pendant quelques minutes. L'eau de fonte s'écoule par le bas de l'unité. Ne pas s'inquiéter d'un dégivrage bref et régulier ; en revanche, un dégivrage toutes les 20 minutes, qui ne s'arrête jamais ou qui laisse une épaisse couche de glace, signale une sonde déplacée, une charge anormale, un débit d'air insuffisant ou un paramètre mal réglé. Ne jamais modifier les paramètres de dégivrage sans la notice constructeur.

**Points de contrôle d'une PAC en chauffage.** Vérifier le débit d'air intérieur (filtres, vitesse), la propreté de l'échangeur extérieur, l'absence de glace persistante, la température d'air soufflé, les températures d'eau départ/retour (PAC air/eau), l'absence de fuite, les codes défaut, le fonctionnement de la vanne 4 voies et la régulation. En hiver, le dégivrage peut modifier temporairement pressions et températures : interpréter les mesures avec prudence.

## 7.3 Régulation, dimensionnement indicatif et mise en service

| Dispositif | Rôle | Réglage de base | Erreur à éviter |
| --- | --- | --- | --- |
| Thermostat d'ambiance | Consigne et hystérésis | 24 à 26 °C en froid, hystérésis 1 à 2 K | Consigne trop basse, hystérésis trop faible |
| Inverter | Adapte la fréquence du compresseur | Régulation automatique, limitation de puissance si besoin | Vouloir forcer la fréquence maximale en permanence |
| Détendeur électronique | Ajuste la surchauffe | Pilotage automatique par le régulateur | Déplacer la sonde ou forcer une position |
| Vanne 3 voies | Mélange eau départ/retour selon la loi d'eau | Courbe réglée sur l'installation | Courbe trop raide ou sonde extérieure mal placée |
| Loi d'eau | Température d'eau en fonction de l'extérieur | Exemple : −5 °C → 35 °C ; 10 °C → 28 °C | Température d'eau trop haute : COP dégradé |
| Ballon tampon | Stocke l'énergie, évite les courts cycles | Volume selon constructeur | Ballon absent sur une petite installation mal régulée |
| Résistance d'appoint | Complète la PAC par grand froid | Enclenchement par le régulateur | Enclenchement permanent qui masque une panne |
| Horloge / programmation | Plages de confort et de réduit | Selon usage | Programmation contradictoire avec le thermostat |

**Dimensionnement indicatif.** Pour un logement, les déperditions de chauffage s'estiment par Φ = G × V × ΔT, avec G le coefficient de déperdition en W/(m³·K), V le volume chauffé et ΔT l'écart entre intérieur et extérieur de base. G vaut environ 0,4 à 0,8 W/(m³·K) pour une construction récente bien isolée, 1,0 à 1,5 pour une construction ancienne rénovée, 1,5 à 2,5 pour une maison ancienne non isolée. Exemple : maison de 100 m², 250 m³, G = 0,8, ΔT = 30 K : Φ = 0,8 × 250 × 30 = 6 000 W, soit 6 kW. En froid, les apports internes, le soleil et l'air neuf s'ajoutent : un ordre de grandeur courant est de 80 à 120 W/m² pour une pièce bien isolée, davantage avec de grandes surfaces vitrées. Ces calculs orientent le choix ; le bilan thermique complet et la sélection finale relèvent du concepteur.

**Implantation et mise en service.** Vérifier la stabilité du support, l'accessibilité aux filtres et aux vannes, le dégagement d'air, l'évacuation des condensats et la longueur des liaisons. Avant démarrage : contrôler l'étanchéité, le vide ou l'ouverture des vannes, le serrage électrique, l'isolation des liaisons, la terre, l'absence de court-circuit, la position des disjoncteurs. Mettre sous tension, choisir le mode, laisser stabiliser 15 à 30 min, puis relever les températures d'air entrée/sortie (écart indicatif de 8 à 12 K en froid comme en chaud), les pressions, la surchauffe, le sous-refroidissement, l'intensité, le bruit et l'évacuation des condensats. Régler la consigne, la vitesse de ventilateur et, pour une PAC air/eau, la courbe de loi d'eau selon la notice. Consigner les réglages et remettre le mode d'emploi.

### Installer un split pas à pas : de la pose au premier froid

C'est le chantier le plus fréquent du frigoriste : pose d'un split mural (ou d'un multi-split) avec liaison frigorifique pré-équipée ou à flareter. L'ordre des opérations évite de tout refaire.

| Étape | Gestes et contrôles | Erreur à éviter |
| --- | --- | --- |
| 1. Repérage et accord client | Valider l'emplacement de l'unité intérieure (hauteur, dégagement, soufflage) et de l'extérieure (dégagements d'air, support, bruit, voisinage), le tracé de la liaison et la sortie des condensats. | Poser avant d'avoir vérifié l'accessibilité des filtres et des vannes. |
| 2. Pose de l'unité intérieure | Plaque de montage à niveau, chevilles adaptées au support, passage de la gaine dans un fourreau avec pente extérieure. | Unité de travers : les condensats débordent. |
| 3. Pose de l'unité extérieure | Supports ou équerres solides, silentblocs, dégagements d'air respectés (ordre de grandeur 10–30 cm arrière, 30 cm côtés, 50 cm face), unité stable et accessible. | Support fixé dans un mur creux ou sur un point faible. |
| 4. Liaison frigorifique | Coupe d'équerre au coupe-tube, ébavurage, collet flare à 45° au couple indiqué (6,35 mm ≈ 14–18 N·m ; 9,52 mm ≈ 30–35 N·m ; 12,7 mm ≈ 45–55 N·m), cintrage avec rayon ≥ 3 à 5 fois le diamètre, isolation continue. | Flare fissuré, mal serré ou trop serré ; tube écrasé. |
| 5. Évacuation des condensats | Pente régulière de 1 à 2 %, siphon si le constructeur le prévoit, évacuation libre et vérifiée à l'eau. | Pente inverse ou tuyau remontant jusqu'à l'unité. |
| 6. Raccordement électrique | Alimentation dédiée protégée (disjoncteur et DDR selon la notice et la norme), câblage à l'identique du schéma constructeur, terre, serrage, repérage. | Alimentation sur une prise existante surchargée ; terre oubliée. |
| 7. Épreuve d'étanchéité | Mise sous azote sec via le manifold (pression ≤ PS et consigne constructeur), contrôle au détecteur de fuite et au produit moussant, correction thermique P2 = P1 × T2/T1. | Utiliser l'oxygène ou l'air comprimé ; dépasser la PS. |
| 8. Tirage au vide | Pompe à vide deux étages, vacuomètre, descente sous 500 microns, maintien 15 à 30 min, isolement et contrôle de la remontée. | Se fier à l'aiguille du manifold ; tirer le vide vannes fermées. |
| 9. Ouverture des vannes | Ouvrir les vannes de service en grand (clé adaptée), remettre les chapeaux, vérifier l'étanchéité des raccords de service. | Laisser une vanne à moitié ouverte ou sans chapeau. |
| 10. Charge complémentaire | Seulement si la liaison dépasse la longueur préchargée : calculer la charge par mètre (donnée constructeur, ex. 20 g/m en 9,52 mm), peser à la balance au gramme près. | Charger « au feeling » ou à la pression. |
| 11. Mise en service | Mettre sous tension, mode froid, consigne ≈ 25 °C, laisser stabiliser 15 min, relever air entrée/sortie (écart indicatif 8 à 12 K), BP/HP, SH/SC, intensité, condensats, bruit. | Conclure sans stabilisation ni relevé écrit. |
| 12. Remise au client | Essai des modes froid/chauffage si réversible, démonstration des filtres et de la télécommande, fiche de mise en service, garantie et notice. | Partir sans avoir expliqué le nettoyage des filtres. |

**Multi-split.** Une unité extérieure alimente plusieurs unités intérieures : vérifier la répartition des longueurs et la charge globale, ouvrir les vannes de chaque liaison, contrôler chaque unité intérieure une par une puis toutes ensemble, et veiller à ce que les unités non utilisées restent correctement raccordées et fermées. Ne jamais ajouter de charge sur une seule ligne sans tenir compte de la charge totale de l'installation.

**Courts cycles.** Un thermostat trop sensible, une unité surdimensionnée ou un débit d'air faible provoquent des démarrages et arrêts fréquents, mauvais pour le compresseur et le confort. Vérifier d'abord le débit d'air et la propreté, puis l'hystérésis et le paramétrage constructeur.

### Pannes fréquentes en climatisation et PAC

| Symptôme | Cause probable | Vérification | Action |
| --- | --- | --- | --- |
| Souffle peu froid ou peu chaud | Filtre colmaté, batterie sale, charge anormale, vanne 4 voies | Débit d'air, SH, SC, écart d'air entrée/sortie | Nettoyer, contrôler la charge et la vanne 4 voies |
| Givre sur l'unité intérieure | Débit d'air faible, filtre bouché, détendeur sous-alimenté | Filtre, vitesse ventilateur, SH | Nettoyer ou remplacer le filtre, contrôler le détendeur |
| Dégivrage permanent ou glace épaisse dehors | Sonde déplacée, débit d'air faible, charge anormale, paramètres | Position des sondes, notice, pressions | Remettre la sonde en place, suivre la notice, contrôler la charge |
| Écoulement d'eau à l'unité intérieure | Condensats bouchés, pente insuffisante, bac sale | Écoulement, siphon, propreté du bac | Nettoyer, rétablir la pente, vérifier le siphon |
| Unité extérieure bruyante | Support desserré, silentbloc usé, ventilateur, vibration de tôle | Serrage, jeu, rotation | Resserrer, remplacer silentbloc ou ventilateur |
| Disjonction ou code défaut | Court-circuit, moteur, variateur, sonde, surintensité | Code défaut dans la notice, isolement, intensités | Suivre l'arbre de diagnostic constructeur |
| PAC air/eau sans chauffage | Loi d'eau, vanne 3 voies, purge, pression d'eau, appoint | Températures départ/retour, pression, position vanne | Purger, rétablir la pression, corriger la loi d'eau |

**Checklist avant de quitter le chantier.** Filtres remis, capots et chapeaux de vanne en place, condensats évacués, supports serrés, réglages notés sur la fiche de mise en service, télécommande expliquée au client, emballages et chutes évacués, compte rendu signé. Pour une PAC, vérifier aussi la pression du circuit hydraulique, la position des vannes et l'absence de fuite au glycol.

## 7.4 TP 5 — Mettre en service et régler une climatisation ou une PAC

**Objectif** : mettre en service une unité de climatisation ou une PAC de formation, vérifier l'étanchéité et le vide, ouvrir les vannes, paramétrer le mode et la consigne, puis contrôler le fonctionnement en froid et en chauffage.

**Matériel** : split ou PAC de formation raccordé, manifold, thermomètres à pince ou sondes d'air, pince ampèremétrique, détecteur de fuite, vacuomètre, pompe à vide, clé dynamométrique, notice et télécommande, fiche de mise en service. EPI : lunettes, gants, chaussures de sécurité. L'accès électrique se fait sous la responsabilité d'une personne habilitée.

**Sécurité** : TP sur banc ou installation de formation encadrés. Consigner avant tout contrôle électrique. Ne pas ouvrir un circuit sous fluide, ne pas rejeter de fluide à l'atmosphère, ne pas toucher aux paramètres constructeur de pression ou de dégivrage sans consigne du formateur. Vérifier que l'unité extérieure est stable et que le condensat s'évacue correctement.

**Déroulé.**

1. Lire la notice et la plaque : fluide, charge, pression maximale, plage de fonctionnement, type de régulation.
2. Contrôler visuellement l'implantation : supports, dégagements d'air, stabilité, pente des condensats, propreté des batteries, état des liaisons et de l'isolation.
3. Vérifier l'étanchéité au détecteur, puis contrôler la valeur du vide ou l'état du circuit selon ce qui a été préparé par le formateur.
4. Ouvrir les vannes de service selon la procédure (chapeaux retirés, clé adaptée, recouper les tiges si nécessaire, remettre les chapeaux).
5. Mettre sous tension, sélectionner le mode froid, régler la consigne (par exemple 25 °C) et la vitesse de ventilateur ; attendre 15 min de stabilisation.
6. Relever la température d'air à l'entrée et à la sortie de l'unité intérieure, les pressions BP et HP, la surchauffe, le sous-refroidissement et l'intensité ; calculer l'écart d'air.
7. Vérifier l'évacuation des condensats et l'absence de vibration ou de bruit anormal.
8. Passer en mode chauffage, attendre la stabilisation, relever à nouveau l'écart d'air et les pressions ; pour une PAC air/eau, vérifier la loi d'eau et les températures départ/retour.
9. Si le formateur le demande, observer un cycle de dégivrage et noter sa durée et la reprise normale.
10. Consigner les réglages, les mesures et les observations sur la fiche de mise en service, puis remettre l'installation dans l'état convenu.

**Résultat attendu** : unité opérationnelle en froid et en chauffage, écart d'air entrée/sortie cohérent (ordre de grandeur 8 à 12 K), SH et SC dans les plages usuelles, condensats évacués, absence de fuite, paramètres notés. Critères de réussite : vannes ouvertes et chapeaux remis, mesures stables et reportées avec unités, écart d'air et intensités conformes aux valeurs attendues, dégivrage ou régulation observés sans anomalie, sécurité respectée.

**Corrigé détaillé : annexe E.**

## 7.5 À retenir

- Split, multi-split, DRV/VRV et groupes d'eau glacée relèvent du même cycle ; seuls le nombre d'unités, le mode de détente et la régulation changent.
- Unité extérieure : dégagements d'air suffisants (ordre de grandeur 10 à 30 cm arrière, 30 cm côtés, 50 cm face), supports stables, pas de source de chaleur ni de feuilles.
- Condensats : pente de 1 à 2 %, siphon, évacuation vérifiée ; l'unité extérieure d'une PAC produit aussi de l'eau de dégivrage.
- PAC en chauffage : la vanne 4 voies inverse le cycle, l'échangeur extérieur devient évaporateur et givre ; le dégivrage est automatique et bref.
- Régulation : thermostat avec hystérésis de 1 à 2 K, inverter, détendeur électronique, loi d'eau pour les PAC hydrauliques.
- Dimensionnement indicatif chauffage : Φ = G × V × ΔT, G de 0,4 à 2,5 W/(m³·K) selon l'isolation ; le bilan complet reste du ressort du concepteur.
- Mise en service : étanchéité, vide, ouverture des vannes, serrage électrique, stabilisation 15 à 30 min, relevé des écarts d'air, des pressions, de SH et SC.
- Ne jamais modifier les sécurités, la charge ou les paramètres de dégivrage sans notice et sans habilitation.
