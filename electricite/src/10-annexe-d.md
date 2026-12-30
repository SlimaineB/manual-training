# Annexe D — Aide-mémoire

Synthèse de poche pour réviser avant un TP, un dépannage ou l'examen final. Ce mémo ne remplace pas le cours complet ni la norme en vigueur.

## D.1 Les réflexes sécurité en 10 points

1. **Ne jamais travailler sous tension** ; toute intervention sur l'installation fixe relève d'une habilitation.
2. **Consigner** : séparer → condamner → identifier → VAT → terre et court-circuit (ou ruban).
3. **VAT** sur tous les conducteurs actifs, appareil testé avant et après sur une source connue ; le tournevis néon ne prouve rien.
4. **EPI** : gants isolants, lunettes, chaussures de sécurité, vêtements couvrants, outillage isolé.
5. **Multimètre CAT III 600 V minimum** dans un tableau ; cordons conformes et vérifiés.
6. **Ohmmètre, continuité, mégohmmètre** : uniquement hors tension, circuit déchargé ; déconnecter les récepteurs sensibles.
7. **Ne jamais neutraliser** un DDR, un fusible, un relais thermique ou une terre.
8. **Un déclenchement est une information** : ne pas réarmer sans hypothèse ; chercher la cause.
9. **Barrette de terre** ouverte pour la mesure → **rebranchée et serrée** après.
10. **Doute ou défaut** : arrêter, sécuriser, alerter, faire intervenir un électricien habilité.

## D.2 Valeurs et seuils à connaître

| Grandeur | Valeur repère |
| --- | --- |
| Perception / tétanisation / fibrillation (50 Hz) | ≈ 0,5 mA / ≈ 10 mA / 20–30 mA |
| Domaines de tension (AC) | TBT ≤ 50 V ; BT 50–1 000 V ; HTA 1–50 kV ; HT > 50 kV |
| Réseau logement | 230 V phase-neutre ; 400 V entre phases |
| Tolérance réseau | 230 V ± 10 % (207–253 V) |
| Continuité PE | < 1 Ω |
| Isolement (500 V DC) | ≥ 0,5 MΩ (viser ≥ 1 MΩ) |
| Terre (TT) | Ra ≤ 50 / IΔn ; viser < 100 Ω (≈ 1 667 Ω maxi pour 30 mA) |
| DDR 30 mA | Déclenchement < 300 ms |
| Chute de tension | ≤ 3 % éclairage ; ≤ 5 % autres usages (réseau public BT) |
| Éclairement | Couloir 50–100 lx ; séjour/chambre 100–200 lx ; cuisine/bureau 200–500 lx |
| Température de couleur | 2700–3000 K chaud ; 4000 K neutre ; 5000–6500 K froid |
| IRC | ≥ 80 en logement |

## D.3 Formulaire

```text
U = R × I                         I = P / (U × cos φ)             P = U × I × cos φ
P_tri = √3 × U × I × cos φ × η   R = U² / P                      E (kWh) = P (kW) × t (h)
ΔU_mono = 2 × ρ × L × I × cos φ / S        ΔU_tri = √3 × ρ × L × I × cos φ / S
ΔU % = 100 × ΔU / U               ρ cuivre ≈ 0,023 Ω·mm²/m (0,0172 à 20 °C selon usage, 0,023 retenu couramment)
Iz' = Iz × k_température × k_groupement        Ib ≤ In ≤ Iz'
I_f (TT) = U / (Ra + Rb)          Ra ≤ 50 / IΔn
ns = 60 × f / p                   n ≈ ns × (1 − g)   (g = glissement, quelques %)
Éclairage : n = E × S / (Φ × U)   (U ≈ 0,5 ; n arrondi au supérieur)
```

## D.4 Tables de poche

### Couleurs et repères

| Conducteur | Couleur usuelle | Repère triphasé |
| --- | --- | --- |
| Phase | Brun (ou noir, gris) | L1 brun, L2 noir, L3 gris |
| Neutre | Bleu | N bleu |
| Protection (PE) | Vert-jaune exclusivement | PE |
| Navette de va-et-vient | Autre couleur (souvent orange ou violet) | — |

> En rénovation : **mesurer et tester**, ne jamais se fier à la couleur seule.

### Sections et calibres usuels (logement)

| Circuit | Section | Calibre |
| --- | --- | --- |
| Éclairage | 1,5 mm² | 10 A (16 A possible) |
| Prises | 2,5 mm² | 16 A (20 A possible) |
| Chauffe-eau, lave-linge | 2,5 mm² | 20 A dédié |
| Cuisson monophasée | 6 mm² | 32 A dédié |
| IRVE | 10 mm² (repère) | 40 A dédié |

### Courbes de disjoncteur

