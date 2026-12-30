# Module 2 — Schémas, symboles et lecture d'un plan

**Durée** : 2 h 30 · **Objectif** : lire un schéma ou un plan électrique, identifier les circuits, les protections et les conducteurs avant de toucher à l'installation.
**Prérequis** : module 1 (sécurité, domaines de tension, EPI).

## 2.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Schéma unifilaire | Représentation simplifiée où tous les conducteurs d'un circuit sont ramenés à un seul trait. | Croire qu'un trait = un seul fil : il résume phase, neutre et terre. |
| Schéma multifilaire | Représentation détaillée avec un trait par conducteur et les bornes réelles. | Le confondre avec l'unifilaire au moment de câbler : on oublie le neutre ou la terre. |
| Schéma développé | Schéma de commande ou de puissance montrant chaque élément à sa place logique. | Chercher un ordre physique de câblage dans un schéma développé : c'est une logique. |
| Symbole normalisé | Signe graphique conventionnel (NF EN 60617) représentant un appareil ou une fonction. | Dessiner « à peu près » : un symbole ambigu fait naître une erreur de câblage. |
| Repère | Code alphanumérique identifiant un appareil ou un circuit (QF1, KM1, C1…). | Réutiliser le même repère deux fois : le diagnostic devient impossible. |
| Calibre | Valeur nominale de courant d'un disjoncteur ou d'un fusible (10 A, 16 A, 20 A…). | Confondre calibre du disjoncteur et section du câble : les deux doivent être cohérents. |
| Cheminement | Trajet réel des câbles (gaines, plinthes, plafond, tableau). | Lire le plan comme un schéma électrique : le plan donne le trajet, pas les connexions. |
| Légende | Liste des symboles, repères et observations propre au plan. | Ne pas la lire : les symboles peuvent être adaptés par le bureau d'études. |
| Folio | Numéro de plan ou de page dans un dossier. | Mélanger deux versions de plan : repérer la date et l'indice de révision. |

Un schéma est une **carte routière** : il dit où va l'énergie, par quel organe elle passe et comment on la coupe. Sur le terrain, on lit d'abord la légende et l'indice du plan, puis la chaîne « arrivée → protection → commande → récepteur → terre ». Un opérateur qui sait lire un schéma gagne du temps et évite de démonter au hasard.

> **À retenir** : ne jamais câbler directement depuis un plan architectural sans avoir écrit le schéma multifilaire du circuit concerné.

## 2.1 Les trois schémas à connaître

| Schéma | Ce qu'il montre | Usage sur le terrain |
| --- | --- | --- |
| **Unifilaire** | L'architecture : arrivée, tableau, protections, circuits et récepteurs. | Comprendre l'installation, compter les circuits, choisir un départ. |
| **Multifilaire** | Chaque conducteur, chaque borne, chaque couleur. | Câbler, repérer, contrôler avant mise sous tension. |
| **Développé** | La logique de commande (boutons, relais, contacteurs, auto-maintien). | Dépanner une commande moteur ou un automatisme. |

Méthode de lecture en six gestes :

1. **Identifier le plan** : titre, indice, date, échelle, folio et légende.
2. **Repérer l'arrivée** : réseau, compteur, interrupteur général (AGCP), tableau.
3. **Suivre les départs** : chaque circuit a un repère, une section, un calibre et une protection différentielle.
4. **Lire la commande** : qui commande quoi (interrupteur, va-et-vient, télérupteur, thermostat, contacteur).
5. **Repérer la terre** : barrette de terre, liaison équipotentielle, conducteur vert-jaune.
6. **Confronter au réel** : ouvrir le tableau hors tension et vérifier que les repères du schéma correspondent aux étiquettes et aux conducteurs.

## 2.2 Symboles et repères de terrain

| Symbole (description) | Élément | Piège fréquent |
| --- | --- | --- |
| Trait avec petit rond ou levier | Interrupteur / sectionneur | Sectionneur ≠ interrupteur : le sectionneur isole, il ne coupe pas en charge. |
| Trait avec disjoncteur (crochet) | Disjoncteur | Vérifier la courbe (B, C, D) et le calibre inscrits à côté. |
| Carré avec fusible | Fusible / porte-fusible | Ne jamais remplacer par un calibre supérieur « pour que ça tienne ». |
| Rectangle avec bobine et contacts | Contacteur / relais | Repérer les bornes de bobine (A1-A2) et les contacts NO/NC. |
| Carré avec « M » et « 3~ » | Moteur triphasé | Vérifier le couplage étoile ou triangle sur la plaque. |
| Cercle avec croix | Lampe / luminaire | Un luminaire LED peut avoir besoin du neutre : vérifier le schéma. |
| Prise (arc de cercle avec trous) | Prise de courant | Distinguer 16 A, 20 A, 32 A et circuits spécialisés. |
| Carré avec « DDR » ou différentiel | Dispositif différentiel résiduel | Le DDR protège les personnes ; il ne remplace pas le disjoncteur. |
| Trois traits décroissants | Terre | Le conducteur vert-jaune ne se coupe jamais et ne sert pas de neutre. |
| Bouton poussoir | Commande momentanée | Ne pas confondre avec un interrupteur à verrouillage. |

