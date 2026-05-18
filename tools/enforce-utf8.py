# -*- coding: utf-8 -*-
"""
Solution encodage PCSM-CI — a lancer apres chaque edition risquee ou avant mise en ligne.

- Convertit tous les fichiers texte du site en UTF-8 (sans BOM sauf HTML)
- Repare les octets Windows corrompus (0x9d, 0x97, 0x9c, U+FFFD)
- Corrige le mojibake UTF-8 / Latin-1 classique
- Verifie qu'il ne reste aucun caractere suspect

Usage:
  python tools/enforce-utf8.py
  python tools/enforce-utf8.py --check   # controle seulement, pas d'ecriture
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"vendor", "node_modules", ".git", "__pycache__"}
EXTENSIONS = {".html", ".htm", ".css", ".js", ".json", ".txt", ".php"}
HTML_BOM = b"\xef\xbb\xbf"
R = "\x9d"  # octet casse Windows (souvent a la place de e accent ou tiret)

# Mojibake UTF-8 lu comme Latin-1 / Windows-1252 (sequences en \u pour eviter la casse du fichier)
def _mojibake_pairs():
    fixes = [
        ("\u00c3\u00a9", "\u00e9"), ("\u00c3\u00a8", "\u00e8"), ("\u00c3\u00aa", "\u00ea"),
        ("\u00c3\u00ab", "\u00eb"), ("\u00c3\u00a0", "\u00e0"), ("\u00c3\u00a2", "\u00e2"),
        ("\u00c3\u00ae", "\u00ee"), ("\u00c3\u00af", "\u00ef"), ("\u00c3\u00b4", "\u00f4"),
        ("\u00c3\u00b9", "\u00f9"), ("\u00c3\u00bb", "\u00fb"), ("\u00c3\u00a7", "\u00e7"),
        ("\u00c3\u0089", "\u00c9"), ("\u00c3\u0080", "\u00c0"), ("\u00c3\u0087", "\u00c7"),
        ("\u00c5\u201c", "\u0153"), ("\u00c5\u2019", "\u0152"),
        ("\u00e2\u0080\u0099", "'"), ("\u00e2\u0080\u0098", "'"),
        ("\u00e2\u0080\u009c", "\u00ab"), ("\u00e2\u0080\u009d", "\u00bb"),
        ("\u00e2\u0080\u0094", "\u2014"), ("\u00e2\u0080\u0093", "\u2013"),
        ("\u00e2\u0080\u00a6", "\u2026"),
    ]
    return fixes


MOJIBAKE = _mojibake_pairs()

# Remplacements contextuels supplementaires (0x97 affiche comme controle)
CP1252_CONTROL = [
    ("\u0097", "\u2014"),
    ("\u009c", "\u0153"),
    ("\ufffd", ""),
]

MOTION_OPEN = "<" + "motion"
MOTION_CLOSE = "</" + "motion" + ">"


def load_fix_index():
    path = Path(__file__).parent / "fix-index-encoding.py"
    spec = importlib.util.spec_from_file_location("fix_index_encoding", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def decode_bytes(data: bytes) -> str:
    if not data:
        return ""
    if data.startswith(HTML_BOM):
        data = data[3:]
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        pass
    for enc in ("cp1252", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def fix_text(text: str, fix_mod) -> str:
    open_bad = "<" + "motion"
    close_bad = "</" + "motion" + ">"
    text = text.replace(open_bad, "<" + "div")
    text = text.replace(close_bad, "</" + "div>")

    for old, new in MOJIBAKE:
        text = text.replace(old, new)

    text = fix_mod.fix(text)

    for old, new in CP1252_CONTROL:
        text = text.replace(old, new)

    # Dernier filet : 0x9d restant -> suppression (evite affichage parasite)
    text = text.replace(R, "")

    # Espaces typographiques autour des tirets
    text = re.sub(r"\s+—\s+", " — ", text)
    text = re.sub(r"—{2,}", "—", text)

    return text


def iter_files():
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in EXTENSIONS:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        yield path


def has_issues(text: str) -> list[str]:
    problems = []
    if R in text:
        problems.append(f"octet 0x9d ({text.count(R)}x)")
    if "\ufffd" in text:
        problems.append(f"U+FFFD ({text.count(chr(0xFFFD))}x)")
    if "\u0097" in text:
        problems.append(f"U+0097 ({text.count(chr(0x97))}x)")
    if MOTION_OPEN in text:
        problems.append("balises <motion>")
    if "Ã" in text and re.search(r"Ã[©¨ª« ]", text):
        problems.append("mojibake probable")
    if re.search(r"d'[\x00-\x1f\u0090-\u009f]uvre", text):
        problems.append("oeuvre cassee")
    return problems


def write_utf8(path: Path, text: str) -> None:
    data = text.encode("utf-8")
    if path.suffix.lower() in {".html", ".htm"}:
        data = HTML_BOM + data
    path.write_bytes(data)


def main() -> int:
    check_only = "--check" in sys.argv
    fix_mod = load_fix_index()
    fixed = 0
    failed: list[tuple[str, list[str]]] = []

    for path in sorted(iter_files()):
        rel = path.relative_to(ROOT)
        original = path.read_bytes()
        text = decode_bytes(original)
        repaired = fix_text(text, fix_mod)
        issues_after = has_issues(repaired)

        changed = repaired != text or (
            path.suffix.lower() in {".html", ".htm"} and not original.startswith(HTML_BOM)
        )

        if check_only:
            if issues_after:
                failed.append((str(rel), issues_after))
            continue

        if changed:
            write_utf8(path, repaired)
            fixed += 1
        issues_after = has_issues(repaired)
        if issues_after:
            failed.append((str(rel), issues_after))

    if check_only:
        if failed:
            print("Fichiers avec problemes d'encodage :")
            for rel, probs in failed:
                print(f"  - {rel}: {', '.join(probs)}")
            return 1
        print("OK — aucun probleme detecte.")
        return 0

    print(f"{fixed} fichier(s) re-enregistre(s) en UTF-8.")
    if failed:
        print("\nATTENTION — il reste des anomalies :")
        for rel, probs in failed:
            print(f"  - {rel}: {', '.join(probs)}")
        return 1
    print("Tous les fichiers sont propres.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