| Courbe | Déclenchement magnétique | Emploi |
| --- | --- | --- |
| B | 3–5 In | Résistif, prises, éclairage |
| C | 5–10 In | Usage général, moteurs |
| D | 10–20 In | Fortes pointes |

### DDR

| Type | Sensible à | Emploi typique |
| --- | --- | --- |
| AC | Alternatif sinusoïdal | Circuits simples sans électronique |
| A | Alternatif + continu pulsé | Électroménager, variateurs, chargeurs |
| F | Continu lisse + HF | Équipements spécifiques |
| B | Continu lisse + HF | Bornes de recharge, variateurs, installations spécifiques |

### Volumes des salles d'eau (repères)

| Volume | Zone | Règle clé |
| --- | --- | --- |
| 0 | Intérieur du bac / receveur | TBTS 12 V uniquement, IPX7 ; aucun appareillage 230 V |
| 1 | Au-dessus du volume 0 jusqu'à 2,25 m | IPX4 ; aucun appareillage 230 V |
| 2 | 60 cm autour du volume 1 | IPX4 ; prise rasoir à transformateur de séparation admise |
| Hors volume | Reste de la pièce | Règles normales ; DDR 30 mA et liaison équipotentielle |

### Symboles d'habilitation (repères)

| Symbole | Ce que le titulaire peut faire |
| --- | --- |
| B0 | Opérations d'ordre non électrique à proximité d'installations ; aucune opération électrique |
| BS | Remplacements à l'identique, raccordements sur circuit en attente, réarmement ; circuits terminaux ≤ 400 V / ≤ 32 A |
| BE + attribut | Essai, Vérification, Mesurage ou Manœuvre selon l'attribut |
| BR | Intervention BT générale : dépannage, mesures, remplacement, raccordement ; consignation pour son propre compte |
| B1V | Exécutant de travaux BT au voisinage renforcé (sous chargé de travaux) |
| B2V | Chargé de travaux BT au voisinage renforcé |
| BC | Chargé de consignation BT (pour des tiers) |

## D.5 Méthode de diagnostic en 8 étapes

1. **Questionner** : depuis quand, quoi changé, quel appareil, quel circuit ?
2. **Sécuriser** : couper, condamner, VAT, baliser.
3. **Observer** : traces, odeurs, échauffement, borne desserrée, câble abîmé.
4. **Formuler des hypothèses** (2 à 3) classées par probabilité.
5. **Tester par élimination** : une mesure par hypothèse, noter la valeur et l'unité.
6. **Réparer** : une seule modification à la fois, pièce adaptée.
7. **Vérifier** : continuité, isolement, essai fonctionnel, absence d'échauffement.
8. **Tracer** : rapport écrit (constat, mesures, cause, réparation, essais, réserves).

## D.6 Pannes express

| Symptôme | Premières pistes |
| --- | --- |
| Rien ne fonctionne | AGCP/DDR déclenché, absence réseau, coupure générale |
| Un circuit sans courant, disjoncteur armé | Phase ou neutre coupé, borne desserrée, prise HS, disjoncteur ouvert en interne |
| Disjoncteur qui déclenche à l'usage | Surcharge, appareil en court-circuit, prise desserrée |
| DDR qui déclenche | Fuite d'un appareil (chauffe-eau, lave-linge), humidité, câble abîmé, prise d'eau extérieure |
| Éclairage faible / clignotant | Chute de tension, LED incompatible variateur, faux contact |
| Moteur qui ne démarre pas | Commande ouverte (arrêt, urgence, thermique), bobine HS, absence de phase |
| Moteur qui s'arrête au relâchement du bouton | Auto-maintien absent ou contact 13-14 HS |
| Moteur qui chauffe | Surcharge mécanique, ventilation, tension, réglage thermique, enroulement |
| Odeur de brûlé dans le tableau | Borne desserrée ou appareil surchargé : couper, remplacer, chercher la cause |

## D.7 Câblage express : démarrage direct avec auto-maintien

```text
Puissance : L1/L2/L3 → Q1 (sectionneur ou disjoncteur moteur) → KM1 (1-2, 3-4, 5-6)
            → F1 (relais thermique) → Moteur U1-V1-W1 ; PE sur la carcasse.

Commande (exemple 230 V) :
Phase → 95-96 F1 (NC) → S1 arrêt d'urgence (NC) → S0 arrêt (NC)
      → [ S2 marche (NO) || 13-14 KM1 (NO) ] → A1 bobine KM1 → A2 neutre.
```

- Régler F1 au courant nominal inscrit sur la plaque du moteur.
- Relire la plaque avant de coupler : **230 V Δ / 400 V Y** → étoile sur 400 V, triangle sur 230 V.
- Inverser le sens : permuter deux phases **hors tension**.
