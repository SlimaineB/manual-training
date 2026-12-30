# Module 3 — Alimentation en eau froide

**Durée** : 3 h 30 (dont 1 h 30 de TP) · **Objectif** : identifier les organes d'une alimentation en eau froide, choisir les diamètres, poser dans les règles et réussir l'épreuve d'étanchéité.
**Prérequis** : modules 1 et 2 ; savoir couper, calibrer et sertir un PER ou un multicouche.

## 3.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
|---|---|---|
| Branchement d'eau | Canalisation enterrée reliant le réseau public au compteur, généralement en PEHD, posée par le distributeur ou une entreprise agréée. | Vouloir la modifier soi-même : toute intervention en amont du compteur relève du distributeur. |
| Compteur d'eau | Appareil de mesure du volume consommé, avec un index et souvent un détecteur de fuite (petite roue ou aiguille). | Croire que le compteur appartient au client : il est entretenu par le distributeur, mais doit rester accessible. |
| Vanne d'arrêt | Robinet à quart de tour ou vanne à opercule qui coupe toute l'eau du logement ou d'une branche. | La laisser bloquée ou inaccessible : en cas de fuite, on perd de précieuses minutes. |
| Clapet anti-retour | Pièce qui n'autorise l'écoulement que dans un sens et s'oppose à un reflux. | Le considérer comme une protection universelle contre le retour d'eau : il ne protège pas du siphonnage. |
| Réducteur de pression | Appareil qui abaisse une pression d'entrée élevée et la stabilise en aval (souvent 2,5 à 3 bar). | Le régler trop bas : mitigeurs et machines manquent de pression ; trop haut : ballons et flexibles souffrent. |
| Filtre à eau | Cartouche (souvent 50 à 100 µm) qui retient sable et particules avant la distribution et les appareils. | Oublier de le nettoyer : perte de débit et dégâts sur les électrovannes. |
| Surpresseur | Pompe qui augmente la pression quand le réseau est insuffisant, avec souvent un petit vase d'expansion. | Le poser sans calcul : il peut aspirer le réseau public et créer un risque de contamination. |
| Nourrice / collecteur | Tube ou profilé avec plusieurs départs, chaque appareil ayant sa propre ligne et son robinet d'arrêt. | Tout raccorder en série par des tés : difficile d'isoler une fuite et d'équilibrer les débits. |
| Débit probable | Débit retenu pour le dimensionnement après application d'un coefficient de simultanéité aux appareils. | Additionner tous les appareils comme s'ils fonctionnaient ensemble : on surdimensionne le tube et on sous-estime la pression. |
| Épreuve d'étanchéité | Essai sous pression du réseau terminé, avant fermeture des saignées, avec relevé de pression et de durée. | La sauter ou la faire « à l'œil » : une fuite encastrée coûte dix fois plus cher à réparer. |

Une alimentation en eau froide se lit comme une chaîne : réseau public, branchement, compteur, vanne, clapet, filtre, réducteur, distribution, nourrice, appareils. Chaque organe a un rôle de sécurité ou de confort, et chacun doit rester accessible. Le travail du plombier consiste à ne pas casser cette chaîne : ni par un diamètre trop petit, ni par une liaison contaminante, ni par une pose encastrée sans protection contre le gel ou sans essai.

> **Sécurité** : avant toute ouverture, couper la vanne d'arrêt, dépressuriser à un robinet d'eau froide, vérifier l'absence d'eau chaude. Un clapet ou un dispositif de protection contre le retour d'eau conforme à la NF EN 1717 est obligatoire dès qu'un appareil peut refouler ou aspirer (arrosage, chaudière, adoucisseur, piscine).

## 3.1 Du compteur au robinet : les organes à connaître

```text
 réseau public ---> [branchement PEHD] ---> [compteur] ---> [vanne d'arrêt]
                                                               |
     +---------------------------------------------------------+
     |
     v
 [clapet anti-retour] -> [filtre] -> [réducteur 2,5-3 bar] -> [disconnecteur si risque]
                                                                      |
                                                                      v
                                              [nourrice] --> départs appareils (EF et EC)
```

