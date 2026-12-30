# Module 6 — Diagnostic et dépannage

**Durée** : 7 h (méthode, pannes fréquentes et TP 4) · **Objectif** : conduire un diagnostic ordonné à partir des pressions, températures et mesures électriques, localiser une fuite et choisir l'action adaptée sans jamais improviser sur un circuit sous fluide.  
**Prérequis** : modules 1 à 5. TP sur bancs de formation encadrés ; récupération obligatoire avant toute ouverture.

## 6.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Diagnostic | Démarche qui relie un symptôme à une cause par des mesures et des hypothèses éliminées une à une. | Remplacer une pièce « au cas où » avant d'avoir mesuré. |
| Manque de charge | Quantité de fluide inférieure à la charge nominale, le plus souvent à cause d'une fuite. | Recharger sans rechercher la fuite : elle réapparaît en quelques semaines. |
| Surchauffe anormale | SH très supérieure ou très inférieure à la plage 4 à 8 K. | La confondre avec la température de refoulement ou avec l'écart à l'air ambiant. |
| Sous-refroidissement anormal | SC très supérieur ou très inférieur à la plage 4 à 8 K. | Interpréter SC bas comme une fuite sans vérifier le condenseur et la charge. |
| Fuite | Perte de fluide par un joint, un flare, un brasage, une batterie ou une vanne. | Chercher uniquement au détecteur sans contrôler les traces d'huile et les points connus. |
| Givre | Cristaux de glace sur une conduite ou une batterie, signe d'une température locale inférieure à 0 °C. | Croire que tout givre est normal : le givre en aval d'un filtre signale une restriction. |
| Encrassement | Dépôt de poussière, de graisse ou de calcaire sur un échangeur. | Nettoyer la batterie sans vérifier le débit d'air et le ventilateur. |
| Incondensables | Gaz non condensables (air, azote) piégés dans le circuit. | Les oublier devant une HP haute avec sous-refroidissement élevé. |
| Humidité | Eau présente dans le circuit, souvent liée à un vide insuffisant. | Charger sans tirage au vide ou sans changer le filtre déshydrateur après ouverture. |
| Acidité | Formée par la décomposition de l'huile et du fluide en présence d'humidité, elle attaque le compresseur. | Se contenter de remplacer le fluide sans traiter l'huile et les filtres. |
| Point de contrôle | Mesure de référence à un endroit précis, prise dans des conditions stables. | Comparer des mesures prises à des régimes différents. |

Un dépannage réussi suit toujours le même ordre : écouter le client, regarder la machine, mesurer sans intervenir, comparer aux valeurs attendues, formuler une hypothèse, tester l'hypothèse la moins coûteuse, réparer, puis vérifier que le fonctionnement est revenu conforme. Sauter une étape fait perdre du temps et parfois détruit un compresseur. Le bon réflexe est de toujours croiser **deux mesures** : une pression ne signifie rien sans la température correspondante, et une surchauffe ne signifie rien sans le sous-refroidissement.

> **Sécurité** : avant toute intervention, consigner l'énergie électrique, récupérer le fluide si le circuit doit être ouvert, ventiler si le local est petit et porter les EPI. Ne jamais shunter un pressostat, une protection thermique ou une sonde de sécurité. En présence de A2L/A3, supprimer toute source d'ignition et utiliser un détecteur adapté.

## 6.1 Méthode de diagnostic et outillage

**Les sept étapes du diagnostic.**

1. **Écouter et questionner** : depuis quand, quels symptômes, quelles interventions récentes, quelle météo, quel usage. Noter les dires du client sans les prendre pour des conclusions.
2. **Observer** : propreté des échangeurs, givre, traces d'huile, fils débranchés, code d'erreur, bruit, vibration, position des vannes.
3. **Sécuriser et mesurer à l'état stable** : température ambiante, BP, HP, températures d'aspiration, de refoulement, de liquide, air entrée/sortie, tension, intensité.
4. **Calculer** : pressions absolues, températures de saturation, SH, SC, approche condenseur et évaporateur, puissance électrique.
5. **Comparer** aux valeurs nominales, aux plages usuelles et à l'historique de la machine.
6. **Hypothèse et test** : choisir le test le plus simple et le moins destructif ; un seul changement à la fois.
7. **Réparer, vérifier, tracer** : recharge pesée, tirage au vide si ouverture, contrôle d'étanchéité, remise en service, compte rendu.

