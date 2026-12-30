#!/usr/bin/env python3
"""Génère les pistes audio TTS des versions condensées.

Prérequis : `pip install edge-tts` (et éventuellement `mutagen` pour la durée exacte).
Usage :
    python3 make_audio.py                 # toutes les formations
    python3 make_audio.py frigoriste      # une seule formation
    python3 make_audio.py --force         # régénère les MP3 existants
    python3 make_audio.py --voice fr-FR-YvesNeural --rate +0% --pitch +0Hz

Voix par défaut : fr-FR-YvetteNeural, débit -8 %, hauteur -4 Hz (voix posée).

Les scripts parlés sont écrits dans <cours>/audio/condense-NN.txt, les MP3 dans
<cours>/audio/condense-NN.mp3 et les métadonnées dans <cours>/audio/tracks.json.
Le site intègre automatiquement les lecteurs dès que tracks.json est présent.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
import time
from pathlib import Path

from catalog import COURSES

ROOT = Path(__file__).resolve().parent
DEFAULT_VOICE = "fr-FR-YvetteNeural"
DEFAULT_RATE = "-8%"
DEFAULT_PITCH = "-4Hz"


# --- Nettoyage du Markdown pour une lecture à voix haute -------------------

def _replace_regex(text: str, pattern: str, repl: str, flags: int = 0) -> str:
    return re.sub(pattern, repl, text, flags=flags)


def inline_speech(text: str) -> str:
    """Transforme un fragment Markdown en texte lisible par la synthèse vocale."""
    text = text.replace("\u00a0", " ").replace("\u202f", " ")
    # Images et liens Markdown : on garde le libellé.
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    # Emphase, code, balises HTML.
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("&nbsp;", " ").replace("&rsaquo;", " ").replace("&middot;", ", ")

    # Termes techniques et symboles (les plus spécifiques d'abord).
    words = {
        r"\btCO₂eq\b": "tonnes équivalent CO2",
        r"\btCO2eq\b": "tonnes équivalent CO2",
        r"\bCO₂\b": "CO2",
        r"\bN₂\b": "azote",
        r"\bR-410A\b": "R quatre cent dix A",
        r"\bR-32\b": "R trente-deux",
        r"\bR-134a\b": "R cent trente-quatre A",
        r"\bR-404A\b": "R quatre cent quatre A",
        r"\bR-407C\b": "R quatre cent sept C",
        r"\bR-290\b": "R deux cent quatre-vingt-dix",
        r"\bR-744\b": "R sept cent quarante-quatre",
        r"\bR-717\b": "R sept cent dix-sept",
        r"\bNF C 18-510\b": "N F C 18 510",
        r"\bNF C 15-100\b": "N F C 15 100",
        r"\bNF C 13-100\b": "N F C 13 100",
        r"\bNF C 13-200\b": "N F C 13 200",
        r"\bNF EN\b": "N F E N",
        r"\bF-Gas\b": "F Gas",
        r"\bA2L\b": "A deux L",
        r"\bB2L\b": "B deux L",
        r"\bA3\b": "A trois",
        r"\bA1\b": "A un",
        r"\bN·m\b": "newtons mètres",
        r"\bkWc\b": "kilowatts crête",
        r"\bkWh\b": "kilowattheures",
        r"\bWh\b": "wattheures",
        r"\bkW\b": "kilowatts",
        r"\bkVA\b": "kilovoltampères",
        r"\bkPa\b": "kilopascals",
        r"\bMPa\b": "mégapascals",
        r"\bPa\b": "pascals",
        r"\bHz\b": "hertz",
        r"\bL/min\b": "litres par minute",
        r"\bm³/h\b": "mètres cubes par heure",
        r"\bm³/s\b": "mètres cubes par seconde",
        r"\bcm/m\b": "centimètres par mètre",
        r"\bm/s\b": "mètres par seconde",
        r"\bmCE\b": "mètres de colonne d'eau",
        r"\bm³\b": "mètres cubes",
        r"\bm²\b": "mètres carrés",
        r"\bmm²\b": "millimètres carrés",
        r"\bcm²\b": "centimètres carrés",
        r"\bmm\b": "millimètres",
        r"\bcm\b": "centimètres",
        r"\bkm\b": "kilomètres",
        r"\bkg\b": "kilogrammes",
        r"\bg/m\b": "grammes par mètre",
        r"\bg\b": "grammes",
    }
    for pattern, repl in words.items():
        text = re.sub(pattern, repl, text)

    # Unités précédées d'un nombre : 230 V, 16 A, 2,5 mm, 10 L, 50 m.
    text = re.sub(r"(?<=\d)\s?V\b", " volts", text)
    text = re.sub(r"(?<=\d)\s?A\b", " ampères", text)
    text = re.sub(r"(?<=\d)\s?mA\b", " milliampères", text)
    text = re.sub(r"(?<=\d)\s?W\b", " watts", text)
    text = re.sub(r"(?<=\d)\s?L\b", " litres", text)
    text = re.sub(r"(?<=\d)\s?m\b", " mètres", text)
    text = re.sub(r"(?<=\d)\s?g\b", " grammes", text)

    # Puissances de dix.
    sup = {"⁻": "moins ", "⁰": "zéro ", "¹": "un ", "²": "deux ", "³": "trois ",
           "⁴": "quatre ", "⁵": "cinq ", "⁶": "six "}
    def _pow(m: re.Match) -> str:
        exp = "".join(sup.get(ch, ch) for ch in m.group(1)).strip()
        return f" dix puissance {exp} "
    text = re.sub(r"10([⁻⁰¹²³⁴⁵⁶]+)", _pow, text)

    # Symboles.
    sym = {
        "≈": " environ ", "≤": " inférieur ou égal à ", "≥": " supérieur ou égal à ",
        "→": " vers ", "←": " depuis ", "×": " fois ", "÷": " divisé par ",
        "°C": " degrés Celsius", "°": " degrés", "Ø": " diamètre ", "⌀": " diamètre ",
        "%": " pour cent ", "€": " euros ", "Ω": " ohms ", "µ": " micro ",
        "∝": " proportionnel à ", "⇒": " donc ", "·": ", ", "—": ", ", "–": ", ",
        "«": "", "»": "", "“": "", "”": "",
        "=": " égale ", "~": " environ ", "#": " ", "&": " et ",
    }
    for a, b in sym.items():
        text = text.replace(a, b)
    text = text.replace("+", " et ")
    # Puissances restantes (D², v², etc.).
    text = text.replace("²", " au carré").replace("³", " au cube")
    # Les slashs restants séparent des alternatives ou une division.
    text = re.sub(r"\s+/\s+", " sur ", text)
    text = re.sub(r"(?<=\w)/(?=\w)", " ou ", text)
    text = re.sub(r"\s+", " ", text).strip()
    # Espaces avant ponctuation, puis après ponctuation (sans casser les décimaux).
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"([,.;:!?])(?=[A-Za-zÀ-ÖØ-öø-ÿ])", r"\1 ", text)
    # Accord singulier après « 1 ».
    singular = {
        "mètres cubes": "mètre cube", "mètres carrés": "mètre carré",
        "mètres de colonne d'eau": "mètre de colonne d'eau",
        "millimètres carrés": "millimètre carré", "centimètres carrés": "centimètre carré",
        "centimètres par mètre": "centimètre par mètre", "mètres par seconde": "mètre par seconde",
        "litres par minute": "litre par minute", "mètres": "mètre", "litres": "litre",
        "kilogrammes": "kilogramme", "grammes": "gramme", "volts": "volt",
        "ampères": "ampère", "milliampères": "milliampère", "watts": "watt",
        "kilowatts": "kilowatt", "kilowattheures": "kilowattheure",
        "millimètres": "millimètre", "centimètres": "centimètre",
        "degrés Celsius": "degré Celsius", "degrés": "degré",
    }
    for plural, one in sorted(singular.items(), key=lambda kv: -len(kv[0])):
        text = re.sub(rf"\b1 {re.escape(plural)}\b", f"1 {one}", text)
    return text.strip()


def _table_to_speech(lines: list[str]) -> list[str]:
    rows = []
    for line in lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c):
            continue
        rows.append(cells)
    if not rows:
        return []
    header, *data = rows
    out = []
    for cells in data:
        if not any(cells):
            continue
        label = inline_speech(cells[0]) if cells else ""
        parts = []
        for i in range(1, len(cells)):
            cell = inline_speech(cells[i])
            if not cell:
                continue
            h = inline_speech(header[i]) if i < len(header) else ""
            parts.append(f"{h} : {cell}" if h else cell)
        if parts:
            out.append(f"{label} : " + " ; ".join(parts) + ".")
        elif label:
            out.append(label + ".")
    return out


def section_to_speech(title: str, body: str) -> str:
    """Convertit le Markdown d'un chapitre condensé en script parlé."""
    lines = body.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    i = 0
    n = len(lines)

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            raw = " ".join(line.strip() for line in paragraph).strip()
            paragraph = []
            # Les paragraphes « Approfondir » sont des liens de navigation.
            if re.fullmatch(r"(?:\[Approfondir[^\]]*\]\([^)]*\)\s*[·.]?\s*)+", raw):
                return
            spoken = inline_speech(raw)
            if spoken:
                if spoken[-1] not in ".!?:":
                    spoken += "."
                out.append(spoken)

    while i < n:
        line = lines[i]
        stripped = line.strip()
        # Bloc de code : on ne lit pas les caractères bruts.
        if stripped.startswith("```"):
            flush_paragraph()
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                i += 1
            i += 1
            out.append("Un schéma ou un bloc de code figure ici dans le texte.")
            continue
        # Tableau Markdown.
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]):
            flush_paragraph()
            table_lines = [lines[i]]
            i += 1
            while i < n and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            out.extend(_table_to_speech(table_lines))
            continue
        # Titre de sous-partie.
        m = re.match(r"^(#{3,6})\s+(.*)$", stripped)
        if m:
            flush_paragraph()
            spoken = inline_speech(m.group(2))
            if spoken:
                out.append(spoken + ".")
            i += 1
            continue
        # Citation / encadré.
        if stripped.startswith(">"):
            flush_paragraph()
            quote = stripped.lstrip(">").strip()
            if quote:
                spoken = inline_speech(quote)
                if spoken:
                    out.append(spoken + ("" if spoken[-1] in ".!?" else "."))
            i += 1
            continue
        # Listes à puces ou numérotées.
        m = re.match(r"^(\s*)(?:[-*+]|\d+\.)\s+(.*)$", line)
        if m:
            flush_paragraph()
            spoken = inline_speech(m.group(2))
            if spoken:
                out.append(spoken + ("" if spoken[-1] in ".!?" else "."))
            i += 1
            continue
        # Ligne vide : fin de paragraphe.
        if not stripped or re.fullmatch(r"[-*_]{3,}", stripped):
            flush_paragraph()
            i += 1
            continue
        paragraph.append(stripped)
        i += 1
    flush_paragraph()

    header_title = re.sub(r"^(\d+)\.\s*", r"Chapitre \1. ", title).strip()
    spoken_title = inline_speech(header_title)
    if spoken_title and spoken_title[-1] not in ".!?":
        spoken_title += "."
    return spoken_title + "\n\n" + "\n\n".join(out) + "\n"


