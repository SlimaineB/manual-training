# Métiers techniques en pratique — plateforme de formations manuelles

Site : https://slimaineb.github.io/manual-training/

Trois formations pratiques en français pour apprendre un métier du bâtiment côté terrain — profil **opérateur / réparateur** : **électricité**, **froid & climatisation (frigoriste)** et **plomberie & sanitaire**. Chacune est disponible en version condensée (parcours essentiel de 2 à 4 heures), en version complète imprimable (une page) et en version éclatée par chapitre, avec TP guidés, examen final et annexes. L'accent est mis sur les gestes, l'outillage, les repères de terrain, le diagnostic, l'entretien et la réparation plutôt que sur la conception d'ingénieur.

## Formations disponibles

| Formation | Version condensée | Par chapitre | Version complète | Contenu |
|---|---|---|---|---|
| **Électricité en pratique** | https://slimaineb.github.io/manual-training/electricite/condense.html | https://slimaineb.github.io/manual-training/electricite/index.html | https://slimaineb.github.io/manual-training/electricite/cours-complet.html | Avant-propos + 8 modules, 6 TP, examen, annexes A à E |
| **Froid & climatisation en pratique (frigoriste)** | https://slimaineb.github.io/manual-training/frigoriste/condense.html | https://slimaineb.github.io/manual-training/frigoriste/index.html | https://slimaineb.github.io/manual-training/frigoriste/cours-complet.html | Avant-propos + 8 modules, 6 TP, examen, annexes A à E |
| **Plomberie & sanitaire en pratique** | https://slimaineb.github.io/manual-training/plomberie/condense.html | https://slimaineb.github.io/manual-training/plomberie/index.html | https://slimaineb.github.io/manual-training/plomberie/cours-complet.html | Avant-propos + 8 modules, 6 TP, examen, annexes A à E |

Portail : https://slimaineb.github.io/manual-training/

Portail local : ouvrir `index.html` dans un navigateur.

Total : 3 formations, 24 modules, 18 TP, 3 examens finaux, 15 annexes.

Chaque formation comporte 14 chapitres sources : avant-propos, 8 modules (chacun avec un TP), examen final (2 h, 100 points, seuil 70/100) et annexes A à E (glossaire, checklists et formulaires, sources et réglementation, aide-mémoire, corrigés des TP et de l'examen).

Chaque formation comporte aussi une version condensée pensée comme un parcours essentiel de 2 à 4 heures : un chapitre par module, avec notions expliquées progressivement, définitions, exemples chiffrés, pièges et points à retenir, puis un parcours de révision. Chaque chapitre renvoie directement aux sections correspondantes du cours complet (`cours-complet.html#ancre`).

La formation **Froid & climatisation** met l'accent sur l'installation et le dépannage de climatisation : pose et mise en service d'un split et d'un multi-split, épreuve azote, tirage au vide, charge, réglages SH/SC, diagnostic des pannes de clim et des PAC, avec checklists et aide-mémoire dédiés.

## Version audio (TTS)

Les trois versions condensées (**Électricité**, **Froid & climatisation**, **Plomberie & sanitaire**) disposent d'une version audio générée automatiquement avec Edge TTS, voix **`fr-FR-YvetteNeural`** en débit et hauteur normaux (`rate +0%`, `pitch +0Hz`). Chaque formation comporte 8 pistes, un lecteur intégré sur la page condensée, sur la page d'accueil du cours et dans chaque module (chapitres 1 à 8), ainsi qu'un lien direct « Écouter le condensé » sur le portail.

| Formation | Pistes | Durée | Poids MP3 |
|---|---:|---:|---:|
| Électricité | 8 | ~21,6 min | ~7,4 Mo |
| Froid & climatisation | 8 | ~18,1 min | ~6,2 Mo |
| Plomberie & sanitaire | 8 | ~22,7 min | ~7,8 Mo |

- `<formation>/audio/condense-01.mp3` à `condense-08.mp3` : pistes MP3 mono.
- `<formation>/audio/scripts/` : transcriptions lisibles des scripts parlés.
- `<formation>/audio/tracks.json` : métadonnées lues par le build (titres, durées, chemins, voix, débit, hauteur).
- `make_audio.py` : extrait les scripts parlés de `condense.md`, nettoie les termes techniques et génère les MP3 ; le build injecte automatiquement les lecteurs dès que `tracks.json` existe.

```bash
pip install edge-tts mutagen                 # dépendances de génération audio
python3 make_audio.py                        # génère les MP3 des trois formations
python3 make_audio.py plomberie --force      # régénère une formation
python3 make_audio.py --voice fr-FR-YvesNeural --rate +0% --pitch +0Hz   # autre voix
```

Après génération, reconstruire le site (`python3 build_course.py && python3 build.py`) : les lecteurs, les liens et le badge audio du portail sont ajoutés automatiquement. Les fichiers audio sont exclus de l'impression (`@media print`).

## Parcours de certification

Chaque avant-propos contient une section `Certification et parcours` qui rappelle les voies de certification et les limites du support :

- **Électricité** : habilitation électrique **NF C 18-510** (symboles B0, BS, BE, BR, B1V, B2V, BC) et titre professionnel **Électricien d'équipement** ; l'attestation d'habilitation est délivrée par l'employeur après formation et évaluation.
- **Frigoriste** : **attestation d'aptitude** à la manipulation des fluides frigorigènes, catégories A1/A2/B/C/D/E/V (arrêté du 21 novembre 2025, obligatoires au 1er janvier 2027 ; anciennes catégories I à IV valables jusqu'au 12 mars 2029), examen théorique et pratique devant un organisme évaluateur certifié COFRAC, en plus de l'attestation de capacité de l'entreprise.
- **Plomberie** : titre professionnel **Plombier chauffagiste** (niveau 3, deux CCP, nouveau nom au 3 mars 2026), plus selon l'activité les qualifications gaz (PG), l'attestation F-Gas (PAC, chauffe-eau thermodynamique) et l'habilitation électrique.

