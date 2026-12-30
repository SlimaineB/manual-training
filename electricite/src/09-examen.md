# Examen final — Électricité en pratique

**Durée** : 2 h · **Barème** : 100 points · **Seuil de réussite** : 70/100.
**Matériel autorisé** : calculatrice, règle, crayon et feuille de brouillon. Le formulaire et les abaques se trouvent en annexe D. À remettre avec la copie : énoncé annoté, schémas et calculs détaillés (formule, substitution, résultat avec unité).
**Conditions** : examen blanc à faire sans le cours ni Internet. Les questions portent sur l'électricité générale d'un opérateur-réparateur ; les installations réelles restent soumises à l'habilitation électrique (NF C 18-510).

> **Consigne de sécurité** : dans toutes les réponses, une manipulation sous tension est interdite. Une mesure de résistance, de continuité, d'isolement ou de terre se fait **hors tension et consignée**. Une intervention sur tableau ou câblage fixe exige l'habilitation adaptée.

## Partie 1 — Questions courtes (20 points)

Chaque question vaut 2 points. Répondre en une à trois phrases précises, sans recopier le cours.

1. Citez, dans l'ordre, les cinq étapes de la consignation électrique et précisez le moyen de vérification associé à la dernière.
2. À partir de quel ordre de grandeur de courant (50 Hz) le risque de fibrillation cardiaque apparaît-il ? Expliquez en une phrase pourquoi un DDR 30 mA protège les personnes.
3. Que signifie l'inscription « CAT III 600 V » sur un multimètre et pourquoi cette indication compte-t-elle dans un tableau électrique ?
4. Associez chaque appareil à sa fonction : (a) VAT, (b) mégohmmètre, (c) pince ampèremétrique, (d) testeur de terre.
5. Quelle est la différence entre la fonction d'un disjoncteur et celle d'un dispositif différentiel résiduel (DDR) ?
6. Que signifie « C16 » sur un disjoncteur ? Quelles sont les deux protections qu'il assure et comment y parvient-il ?
7. Dans un démarrage direct, quel est le rôle du contact 13-14 du contacteur et comment est-il raccordé ?
8. Un circuit d'éclairage domestique : donnez la section et le calibre usuels. Pourquoi ne peut-on pas poser un disjoncteur 20 A sur du 1,5 mm² ?
9. Citez deux gestes qui limitent le risque d'échauffement dans un tableau et un signe visible qui doit faire arrêter l'intervention.
10. Un DDR 30 mA déclenche dès que le chauffe-eau est mis en marche. Que faites-vous dans l'ordre ? (Trois étapes attendues.)

## Partie 2 — Exercices et calculs (40 points)

### Exercice 1 — Radiateur électrique (10 points)

Un radiateur électrique de 2 000 W fonctionne en 230 V monophasé (cos φ = 1).

1. Calculer le courant d'emploi. **(2 pts)**
2. Calculer la résistance de l'élément chauffant à chaud, puis la résistance à froid (on admettra que la résistance à froid vaut environ 90 % de la valeur à chaud). **(2 pts)**
3. Choisir la section du câble et le calibre du disjoncteur pour un circuit dédié, en justifiant. **(3 pts)**
4. Calculer l'énergie consommée pour 5 h de fonctionnement, en kWh. **(2 pts)**
5. Le disjoncteur déclenche après 20 min de fonctionnement et la prise noircit. Citez deux causes possibles et l'action à mener. **(1 pt)**

### Exercice 2 — Chute de tension sur une prise (10 points)

Une prise 16 A est installée à 32 m du tableau. Le câble est un 3G2,5 cuivre (S = 2,5 mm²), cos φ = 1. On prend ρ = 0,023 Ω·mm²/m.

1. Écrire la formule de la chute de tension en monophasé, en précisant chaque terme et son unité. **(1 pt)**
2. Calculer ΔU en volts puis en pourcentage de 230 V. **(3 pts)**
3. Cette chute de tension est-elle acceptable pour une prise de courant ? Justifier. **(1 pt)**
4. Reprendre le calcul pour un câble de 1,5 mm² et conclure. **(2 pts)**
5. Reprendre le calcul pour un câble de 4 mm² et commenter. **(2 pts)**
6. Citez un autre cas où la longueur rend la chute de tension critique. **(1 pt)**

### Exercice 3 — Câble groupé en local chaud (10 points)

Un câble cuivre 3G2,5 (Iz = 24 A en pose de référence) alimente un circuit de prises. Il partage une gaine avec trois autres circuits (k_groupement = 0,70) et la température ambiante est de 40 °C (k_température = 0,87). Le disjoncteur envisagé est un 20 A.