def parse_condense(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    sections: list[dict] = []
    current_title = None
    current_lines: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^##\s+(\d+)\.\s+(.*)$", line)
        if m:
            if current_title is not None:
                sections.append({"num": len(sections) + 1, "title": current_title, "body": "\n".join(current_lines)})
            current_title = f"{m.group(1)}. {m.group(2).strip()}"
            current_lines = []
        elif current_title is not None:
            current_lines.append(line)
    if current_title is not None:
        sections.append({"num": len(sections) + 1, "title": current_title, "body": "\n".join(current_lines)})
    return sections


# --- Synthèse ---------------------------------------------------------------

def audio_duration(path: Path) -> float:
    try:
        from mutagen.mp3 import MP3  # type: ignore
        return float(MP3(str(path)).info.length)
    except Exception:
        # Estimation : débit edge-tts 48 kbit/s.
        return round(path.stat().st_size * 8 / 48000, 1)


async def synth_one(text: str, out_path: Path, voice: str, rate: str, pitch: str, retries: int = 4) -> None:
    import edge_tts  # type: ignore
    last = None
    for attempt in range(1, retries + 1):
        try:
            comm = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch)
            await comm.save(str(out_path))
            if out_path.exists() and out_path.stat().st_size > 1000:
                return
            raise RuntimeError("fichier audio vide")
        except Exception as exc:  # réseau, quota, service indisponible
            last = exc
            if attempt < retries:
                await asyncio.sleep(2 * attempt)
    raise RuntimeError(f"échec de synthèse pour {out_path.name} : {last}")


