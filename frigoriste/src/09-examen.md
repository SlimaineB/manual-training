# Examen final — Froid & climatisation en pratique

**Durée** : 2 h · **Barème** : 100 points · **Seuil de réussite** : 70/100.
**Matériel autorisé** : calculatrice, règle, feuille de brouillon. Les tables de saturation et le formulaire sont fournis en annexe D. Toute réponse doit indiquer la formule, le calcul et l'unité.
**Conditions** : examen blanc sans le cours ni Internet. Les valeurs de pression sont des ordres de grandeur pédagogiques : sur une machine réelle, se référer à la table du fluide et à la plaque.

> **Rappel réglementaire** : la manipulation des fluides frigorigènes (récupération, charge, brasage sur circuit) est réservée aux titulaires de l'attestation d'aptitude en vigueur et aux entreprises titulaires de l'attestation de capacité. Aucun rejet à l'atmosphère n'est autorisé. Les situations de l'examen sont fictives ou réalisées sur banc de formation encadré.

## Partie 1 — Questions courtes (20 points)

Chaque question vaut 2 points. Répondre en une à trois phrases précises.

1. Convertir 8,3 bar relatifs en bar absolus, puis en kPa.
2. Définir la surchauffe (SH) et le sous-refroidissement (SC) et donner leur plage usuelle.
3. Pourquoi le brasage d'un tube cuivre frigorifique doit-il toujours être réalisé sous balayage d'azote ?
4. Citez les nouvelles catégories de l'attestation d'aptitude issues de l'arrêté du 21 novembre 2025. Laquelle suffit pour un équipement hermétiquement scellé de moins de 3 kg ? Qui délivre l'attestation ?
5. Calculer la tonne équivalent CO₂ d'une charge de 2 kg de R-32 (GWP = 675).
6. Qu'est-ce que le sous-refroidissement et que révèle un SC trop bas ?
7. Quel est le rôle du détendeur thermostatique et où est fixé son bulbe ?
8. Un équipement contient 20 tCO₂eq de fluide. À quelle fréquence faut-il contrôler son étanchéité ? Et avec une détection permanente ?
9. Citez trois vérifications à faire avant de suspecter un manque de charge sur une installation qui refroidit mal.
10. Que signifient des pressions BP et HP basses avec une surchauffe supérieure à 12 K et un sous-refroidissement bas ?

## Partie 2 — Exercices et calculs (40 points)

### Exercice 1 — COP, bilan et F-Gas (10 points)

Un groupe frigorifique au R-410A (GWP = 2 088) fonctionne en régime établi avec une puissance frigorifique de 4,5 kW et une puissance électrique absorbée de 1,6 kW.

1. Calculer le COP froid. **(2 pts)**
2. Calculer le COP chaud, puis l'EER (1 COP = 3,412 EER). **(2 pts)**
3. Calculer la puissance thermique rejetée au condenseur. **(2 pts)**
4. L'installation contient 4,0 kg de R-410A. Calculer la charge en tCO₂eq. **(2 pts)**
5. D'après les seuils usuels du F-Gas, à quelle fréquence un contrôle d'étanchéité est-il requis ? Que devient cette fréquence en cas de détection permanente de fuites ? **(2 pts)**

### Exercice 2 — Relevés et diagnostic sur un split (10 points)

Un split au R-410A fonctionne en mode froid. Relevés : BP = 8,3 bar relatifs, HP = 23,3 bar relatifs, température d'aspiration = 17 °C, température de liquide en sortie de condenseur = 35 °C, air extérieur = 28 °C, air soufflé à l'évaporateur = 12 °C. On rappelle les températures de saturation du R-410A : 5 °C à 8,3 bar relatifs et 40 °C à 23,3 bar relatifs.

1. Convertir BP et HP en bars absolus. **(1 pt)**
2. Calculer la surchauffe SH. **(2 pts)**
3. Calculer le sous-refroidissement SC. **(1 pt)**
4. Calculer l'approche du condenseur (T_cond − T_air extérieur) et l'écart d'air de l'évaporateur (T_air soufflé − T_évap). Sont-ils dans les plages usuelles ? **(2 pts)**
5. Interpréter SH = 12 K et SC = 5 K : quelle hypothèse retenez-vous ? Quel test réalisez-vous avant toute recharge ? **(2 pts)**
6. Que se passe-t-il sur les pressions et la performance si le condenseur est encrassé ? **(2 pts)**

### Exercice 3 — Épreuve azote, tirage au vide et charge (10 points)

