# Annexe D — Aide-mémoire

Synthèse de poche à réviser avant un TP, une intervention ou l'examen final. Les valeurs sont des ordres de grandeur pédagogiques : les DTU, normes NF EN 806 / NF EN 1717 / NF EN 12056, notices et prescriptions du fabricant font foi.

## D.1 Les réflexes sécurité

1. **Identifier avant de couper** : eau froide (bleu), eau chaude (rouge), évacuations, chauffage, électricité, gaz.
2. **Couper l'eau** au bon organe, dépressuriser par un point bas ou un robinet avant tout démontage ; **jamais** un raccord sous pression.
3. **Électricité** : couper, vérifier l'absence de tension, consigner ; outillage sur différentiel 30 mA, hors des flaques. Sur un chauffe-eau : couper **avant** d'ouvrir, ne jamais mettre sous tension un ballon vide.
4. **Gaz** : toute intervention est réservée à un professionnel qualifié. Odeur de gaz : pas d'interrupteur, ouvrir les fenêtres, couper si possible, évacuer, appeler le distributeur ou le 112.
5. **Eau potable** : jamais de raccord permanent avec un circuit de chauffage, d'arrosage ou une machine sans protection adaptée (NF EN 1717).
6. **Gel** : jamais de chalumeau ni d'eau bouillante ; fermer l'amont, ouvrir le robinet, chauffer progressivement au sèche-cheveux.
7. **Produits chimiques** : jamais de mélange soude + acide ni Javel + acide ; jamais de déboucheur sur canalisation totalement bouchée ; gants, lunettes, ventilation ; en cas de projection : rincer 15 minutes, centre antipoison ou 15 avec l'étiquette.
8. **Brasage** : extincteur à portée, pas de matière inflammable, local ventilé, baguette approchée du raccord chaud.
9. **EPI** : lunettes, gants adaptés, chaussures de sécurité ; visière et gants étanches pour le débouchage ; gants cuir pour le brasage.
10. **Hygiène** : bâches, désinfection du matériel et des siphons, déchets évacués, chantier propre.

## D.2 Formulaire et conversions

```text
1 bar = 100 kPa = 0,1 MPa ≈ 10,2 mCE        1 mCE ≈ 0,098 bar ≈ 0,1 bar
1 L = 10⁻³ m³        1 L/min = 1,667 × 10⁻⁵ m³/s
Q = v × S        S = π × D² / 4 (D intérieur en m)        v = Q / S
Pente : chute (cm) = longueur (m) × pente (cm/m)        1 cm/m = 1 %
Pertes de charge : Δp ∝ v² (débit doublé → pertes × 4)
Énergie de chauffe : E (kWh) = m (kg) × 4,18 × ΔT (K) / 3 600
Volume d'eau chaude : V_ch = V_mélange × (T_mélange − T_froide) / (T_chaude − T_froide)
Débit d'un émetteur : q (m³/h) = P (kW) / (1,163 × ΔT)
Vase d'expansion chauffage : volume d'expansion ≈ 3,5 % du volume d'eau
Loi de Pascal : P (bar) = P1 × (273 + t) / (273 + t1)
10 m de hauteur d'eau ≈ 1 bar
```

## D.3 Repères par domaine

| Domaine | Repère |
| --- | --- |
| Pressions | Réseau 2 à 4 bar ; après réducteur 2,5 à 3 bar ; minimum 1 à 1,5 bar à une douche |
| Vitesses | 0,5 à 2 m/s en distribution ; pertes 0,08–0,10 bar/10 m à 1 m/s ; 0,32–0,38 à 2 m/s |
| Débits | Lavabo 10–12 L/min ; lave-mains 8–10 ; douche 12–15 ; baignoire 20–24 ; évier 12 ; lave-linge / lave-vaisselle 10–12 ; WC 8–10 ; jardin 15–18 |
| Simultanéité | 0,5 à 0,8 |
| Eau chaude sanitaire | Ballon 55–60 °C (60 °C conseillé) ; retour de bouclage ≥ 50 °C ; mitigeur thermostatique ≤ 38 °C ; légionelle entre 25 et 45 °C |
| Capacité ballon | 75–100 L par personne (1 pers.) ; 100–150 L (2) ; 150–200 L (3) ; 200–250 L (4) |
| Pentes évacuation | Ø 32 : 2 cm/m ; Ø 40/50 : 1 à 2 cm/m ; Ø 80/100 : 1 cm/m ; Ø 125–160 : 0,5 à 1 cm/m |
| Siphon | Garde d'eau 50 mm minimum ; démontable et accessible |
| Ventilation primaire | Chute prolongée en toiture, même diamètre, sans réduction, sans raccord à la VMC |
| Chauffe-eau | Contrôle annuel du groupe et du vase ; anode magnésium tous les 2 à 3 ans ; détartrage selon l'eau |
| Chauffage | 60–75 °C en classique ; 35–55 °C en condensation/PAC ; 25–40 °C en plancher chauffant ; ΔT 10–20 K (5–15 K en basse température) |
| Vase d'expansion | ≈ 3,5 % du volume d'eau (300 L → 10,5 L, vase de 12 à 18 L) ; gonflage ≈ 0,5 bar sous la pression de remplissage à froid ; soupape 3 bar |
| Puissance chauffage | 10–20 W/m³ (très bien isolé) ; 20–35 W/m³ (RT 2012) ; 35–50 W/m³ (moyen) ; 50–80 W/m³ (peu isolé) |
| Radiateur basse température | À 45/40 °C, environ 35 à 40 % de la puissance nominale (ΔT 50 K) |
| Épreuve d'étanchéité | Environ 1,5 fois la pression maximale de service sans dépasser la pression admissible ; ≥ 30 min ; relevé de pression et de température |
| Coupe / pente / supports | Coupe d'équerre, ébavurage, calibrage PER/multicouche ; supports tous les 0,5 à 1 m |