| Outil | Ce qu'il mesure | Bon usage | Piège fréquent |
| --- | --- | --- | --- |
| Manifold analogique ou numérique | BP et HP relatives | Flexibles purgés, vannes fermées, bon fluide sélectionné | Lire une table absolue sans convertir ; erreur de ±0,5 bar |
| Thermomètre à pince | Températures de tubes | Tube nu, sonde isolée, stabilisation 1 à 2 min | Mesurer dans l'air ou sur un tube givré |
| Pince ampèremétrique | Intensité absorbée | Une phase à la fois, comparer à la plaque | Oublier le cos φ ou une phase |
| Multimètre | Tension, continuité, résistance, capacité | Couper et décharger avant mesure de résistance | Mesurer sous tension sur un mode ohmètre |
| Mégohmmètre | Isolement du moteur | Bornes déconnectées, tension d'essai adaptée | Conclure sur un moteur encore chaud ou humide |
| Détecteur de fuite électronique | Concentration de fluide dans l'air | Vérifier en air propre, sensibilité adaptée au fluide | Passer trop vite, tester dans un courant d'air |
| Vacuomètre | Vide en microns | Port non utilisé, pompe en marche | Se fier au manifold |
| Balance | Masse de fluide chargé ou récupéré | Bouteille posée, tare, zéro avant charge | Charger « à la pression » |
| Caméra thermique | Répartition des températures | Comparer des zones analogues | Confondre reflet et température réelle |
| Produit moussant | Fuites visibles | Appliquer sur joints et raccords propres | Laisser le produit sécher sur les contacts électriques |
| Détecteur de gaz A2L/A3 | Concentration et alarme | Vérifier avant et pendant l'intervention | Utiliser un détecteur non adapté au fluide |

**Outillage complémentaire** : pompe à vide, station de récupération, bouteilles agréées, clés dynamométriques, manomètres de contrôle, mètre ruban, lampe, miroir, appareil photo pour le dossier. Un bon diagnostic se documente : photos avant/après, relevés horodatés, référence de pièce remplacée.

## 6.2 Tableau de diagnostic : pressions, surchauffe et sous-refroidissement

| Symptôme | Cause probable | Vérification | Action |
| --- | --- | --- | --- |
| HP trop haute | Condenseur encrassé, ventilateur faible, air chaud, charge excessive, incondensables | T_cond − T_air > 15 K, SC, propreté batterie | Nettoyer, vérifier ventilateur et débit d'air, contrôler la charge par pesée |
| HP trop basse | Manque de charge, fuite, compresseur usé, ambiance très froide | BP basse, SC bas, recherche de fuite, intensité | Localiser la fuite, réparer, tirer au vide puis recharger |
| BP trop haute | Charge excessive, détendeur trop ouvert, évaporateur surchargé, porte ouverte, débit d'air trop fort | SH basse, SC élevé, charge pesée | Ajuster la charge ou le détendeur ; corriger l'usage ou le débit d'air |
| BP trop basse | Manque de charge, fuite, filtre ou capillaire bouché, détendeur fermé, évaporateur givré, débit d'air faible | SH haute, givre, différence de température avant/après filtre | Après diagnostic : réparer la fuite ou remplacer le filtre ou le détendeur |
| Surchauffe très haute (> 12 K) | Manque de charge, détendeur sous-alimenté, bulbe déchargé, filtre colmaté | SC, état du filtre, position du bulbe | Rechercher la fuite ou remplacer le filtre ; ne pas ouvrir le détendeur à l'aveugle |
| Surchauffe trop basse (< 2 K) | Charge excessive, détendeur trop ouvert, retour de liquide | SC, intensité, givre sur l'aspiration | Réduire la charge par récupération ou corriger le détendeur |
| Sous-refroidissement bas (< 3 K) | Manque de charge, fuite, condenseur trop froid, forte charge thermique | Recherche de fuite, HP, débit d'air | Traiter la cause avant tout appoint |
| Sous-refroidissement haut (> 10 K) | Charge excessive, ligne liquide étranglée, incondensables | HP, température de liquide, historique de charge | Récupérer et peser ; purger les incondensables par un professionnel |
| Givre sur le filtre ou le capillaire | Filtre colmaté, capillaire bouché, humidité | Froid en aval, BP basse, SH haute | Récupérer, remplacer le filtre, tirer au vide |
| Givre sur l'évaporateur | Ventilateur HS, filtre à air colmaté, dégivrage HS, sonde déplacée | Débit d'air, résistance et sonde de dégivrage | Nettoyer, remplacer le ventilateur ou la sonde |
| Givre sur l'aspiration jusqu'au compresseur | Charge excessive, détendeur trop ouvert, retour de liquide | SH nulle ou très basse, SC élevé | Arrêter, récupérer l'excédent, corriger le détendeur |
| Givre localisé au détendeur | Détendeur bouché ou sous-alimenté, humidité | SH haute, BP basse | Récupérer, remplacer le filtre, contrôler le détendeur |
| Manuel de la machine : code défaut | Sonde, variateur, communication, débit | Lire le code dans la notice, contrôler la sonde concernée | Suivre l'arbre de diagnostic constructeur |