| Organe | Rôle | Point de contrôle | Panne typique |
|---|---|---|---|
| Branchement PEHD | Amener l'eau sous pression depuis le réseau | Fuite, affaissement, gel en partie aérienne | Pression faible, compteur qui tourne sans usage |
| Compteur | Mesurer la consommation et détecter une fuite | Index lisible, regard accessible, pas de condensation anormale | Fuite après compteur : l'index tourne robinets fermés |
| Vanne d'arrêt | Couper l'eau du logement ou d'une branche | Manœuvrable à la main, sans effort excessif | Bloquée, fuit à la tige, ne ferme plus à fond |
| Clapet anti-retour | Empêcher le reflux vers l'amont | Sens de pose (flèche), clapet mobile, pas de dépôt | Claquement, retour d'eau tiède, fuite permanente |
| Filtre | Retenir sable et particules | Cartouche propre, joints en place, vidange accessible | Baisse de débit, eau trouble, électrovannes encrassées |
| Réducteur | Stabiliser la pression aval | Réglage entre 2,5 et 3 bar à l'arrêt, avec de l'eau qui coule | Pression qui monte à l'arrêt (fuite interne), sifflement |
| Disconnecteur (BA/CA) | Protéger l'eau potable d'un retour de catégorie 3 à 4 | Orifice de fuite visible, évacuation libre, hors gel | Goutte permanente, non-conformité si supprimé |
| Nourrice | Distribuer séparément chaque appareil | Un départ = un appareil = un robinet d'arrêt | Départs mal repérés, robinets bloqués |
| Robinet d'arrêt d'appareil | Isoler un appareil sans couper tout le logement | Accessible, quart de tour, repère EF/EC | Fuite au presse-étoupe, robinet arraché |

