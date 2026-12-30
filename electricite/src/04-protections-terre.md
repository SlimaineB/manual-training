# Module 4 — Protections et mise à la terre

**Durée** : 3 h · **Objectif** : comprendre à quoi sert chaque protection, choisir un disjoncteur et un différentiel, et contrôler la terre sans se tromper.
**Prérequis** : modules 1 à 3 (sécurité, schémas, sections et calibres).

## 4.0 Comprendre les concepts

| Terme | Définition précise | Piège ou confusion fréquente |
| --- | --- | --- |
| Surcharge | Courant légèrement supérieur au courant nominal pendant un temps plus ou moins long. | Croire qu'un disjoncteur 16 A déclenche instantanément à 16,5 A : il a une temporisation thermique. |
| Court-circuit | Contact direct entre phase et neutre ou entre phases, courant très élevé. | Le disjoncteur doit couper vite : sa courbe et son pouvoir de coupure comptent. |
| Courbe B / C / D | Plage de déclenchement magnétique (B ≈ 3–5 In, C ≈ 5–10 In, D ≈ 10–20 In). | Mettre une courbe D pour une simple prise : risque de déclenchements injustifiés ou de sélectivité ratée. |
| Pouvoir de coupure | Courant de court-circuit maximal que l'appareil peut interrompre sans se détruire (ex. 6 kA, 10 kA). | Installer un disjoncteur 3 kA en tête d'installation : il peut exploser en cas de fort défaut. |
| DDR | Dispositif différentiel résiduel, sensible aux fuites de courant vers la terre (30 mA, 300 mA…). | Le DDR ne remplace ni le disjoncteur ni la terre : il détecte un déséquilibre, il ne coupe pas la surcharge. |
| Type AC / A / F / B | Sensibilité aux formes de courant de défaut (alternatif, pulsé, haute fréquence, continu). | Mettre un type AC là où un variateur ou un chargeur génère des courants pulsés : il peut ne pas déclencher. |
| Schéma TT | Neutre du distributeur à la terre ; masses de l'installation reliées à une prise de terre locale. | C'est le cas le plus fréquent en logement : le DDR y joue un rôle essentiel. |
| Liaison équipotentielle | Connexion de toutes les masses métalliques à la terre pour éviter les différences de potentiel. | L'oublier dans une salle de bains : risque majeur de choc électrique. |
| Prise de terre | Electrode (piquet, fond de fouille, boucle) reliée à la barrette de terre. | Confondre la terre électrique avec le neutre : ils ne doivent jamais être reliés dans l'installation. |
| Parafoudre | Appareil qui dévie les surtensions transitoires (foudre) vers la terre. | Il ne protège pas contre les surcharges lentes ni contre un court-circuit. |

Les protections forment une **chaîne** : la terre évacue le courant de défaut, le DDR détecte la fuite et coupe, le disjoncteur coupe les surcharges et court-circuits, le parafoudre écrête les surtensions. Si un maillon manque, les autres ne suffisent pas.

## 4.1 Surcharges, courts-circuits : fusible ou disjoncteur

| Protection | Surcharge | Court-circuit | Réarmement | Usage |
| --- | --- | --- | --- | --- |
| Fusible | Oui, lent ou rapide selon cartouche | Oui, très rapide | À remplacer | Circuits anciens, protections de réserve. |
| Disjoncteur magnéto-thermique | Oui (bilame thermique) | Oui (déclencheur magnétique) | Réarmable | Standard des tableaux modernes. |

