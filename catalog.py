#!/usr/bin/env python3
"""Catalogue unique de la plateforme : source de vérité du portail, du menu et des builds."""
from html import escape

CATEGORIES = [
    {"id": "electricite", "label": "Électricité"},
    {"id": "froid", "label": "Froid & climatisation"},
    {"id": "plomberie", "label": "Plomberie & sanitaire"},
]

CATALOG = [
    {
        "key": "electricite",
        "builder": "course",
        "kind": "Formation pratique",
        "title": "Électricité en pratique",
        "short_title": "Électricité",
        "category": "electricite",
        "level": "Opérateur / réparateur",
        "tags": ["Électricité", "Dépannage", "Réparation", "Entretien", "Sécurité", "Tableau", "Mesures", "Habilitation"],
        "summary": "Sécurité et gestes de base, lecture de schéma, câbles et calibres, protections et terre, tableau électrique, éclairage et appareillage, moteurs et circuits de commande, mesures et diagnostic de pannes : le métier d'opérateur-réparateur en électricité.",
        "stats": ["8 modules", "6 TP", "Examen"],
        "href": "electricite/index.html",
        "full_href": "electricite/cours-complet.html",
        "brand": "Électricité en pratique",
        "course_title": "Électricité en pratique",
        "eyebrow": "Électricité &amp; dépannage &middot; Opérateur / réparateur",
        "title_html": "Électricité<br><span>en pratique</span>",
        "subtitle": "De la prise de mesures en sécurité au dépannage : repères de terrain, lecture de schéma, câblage d'un tableau, protections, éclairage, commande moteur, outillage et méthode de diagnostic pour intervenir, entretenir et réparer.",
        "chips": '<span class="chip">Avant-propos + 8 modules</span><span class="chip">6 TP guidés</span><span class="chip">Examen final</span><span class="chip">Édition décembre 2026</span>',
        "audience": "Apprentis, opérateurs, agents de maintenance, bricoleurs avancés et réparateurs débutants",
        "format": "Auto-rythmé ou atelier pratique &middot; 32 h + TP &middot; par chapitre ou une page",
        "prereqs": "Aucun prérequis technique. Les TP se font hors tension ou sur maquette ; sur installation réelle, l'habilitation électrique et l'encadrement sont obligatoires.",
        "description": "Formation pratique d'électricité pour opérateur et réparateur : sécurité, repères, schémas, câbles, protections, tableau, éclairage, moteurs, mesures, diagnostic de pannes, entretien et remplacement de pièces.",
    },
    {
        "key": "frigoriste",
        "builder": "course",
        "kind": "Formation pratique",
        "title": "Froid & climatisation en pratique (frigoriste)",
        "short_title": "Frigoriste — froid & clim",
        "category": "froid",
        "level": "Opérateur / réparateur",
        "tags": ["Frigoriste", "Froid", "Climatisation", "Installation clim", "Split", "Multi-split", "Dépannage clim", "PAC", "Réparation", "Entretien", "Fluides frigorigènes", "F-Gas"],
        "summary": "Bases pratiques du froid, fluides et obligations F-Gas, cycle frigorifique, composants, brasage, tirage au vide et charge, diagnostic et réparation des pannes, installation et dépannage de climatisation (split, multi-split, PAC), entretien et sécurité : le métier d'opérateur-réparateur en froid et climatisation.",
        "stats": ["8 modules", "6 TP", "Examen"],
        "href": "frigoriste/index.html",
        "full_href": "frigoriste/cours-complet.html",
        "brand": "Froid &amp; climatisation en pratique",
        "course_title": "Froid & climatisation en pratique (frigoriste)",
        "eyebrow": "Froid, clim &amp; dépannage &middot; Opérateur / réparateur",
        "title_html": "Froid &amp; climatisation<br><span>en pratique</span>",
        "subtitle": "Fort accent sur l'installation et le dépannage de climatisation : pose et mise en service d'un split, multi-split et PAC, charge et tirage au vide, diagnostic des pannes, entretien, avec les repères de terrain, l'outillage et les gestes du frigoriste.",
        "chips": '<span class="chip">Avant-propos + 8 modules</span><span class="chip">6 TP guidés</span><span class="chip">Examen final</span><span class="chip">Édition décembre 2026</span>',
        "audience": "Apprentis frigoristes, opérateurs, agents de maintenance, installateurs et réparateurs débutants",
        "format": "Auto-rythmé ou atelier sur bancs &middot; 32 h + TP &middot; par chapitre ou une page",
        "prereqs": "Aucun prérequis technique. La manipulation des fluides frigorigènes est réglementée : les TP se font sur bancs de formation et l'attestation d'aptitude est obligatoire pour intervenir sur un équipement réel.",
        "description": "Formation pratique de frigoriste pour opérateur et réparateur, orientée installation et dépannage de climatisation : repères du froid, fluides et F-Gas, cycle, composants, brasage, tirage au vide, charge, pose et mise en service d'un split, diagnostic et réparation des pannes de clim, PAC, entretien et sécurité.",
    },
    {
        "key": "plomberie",
        "builder": "course",
        "kind": "Formation pratique",
        "title": "Plomberie & sanitaire en pratique",
        "short_title": "Plomberie & sanitaire",
        "category": "plomberie",
        "level": "Opérateur / réparateur",
        "tags": ["Plomberie", "Sanitaire", "Dépannage", "Réparation", "Entretien", "Eau", "Évacuation", "ECS", "Cuivre", "PER"],
        "summary": "Bases pratiques de l'eau, matériaux et raccords, alimentation en eau froide, eau chaude sanitaire, évacuations, appareils sanitaires et robinetterie, chauffage, dépannage, entretien et remplacement de pièces : le métier d'opérateur-réparateur en plomberie.",
        "stats": ["8 modules", "6 TP", "Examen"],
        "href": "plomberie/index.html",
        "full_href": "plomberie/cours-complet.html",
        "brand": "Plomberie &amp; sanitaire en pratique",
        "course_title": "Plomberie & sanitaire en pratique",
        "eyebrow": "Plomberie &amp; dépannage &middot; Opérateur / réparateur",
        "title_html": "Plomberie &amp; sanitaire<br><span>en pratique</span>",
        "subtitle": "De la fuite au remplacement de pièce : repères de terrain, gestes de coupe, sertissage et brasage, raccordements, pentes, chauffe-eau, WC et robinetterie, outillage et méthode de dépannage pour intervenir et réparer.",
        "chips": '<span class="chip">Avant-propos + 8 modules</span><span class="chip">6 TP guidés</span><span class="chip">Examen final</span><span class="chip">Édition décembre 2026</span>',
        "audience": "Apprentis plombiers, opérateurs, agents de maintenance, rénovateurs et réparateurs débutants",
        "format": "Auto-rythmé ou atelier pratique &middot; 32 h + TP &middot; par chapitre ou une page",
        "prereqs": "Aucun prérequis technique. Les interventions sur le gaz et certains réseaux sous pression sont réservées à des professionnels qualifiés ; les TP se font sur plateaux pédagogiques.",
        "description": "Formation pratique de plomberie et sanitaire pour opérateur et réparateur : repères de l'eau, raccords et matériaux, eau froide, ECS, évacuations, appareils sanitaires, robinetterie, chauffage, dépannage, entretien et mise en service.",
    },
]