## D.4 Catégories de retour d'eau (NF EN 1717)

| Catégorie | Risque | Protection type |
| --- | --- | --- |
| 1 | Aucun risque | Aucune protection particulière |
| 2 | Altération du goût, de l'odeur, de la couleur ou de la température | Clapet anti-retour AA/AB ou dispositif équivalent |
| 3 | Danger pour la santé (substances dangereuses) | Disconnecteur BA ou CA contrôlable |
| 4 | Danger mortel (substances très toxiques ou radioactives) | Disconnecteur BA/CA ou rupture totale adaptée |
| 5 | Risque microbien ou viral grave | **Coupure physique** : surverse, écoulement libre, entrée d'air (ex. arrosage, machine, piscine) |

## D.5 Chaîne d'eau froide et points de contrôle

```text
Branchement PEHD → compteur → vanne d'arrêt → clapet anti-retour → filtre à tamis
→ réducteur (2,5 à 3 bar) → disconnecteur si risque → nourrice → robinets d'arrêt par appareil
```

- Pression faible : lire au manomètre **après le compteur**, **après le filtre** puis **après le réducteur** pour localiser la cause.
- Chaque organe reste **accessible** ; chaque départ est repéré (EF bleu, EC rouge), étiqueté, et tracé sur un plan.
- Réseau encastré sous gaine, hors gel, ou calorifugé/vidangeable.
- Après pose : épreuve d'étanchéité écrite avant fermeture, rinçage, purge, contrôle des débits.

## D.6 Repères de dépannage express

| Symptôme | Piste principale | Vérification / action |
| --- | --- | --- |
| Fuite sous l'évier, l'eau continue malgré le petit robinet fermé | Robinet d'arrêt qui ne ferme pas, fuite en amont, siphon | Couper au compteur, sécher, papier absorbant, localiser, réparer |
| Robinet goutte-à-goutte | Cartouche usée, joints | Remplacer cartouche et joints |
| Eau tiède au lieu de chaude | Cartouche à l'envers, clapets inversés | Remonter la cartouche, inverser les raccords |
| Eau chaude qui remonte dans l'eau froide | Clapet anti-retour absent ou HS | Poser ou remplacer le clapet |
| Débit faible à l'eau chaude | Mousseur entartré, flexible plié, clapet | Détartrer, remplacer le flexible |
| Pas d'eau chaude | Disjoncteur, thermostat en sécurité, résistance | Réarmer, tester, remplacer le thermostat ou la résistance |
| Eau bouillante | Thermostat bloqué | Couper, remplacer le thermostat, vérifier le groupe |
| Groupe de sécurité qui goutte en permanence | Vase d'expansion sanitaire dégonflé ou percé, soupape entartrée | Contrôler/regonfler/remplacer le vase, vérifier la soupape, ne jamais boucher |
| Disjoncteur qui saute | Résistance fuyarde, humidité | Sécher, remplacer la résistance ou le joint |
| Glouglou + odeur au lavabo | Siphon désamorcé, ventilation bouchée ou insuffisante | Nettoyer le siphon, rétablir la ventilation |
| Odeur sans glouglou | Siphon absent ou sec, joint de WC | Vérifier le siphon et le joint, remplir |
| Eau qui remonte | Bouchon en aval | Ne pas inonder, déboucher ou appeler |
| Radiateur froid en haut | Air | Purger, compléter la pression |
| Radiateur froid en bas | Boues | Vidanger, rincer, désembouer, inhibiteur |
| Un radiateur froid, les autres chauds | Tête bloquée, robinet fermé, air, déséquilibre | Ouvrir, purger, débloquer, équilibrer |
| Pression qui monte en chauffe | Vase dégonflé ou percé | Regonfler ou remplacer le vase |
| Claquement à la chauffe | Dilatation des tubes | Ajouter un support, laisser du jeu |
| Bruit de bélier | Air, fixation, fermeture brutale | Purger, fixer, fermer progressivement, anti-bélier |

## D.7 Les gestes qui font l'étanchéité

- **Cuivre** : coupe d'équerre, ébavurage, décapage ; chauffer le raccord (pas la baguette), cordon continu, refroidissement sans déplacement, essuyage.
- **PER / multicouche** : calibrage, profondeur marquée, raccord et mâchoire du même système, sertissage contrôlé au gabarit go/no-go ; un sertissage raté se coupe et se refait.
- **PVC collage** : dégraisser, encoller manchon puis tube, emboîter quart de tour, maintenir 30 s, attendre ≈ 24 h avant l'eau.
- **Filetage métal** : filasse + pâte dans le sens du filetage ; PTFE en dépannage ; jamais de filasse ni de PTFE sur un raccord à joint plat.
- **Silicone** : surface propre, sèche et dégraissée, largeur régulière, lissage immédiat ; ne remplace pas un joint mécanique.
- **Manchon isolant** obligatoire entre cuivre et acier galvanisé (corrosion galvanique).
- **Joints neufs** à chaque démontage ; **deux clés** pour serrer un raccord ; remontée modérée.
