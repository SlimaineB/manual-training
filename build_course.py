#!/usr/bin/env python3
"""Construit un cours autonome : page complète, chapitres éclatés et page de garde."""
import json
import re
import sys
from html import escape, unescape
from pathlib import Path

import markdown

from build import (
    CSS, MULTI_CSS, SCRIPT,
    make_markdown, wrap_tables, render_page_toc,
    render_global_toc, render_toc_html, render_toc_md,
)
from catalog import COURSES, escape_attr

ROOT = Path(__file__).resolve().parent


def split_sources(src_dir):
    chunks = []
    for path in sorted(src_dir.glob("*.md")):
        lines = [
            line for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() != "<!-- TOC -->"
        ]
        current = []
        in_fence = False
        for line in lines:
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
            if not in_fence and line.startswith("# "):
                if current:
                    text = "\n".join(current).strip()
                    if text:
                        chunks.append(text)
                current = [line]
            else:
                current.append(line)
        if current:
            text = "\n".join(current).strip()
            if text:
                chunks.append(text)
    return chunks


def slug_for(title):
    if title.startswith("Avant-propos"):
        return "avant-propos", "front"
    if title.startswith("Examen"):
        return "examen", "exam"
    m = re.match(r"Module\s+(\d+)", title)
    if m:
        return f"module-{int(m.group(1)):02d}", "module"
    m = re.match(r"Annexe\s+([A-Z])", title)
    if m:
        return f"annexe-{m.group(1).lower()}", "annexe"
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "chapitre", "module"


def render_chunk(chunk_md):
    md = make_markdown()
    body = wrap_tables(md.convert(chunk_md))
    tokens = md.toc_tokens
    title = unescape(tokens[0]["name"]) if tokens else chunk_md.splitlines()[0].lstrip("# ").strip()
    children = [
        {**c, "name": unescape(c["name"])}
        for c in (tokens[0].get("children", []) if tokens else [])
        if c["level"] == 2
    ]
    slug, category = slug_for(title)
    return {
        "title": title,
        "slug": slug,
        "category": category,
        "body": body,
        "children": children,
    }


def split_card_title(title):
    if " — " in title:
        kicker, rest = title.split(" — ", 1)
        rest = rest[:1].upper() + rest[1:]
    else:
        kicker, rest = "Chapitre", title
    return kicker, rest


def cards_html(chunks, prefix=""):
    def card(ch):
        kicker, rest = split_card_title(ch["title"])
        count = len(ch["children"])
        meta = f"{count} sections" if count else "1 page"
        return (
            f'<a class="chapter-card" href="{prefix}{ch["slug"]}.html">'
            f'<span class="card-kicker">{escape(kicker)}</span>'
            f'<strong>{escape(rest)}</strong>'
            f'<span class="card-meta">{meta}</span></a>'
        )
    groups = [
        ("Avant-propos et modules", [c for c in chunks if c["category"] in ("front", "module", "exam")]),
        ("Annexes", [c for c in chunks if c["category"] == "annexe"]),
    ]
    out = []
    for heading, items in groups:
        if not items:
            continue
        out.append(f"<h2>{heading}</h2>")
        out.append('<div class="chapter-grid">')
        out.extend(card(c) for c in items)
        out.append("</div>")
    return "\n".join(out)


def drawer_toc(chunks, prefix="", current_slug=None):
    out = ['<ol class="toc-list">']
    for ch in chunks:
        if current_slug == ch["slug"]:
            href = "#top"
        else:
            href = f'{prefix}{ch["slug"]}.html'
        out.append(f'<li><a href="{href}">{escape(ch["title"])}</a>')
        if ch["children"]:
            out.append('<ul class="toc-sub">')
            for c in ch["children"]:
                if current_slug == ch["slug"]:
                    anchor = f'#{c["id"]}'
                else:
                    anchor = f'{prefix}{ch["slug"]}.html#{c["id"]}'
                out.append(f'<li><a href="{anchor}">{escape(c["name"])}</a></li>')
            out.append('</ul>')
        out.append('</li>')
    out.append('</ol>')
    return "\n".join(out)