for _course in CATALOG:
    _course.setdefault("condensed_href", f'{_course["key"]}/condense.html')

COURSES = {c["key"]: c for c in CATALOG if c.get("builder") == "course"}


def category_label(category_id):
    for category in CATEGORIES:
        if category["id"] == category_id:
            return category["label"]
    return category_id


def search_text(course):
    parts = [
        course.get("title", ""),
        course.get("short_title", ""),
        course.get("kind", ""),
        course.get("level", ""),
        category_label(course.get("category", "")),
        " ".join(course.get("tags", [])),
        course.get("summary", ""),
        course.get("description", ""),
        course.get("key", ""),
    ]
    return " ".join(parts).lower()


def escape_attr(value):
    return escape(str(value), quote=True)


def catalog_json():
    """Catalogue sérialisable pour un futur moteur de recherche ou une application cliente."""
    return [
        {
            "key": c["key"],
            "kind": c["kind"],
            "title": c["title"],
            "short_title": c["short_title"],
            "category": c["category"],
            "category_label": category_label(c["category"]),
            "level": c["level"],
            "tags": c["tags"],
            "summary": c["summary"],
            "stats": c["stats"],
            "href": c["href"],
            "condensed_href": c["condensed_href"],
            "full_href": c["full_href"],
            "search": search_text(c),
        }
        for c in CATALOG
    ]