**Repérage courant des circuits domestiques** (à adapter à la norme et au tableau) :

| Repère | Circuit typique | Section / calibre usuels indicatifs |
| --- | --- | --- |
| C1 | Éclairage | 1,5 mm² · disjoncteur 10 A (ou 16 A selon circuit) |
| C2, C3 | Prises de courant | 2,5 mm² · disjoncteur 16 A (ou 20 A) |
| C4 | Cuisine / plaque | 6 mm² · disjoncteur 32 A (circuit spécialisé) |
| C5 | Chauffe-eau | 2,5 mm² · disjoncteur 20 A dédié |
| C6 | Lave-linge / lave-vaisselle | 2,5 mm² · disjoncteur 20 A dédié |
| — | Terre | Conducteur vert-jaune, barrette de terre |

**Couleurs usuelles des conducteurs** : phase en brun (ou noir/gris selon convention), neutre en bleu, terre en vert-jaune. En triphasé : L1 brun, L2 noir, L3 gris, N bleu. En rénovation, on trouve parfois d'anciennes couleurs : **on identifie avec un testeur, jamais avec la couleur seule**.

## 2.3 Du plan architectural au schéma de câblage

Sur un plan architectural, on lit d'abord les **pièces et les hauteurs** : interrupteurs à environ 0,90–1,30 m du sol fini, prises à 0,30 m ou 1,20 m selon usage (valeurs indicatives à confirmer selon la norme et le projet). On repère ensuite :

- l'emplacement du **tableau** et de la **GTL** (gaine technique de logement) ;
- les **appareils** : points lumineux, interrupteurs, prises, appareils fixes ;
- les **traversées** et gaines : éviter les zones humides, respecter les réserves ;
- les **circuits** : regrouper par usage et par pièce, sans mélanger cuisine et éclairage.

Exercice de conversion : pour une chambre avec un plafonnier commandé par un interrupteur simple et deux prises, le schéma multifilaire comporte :

- un départ **C1** : phase → disjoncteur 10 A → interrupteur → luminaire → neutre ; terre au luminaire ;
- un départ **C2** : phase → disjoncteur 16 A → prises en parallèle → neutre ; terre aux prises ;
- la **terre** repart de la barrette du tableau vers chaque appareil.

> **Erreur classique** : mettre deux circuits sur le même disjoncteur parce qu'ils sont dans la même pièce. Chaque circuit doit rester identifiable et protégé selon son usage.

## 2.4 Exercice guidé — Lire un petit schéma

Un tableau comporte : un interrupteur différentiel 30 mA en tête, un disjoncteur 10 A repéré C1, un disjoncteur 16 A repéré C2, un disjoncteur 20 A repéré C5. Le schéma montre un va-et-vient dans le couloir et une prise dans le séjour.

1. Quel circuit alimente l'éclairage du couloir ? → **C1**, 10 A, 1,5 mm².
2. Quelle section attendue pour C2 et C5 ? → **2,5 mm²** pour C2 et C5 (à vérifier selon la longueur et la norme).
3. Pourquoi le va-et-vient possède-t-il trois fils entre les deux interrupteurs ? → deux fils de navette + le retour de phase vers le luminaire (ou une borne commune selon le montage) ; le neutre va directement au luminaire.
4. Que signifie « 30 mA » sur l'interrupteur différentiel ? → il déclenche pour un courant de fuite d'environ 30 mA, protégeant les personnes contre les contacts indirects.

## 2.5 À retenir

- L'unifilaire donne l'architecture, le multifilaire le câblage, le développé la logique de commande.
- Toujours lire la légende et l'indice de révision avant de se fier à un plan.
- Un repère unique par circuit ou appareil rend le diagnostic possible.
- Les couleurs aident, mais seuls la mesure et le repérage certifié font foi.
- Chaque circuit garde son calibre, sa section et sa protection : pas de mélange.
- Avant de câbler : schéma multifilaire écrit, conducteurs repérés, terre vérifiée.
