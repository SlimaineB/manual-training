# Module 6 — Éclairage, prises et appareillage

**Durée** : 3 h · **Objectif** : choisir un éclairage adapté, remplacer ou câbler un interrupteur, un va-et-vient, un télérupteur et une prise, et diagnostiquer les pannes courantes.
**Prérequis** : modules 1 à 5, savoir dénuder et serrer une borne.

## 6.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Lumen (lm) | Flux lumineux total émis par une source. | Comparer des ampoules en watts alors que les LED affichent surtout des lumens. |
| Lux (lx) | Éclairement d'une surface (lm/m²). | Croire qu'un lumen élevé suffit dans une grande pièce : la surface et la hauteur comptent. |
| IRC | Indice de rendu des couleurs (0 à 100) ; plus il est élevé, plus les couleurs sont fidèles. | Choisir une LED bas de gamme à faible IRC pour un salon ou un commerce. |
| Température de couleur | Teinte de la lumière en kelvins (2700 K chaud, 4000 K neutre, 6500 K froid). | Mélanger plusieurs températures dans une même pièce : rendu incohérent. |
| Interrupteur | Appareil à verrouillage qui ouvre ou ferme un circuit d'éclairage. | Le confondre avec un bouton poussoir momentané. |
| Va-et-vient | Montage permettant de commander un même luminaire depuis deux points. | Oublier la navette entre les deux interrupteurs ou mal repérer les bornes. |
| Télérupteur | Relais bistable commandé par des boutons poussoirs momentanés. | Le câbler sans neutre au bouton poussoir ou sans respecter la borne de commande. |
| Prise de courant | Socle 2P+T (16 A, 20 A, 32 A selon usage) alimenté par un circuit protégé. | Brancher un appareil 16 A sur une prise 10 A ou une rallonge sous-dimensionnée. |
| Appareillage connecté | Interrupteur, prise ou module piloté par ondes radio ou protocole domotique. | Oublier le neutre nécessaire à certains modules. |

L'éclairage et l'appareillage sont les interventions les plus fréquentes du réparateur : changement d'ampoule ou de luminaire, remplacement d'interrupteur ou de prise, ajout d'une commande. Le principe est simple : **couper, vérifier l'absence de tension, repérer, remplacer à l'identique ou câbler selon un schéma écrit, puis tester**.

## 6.1 Choisir un éclairage sans se tromper

| Pièce / usage | Besoin indicatif | Température conseillée | Remarque |
| --- | --- | --- | --- |
| Salon, chambre | 100–300 lx, ambiance chaleureuse | 2700–3000 K | IRC ≥ 80, variateur si compatible. |
| Cuisine, salle de bains | 300–500 lx sur les plans de travail | 3000–4000 K | Éviter les ombres sur le plan de travail. |
| Couloir, escalier | 100–200 lx | 3000–4000 K | Détecteur ou minuterie pratique. |
| Garage, atelier | 300–500 lx | 4000–5000 K | Prévoir un indice IP adapté à l'humidité. |
| Extérieur | 50–200 lx | 3000–4000 K | Luminaire IP65 ou plus, commande protégée. |

Ordre de grandeur : une ampoule LED de 9–12 W (≈ 800–1 100 lm) remplace une ampoule à incandescence de 60–75 W. Vérifier la compatibilité avec le variateur et le culot (E27, E14, GU10). Un luminaire classe I doit être raccordé à la terre ; les luminaires classe II (double isolation) n'ont pas de borne terre.

## 6.2 Trois montages d'éclairage à maîtriser

### Interrupteur simple

Deux bornes : la phase arrive sur une borne, repart vers le luminaire par l'autre (retour de phase). Le neutre va directement au luminaire, la terre au luminaire si classe I. **On coupe toujours la phase, jamais seulement le neutre.**

### Va-et-vient (deux commandes pour un luminaire)

- Un conducteur d'arrivée de phase au premier interrupteur (borne commune L).
- Deux fils de **navette** entre les deux interrupteurs (bornes 1 et 2).
- Un retour de phase du second interrupteur (borne commune L) vers le luminaire.
- Le neutre et la terre arrivent directement au luminaire.

Repérage pratique : numéroter les fils avant de démonter (photo + étiquettes). En rénovation, si vous trouvez un montage avec 3 fils entre interrupteurs et un seul au luminaire, identifiez l'arrivée de phase avec le multimètre **hors tension** (continuité) ou après coupure contrôlée.

### Télérupteur (plusieurs boutons poussoirs pour un luminaire)

