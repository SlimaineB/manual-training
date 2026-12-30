# Module 5 — Installation domestique et tableau électrique

**Durée** : 3 h 30 · **Objectif** : connaître les circuits d'un logement, lire et organiser un tableau, câbler un départ ou un petit tableau divisionnaire dans les règles.
**Prérequis** : modules 1 à 4.

## 5.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| NF C 15-100 | Norme des installations électriques basse tension, avec ses amendements. | Croire que les tableaux de ce cours remplacent la norme : ils donnent des repères à vérifier. |
| AGCP | Appareil général de commande et de protection, en tête d'installation (disjoncteur d'abonné ou de branchement). | Confondre AGCP et interrupteur différentiel : l'AGCP coupe toute l'installation. |
| GTL | Gaine technique de logement regroupant arrivée, compteur, tableau et courants faibles. | Y faire passer n'importe quoi : elle a des règles de compartimentage. |
| Tableau divisionnaire | Tableau secondaire alimenté depuis le tableau principal. | Oublier de protéger l'alimentation du divisionnaire en tête. |
| Circuit spécialisé | Circuit dédié à un appareil ou usage (cuisine, chauffe-eau, lave-linge…). | Mettre une plaque et un four sur le même départ sans vérifier la puissance. |
| Peigne | Barre de répartition phase/neutre qui alimente plusieurs disjoncteurs. | Serrer à la main un conducteur mal dénudé : échauffement et arc. |
| Section / calibre | Couple câble-disjoncteur d'un circuit. | Mettre 32 A sur 2,5 mm² ou 10 A sur un chauffe-eau : protection inadaptée. |
| Volume des salles d'eau | Zones 0, 1, 2 autour de la douche/baignoire avec règles d'appareillage. | Installer une prise ou un interrupteur dans un volume interdit. |
| Rénovation | Modification d'une installation existante. | Croire que ce qui existait est forcément conforme aux règles actuelles. |

Un tableau est le **poste de commandement** de l'installation : il reçoit l'énergie, la répartit, la protège et permet de la couper. Un opérateur doit savoir identifier chaque départ, le tester, le remplacer à l'identique ou le consigner en vue d'une intervention par un électricien habilité.

## 5.1 Architecture d'un tableau de logement

Ordre habituel (indicatif, à adapter selon la version en vigueur et le projet) :

1. **Arrivée** : câble d'alimentation, bornier ou peigne d'arrivée, repérage.
2. **AGCP** : disjoncteur général ou de branchement, avec sa commande accessible.
3. **Protection différentielle** : interrupteur différentiel 30 mA (type AC ou A selon circuits), éventuellement 300 mA en amont pour les locaux professionnels ou selon configuration.
4. **Disjoncteurs de départ** : un par circuit, repérés (C1, C2, C3…), calibre adapté à la section.
5. **Barrettes** : terre, neutre, phase ; conducteurs repérés et serrés correctement.
6. **Réserve** : emplacements libres et espace pour l'évolution.

Bonnes pratiques de câblage : dénuder sur la longueur prévue par la borne, ne pas laisser de cuivre apparent, serrer au tournevis dynamométrique ou au couple indiqué, respecter les sections de raccordement, repérer chaque départ sur étiquette lisible, ranger les conducteurs par cheminement (pas de croisement inutile), ne jamais mélanger courants forts et courants faibles dans le même compartiment sans séparation.

## 5.2 Les circuits d'un logement (repères de terrain)

| Circuit | Usage | Section indicative | Calibre indicatif | Observations |
| --- | --- | --- | --- | --- |
| Éclairage | Lampes, plafonniers, appliques | 1,5 mm² | 10 A | Maximum de points et chute de tension à vérifier. |
| Prises | Prises 16 A | 2,5 mm² | 16 A (ou 20 A) | Nombre de prises et répartition par pièce selon norme. |
| Cuisine | Plaque, four, cuisson | 6 mm² | 32 A | Circuit spécialisé dédié. |
| Chauffe-eau | Ballon ECS | 2,5 mm² | 20 A | Circuit dédié, protection différentielle adaptée. |
| Lave-linge / lave-vaisselle | Machines | 2,5 mm² | 20 A | Circuit dédié ou prise dédiée. |
| Convecteurs / chauffage | Radiateurs | 2,5 mm² (ou plus) | Selon puissance | Un circuit par appareil ou par zone selon projet. |
| Extérieur / garage | Éclairage, prises, portail | À calculer | DDR 30 mA | Attention à l'humidité et aux chutes de tension. |