1. Calculer le courant admissible corrigé Iz_corrigé. **(2 pts)**
2. Le disjoncteur 20 A est-il acceptable ? Justifier à l'aide de la relation Ib ≤ In ≤ Iz. **(2 pts)**
3. Un disjoncteur 16 A conviendrait-il ? Justifier. **(2 pts)**
4. Proposer une solution et la vérifier par le calcul. **(2 pts)**
5. Que protège le disjoncteur ? Que risque-t-il avec le 20 A laissé sur ce câble dans ces conditions ? **(2 pts)**

### Exercice 4 — Moteur asynchrone triphasé (10 points)

Un moteur porte les indications : 3 kW, 400 V, cos φ = 0,8, rendement η = 0,85, 50 Hz, 4 pôles. Sa plaque à bornes indique 230 V Δ / 400 V Y.

1. Calculer le courant nominal absorbé. **(2 pts)**
2. Quel réglage faut-il appliquer au relais thermique ? **(1 pt)**
3. Quel couplage retenir sur un réseau 230/400 V ? Justifier en une phrase. **(2 pts)**
4. Le moteur s'arrête dès qu'on relâche le bouton marche. Quelle est la cause la plus probable ? Comment y remédier ? **(2 pts)**
5. Le moteur tourne à l'envers. Que faites-vous et à quelle condition ? **(2 pts)**
6. Le moteur chauffe et le thermique déclenche après quelques minutes. Citez deux causes probables. **(1 pt)**

## Partie 3 — Cas pratiques (40 points)

### Cas 1 — Incident domestique : le chauffe-eau fait sauter le différentiel (20 points)

> **Appel téléphonique** : « Depuis hier, quand je mets mon chauffe-eau en marche, le bouton du tableau saute. Je l'ai réarmé trois fois. Maintenant, ça sent le brûlé près de la prise du chauffe-eau. »

1. Décrire la conduite à tenir immédiate et les mesures de sécurisation (au moins quatre). **(4 pts)**
2. Formuler trois hypothèses de cause probable. **(3 pts)**
3. Quelles mesures et inspections réaliser pour confirmer l'hypothèse ? Préciser l'ordre, l'appareil et les précautions. **(5 pts)**
4. Que peut faire un opérateur non habilité dans cette situation ? Quelles opérations doit-il confier à un électricien habilité ? **(4 pts)**
5. Rédiger la conclusion du compte rendu d'intervention en trois phrases (constat, mesures, action). **(4 pts)**

### Cas 2 — Chantier : ajout d'une prise de garage (20 points)

> **Demande** : un particulier veut ajouter une prise 16 A dans son garage, à 35 m du tableau. Deux autres circuits passent déjà dans la gaine empruntée (3 circuits groupés au total, k_groupement = 0,70 ; température 30 °C, k = 1).

On donne : Iz = 24 A pour le 2,5 mm² et 32 A pour le 4 mm² dans les conditions de référence.

1. Tracer le schéma unifilaire du nouveau départ (protections, câble, prise, terre). **(2 pts)**
2. Calculer la chute de tension en 2,5 mm² (L = 35 m, I = 16 A) et conclure. **(4 pts)**
3. Vérifier le courant admissible corrigé en 2,5 mm² puis en 4 mm² avec le groupement (k = 0,70) et un disjoncteur 16 A. Conclure sur la section à retenir. **(4 pts)**
4. Décrire les étapes de l'intervention, de la préparation au contrôle final. **(6 pts)**
5. Quelles sont les limites de l'intervention pour un opérateur et quand faut-il faire appel à un électricien habilité ? **(4 pts)**

## Barème et conseils

| Partie | Contenu | Points | Temps conseillé |
| --- | --- | --- | --- |
| 1 | Questions courtes (10 × 2) | 20 | 20 min |
| 2 | Exercices et calculs (4 × 10) | 40 | 50 min |
| 3 | Cas pratiques (2 × 20) | 40 | 50 min |
| **Total** | | **100** | **2 h** |

- Écrire la formule avant le calcul, donner l'unité et encadrer le résultat.
- Une réponse de sécurité sans « hors tension », « consignation », « VAT » ou « habilitation » perdu des points.
- Seuil de réussite : **70/100**. En dessous, relire les modules concernés et refaire les TP avant de repasser l'examen.
- Les corrigés détaillés, ainsi que ceux des six TP, se trouvent en **annexe E**.