Le télérupteur est un relais bistable à bobine alimentée momentanément. Le circuit de commande relie la phase à la bobine à travers un ou plusieurs boutons poussoirs **normalement ouverts**, puis revient au neutre. Le circuit de puissance commute la phase vers le luminaire (contacts du télérupteur). Prévoir le neutre au télérupteur et, selon le modèle, au bornier de commande. En cas de coupure secteur, le télérupteur revient à l'état repos : la lumière peut s'allumer après retour du courant, c'est normal.

**Minuteur / détecteur** : remplacent un interrupteur pour commander un luminaire temporairement. Respecter le schéma fournisseur (phase, neutre, sortie lampe, éventuellement borne de commande par poussoir). Un détecteur a souvent un réglage de temps et de sensibilité ; le tester en marchant devant après avoir fermé le boîtier.

## 6.3 Prises et appareillage : remplacer et dépanner

Remplacement d'une prise à l'identique : couper au disjoncteur, vérifier l'absence de tension, photographier les connexions, respecter phase (à droite sur prise vue de face), neutre (à gauche) et terre (en haut, bornier vert-jaune). Un **fil de pontage** peut relier deux prises d'une même boîte : ne pas le supprimer sans comprendre.

| Panne | Causes probables | Vérifications | Action |
| --- | --- | --- | --- |
| Luminaire ne s'allume pas | Ampoule grillée, disjoncteur déclenché, interrupteur défectueux, faux contact | Tester une autre ampoule, vérifier le disjoncteur, mesurer la tension aux bornes du luminaire | Remplacer l'ampoule, réarmer après avoir cherché la cause, remplacer l'interrupteur |
| Va-et-vient inverse ou ne coupe pas | Navette mal repérée, mauvaise borne commune | Comparer au schéma, contrôler la continuité des navettes hors tension | Replacer les fils sur les bornes 1 et 2 et la commune L |
| Télérupteur « claque » sans allumer | Bobine ou contact HS, bouton coincé | Mesurer la commande, tester la continuité du contact | Remplacer le télérupteur ou le bouton |
| Prise sans courant | Disjoncteur déclenché, borne desserrée, faux contact | Vérifier le disjoncteur, ouvrir la prise hors tension, contrôler les serrages | Resserrer, remplacer la prise si brûlée |
| Odeur de brûlé au tableau | Borne mal serrée, surcharge | Couper, contrôler visuellement et au serrage | Remplacer l'appareil et la borne, ne pas remettre sous tension |
| Éclairage faible ou clignotant | Chute de tension, LED incompatible variateur, faux contact | Mesurer la tension en charge, tester une autre ampoule | Adapter la section, le variateur ou la LED |

> **Sécurité** : une prise ou un interrupteur qui noircit, chauffe ou sent le brûlé ne se remet pas sous tension « pour tester ». On coupe, on remplace, on cherche la cause.

## 6.4 Exercice guidé — Remplacer un interrupteur par un va-et-vient

Un client veut ajouter une commande d'éclairage dans un couloir. L'interrupteur existant est simple ; il n'y a pas de gaine entre les deux points.

1. Vérifier la faisabilité : passage d'une gaine ou d'un câble, longueur, section 1,5 mm².
2. Couper et consigner le circuit éclairage, vérifier l'absence de tension.
3. Remplacer l'interrupteur simple par un interrupteur va-et-vient ; identifier la phase d'arrivée (commune L) et le retour vers le luminaire (à placer sur L ou sur une navette selon le montage retenu).
4. Tirer deux navettes entre les deux interrupteurs et raccorder les bornes 1 et 2.
5. Raccorder le second interrupteur : navettes sur 1 et 2, commune L vers le luminaire.
6. Remettre sous tension, tester les quatre combinaisons de commande, vérifier que la phase est coupée quand la lumière est éteinte (testeur de tension).

## 6.5 À retenir

- On choisit une ampoule en lumens et en température de couleur, pas seulement en watts.
- Interrupteur simple : deux fils ; va-et-vient : navette + commune ; télérupteur : commande par poussoir + puissance.
- Toujours couper la phase et vérifier l'absence de tension avant de toucher un appareillage.
- Photographier et repérer avant de démonter : gain de temps garanti au remontage.
- Un appareil qui chauffe ou noircit se remplace et la cause se cherche : on ne remet jamais sous tension à l'aveugle.
- Les modules connectés demandent souvent le neutre : vérifier la compatibilité avant achat.