**Méthode de calcul rapide sur le terrain.** Convertir BP et HP en absolu (+1,013 bar), lire les températures de saturation dans la table ou l'application du fluide. Calculer SH = T_asp − T_sat(BP) et SC = T_sat(HP) − T_liq. Exemple : R-410A, BP 7,5 bar relatifs (8,5 bar absolus, soit environ 2,5 °C), aspiration 12 °C : SH = 9,5 K. HP 22 bar relatifs (23 bar absolus, soit environ 38 °C), liquide 40 °C : SC = −2 K. Lecture : surchauffe élevée et sous-refroidissement négatif, donc manque de charge ou détendeur sous-alimenté ; vérifier d'abord l'étanchéité et le filtre.

**Recherche de fuite.** Procéder du plus probable au moins probable : raccords flare, vannes de service et chapeaux, bagues de presse-étoupe, brasures, collecteurs de batterie, capteurs et pressostats, points de frottement. Utiliser d'abord le détecteur électronique en balayant lentement, sonde près des points bas (les fluides sont plus lourds que l'air), dans un local sans courant d'air. Confirmer au produit moussant sur les raccords accessibles ou à l'azote sous pression pour les parties cachées. Un détecteur qui sonne partout doit d'abord être vérifié en air propre ou remplacé : ne jamais conclure sur une alarme unique. Après réparation : épreuve à l'azote, tirage au vide, charge pesée, puis contrôle d'étanchéité final.

**Manque de charge : la règle.** On ne recharge jamais une machine sans avoir trouvé et réparé la fuite, sauf dépannage provisoire autorisé et documenté. La recharge se fait par pesée, après tirage au vide si le circuit a été ouvert. Ajouter du fluide « pour voir » masque la fuite, surcharge la machine et fausse tous les diagnostics ultérieurs.

## 6.3 Pannes électriques, mécaniques, bruit et contamination

| Symptôme | Cause probable | Vérification | Action |
| --- | --- | --- | --- |
| Aucun démarrage, aucun bruit | Absence d'alimentation, disjoncteur, fusible, thermostat, protection ouverte | Tension aux bornes, continuité des protections | Rétablir après avoir identifié l'origine du déclenchement |
| Bourdonnement, pas de démarrage | Condensateur HS, tension trop basse, rotor bloqué, relais de démarrage | Capacité, tension, résistances des enroulements | Remplacer le condensateur ou déclarer le compresseur bloqué |
| Disjonction dès le démarrage | Court-circuit, moteur à la masse, câble abîmé | Isolement au mégohmmètre, résistances | Isoler le défaut, remplacer le moteur ou le câble |
| Déclenchement après quelques minutes | HP haute, surchauffe, protection mal dimensionnée, ventilateur faible | HP, intensité, température de carter, débit d'air | Traiter la cause thermique avant de remplacer la protection |
| Compresseur tourne mais pas de froid | Clapets usés, manque de charge, détendeur bloqué | BP, HP, SH, SC, intensité | Confirmer par mesures avant tout remplacement |
| Intensité déséquilibrée (triphasé) | Phase coupée, enroulement défectueux, tension asymétrique | Tension et courant par phase | Couper, contrôler le moteur et l'alimentation |
| Bruit de liquide (clapotis, cognement) | Retour de liquide, SH trop basse, charge excessive | SH, SC, givre sur l'aspiration | Arrêter, corriger la charge ou le détendeur |
| Bruit métallique interne | Clapets, roulement, pièce desserrée dans le compresseur | Localisation à l'écoute, vibration | Arrêter, faire expertiser le compresseur |
| Vibration anormale, bruit de tôle | Supports desserrés, silentblocs usés, panneau mal fixé | Contrôle visuel et tactile, serrage | Resserrer, remplacer les silentblocs |
| Bruit de ventilateur | Pale cassée, roulement, corps étranger | Rotation manuelle hors tension, jeu | Nettoyer, remplacer la pale ou le moteur |
| Huile noire, odeur âcre, traces de cuivrage | Acidité, humidité, surchauffe prolongée | Test d'acidité de l'huile, aspect du filtre | Récupérer, remplacer filtres et huile, rechercher la cause |
| Givre au détendeur, BP instable | Humidité dans le circuit | Historique de tirage au vide, indicateur d'humidité | Récupérer, remplacer le filtre, tirer au vide, ne jamais ajouter d'additif sans avis constructeur |
| Fuite récurrente au même endroit | Vibration, serrage insuffisant, brasage poreux, matériau incompatible | Aspect du joint, couple, propreté | Réparer durablement : brasure, nouveau flare ou remplacement du raccord |

**Contrôle électrique : ordre conseillé.** Consigner, attendre la décharge des condensateurs, vérifier la tension d'alimentation et l'équilibre des phases, contrôler disjoncteurs, fusibles et contacteurs, puis condensateurs, puis enroulements et isolement. Pour un moteur inverter, couper le variateur et respecter un temps d'attente avant intervention ; lire les codes défaut dans la documentation constructeur et ne jamais ouvrir le module sous tension.

