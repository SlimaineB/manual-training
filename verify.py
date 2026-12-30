#!/usr/bin/env python3
"""Vérifie les sources, les pages HTML générées, les ancres et les scripts."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

from catalog import CATALOG, COURSES, catalog_json

ROOT = Path(__file__).resolve().parent
CJK_RE = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af]")
PLACEHOLDER_RE = re.compile(r"__[A-Z][A-Z0-9_]*__")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.hrefs: list[str] = []
        self.srcs: list[str] = []
        self.scripts: list[str] = []
        self._in_script = False
        self._script_buf: list[str] = []
        self._stack: list[str] = []
        self.unbalanced: list[str] = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if "href" in attrs:
            self.hrefs.append(attrs["href"])
        if "src" in attrs and tag in ("audio", "source"):
            self.srcs.append(attrs["src"])
        if tag == "script":
            self._in_script = True
            self._script_buf = []
        if tag not in VOID:
            self._stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_script = False
            self.scripts.append("".join(self._script_buf))
        if tag in VOID:
            return
        if self._stack and self._stack[-1] == tag:
            self._stack.pop()
        elif tag in self._stack:
            while self._stack and self._stack[-1] != tag:
                self.unbalanced.append(self._stack.pop())
            if self._stack:
                self._stack.pop()
        else:
            self.unbalanced.append(f"/{tag}")

    def handle_data(self, data):
        if self._in_script:
            self._script_buf.append(data)


def parse_html(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    if parser._stack:
        parser.unbalanced.extend(parser._stack)
    return parser


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    catalog_json_file = ROOT / "catalog.json"
    if not catalog_json_file.exists():
        errors.append("catalog.json manquant")
    else:
        exported = json.loads(catalog_json_file.read_text(encoding="utf-8"))
        if exported.get("items") != catalog_json():
            errors.append("catalog.json n'est pas synchronisé avec catalog.py")
        if len(exported.get("categories", [])) != 3:
            errors.append("catalog.json : 3 catégories attendues")

    html_cache: dict[Path, PageParser] = {}

    def get_page(path: Path) -> PageParser:
        if path not in html_cache:
            html_cache[path] = parse_html(path)
        return html_cache[path]

    # Pages communes
    for page in [ROOT / "index.html"] + [ROOT / c["key"] / name for c in CATALOG for name in ("index.html", "condense.html", "cours-complet.html")]:
        if not page.exists():
            errors.append(f"page manquante : {page.relative_to(ROOT)}")
            continue
        raw = page.read_text(encoding="utf-8")
        if PLACEHOLDER_RE.search(raw):
            errors.append(f"placeholder non remplacé dans {page.relative_to(ROOT)}")
        parsed = get_page(page)
        dup = sorted({i for i in parsed.ids if parsed.ids.count(i) > 1})
        if dup:
            errors.append(f"IDs dupliqués dans {page.relative_to(ROOT)} : {dup[:8]}")
        if "```" in raw:
            errors.append(f"fence Markdown brute dans {page.relative_to(ROOT)}")
        if parsed.unbalanced:
            errors.append(f"balises déséquilibrées dans {page.relative_to(ROOT)} : {parsed.unbalanced[:8]}")
        for script in parsed.scripts:
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
                fh.write(script)
                tmp = Path(fh.name)
            result = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True)
            tmp.unlink(missing_ok=True)
            if result.returncode != 0:
                errors.append(f"script invalide dans {page.relative_to(ROOT)} : {result.stderr.strip()[:200]}")

    # Sources et pages par cours
    for course in CATALOG:
        key = course["key"]
        out_dir = ROOT / key
        src_dir = out_dir / "src"
        if not src_dir.exists():
            errors.append(f"{key}: dossier src manquant")
            continue
        md_files = sorted(src_dir.glob("*.md"))
        if not md_files:
            errors.append(f"{key}: aucun fichier source")
        modules = 0
        tps: set[str] = set()
        for path in md_files:
            text = path.read_text(encoding="utf-8")
            h1 = [line for line in text.splitlines() if line.startswith("# ")]
            if len(h1) != 1:
                errors.append(f"{path.relative_to(ROOT)} : {len(h1)} titre(s) H1 (attendu 1)")
            elif not text.lstrip().startswith("# "):
                errors.append(f"{path.relative_to(ROOT)} : le H1 n'est pas en tête de fichier")
            if sum(1 for line in text.splitlines() if line.lstrip().startswith("```")) % 2:
                errors.append(f"{path.relative_to(ROOT)} : fences Markdown non équilibrées")
            if CJK_RE.search(text):
                errors.append(f"{path.relative_to(ROOT)} : caractère CJK détecté")
            if h1 and h1[0].startswith("# Module "):
                modules += 1
            for m in re.finditer(r"TP (\d+)\s+—", text):
                tps.add(m.group(1))
        condensed_md = out_dir / "condense.md"
        if not condensed_md.exists():
            errors.append(f"{key}: condense.md manquant")
        else:
            text = condensed_md.read_text(encoding="utf-8")
            h1 = [line for line in text.splitlines() if line.startswith("# ")]
            if len(h1) != 1:
                errors.append(f"{condensed_md.relative_to(ROOT)} : {len(h1)} H1 (attendu 1)")
            if sum(1 for line in text.splitlines() if line.lstrip().startswith("```")) % 2:
                errors.append(f"{condensed_md.relative_to(ROOT)} : fences non équilibrées")
            if CJK_RE.search(text):
                errors.append(f"{condensed_md.relative_to(ROOT)} : caractère CJK détecté")

        expected_modules = next((int(s.split()[0]) for s in course["stats"] if "module" in s), None)
        expected_tps = next((int(s.split()[0]) for s in course["stats"] if re.match(r"\d+\s+TP", s)), None)
        if expected_modules is not None and modules != expected_modules:
            errors.append(f"{key}: {modules} modules trouvés, {expected_modules} annoncés")
        if expected_tps is not None and len(tps) != expected_tps:
            errors.append(f"{key}: TP trouvés {sorted(tps, key=int)}, {expected_tps} annoncés")

        pages_dir = out_dir / "modules"
        if not pages_dir.exists():
            errors.append(f"{key}: dossier modules manquant")
            continue
        html_pages = sorted(pages_dir.glob("*.html"))
        if len(html_pages) != len(md_files):
            errors.append(f"{key}: {len(html_pages)} pages modules (attendu {len(md_files)})")
        if not (out_dir / "index.html").exists():
            errors.append(f"{key}: index.html du cours manquant")
        for page in html_pages:
            raw = page.read_text(encoding="utf-8")
            if PLACEHOLDER_RE.search(raw):
                errors.append(f"placeholder dans {page.relative_to(ROOT)}")
            parsed = get_page(page)
            dup = sorted({i for i in parsed.ids if parsed.ids.count(i) > 1})
            if dup:
                errors.append(f"IDs dupliqués dans {page.relative_to(ROOT)} : {dup[:8]}")
            if parsed.unbalanced:
                errors.append(f"balises déséquilibrées dans {page.relative_to(ROOT)} : {parsed.unbalanced[:8]}")
            for script in parsed.scripts:
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
                    fh.write(script)
                    tmp = Path(fh.name)
                result = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True)
                tmp.unlink(missing_ok=True)
                if result.returncode != 0:
                    errors.append(f"script invalide dans {page.relative_to(ROOT)} : {result.stderr.strip()[:200]}")

        # Pistes audio déclarées et effectivement présentes
        audio_meta = out_dir / "audio" / "tracks.json"
        if audio_meta.exists():
            try:
                meta = json.loads(audio_meta.read_text(encoding="utf-8"))
            except ValueError:
                errors.append(f"{audio_meta.relative_to(ROOT)} : JSON invalide")
                meta = {}
            for track in meta.get("tracks", []):
                for field in ("src", "script"):
                    rel = track.get(field)
                    if rel and not (out_dir / rel).exists():
                        errors.append(f"{audio_meta.relative_to(ROOT)} : {field} manquant : {rel}")

        # Liens locaux et ancres de toutes les pages du cours
        course_pages = [out_dir / "index.html", out_dir / "condense.html", out_dir / "cours-complet.html"] + html_pages
        full_ids = set(get_page(out_dir / "cours-complet.html").ids) if (out_dir / "cours-complet.html").exists() else set()
        for page in course_pages:
            if not page.exists():
                continue
            for href in get_page(page).hrefs:
                if not href or href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
                    continue
                if href == "#":
                    continue
                target_part, _, anchor = href.partition("#")
                target = page if not target_part else (page.parent / target_part).resolve()
                if not target.exists():
                    errors.append(f"lien cassé dans {page.relative_to(ROOT)} : {href}")
                    continue
                if anchor and target.suffix == ".html":
                    if anchor not in set(get_page(target).ids):
                        errors.append(f"ancre manquante dans {page.relative_to(ROOT)} : {href}")
            for src in get_page(page).srcs:
                if not src or src.startswith(("http://", "https://", "data:")):
                    continue
                target = (page.parent / src).resolve()
                if not target.exists():
                    errors.append(f"média manquant dans {page.relative_to(ROOT)} : {src}")
            if page.name == "condense.html":
                for href in get_page(page).hrefs:
                    if href.startswith("cours-complet.html#"):
                        anchor = href.split("#", 1)[1]
                        if anchor not in full_ids:
                            errors.append(f"ancre condensée invalide : {href}")

    # Liens du portail
    portal = ROOT / "index.html"
    if portal.exists():
        for href in get_page(portal).hrefs:
            if not href or href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#")):
                continue
            target_part, _, anchor = href.partition("#")
            target = (ROOT / target_part).resolve()
            if not target.exists():
                errors.append(f"lien cassé dans index.html : {href}")
            elif anchor and target.suffix == ".html" and anchor not in set(get_page(target).ids):
                errors.append(f"ancre manquante dans index.html : {href}")

    if warnings:
        for w in warnings:
            print(f"AVERTISSEMENT: {w}")
    if errors:
        print(f"ÉCHEC : {len(errors)} problème(s)")
        for e in errors:
            print(" -", e)
        return 1
    courses = len(CATALOG)
    print(f"OK : {courses} formations, {len(html_cache)} pages HTML vérifiées, sources et ancres valides.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