1. Une épreuve à l'azote est réalisée : P1 = 30,0 bar à T1 = 293 K ; après 15 min, P2 = 30,6 bar et T2 = 298 K. Calculer la pression corrigée P2_corr = P1 × T2 / T1, la comparer à P2 et conclure. **(3 pts)**
2. Quel est l'objectif de vide courant et pourquoi un vide de 1 000 microns ne suffit-il pas ? **(2 pts)**
3. Un split au R-32 (GWP = 675) porte une charge plaque de 1,2 kg. La ligne liquide (9,52 mm) mesure 12 m et sa charge spécifique est de 20 g/m. Calculer la charge totale à charger et expliquer la méthode de charge. **(3 pts)**
4. Pour un raccord flare de 9,52 mm, donner l'ordre de grandeur du couple de serrage et deux contrôles visuels avant serrage. **(2 pts)**

### Exercice 4 — Pannes et sécurité (10 points)

1. Le compresseur ne démarre pas et bourdonne. Citez trois causes possibles et le contrôle associé à chacune. **(3 pts)**
2. La HP est haute et l'écart T_cond − T_air extérieur atteint 20 K, alors que le ventilateur tourne lentement. Quelle est la cause la plus probable ? Quelle action ? **(2 pts)**
3. Un split souffle tiède ; BP basse, HP basse, SH très élevée, SC bas. Quelle est l'hypothèse principale ? **(2 pts)**
4. Pourquoi ne faut-il jamais shunter un pressostat HP ni recharger sans recherche de fuite ? **(2 pts)**
5. Que faire du fluide frigorigène avant toute ouverture du circuit ? **(1 pt)**

## Partie 3 — Cas pratiques (40 points)

### Cas 1 — Fuite sur un split au R-32 (20 points)

> **Contexte** : un client signale que son split au R-32 (charge plaque 1,1 kg) ne refroidit plus. Sur place, vous constatez une trace d'huile sur un raccord flare et une pression BP inférieure à la normale.

1. Quelles conditions réglementaires et quel matériel devez-vous vérifier avant d'intervenir sur le circuit ? **(4 pts)**
2. Décrire la démarche de diagnostic et de localisation de la fuite. **(4 pts)**
3. Décrire les étapes de la réparation jusqu'à la remise en service (récupération, réparation, épreuve, vide, charge). **(6 pts)**
4. Calculer la charge en tCO₂eq. Un contrôle d'étanchéité périodique est-il obligatoire pour cette charge ? Justifier. **(3 pts)**
5. Que devez-vous consigner dans le compte rendu et le registre de l'équipement ? **(3 pts)**

### Cas 2 — Installation et mise en service d'un split (20 points)

> **Contexte** : un client fait installer un split mural réversible au R-32 (charge plaque 1,2 kg, GWP = 675) dans un séjour de 22 m². La liaison frigorifique mesure 12 m (ligne liquide 9,52 mm). Le constructeur prévoit un complément de charge de 20 g de R-32 par mètre de ligne liquide, soit 240 g pour cette longueur. Le chantier comprend la pose, le raccordement frigorifique et électrique, puis la mise en service.

1. Lister les contrôles et choix à faire avant la pose (emplacement de l'unité intérieure, de l'unité extérieure, condensats, alimentation électrique, accord du client). **(4 pts)**
2. Décrire les étapes du raccordement frigorifique jusqu'à l'ouverture des vannes (coupe, flare, épreuve à l'azote, tirage au vide). **(5 pts)**
3. Calculer la charge totale à charger et décrire la méthode de charge. **(4 pts)**
4. Décrire les contrôles de mise en service en mode froid : valeurs à relever et critères attendus. **(4 pts)**
5. Quelles obligations réglementaires s'appliquent à cette intervention et que doit contenir le compte rendu ? **(3 pts)**

## Barème et conseils

| Partie | Contenu | Points | Temps conseillé |
| --- | --- | --- | --- |
| 1 | Questions courtes (10 × 2) | 20 | 20 min |
| 2 | Exercices et calculs (4 × 10) | 40 | 50 min |
| 3 | Cas pratiques (2 × 20) | 40 | 50 min |
| **Total** | | **100** | **2 h** |

- Toujours préciser **relatif** ou **absolu** pour une pression, et **K** pour une surchauffe ou un sous-refroidissement.
- Convertir les températures en kelvins pour les calculs de pression (loi de Gay-Lussac simplifiée).
- Aucune réponse ne doit proposer de rejet à l'atmosphère, de shunt de sécurité ou de recharge sans recherche de fuite.
- Seuil de réussite : **70/100**. En dessous, revoir les modules concernés et refaire les TP avant de repasser l'examen.
- Les corrigés détaillés, ainsi que ceux des six TP, se trouvent en **annexe E**.