**Humidité et acidité : que faire ?** En présence d'eau dans le circuit (glace au détendeur, indicateur d'humidité jaune, huile trouble), l'action est lourde : récupérer le fluide, remplacer le filtre déshydrateur, vérifier l'absence de fuite d'eau, tirer au vide longuement, charger. Si l'huile est acide ou noire, un rinçage à l'azote et un changement d'huile sont nécessaires ; sur un petit compresseur hermétique, le remplacement peut être la seule solution économique. Ne jamais « réparer » une acidité avec un additif ou un sécheur chimique sans avis du constructeur.

## 6.4 TP 4 — Diagnostiquer une surchauffe, un sous-refroidissement et une fuite

**Objectif** : sur un banc préparé par le formateur avec un ou plusieurs défauts (charge insuffisante, fuite localisée, filtre partiellement colmaté, excès de charge), conduire la démarche complète, calculer SH et SC, localiser la fuite et proposer l'action adaptée.

**Matériel** : banc frigorifique de formation avec défaut préparé, manifold, thermomètre à pince, pince ampèremétrique, détecteur de fuite électronique, produit moussant, table de saturation, fiche de diagnostic, chiffon isolant, EPI. Une bouteille de récupération et une station sont disponibles sur le banc pour l'après-diagnostic, sous contrôle du formateur.

**Sécurité** : TP sur banc de formation encadré. Le formateur seul a préparé le défaut et validé l'état du banc. Aucune réparation, aucun appoint de fluide, aucun rejet à l'atmosphère sans son accord. Lunettes et gants. Supprimer toute flamme et toute source d'ignition à proximité. Signaler toute odeur ou fuite.

**Déroulé.**

1. Lire la fiche d'incident rédigée par le formateur et noter les symptômes annoncés sans formuler de conclusion.
2. Inspecter le banc : propreté des échangeurs, givre, traces d'huile, état des flexibles et des vannes, affichage éventuel.
3. Mettre le banc en régime stable selon la procédure ; noter la température ambiante et la consigne.
4. Relever BP et HP relatives, les convertir en absolu, lire les températures de saturation, relever les températures d'aspiration, de refoulement, de liquide et de l'air entrée/sortie de chaque échangeur.
5. Calculer SH, SC, approche condenseur et évaporateur, puis compléter le tableau « symptôme → cause probable → vérification ».
6. Formuler deux hypothèses classées par probabilité et choisir le test le moins coûteux pour les départager.
7. Rechercher la fuite au détecteur électronique en balayant lentement chaque raccord, vanne et brasure, puis confirmer au produit moussant sur les points repérés.
8. Conclure : localisation de la fuite ou du défaut, cause retenue, action proposée (réparation, remplacement du filtre, récupération et charge pesée, tirage au vide), mesures de vérification après réparation.
9. Présenter oralement la démarche au formateur en trois minutes : faits mesurés, hypothèses écartées, décision.

**Résultat attendu** : fiche de diagnostic renseignée avec valeurs et unités, calculs de SH et SC justes, fuite localisée avec méthode de confirmation, action proposée cohérente et sécurisée. Critères de réussite : mesures prises au bon endroit et stabilisées, conclusion appuyée sur au moins deux mesures concordantes, aucune intervention non autorisée, fuite effectivement détectée à l'endroit préparé, capacité à justifier pourquoi les autres hypothèses ont été écartées.

**Corrigé détaillé : annexe E.**

## 6.5 À retenir

- Méthode : écouter, observer, sécuriser, mesurer à l'état stable, calculer, comparer, tester une hypothèse à la fois, réparer, vérifier, tracer.
- Toujours croiser deux mesures : SH + SC, pressions + températures, intensité + pressions.
- HP haute : condenseur, ventilateur, air chaud, charge excessive, incondensables. HP basse : manque de charge, fuite, compresseur usé.
- BP haute : charge excessive, détendeur trop ouvert, charge thermique. BP basse : manque de charge, fuite, filtre ou capillaire bouché, givre, débit d'air faible.
- SH très haute (> 12 K) et SC bas : manque de charge, fuite ou alimentation insuffisante. SH basse : excès de charge ou détendeur trop ouvert.
- Givre en aval du filtre = restriction ; givre sur l'évaporateur = débit d'air ou dégivrage ; givre sur l'aspiration = retour de liquide.
- Fuite : détecteur électronique vérifié en air propre, balayage lent, confirmation au produit moussant ; réparer puis épreuve, vide, charge pesée.
- Jamais de recharge sans recherche de fuite, jamais de shunt d'une sécurité, jamais de rejet à l'atmosphère ; récupération obligatoire avant toute ouverture.