> **Repère pratique** : puissance (W) ≈ tension (V) × courant (A) en monophasé résistif. Un chauffe-eau 2 000 W tire ≈ 8,7 A ; un lave-linge 2 000 W + résistance d'eau chaude peuvent approcher 16 A. Toujours vérifier la plaque de l'appareil.

## 5.3 Règles de pose et zones sensibles

- **Gaines** : les conducteurs sont posés dans des conduits ou canalisations adaptés ; le taux de remplissage doit permettre de tirer les fils sans les blesser (ordre de grandeur : ne pas dépasser environ 1/3 de la section du conduit).
- **Hauteurs** : interrupteurs et prises à des hauteurs usuelles (≈ 0,90–1,30 m pour commandes, 0,30 m ou 1,20 m pour prises selon usage) ; respecter les plans et la norme.
- **Salles d'eau** : respecter les volumes 0, 1 et 2 définis par la norme ; pas de prise dans le volume 0, appareillage adapté (IP) dans les volumes 1 et 2, liaisons équipotentielles supplémentaires. En cas de doute, ne pas installer et demander validation.
- **Traversées de murs** : fourreaux, rebouchage coupe-feu si nécessaire, pas de câble coincé ou cisaille.
- **Extérieur** : câbles et appareillages adaptés à l'humidité (indice IP), protection différentielle 30 mA, entrée de câble par le bas ou avec goutte d'eau.
- **Repérage** : chaque circuit porte un numéro et un usage ; un plan de tableau à jour est laissé près du tableau.

## 5.4 TP 4 — Câbler un tableau divisionnaire et ses circuits

**Objectif** : organiser un petit tableau, raccorder l'arrivée, les protections et deux circuits (éclairage + prise), repérer et contrôler avant mise sous tension.

**Matériel** : coffret ou tableau pédagogique, rail DIN, peigne ou bornier, disjoncteur général, interrupteur différentiel 30 mA, disjoncteurs 10 A et 16 A, conducteurs 1,5 mm² et 2,5 mm², gaines, étiquettes, tournevis isolés, multimètre, contrôleur de continuité.

**Sécurité** : montage **hors tension** sur maquette non alimentée ; contrôle par le formateur avant tout essai ; ne jamais intervenir sur un tableau réel sous tension.

**Étapes** :
1. Dessiner le schéma unifilaire du tableau : arrivée, AGCP, DDR, départs C1 (éclairage) et C2 (prises), terre.
2. Fixer les appareils sur le rail, respecter l'ordre et les espaces de ventilation.
3. Raccorder l'arrivée et les peignes selon le schéma, en respectant phase/neutre.
4. Raccorder les départs : C1 en 1,5 mm² vers un interrupteur et un luminaire ; C2 en 2,5 mm² vers une prise.
5. Raccorder la terre à la barrette et aux appareils concernés (luminaire classe I, prise).
6. Serrer les bornes, tirer légèrement chaque fil pour vérifier le maintien, repérer chaque circuit.
7. Hors tension, contrôler la continuité et l'absence de court-circuit entre phase/neutre et phase/terre.
8. Sous supervision, mettre sous tension, tester l'éclairage et la prise, appuyer sur le test du DDR.
9. Remplir la fiche de contrôle et le plan de tableau.

**Résultat attendu** : tableau conforme au schéma, conducteurs bien dénudés et serrés, repérage lisible, terre continue, DDR fonctionnel, aucun échauffement anormal.

## 5.5 Rénovation : les points de vigilance

Avant de modifier une installation ancienne : couper et consigner, identifier les conducteurs sans se fier aux couleurs, vérifier la présence de terre, repérer les circuits et noter l'état initial (photos, schéma). Des points fréquents de mise en sécurité : absence de terre, prise non protégée par DDR, fils nus, gaines abîmées, tableau sans repérage, sections sous-dimensionnées. Ne remplacer que ce que l'on maîtrise ; pour le reste, remettre un rapport clair et faire intervenir un électricien habilité.

## 5.6 À retenir

- Tableau = arrivée → AGCP → différentiel → disjoncteurs de départ → terre, avec repérage propre.
- Un circuit = un usage, une section, un calibre, une protection cohérente.
- En salle d'eau, les volumes et les liaisons équipotentielles ne s'improvisent pas.
- Dénuder correctement, serrer les bornes, tirer pour tester le maintien : trois gestes qui évitent les échauffements.
- Toujours contrôler hors tension avant la mise en service.
- En rénovation, photographier, schématiser et signaler ce qui dépasse son champ d'intervention.
