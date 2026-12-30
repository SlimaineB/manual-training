# Module 7 — Moteurs et circuits de commande : câblage et dépannage

**Durée** : 4 h · **Objectif** : lire la plaque d'un moteur, câbler un démarrage direct avec auto-maintien et arrêt d'urgence, comprendre l'étoile-triangle et diagnostiquer une panne de commande.
**Prérequis** : modules 1 à 5 ; savoir lire un schéma développé.

## 7.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Moteur asynchrone triphasé | Moteur alimenté par trois phases, robuste et standard en industrie. | Le brancher en 400 V alors que la plaque impose un couplage étoile en 230 V. |
| Plaque à bornes | Boîte de raccordement du moteur avec barrettes de couplage étoile ou triangle. | Retirer les barrettes sans noter le couplage d'origine. |
| Couplage étoile (Y) | Enroulements reliés en étoile : chaque enroulement reçoit U/√3. | Croire que le moteur délivre sa pleine puissance en étoile. |
| Couplage triangle (Δ) | Enroulements reliés en triangle : chaque enroulement reçoit la tension entre phases. | Démarrage prolongé en étoile : échauffement et couple insuffisant. |
| Contacteur | Relais de puissance commandé par une bobine (A1-A2), avec contacts de puissance et auxiliaires. | Câbler la commande sur le contact de puissance : court-circuit assuré. |
| Auto-maintien | Contact auxiliaire NO du contacteur placé en parallèle du bouton marche pour maintenir la bobine alimentée. | Oublier ce contact : le moteur ne tourne que tant qu'on appuie sur le bouton. |
| Relais thermique | Protection contre les surcharges moteur, réglé au courant nominal de la plaque. | Le régler au hasard ou le pont er : le moteur grille ou déclenche sans raison. |
| Arrêt d'urgence | Organe de coupure à action positive, à clé ou à couvercle, qui coupe la commande. | Le placer en série dans un circuit de puissance sans contact adapté. |
| Disjoncteur moteur | Protection magnéto-thermique réglable, parfois associée à un contacteur. | Le confondre avec un simple disjoncteur domestique. |
| Variateur de vitesse | Électronique qui alimente le moteur à fréquence et tension variables. | Ouvrir le bornier moteur sous tension ou toucher les bornes DC avant décharge. |