**Méthode de diagnostic « pression faible » (dans l'ordre) :** lire la pression au manomètre après le compteur, puis après le filtre et après le réducteur. Si la pression chute avant le filtre : réseau ou branchement ; entre filtre et réducteur : filtre colmaté ; après le réducteur : réglage trop bas ou appareil défaillant ; seulement aux étages hauts : diamètre ou pertes de charge. Si la pression dépasse 4 bar à l'arrêt et que le groupe de sécurité du chauffe-eau goutte, le réducteur est souvent en cause ou absent.

**Quand appeler le distributeur ou un professionnel :** compteur qui tourne sans consommation après fermeture de la vanne d'arrêt (fuite sur le branchement), fuite en amont du compteur, compteur bloqué ou embué, travaux sur le branchement enterré. Ne jamais démonter le compteur soi-même.

## 3.2 Dimensionner vite et juste : débits indicatifs et diamètres

| Appareil | Débit indicatif (L/min) | Raccordement EF recommandé | Observation |
|---|---|---|---|
| Lavabo, lave-mains | 8 à 12 | Cuivre Ø 14 ou PER Ø 16 | Mousseur économiseur courant |
| Douche | 12 à 15 | Cuivre Ø 16 ou PER Ø 20 | 15 L/min pour un pommeau confortable |
| Baignoire | 20 à 24 | Cuivre Ø 16 à 22 ou PER Ø 20 à 25 | Débit élevé mais intermittents |
| Évier | 12 | Cuivre Ø 16 ou PER Ø 16 | Mitigeur avec mousseur |
| Lave-vaisselle | 10 à 12 | Cuivre Ø 14 ou PER Ø 16 | Raccordement sur eau froide en général |
| Lave-linge | 10 à 12 | Cuivre Ø 14 ou PER Ø 16 | Flexible d'origine avec entrée d'air |
| WC à réservoir | 8 à 10 | Cuivre Ø 12 ou PER Ø 16 | Remplissage court |
| Robinet de jardin | 15 à 18 | Cuivre Ø 16 ou PER Ø 20 | Disconnecteur obligatoire si tuyau utilisé |

**Méthode en 5 étapes, avec exemple :**

1. Lister les appareils d'un T3 : douche, baignoire, lavabo, lave-mains, évier, lave-linge, lave-vaisselle, WC, robinet de jardin.
2. Retenir les appareils susceptibles de fonctionner ensemble : douche 15 + lavabo 12 + WC 10 + évier 12 = 49 L/min. Les autres (baignoire, lave-linge, lave-vaisselle, jardin) sont probabilisés par un coefficient de simultanéité de 0,6 à 0,8.
3. Débit probable retenu pour la colonne : 49 + 0,6 × (20 + 12 + 12 + 18) = 49 + 37 = 86 L/min en pointe théorique ; en pratique on retient 35 à 45 L/min pour une colonne Ø 22 (di 20 mm), ce qui donne v = 1,9 à 2,4 m/s. Pour rester sous 2 m/s, passer à Ø 28 (di 25 mm) si le débit probable dépasse 37 L/min sur une longueur importante.
4. Choisir les diamètres : colonne Ø 22 pour 30 à 37 L/min, nourrice ou collecteur alimenté en Ø 22 à 28, départ douche Ø 16, départ lavabo Ø 14, WC Ø 12.
5. Vérifier les pertes : 20 m de Ø 22 à 1,9 m/s ≈ 0,5 à 0,6 bar avec les raccords ; si la pression disponible après réducteur est de 3 bar, il reste environ 2 bar au point le plus haut, acceptable. Sinon, augmenter la colonne ou déplacer le réducteur.

**Repères de pression et de vitesse :** réseau 2 à 4 bar ; après réducteur 2,5 à 3 bar ; minimum 1 à 1,5 bar aux appareils ; vitesse 0,5 à 2 m/s en distribution ; pertes admissibles 0,3 à 0,6 bar sur le trajet le plus défavorisé. Si ces repères ne sont pas tenus, ne pas « compenser » par une pompe sans vérifier le risque d'aspiration du réseau : un surpresseur se pose avec un clapet anti-retour et, si nécessaire, un disconnecteur adapté.

**Quand arrêter et appeler un professionnel :** réseau public sous 2 bar ou très variable, immeuble de plus de deux niveaux à alimenter, besoin d'un surpresseur ou d'un disconnecteur BA, branchement à créer ou à modifier.

## 3.3 Poser et protéger une alimentation : gel, accessibilité, traçage

**Gestes de pose (PER et multicouche) :**

1. Tracer le passage sur les murs et plafonds, en évitant les gaines électriques (écart minimal de quelques centimètres, jamais de tube d'eau dans la même gaine).
2. Mettre le tube sous gaine annelée dès qu'il est encastré ou dans une chape ; gaine continue de boîte à boîte, sans raccord noyé.
3. Fixer avec des colliers adaptés, espacés de 0,6 à 1,2 m en horizontal et de 1 à 1,5 m en vertical ; un collier de chaque côté des raccords.
4. Saignées et traversées : largeur et profondeur suffisantes pour la gaine, rebouchage au mortier ou plâtre après essai ; pas de raccord dans une saignée rebouchée sans regard accessible.
5. Raccorder les appareils sur la nourrice avec un robinet d'arrêt par départ, en repérant chaque ligne (EF bleu, EC rouge, étiquettes).
6. Prévoir l'accessibilité : vanne d'arrêt, filtre, réducteur, disconnecteur et raccords de ballon dans un regard ou une trappe démontable.

**Protection contre le gel.** Un tube exposé gèle dès que la température descend sous 0 °C et éclate souvent à la remise en eau. Règles pratiques : enterrer les canalisations sous la profondeur hors gel locale (ordre de grandeur : 0,6 à 1 m selon la région) ; calorifuger les tubes en local non chauffé, combles, garage, vide sanitaire ; ne jamais laisser un tube d'eau dans un mur extérieur non isolé ; fermer et vidanger les parties hors gel avant l'hiver, ou installer un traceur chauffant avec thermostat ; ouvrir les robinets extérieurs et purger les parties concernées. En cas de départ prolongé, fermer la vanne générale et vidanger par le point le plus bas.

**Traçage et documentation.** Pour chaque départ de nourrice, noter l'appareil desservi et coller une étiquette. Conserver un plan de l'installation réellement posée (photo avant fermeture, schéma avec diamètres et organes) ; c'est indispensable pour un dépannage ultérieur et pour l'entretien du filtre et du réducteur.

**Checklist avant fermeture des saignées :**

- Tous les raccords sont accessibles ou dans une trappe prévue.
- Les tubes sont sous gaine, fixés, sans pli ni coude serré.
- Les rainures ne coupent pas les gaines électriques et respectent les distances.
- La vanne d'arrêt, le filtre et le réducteur sont manœuvrables.
- L'épreuve d'étanchéité est réussie et consignée (pression, durée, heure, opérateur).

## 3.4 Épreuves d'étanchéité et mise en service

**Principe.** L'essai se fait sur le réseau terminé, appareils raccordés ou départs bouchonnés, avant rebouchage et avant pose des revêtements. Les valeurs exactes dépendent du matériau, de la température et de la version en vigueur de la NF EN 806-4 et du DTU 60.1 ; les ordres de grandeur suivants servent de repère de chantier.

| Étape | Repère courant | Observation |
|---|---|---|
| Pression d'essai | 1,5 fois la pression maximale de service, sans dépasser la pression admissible des composants | Pour un réseau domestique à 4 bar : essai souvent à 6 à 10 bar selon le matériau et la notice |
| Fluide | Eau (essai hydraulique) | L'essai à l'air comprimé stocke de l'énergie : réservé à un opérateur formé, avec pression limitée et zone balisée |
| Durée | Au moins 30 minutes après stabilisation | Certains matériaux plastiques exigent un délai plus long ou une correction de température |
| Lecture | Manomètre enregistreur ou relevé à l'heure, à la fin | Une baisse faible peut venir d'une variation de température ; l'expliquer avant de conclure |
| Contrôle | Inspection visuelle de tous les raccords accessibles | Palper autour des sertissages, essuyer, observer |

**Procédure pas à pas :**

1. Fermer toutes les vannes de départ, bouchonner les départs non raccordés, retirer les appareils sensibles si leur pression admissible est inférieure à celle de l'essai.
2. Remplir lentement à l'eau par le point le plus bas, purger l'air par un point haut jusqu'à écoulement continu.
3. Monter en pression avec la pompe d'épreuve, sans dépasser la valeur retenue ; noter l'heure et la pression.
4. Attendre 30 minutes, relever la pression, corriger la lecture si la température a varié, inspecter tous les raccords.
5. Si la pression chute de façon anormale : dépressuriser, chercher le point humide, réparer ou remplacer le raccord, recommencer l'essai depuis le début. Jamais de serrage d'un raccord sous pression.
6. Si l'essai est satisfaisant : dépressuriser partiellement pour le rinçage, ouvrir les robinets, laisser couler à l'eau froide jusqu'à disparition de la turbidité, contrôler l'absence de fuite aux départs.
7. Consigner le résultat (schéma, pressions, durée, opérateur, date) et refermer les saignées.

**Mise en service et sécurité sanitaire.** Rincer chaque appareil, vérifier le débit au point le plus éloigné, la pression dynamique, l'absence de bruit et l'étanchéité des flexibles. Si le réseau est resté ouvert longtemps ou a été souillé, désinfecter selon une procédure validée (chloration, temps de contact, rinçage, contrôle) avant remise en consommation. Vérifier le bon fonctionnement du clapet ou disconnecteur éventuel.

**Quand appeler un professionnel :** réseau sous pression avec essai impossible, fuite récurrente sur raccord encastré, suspicion de contamination, pose d'un disconnecteur BA ou d'un surpresseur, modification du branchement.

## 3.5 TP 3 — Dimensionner et installer une alimentation en eau froide

**Objectif** : dimensionner et réaliser sur plateau pédagogique une alimentation en eau froide pour trois appareils (lavabo, douche, WC), avec nourrice, robinets d'arrêt et épreuve d'étanchéité.

**Matériel** : plan du plateau avec cotes, tubes PER Ø 16 et Ø 20 (ou multicouche), gaine annelée, nourrice 3 ou 4 départs avec robinets d'arrêt, coudes, tés, raccords à sertir, pince à sertir et mâchoires, calibreur, coupe-tube, colliers et rail, pompe d'épreuve manuelle, manomètre 0 à 16 bar, bouchons, collets de test, mètre, crayon, niveau, étiquettes, seau, chiffons, EPI.

**Sécurité** : plateau pédagogique hors service, pas de raccordement au réseau réel ; essai à l'eau uniquement, pression limitée à 10 bar, dépressurisation avant démontage ; gants et lunettes pour la coupe et le sertissage ; sol essuyé.

**Étapes**

1. Relever le plan et calculer le débit probable des trois appareils : lavabo 12 + douche 15 + WC 10 = 37 L/min en pointe ; avec simultanéité 0,7, retenir environ 26 L/min.
2. Choisir les diamètres : nourrice et tronc commun en PER Ø 20 (di 16, débit max conseillé 24 L/min, donc accepter 26 L/min en pointe ou passer en Ø 25), départs lavabo et WC en Ø 16, départ douche en Ø 16 ou 20 ; justifier par écrit.
3. Tracer le tracé sur le plateau : tronc commun, emplacement de la nourrice, quatre départs, robinets d'arrêt accessibles.
4. Couper et calibrer les tubes aux cotes ; mettre sous gaine la partie encastrée ; fixer les colliers.
5. Assembler le tronc et la nourrice, puis les départs ; sertir selon le système, contrôler au gabarit go/no-go, marquer les sertissages.
6. Fermer les départs par des bouchons ou des robinets d'arrêt fermés, raccorder la pompe d'épreuve et le manomètre en queue de réseau.
7. Remplir, purger, monter à 10 bar (ou à la pression d'essai fixée par l'encadrant), noter l'heure et la pression.
8. Après 30 minutes, relever la pression, inspecter tous les raccords ; corriger une éventuelle fuite en remplaçant le raccord, puis refaire l'essai.
9. Dépressuriser, ouvrir les robinets un à un, vérifier le débit et l'absence de fuite, étiqueter chaque départ.
10. Consigner les résultats sur la fiche d'essai et ranger le plateau.

**Résultats attendus et critères de réussite**

| Contrôle | Critère |
|---|---|
| Calcul de débit | Somme des débits, coefficient de simultanéité et débit probable justifiés |
| Choix des diamètres | Vitesse inférieure ou égale à 2 m/s au tronc, diamètres cohérents avec les appareils |
| Pose | Tubes sous gaine, colliers réguliers, pas de pli, robinets accessibles, repérage EF lisible |
| Sertissages | Bagues au bon endroit, go/no-go conforme, marquage présent |
| Épreuve | Aucune baisse significative après 30 minutes, aucun suintement, fiche d'essai remplie |
| Mise en service | Chaque départ coule correctement, étanchéité des robinets vérifiée |

Réussite : l'installation tient la pression, le tableau de dimensionnement et la fiche d'essai sont complets, la vitesse est calculée et inférieure à 2 m/s, le plateau est propre et dépressurisé. Corrigé détaillé : annexe E.

## 3.6 À retenir

- Chaîne d'eau froide : branchement, compteur, vanne d'arrêt, clapet, filtre, réducteur, disconnecteur si risque, nourrice, robinets d'appareil.
- Pression : réseau 2 à 4 bar, aval du réducteur 2,5 à 3 bar, minimum 1 à 1,5 bar aux appareils ; vitesses de 0,5 à 2 m/s.
- Débits indicatifs : lavabo 12, douche 15, baignoire 20 à 24, évier 12, lave-linge et lave-vaisselle 10 à 12, WC 8 à 10, jardin 15 à 18 L/min.
- Colonne Ø 22 (di 20) pour environ 30 à 37 L/min ; au-delà, Ø 28 ou réduction du débit probable par la simultanéité.
- Poser sous gaine en encastré, colliers réguliers, aucun raccord noyé, organes accessibles, départs étiquetés.
- Gel : profondeur hors gel, calorifugeage, vidange ou traceur ; jamais de tube d'eau exposé sans protection.
- Épreuve d'étanchéité avant rebouchage : environ 1,5 fois la pression de service, au moins 30 minutes, à l'eau, avec relevé et fiche signée.
- Eau potable : disconnecteur ou coupure physique dès qu'un appareil peut refouler ou aspirer ; en cas de doute, désinfecter et faire contrôler.