Le cours prépare aux épreuves et donne les réflexes attendus ; il ne délivre lui-même ni habilitation, ni attestation, ni titre professionnel.

Le portail propose une recherche plein texte, des filtres par métier et un menu latéral groupé et recherchable. Le catalogue est exporté dans `catalog.json`.

## Avertissement pédagogique

Ces supports sont conçus pour apprendre et s'entraîner. Ils ne remplacent ni une formation diplômante, ni les habilitations et attestations obligatoires :

- **Électricité** : l'habilitation électrique (NF C 18-510) est obligatoire pour intervenir sur une installation réelle ; les travaux sont réalisés hors tension ou selon une procédure encadrée.
- **Frigoriste** : la manipulation des fluides frigorigènes est réglementée (règlement F-Gas, Code de l'environnement) et réservée aux titulaires de l'attestation d'aptitude en vigueur ; le rejet à l'atmosphère est interdit, la récupération est obligatoire.
- **Plomberie** : les interventions sur le gaz et certains réseaux sous pression sont réservées à des professionnels qualifiés ; l'eau potable exige le respect des règles de protection contre le retour d'eau.

Les normes, versions et réglementations évoluent : vérifiez les sources officielles avant toute intervention et faites valider vos travaux par un professionnel qualifié.

## Structure du dépôt

- `catalog.py` : source de vérité du catalogue (formations, catégories, métadonnées du portail, configs de build, recherche et export JSON). Ajouter un contenu ici le publie dans les cartes, filtres et menus.
- `index.html` : portail de la plateforme (généré).
- `catalog.json` : export JSON du catalogue (généré).
- `build.py` : socle partagé (styles, scripts, portail) et génération de `index.html` et `catalog.json`.
- `build_course.py` : génère les formations déclarées dans `catalog.py` (`electricite`, `frigoriste`, `plomberie`) : page d'accueil, version condensée, pages par chapitre et version complète ; injecte les lecteurs audio si `<formation>/audio/tracks.json` existe.
- `make_audio.py` : génère les scripts parlés et les MP3 TTS des versions condensées (`edge-tts` requis).
- `<formation>/src/*.md` : sources Markdown, un H1 par fichier (avant-propos, module, examen ou annexe).
- `<formation>/condense.md` : source Markdown de la version condensée ; les liens pointent vers les ancres de `cours-complet.html`.
- `<formation>/condense.html` : version condensée générée.
- `<formation>/modules/*.html` : pages générées par chapitre.
- `<formation>/cours-complet.html` et `.md` : version complète générée.
- `<formation>/audio/` : pistes MP3, scripts parlés et `tracks.json` pour les formations disposant d'une version audio.
- `verify.py` : vérifications automatiques (sources, ancres, liens, médias audio, IDs, scripts, catalogue).
- `README.md` : ce fichier.

## Construire localement

Prérequis : Python 3, module `markdown` (`pip install markdown`), Node.js pour vérifier le JavaScript généré.

```bash
python3 build_course.py                 # reconstruit toutes les formations déclarées dans catalog.py
python3 build_course.py electricite     # reconstruit une seule formation
python3 build.py                        # reconstruit le portail et catalog.json
python3 verify.py                       # vérifie sources, pages, ancres, liens et scripts
```

## Vérifications

- `python3 -m py_compile build.py build_course.py catalog.py verify.py`
- Chaque page HTML ne contient pas d'ID dupliqué, de lien local cassé, d'ancre manquante, de balise non équilibrée ni de fence Markdown brute.
- Chaque bloc `<script>` inline est valide (`node --check`).
- Chaque source comporte un seul H1, des fences équilibrées et aucun caractère CJK parasite.
- Chaque version condensée existe et ses liens pointent vers des ancres valides du cours complet.
- `catalog.json` et le portail sont synchronisés avec `catalog.py`, sans placeholders `__...__`.
- Les lecteurs `<audio>` pointent vers des fichiers existants et `tracks.json` référence des pistes présentes.

## Sorties attendues

Résultat de la dernière reconstruction :

```text
electricite: 15 chapitres + index, 22571 mots, 221 Ko (complet)
frigoriste: 15 chapitres + index, 30982 mots, 287 Ko (complet)
plomberie: 15 chapitres + index, 35658 mots, 312 Ko (complet)
PLATEFORME: index.html (3 cours, 24 modules, 18 TP, 3 examens)
OK : 3 formations, 55 pages HTML vérifiées, sources et ancres valides.
```

## Publier sur GitHub

```bash
git init
git add -A
git commit -m "Plateforme de formations pratiques : électricité, froid & climatisation, plomberie"
git branch -M main
git remote add origin https://github.com/SlimaineB/manual-training.git
git push -u origin main
```

Le site est statique (HTML/CSS/JS, fichier `.nojekyll` présent) et peut être publié directement via GitHub Pages.