Un circuit moteur comporte toujours **deux parties** : le **circuit de puissance** (alimentation du moteur via contacteur, protection, sectionneur) et le **circuit de commande** (boutons, bobine, contacts auxiliaires, arrêt d'urgence, capteurs). La majorité des pannes se trouvent dans la commande : bouton, contact auxiliaire, bobine, relais thermique ou capteur.

## 7.1 Lire la plaque et coupler le moteur

Sur la plaque : puissance (kW), tension (V), fréquence (Hz), courant nominal (A), vitesse (tr/min), cos φ, indice IP, classe d'isolation, couplage possible (ex. 230 V Δ / 400 V Y). Exemple : un moteur 1,5 kW 400 V Y / 230 V Δ, courant nominal 3,4 A en 400 V. Sur un réseau 230/400 V, on le couple en **étoile (Y)** pour l'alimenter en 400 V entre phases.

| Couplage | Tension par enroulement | Barretes | Courant de ligne |
| --- | --- | --- | --- |
| Étoile (Y) | U/√3 | Relient les trois bornes de fin ensemble | Plus faible |
| Triangle (Δ) | U | Relient début et fin en boucle | Plus élevé (× √3) |

Vérifier toujours la tension réseau et le sens de rotation (permuter deux phases pour inverser). Tester l'isolement des enroulements au mégohmmètre **avant** raccordement si le moteur a pris l'humidité.

## 7.2 Démarrage direct avec auto-maintien (schéma type)

**Circuit de puissance** : alimentation L1-L2-L3 → sectionneur porte-fusible ou disjoncteur moteur → contacteur (contacts 1-2, 3-4, 5-6) → relais thermique → moteur (U1-V1-W1). La terre est raccordée à la carcasse.

**Circuit de commande** (exemple 230 V ou 24 V selon bobine) :

1. Phase commande → contact NC du relais thermique (bornes 95-96).
2. → contact NC du bouton arrêt d'urgence.
3. → contact NC du bouton arrêt (ou directement à l'arrêt d'urgence si un seul organe).
4. → contact NO du bouton marche, en parallèle du contact auxiliaire NO 13-14 du contacteur (auto-maintien).
5. → bobine du contacteur (A1), puis retour neutre ou autre phase (A2).

**Repères usuels** : KM1 = contacteur, FR1 = relais thermique, Q1 = sectionneur/disjoncteur, SB1 = arrêt, SB2 = marche, HL = voyant. Les repères des bornes suivent la norme : contacts de puissance 1-2, 3-4, 5-6 ; auxiliaires NO 13-14, NC 21-22 ; bobine A1-A2 ; relais thermique 95-96 (NC) et 97-98 (NO).

**Procédure de câblage** : hors tension, dessiner le schéma, repérer chaque fil, câbler la puissance puis la commande, contrôler la continuité des bobines et l'absence de court-circuit, régler le relais thermique au courant nominal de la plaque, faire vérifier avant essai.

## 7.3 Étoile-triangle, inverseur, variateur et automatismes

- **Étoile-triangle** : trois contacteurs (ligne, étoile, triangle) et un temporisateur ; le moteur démarre en étoile, puis bascule en triangle après quelques secondes. Nécessite un moteur dont les six bornes sont accessibles et un couplage adapté. Verrouillage mécanique et électrique obligatoire entre étoile et triangle.
- **Inverseur de sens** : deux contacteurs avec verrouillage croisé (NC du contacteur opposé dans la commande de chaque sens) pour éviter de couper le moteur en pleine vitesse ou de court-circuiter les phases.
- **Variateur** : raccorder selon la notice (alimentation réseau, moteur, commande, éventuelle résistance de freinage). Attendre la décharge des condensateurs avant intervention (plusieurs minutes). La mise à la terre et le blindage des câbles moteur sont importants en milieu industriel.
- **Capteurs et API** : fin de course, détecteur de présence, pressostat, automate programmable. Diagnostiquer en contrôlant d'abord l'alimentation du capteur, puis son signal (sortie sèche ou tension), puis l'entrée de l'automate. Consulter le programme et les voyants d'E/S avant de démonter.

## 7.4 TP 5 — Câbler et dépanner un démarrage direct de moteur

**Objectif** : réaliser un démarrage direct avec auto-maintien, arrêt d'urgence et relais thermique, puis localiser une panne injectée.

**Matériel** : maquette moteur triphasé (ou moteur didactique basse tension), sectionneur, disjoncteur moteur, contacteur, relais thermique, boutons marche/arrêt, arrêt d'urgence, fils repérés, multimètre, pince ampèremétrique, schéma.

**Sécurité** : montage et essais sur maquette pédagogique uniquement, sous supervision ; vérifier l'absence de tension avant toute modification ; ne jamais intervenir sur un départ moteur en fonctionnement.

**Étapes** :
1. Relever la plaque du moteur : tension, couplage, courant nominal, puissance.
2. Dessiner le schéma puissance et commande, lister les repères et les fils.
3. Câbler la puissance : sectionneur → contacteur → relais thermique → moteur, terre à la carcasse.
4. Câbler la commande : thermique NC → arrêt d'urgence NC → bouton marche / auto-maintien en parallèle → bobine A1.
5. Régler le relais thermique au courant nominal et vérifier le serrage des bornes.
6. Contrôler hors tension : continuité de la commande, absence de court-circuit, isolement du moteur.
7. Sous supervision, mettre sous tension, tester marche/arrêt, vérifier le courant aux trois phases à la pince, le sens de rotation et le déclenchement du thermique.
8. Le formateur introduit une panne (fil coupé, contact NC ouvert, bobine HS, mauvais réglage thermique). Diagnostiquer par mesures successives et consigner le compte rendu.

**Résultat attendu** : moteur qui démarre et s'arrête correctement, auto-maintien opérationnel, courant équilibré et proche de la plaque, panne identifiée avec preuve (mesure ou observation).

## 7.5 À retenir

- Puissance et commande sont deux circuits distincts : on les schématise et on les dépanne séparément.
- Couplage étoile ou triangle : toujours lire la plaque et noter les barrettes avant démontage.
- Auto-maintien = contact auxiliaire NO du contacteur en parallèle du bouton marche.
- Relais thermique réglé au courant nominal : c'est la protection du moteur, pas celle des personnes.
- Arrêt d'urgence et verrouillages (inverseur, étoile-triangle) ne se suppriment jamais.
- Avant tout essai : contrôle hors tension, terre vérifiée, accord du formateur ou du chargé de travaux.