async def process_course(cfg: dict, voice: str, rate: str, pitch: str, force: bool) -> None:
    key = cfg["key"]
    course_dir = ROOT / key
    condense = course_dir / "condense.md"
    if not condense.exists():
        print(f"{key}: condense.md absent, ignoré")
        return
    sections = parse_condense(condense)
    if not sections:
        print(f"{key}: aucun chapitre condensé trouvé")
        return
    audio_dir = course_dir / "audio"
    script_dir = audio_dir / "scripts"
    script_dir.mkdir(parents=True, exist_ok=True)
    tracks = []
    for sec in sections:
        num = sec["num"]
        stem = f"condense-{num:02d}"
        script_path = script_dir / f"{stem}.txt"
        mp3_path = audio_dir / f"{stem}.mp3"
        spoken = section_to_speech(sec["title"], sec["body"])
        script_path.write_text(spoken, encoding="utf-8")
        if force or not mp3_path.exists():
            print(f"{key}: synthèse {stem} ({len(spoken.split())} mots)…", flush=True)
            await synth_one(spoken, mp3_path, voice, rate, pitch)
            await asyncio.sleep(0.6)
        duration = audio_duration(mp3_path)
        tracks.append({
            "num": num,
            "title": sec["title"],
            "src": f"audio/{stem}.mp3",
            "script": f"audio/scripts/{stem}.txt",
            "duration": round(duration, 1),
            "words": len(spoken.split()),
        })
    meta = {
        "voice": voice,
        "rate": rate,
        "pitch": pitch,
        "generator": "edge-tts",
        "tracks": tracks,
    }
    (audio_dir / "tracks.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total = sum(t["duration"] for t in tracks)
    size = sum((audio_dir / f"condense-{t['num']:02d}.mp3").stat().st_size for t in tracks)
    print(f"{key}: {len(tracks)} pistes, {total/60:.1f} min, {size/1024/1024:.1f} Mo, voix {voice}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Génère les versions audio TTS des condensés.")
    parser.add_argument("courses", nargs="*", help="clés des formations (défaut : toutes)")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help=f"voix edge-tts (défaut : {DEFAULT_VOICE})")
    parser.add_argument("--rate", default=DEFAULT_RATE, help=f"débit (défaut : {DEFAULT_RATE})")
    parser.add_argument("--pitch", default=DEFAULT_PITCH, help=f"hauteur (défaut : {DEFAULT_PITCH})")
    parser.add_argument("--force", action="store_true", help="régénérer les MP3 existants")
    args = parser.parse_args()
    names = args.courses or list(COURSES)
    for name in names:
        if name not in COURSES:
            raise SystemExit(f"Cours inconnu : {name}")
    async def run() -> None:
        for name in names:
            await process_course(COURSES[name], args.voice, args.rate, args.pitch, args.force)
    asyncio.run(run())


if __name__ == "__main__":
    main()