**Choisir un disjoncteur** : vérifier le calibre (10, 16, 20, 32 A), la courbe (B pour résistif, C pour moteurs/transformateurs, D pour pointes fortes), le pouvoir de coupure (au moins 6 kA en logement, à vérifier selon l'installation) et le nombre de pôles (1P+N, 2P, 3P+N). Un disjoncteur **ne protège pas les personnes** : c'est le rôle du DDR.

## 4.2 Le différentiel 30 mA, protecteur des personnes

En logement, un **DDR 30 mA** est utilisé pour la protection complémentaire contre les contacts indirects. Il compare le courant qui entre par la phase et celui qui revient par le neutre : si la différence dépasse 30 mA, il coupe. Un courant de fuite peut venir d'un appareil humide, d'un câble abîmé ou d'un défaut d'isolement.

**Types à connaître** :

| Type | Sensible à | Où l'utiliser |
| --- | --- | --- |
| AC | Courant alternatif sinusoïdal | Circuits simples sans électronique de puissance (selon norme). |
| A | Alternatif + courant pulsé continu | Circuits avec variateurs, chargeurs, électroménager moderne. |
| F | Courant haute fréquence | Certains équipements spéciaux, à vérifier au cas par cas. |
| B | Continu lisse et haute fréquence | Bornes de recharge, variateurs, installations spécifiques. |

**Tests** : bouton « Test » du DDR à actionner périodiquement (mensuel ou selon notice) ; sur installation réelle, mesure du temps de déclenchement avec un testeur de DDR par un électricien habilité. Un DDR qui ne déclenche pas au test doit être remplacé sans attendre.

> **Piège** : un DDR qui déclenche n'est pas forcément en cause. Il peut révéler un appareil qui fuit (chauffe-eau, machine à laver, rallonge humide). On isole les circuits pour trouver le fautif, on ne « shunte » jamais le DDR.

## 4.3 Terre, schémas de liaison et équipotentialité

| Schéma | Principe | Conséquence pratique |
| --- | --- | --- |
| TT | Neutre distributeur à la terre, masses de l'installation à une terre locale. | Très courant en logement : DDR obligatoire et terre de valeur suffisante. |
| TN-S | Neutre et protection (PE) séparés, mis à la terre au poste. | Courant de défaut élevé, coupure rapide par disjoncteur. |
| TN-C | Neutre et protection confondus (PEN). | Interdit dans certaines installations domestiques ; ne jamais bricoler. |
| IT | Installation isolée de la terre, surveillance de l'isolement. | Milieux industriels ou médicaux ; contrôle permanent. |

En logement (schéma TT), la **prise de terre** est reliée à la barrette de terre du tableau, puis à toutes les masses et aux **liaisons équipotentielles** (salle de bains, cuisine, canalisations métalliques). Le conducteur vert-jaune ne doit jamais être coupé, servant de neutre ou raccordé à un bornier actif.

**Valeurs indicatives** : une résistance de terre de quelques dizaines d'ohms est courante ; la valeur exigée dépend du DDR et de la norme (se référer à la mesure et à la NF C 15-100). On mesure avec un testeur de terre ou une pince de terre, jamais avec un multimètre ordinaire sur une prise.

## 4.4 TP 3 — Vérifier la terre et choisir ses protections

**Objectif** : contrôler la continuité de terre, comprendre le déclenchement d'un DDR et choisir les protections d'un petit tableau.

**Matériel** : maquette de tableau, multimètre en mode continuité, testeur de prise avec témoin de terre (ou testeur de terre selon disponibilité), disjoncteurs 10/16/20/32 A, DDR 30 mA, étiquettes, fiche de contrôle.

**Sécurité** : contrôle de continuité **hors tension** ; ne jamais tester la terre avec un multimètre sur des parties actives ; les essais sous tension se font uniquement sur maquette alimentée par une alimentation de sécurité ou sous supervision d'un formateur habilité.

**Étapes** :
1. Repérer la barrette de terre et le conducteur vert-jaune sur la maquette.
2. Hors tension, mesurer la continuité entre la barrette de terre et les masses métalliques (prises de terre, carcasse d'un appareil de classe I, rail DIN du tableau). Noter les valeurs.
3. Vérifier qu'aucun conducteur de terre n'est coupé ou utilisé comme neutre.
4. Choisir et poser les disjoncteurs : éclairage 10 A, prises 16 A, circuit spécialisé 32 A, en vérifiant la section associée.
5. Installer le DDR 30 mA en tête des circuits concernés, repérer les départs.
6. Sur maquette alimentée, appuyer sur « Test » : vérifier le déclenchement. Simuler un défaut de terre avec l'appareil de test adapté ou un dispositif pédagogique fourni (jamais avec un doigt ou un objet humide).
7. Remplir la fiche : valeurs de continuité, calibres choisis, résultat du test DDR, anomalies.

**Résultat attendu** : continuité de terre < quelques ohms sur les liaisons de protection (à comparer aux critères du formateur), DDR qui déclenche au test, calibres cohérents avec les sections, fiche complète.

## 4.5 À retenir

- La terre évacue, le DDR détecte et coupe, le disjoncteur protège le câble : chaque protection a son rôle.
- Un DDR 30 mA protège les personnes ; il ne dispense ni de la terre ni du disjoncteur.
- Courbe B = usage courant ; C = moteurs ; D = fortes pointes ; vérifier le pouvoir de coupure.
- Un DDR qui déclenche signale souvent un appareil défectueux ou humide : chercher la fuite, ne jamais le neutraliser.
- La terre se contrôle hors tension ; la mesure de terre se fait avec l'appareil adapté.
- En cas de doute sur une protection ou une terre : ne pas improviser, faire contrôler par un électricien habilité.