def pager(chunks, index, landing="../index.html"):
    prev_link = f'<a class="prev" href="{landing}"><small>Sommaire</small>← Tous les chapitres</a>'
    next_link = f'<a class="next" href="{landing}"><small>Fin du cours</small>Retour au sommaire</a>'
    if index > 0:
        prev = chunks[index - 1]
        prev_link = (
            f'<a class="prev" href="{prev["slug"]}.html"><small>Chapitre précédent</small>'
            f'← {escape(prev["title"])}</a>'
        )
    if index < len(chunks) - 1:
        nxt = chunks[index + 1]
        next_link = (
            f'<a class="next" href="{nxt["slug"]}.html"><small>Chapitre suivant</small>'
            f'{escape(nxt["title"])} →</a>'
        )
    return f'<nav class="pager no-print" aria-label="Navigation entre chapitres">{prev_link}{next_link}</nav>'


def format_duration(seconds):
    try:
        total = max(0, int(round(float(seconds))))
    except (TypeError, ValueError):
        total = 0
    return f"{total // 60}:{total % 60:02d}"


def load_audio(course_key):
    meta_path = ROOT / course_key / "audio" / "tracks.json"
    if not meta_path.exists():
        return None
    try:
        data = json.loads(meta_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    tracks = []
    for track in data.get("tracks", []):
        src = track.get("src")
        if src and (ROOT / course_key / src).exists():
            tracks.append(track)
    if not tracks:
        return None
    data["tracks"] = tracks
    data["total_duration"] = sum(float(t.get("duration", 0)) for t in tracks)
    return data


def module_audio_html(course_key, audio, num):
    track = next((t for t in audio["tracks"] if int(t.get("num", 0)) == int(num)), None)
    if not track:
        return ""
    title = escape(track.get("title", "Chapitre"))
    src = "../" + escape_attr(track["src"])
    duration = format_duration(track.get("duration"))
    links = [f'Durée {duration}']
    links.append(f'<a href="{src}" download>Télécharger le MP3</a>')
    script_rel = track.get("script")
    if script_rel and (ROOT / course_key / script_rel).exists():
        links.append(f'<a href="../{escape_attr(script_rel)}">Transcription</a>')
    links.append('<a href="../condense.html#audio-condense">Toutes les pistes audio</a>')
    return (
        '<section class="audio-box no-print" aria-label="Version audio du chapitre">'
        '<span class="audio-kicker">Audio &middot; version condensée</span>'
        f'<strong>Écouter ce chapitre — {title}</strong>'
        f'<audio controls preload="none" src="{src}"></audio>'
        f'<p class="audio-note">{" &middot; ".join(links)}</p>'
        '</section>'
    )


CONDENSE_AUDIO_SCRIPT = """<script>
(function () {
  var panel = document.getElementById('audio-condense');
  if (!panel) return;
  var audio = document.getElementById('audioCondensePlayer');
  var buttons = Array.prototype.slice.call(panel.querySelectorAll('.audio-track'));
  if (!audio || !buttons.length) return;
  var key = panel.getAttribute('data-audio-key') || 'cours';
  var storeKey = 'audioCondense:' + key;
  var current = 0;

  function updateButtons() {
    buttons.forEach(function (btn, i) {
      btn.classList.toggle('active', i === current);
      if (i === current) btn.setAttribute('aria-current', 'true');
      else btn.removeAttribute('aria-current');
    });
  }
  function save() {
    try {
      localStorage.setItem(storeKey, JSON.stringify({i: current, t: audio.currentTime || 0}));
    } catch (e) {}
  }
  function playCurrent() {
    var p = audio.play();
    if (p && p.catch) p.catch(function () {});
  }
  function setTrack(i, autoplay) {
    current = i;
    var btn = buttons[i];
    audio.src = btn.getAttribute('data-src');
    audio.setAttribute('aria-label', 'Lecture : ' + btn.getAttribute('data-title'));
    updateButtons();
    save();
    if (autoplay) playCurrent();
  }
  function restore() {
    try {
      var raw = localStorage.getItem(storeKey);
      if (!raw) return false;
      var state = JSON.parse(raw);
      if (!state || typeof state.i !== 'number' || !buttons[state.i]) return false;
      current = state.i;
      var btn = buttons[current];
      audio.src = btn.getAttribute('data-src');
      audio.setAttribute('aria-label', 'Lecture : ' + btn.getAttribute('data-title'));
      updateButtons();
      var pos = Number(state.t) || 0;
      if (pos > 0) {
        audio.addEventListener('loadedmetadata', function () {
          if (isFinite(audio.duration) && pos < audio.duration - 2) audio.currentTime = pos;
        }, {once: true});
      }
      return true;
    } catch (e) {
      return false;
    }
  }

  buttons.forEach(function (btn, i) {
    btn.addEventListener('click', function () {
      if (i === current && audio.src) {
        if (audio.paused) playCurrent();
        else audio.pause();
      } else {
        setTrack(i, true);
      }
    });
  });
  audio.addEventListener('ended', function () {
    if (current < buttons.length - 1) setTrack(current + 1, true);
    else save();
  });
  audio.addEventListener('pause', save);
  window.addEventListener('beforeunload', save);
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) save();
  });
  if (!restore()) setTrack(0, false);
})();
</script>"""


def condense_audio_html(course_key, audio):
    tracks = audio["tracks"]
    first_src = escape_attr(tracks[0]["src"])
    items = []
    for idx, track in enumerate(tracks):
        num = track.get("num", idx + 1)
        title = re.sub(r"^\d+\.\s*", "", str(track.get("title", f"Chapitre {num}")))
        src = escape_attr(track["src"])
        title_attr = escape_attr(track.get("title", title))
        duration = format_duration(track.get("duration"))
        items.append(
            f'<li><button type="button" class="audio-track" data-src="{src}" '
            f'data-title="{title_attr}"><span class="audio-num">{int(num)}</span>'
            f'<span class="audio-track-title">{escape(title)}</span>'
            f'<span class="audio-dur">{duration}</span></button></li>'
        )
    total = format_duration(audio.get("total_duration", 0))
    return (
        f'<section class="audio-panel no-print" id="audio-condense" data-audio-key="{escape_attr(course_key)}" '
        'aria-labelledby="audio-condense-title">'
        '<div class="audio-panel-head"><div>'
        '<span class="audio-kicker">Audio &middot; version condensée</span>'
        '<h2 id="audio-condense-title">Écouter le condensé</h2></div>'
        f'<span class="audio-total">{len(tracks)} pistes &middot; {total}</span></div>'
        '<p class="audio-note">Lecture à voix haute générée automatiquement (TTS). '
        'Le texte reste la référence ; les MP3 et les transcriptions sont téléchargeables.</p>'
        f'<audio id="audioCondensePlayer" controls preload="metadata" src="{first_src}"></audio>'
        f'<ol class="audio-tracks">{"".join(items)}</ol>'
        f'{CONDENSE_AUDIO_SCRIPT}'
        '</section>'
    )


MULTI_TEMPLATE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0b1f3a">
<meta name="description" content="__DESCRIPTION__">
<title>__TITLE__</title>
<style>__CSS__</style>
</head>
<body id="top" class="multi">
<div class="progress" id="progress" aria-hidden="true"></div>
<nav class="topbar no-print" aria-label="Navigation du support">
  <a class="topbar-brand" href="../../index.html">__BRAND__ <small>édition 2026</small></a>
  <div class="topbar-actions">
    <button type="button" class="menu-btn" id="menuBtn" aria-controls="tocDrawer" aria-expanded="false">☰ Sommaire</button>
    <a class="btn" href="../../index.html">Tous les cours</a>
    <a class="btn" href="../condense.html">Version condensée</a>
    __AUDIO_BTN__
    <a class="btn" href="../cours-complet.html">Version complète</a>
    <a class="btn" href="#" onclick="window.print();return false;">Imprimer</a>
  </div>
</nav>
<div class="drawer-overlay" id="drawerOverlay"></div>
<aside class="toc-drawer no-print" id="tocDrawer" aria-label="Sommaire" aria-hidden="true">
  <div class="drawer-head">
    <strong>Sommaire du cours</strong>
    <button type="button" id="closeDrawer" aria-label="Fermer le sommaire">✕</button>
  </div>
  <div class="drawer-body" id="drawerToc">__DRAWER_TOC__</div>
</aside>
<div class="page">
  <main class="content chapter-page">
__BODY__
__PAGER__
  </main>
  <p class="print-hint"><strong>__COURSE_TITLE__ &mdash; édition décembre 2026.</strong> Support pédagogique : la réglementation et les normes évoluent ; faites valider vos travaux par un professionnel qualifié.</p>
</div>
<a class="back-top no-print" id="toTop" href="#top" aria-label="Retour en haut de page">↑</a>
__SCRIPT__
</body>
</html>
"""


LANDING_TEMPLATE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0b1f3a">
<meta name="description" content="__DESCRIPTION__">
<title>__TITLE__</title>
<style>__CSS__</style>
</head>
<body id="top" class="multi">
<nav class="topbar no-print" aria-label="Navigation du support">
  <a class="topbar-brand" href="../index.html">__BRAND__ <small>édition 2026</small></a>
  <div class="topbar-actions">
    <button type="button" class="menu-btn" id="menuBtn" aria-controls="tocDrawer" aria-expanded="false">☰ Sommaire</button>
    <a class="btn" href="../index.html">Tous les cours</a>
    <a class="btn" href="condense.html">Version condensée (2-4 h)</a>
    __AUDIO_BTN__
    <a class="btn" href="cours-complet.html">Cours complet (une page)</a>
  </div>
</nav>
<div class="drawer-overlay" id="drawerOverlay"></div>
<aside class="toc-drawer no-print" id="tocDrawer" aria-label="Sommaire" aria-hidden="true">
  <div class="drawer-head">
    <strong>Sommaire du cours</strong>
    <button type="button" id="closeDrawer" aria-label="Fermer le sommaire">✕</button>
  </div>
  <div class="drawer-body" id="drawerToc">__DRAWER_TOC__</div>
</aside>
<div class="page">
  <header class="cover home-hero">
    <div>
      <span class="eyebrow">__EYEBROW__</span>
      <h1 class="cover-title">__TITLE_HTML__</h1>
      <p class="cover-sub">__SUBTITLE__</p>
      <div class="cover-chips">__CHIPS__</div>
    </div>
    <div class="cover-bottom">
      <div><strong>Public</strong>__AUDIENCE__</div>
      <div><strong>Format</strong>__FORMAT__</div>
      <div><strong>Versions</strong><a href="condense.html" style="color:#8fe4ec">Condensée (2-4 h)</a> &middot; __AUDIO_LINK__<a href="cours-complet.html" style="color:#8fe4ec">Complète (une page)</a></div>
    </div>
  </header>
  <section>
    <p class="small" style="margin-top:20px">Pour une première lecture, commencez par la <a href="condense.html">version condensée</a> : chaque chapitre renvoie aux sections correspondantes du cours complet. Un chapitre par page, avec navigation précédent/suivant et sommaire complet dans le tiroir. Pour imprimer l'ensemble, utilisez la version complète.</p>
    __CARDS__
  </section>
  <p class="print-hint"><strong>__COURSE_TITLE__ &mdash; édition décembre 2026.</strong> Support pédagogique : la réglementation et les normes évoluent ; faites valider vos travaux par un professionnel qualifié.</p>
</div>
<a class="back-top no-print" id="toTop" href="#top" aria-label="Retour en haut de page">↑</a>
__SCRIPT__
</body>
</html>
"""


FULL_TEMPLATE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0b1f3a">
<meta name="description" content="__DESCRIPTION__">
<title>__TITLE__</title>
<style>__CSS__</style>
</head>
<body id="top">
<div class="progress" id="progress" aria-hidden="true"></div>
<nav class="topbar no-print" aria-label="Navigation du support">
  <a class="topbar-brand" href="../index.html">__BRAND__ <small>édition 2026</small></a>
  <div class="topbar-actions">
    <button type="button" class="menu-btn" id="menuBtn" aria-controls="tocDrawer" aria-expanded="false">☰ Sommaire</button>
    <a class="btn" href="../index.html">Tous les cours</a>
    <a class="btn" href="condense.html">Version condensée</a>
    __AUDIO_BTN__
    <a class="btn" href="index.html">Par chapitre</a>
    <a class="btn" href="#" onclick="window.print();return false;">Imprimer</a>
  </div>
</nav>
<div class="drawer-overlay" id="drawerOverlay"></div>
<aside class="toc-drawer no-print" id="tocDrawer" aria-label="Sommaire" aria-hidden="true">
  <div class="drawer-head">
    <strong>Sommaire</strong>
    <button type="button" id="closeDrawer" aria-label="Fermer le sommaire">✕</button>
  </div>
  <div class="drawer-body" id="drawerToc"></div>
</aside>
<div class="page">
  <header class="cover">
    <div>
      <span class="eyebrow">__EYEBROW__</span>
      <h1 class="cover-title">__TITLE_HTML__</h1>
      <p class="cover-sub">__SUBTITLE__</p>
      <div class="cover-chips">__CHIPS__</div>
    </div>
    <div class="cover-bottom">
      <div><strong>Public</strong>__AUDIENCE__</div>
      <div><strong>Format</strong>__FORMAT__</div>
      <div><strong>Prérequis</strong>__PREREQS__</div>
    </div>
  </header>

  <section class="toc-page">
    <div class="toc-title">Sommaire</div>
    <p class="toc-intro">Les liens sont cliquables à l'écran comme dans le PDF exporté. Sur mobile, le bouton «&nbsp;Sommaire&nbsp;» ouvre le plan en tiroir. Pour imprimer : format A4, marges par défaut, cocher «&nbsp;Imprimer les arrière-plans&nbsp;» (Chrome/Edge) ou activer les couleurs d'arrière-plan (Firefox). Version condensée : <a href="condense.html">parcours essentiel en 2 à 4 heures</a> ; version éclatée par chapitre : <a href="index.html">sommaire par module</a>.</p>
    <details class="toc-box" open>
      <summary>Sommaire complet</summary>
      __TOC__
    </details>
  </section>

  <main class="content">
__BODY__
  </main>

  <p class="print-hint"><strong>__COURSE_TITLE__ &mdash; édition décembre 2026.</strong> Support pédagogique : la réglementation et les normes évoluent ; faites valider vos travaux par un professionnel qualifié.</p>
</div>
<a class="back-top no-print" id="toTop" href="#top" aria-label="Retour en haut de page">↑</a>
__SCRIPT__
</body>
</html>
"""



CONDENSED_TEMPLATE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0b1f3a">
<meta name="description" content="__DESCRIPTION__">
<title>__TITLE__</title>
<style>__CSS__</style>
</head>
<body id="top" class="multi">
<nav class="topbar no-print" aria-label="Navigation du support">
  <a class="topbar-brand" href="../index.html">__BRAND__ <small>édition 2026</small></a>
  <div class="topbar-actions">
    <a class="btn" href="../index.html">Tous les cours</a>
    <a class="btn" href="index.html">Par chapitre</a>
    <a class="btn" href="cours-complet.html">Cours complet</a>
    <a class="btn" href="#" onclick="window.print();return false;">Imprimer</a>
  </div>
</nav>
<div class="page">
  <main class="content chapter-page">
__BODY__
  </main>
  <p class="print-hint"><strong>__COURSE_TITLE__ &mdash; édition décembre 2026.</strong> Version condensée : chaque chapitre renvoie aux sections correspondantes du cours complet.</p>
</div>
<a class="back-top no-print" id="toTop" href="#top" aria-label="Retour en haut de page">↑</a>
</body>
</html>
"""

def build_course(cfg):
    src_dir = ROOT / cfg["key"] / "src"
    out_dir = ROOT / cfg["key"]
    pages_dir = out_dir / "modules"
    pages_dir.mkdir(parents=True, exist_ok=True)
    for old in pages_dir.glob("*.html"):
        old.unlink()

    raw_chunks = split_sources(src_dir)
    chunks = [render_chunk(text) for text in raw_chunks]
    if not chunks:
        raise SystemExit(f"Aucun contenu dans {src_dir}")

    course_title_plain = unescape(cfg["course_title"])
    audio = load_audio(cfg["key"])
    audio_btn_module = '<a class="btn" href="../condense.html#audio-condense">Audio</a>' if audio else ""
    audio_btn_course = '<a class="btn" href="condense.html#audio-condense">Audio</a>' if audio else ""
    audio_link_landing = '<a href="condense.html#audio-condense" style="color:#8fe4ec">Audio</a> &middot; ' if audio else ""
    common = {
        "__BRAND__": cfg["brand"],
        "__COURSE_TITLE__": cfg["course_title"],
        "__EYEBROW__": cfg["eyebrow"],
        "__TITLE_HTML__": cfg["title_html"],
        "__SUBTITLE__": cfg["subtitle"],
        "__CHIPS__": cfg["chips"],
        "__AUDIENCE__": cfg["audience"],
        "__FORMAT__": cfg["format"],
        "__DESCRIPTION__": cfg["description"],
    }

    for index, ch in enumerate(chunks):
        toc = render_page_toc(ch["children"])
        body = ch["body"]
        module_num = None
        m_mod = re.match(r"module-(\d+)$", ch["slug"])
        if m_mod:
            module_num = int(m_mod.group(1))
        audio_html = module_audio_html(cfg["key"], audio, module_num) if (audio and module_num) else ""
        if audio_html:
            m = re.search(r"</h1>", body)
            if m:
                body = body[:m.end()] + "\n" + audio_html + body[m.end():]
            else:
                body = audio_html + "\n" + body
        if toc:
            m = re.search(r"</h1>", body)
            if m:
                body = body[:m.end()] + "\n" + toc + body[m.end():]
            else:
                body = toc + "\n" + body
        breadcrumb = (
            f'<p class="breadcrumb no-print"><a href="../index.html">Sommaire du cours</a> '
            f'&rsaquo; <span>{escape(ch["title"])}</span></p>'
        )
        html = (MULTI_TEMPLATE
                .replace("__CSS__", CSS + MULTI_CSS)
                .replace("__DESCRIPTION__", escape(f'{ch["title"]} — {course_title_plain}, édition décembre 2026.'))
                .replace("__TITLE__", escape(f'{ch["title"]} — {course_title_plain}'))
                .replace("__DRAWER_TOC__", drawer_toc(chunks, "", ch["slug"]))
                .replace("__BODY__", breadcrumb + "\n" + body)
                .replace("__PAGER__", pager(chunks, index))
                .replace("__AUDIO_BTN__", audio_btn_module)
                .replace("__SCRIPT__", SCRIPT))
        for k, v in common.items():
            html = html.replace(k, v)
        (pages_dir / f'{ch["slug"]}.html').write_text(html, encoding="utf-8")

    landing = (LANDING_TEMPLATE
               .replace("__CSS__", CSS + MULTI_CSS)
               .replace("__TITLE__", escape(f'{course_title_plain} — Sommaire par chapitre'))
               .replace("__DRAWER_TOC__", drawer_toc(chunks, "modules/"))
               .replace("__CARDS__", cards_html(chunks, "modules/"))
               .replace("__AUDIO_BTN__", audio_btn_course)
               .replace("__AUDIO_LINK__", audio_link_landing)
               .replace("__SCRIPT__", SCRIPT))
    for k, v in common.items():
        landing = landing.replace(k, v)
    (out_dir / "index.html").write_text(landing, encoding="utf-8")

    assembled = "\n\n".join(raw_chunks) + "\n"
    md = make_markdown()
    body = wrap_tables(md.convert(assembled))
    toc_html = render_toc_html(md.toc_tokens)
    toc_md = render_toc_md(md.toc_tokens)
    full = (FULL_TEMPLATE
            .replace("__CSS__", CSS + MULTI_CSS)
            .replace("__TITLE__", escape(f'{course_title_plain} — Édition 2026'))
            .replace("__TOC__", toc_html)
            .replace("__BODY__", body)
            .replace("__PREREQS__", cfg.get("prereqs", cfg["audience"]))
            .replace("__AUDIO_BTN__", audio_btn_course)
            .replace("__SCRIPT__", SCRIPT))
    for k, v in common.items():
        full = full.replace(k, v)
    (out_dir / "cours-complet.html").write_text(full, encoding="utf-8")
    condense_path = ROOT / cfg["key"] / "condense.md"
    if condense_path.exists():
        md_condensed = make_markdown()
        condensed_body = wrap_tables(md_condensed.convert(condense_path.read_text(encoding="utf-8").strip()))
        if audio:
            panel = condense_audio_html(cfg["key"], audio)
            m_h1 = re.search(r"</h1>", condensed_body)
            if m_h1:
                condensed_body = condensed_body[:m_h1.end()] + "\n" + panel + condensed_body[m_h1.end():]
            else:
                condensed_body = panel + "\n" + condensed_body
        condensed = (CONDENSED_TEMPLATE
                     .replace("__CSS__", CSS + MULTI_CSS)
                     .replace("__DESCRIPTION__", escape(f"Version condensée de {course_title_plain}, édition décembre 2026."))
                     .replace("__TITLE__", escape(f"Version condensée — {course_title_plain}"))
                     .replace("__BODY__", condensed_body)
                     .replace("__BRAND__", cfg["brand"])
                     .replace("__COURSE_TITLE__", cfg["course_title"]))
        (out_dir / "condense.html").write_text(condensed, encoding="utf-8")
    (out_dir / "cours-complet.md").write_text(
        assembled.replace("<!-- TOC -->", toc_md, 1), encoding="utf-8"
    )

    text_only = re.sub(r"<[^>]+>", " ", body)
    words = len(re.findall(r"\b[\wÀ-ÿ'-]+\b", text_only))
    print(f'{cfg["key"]}: {len(chunks)} chapitres + index, {words} mots, {len(full)//1024} Ko (complet)')
    return chunks


if __name__ == "__main__":
    names = sys.argv[1:] or list(COURSES)
    for name in names:
        if name not in COURSES:
            raise SystemExit(f"Cours inconnu : {name}")
        build_course(COURSES[name])
