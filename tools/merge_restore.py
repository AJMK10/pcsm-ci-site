# -*- coding: utf-8 -*-
"""Recupere le corps des sections depuis le transcript et recompose index.html."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRANSCRIPT = Path(
    r"C:\Users\burinfort\.cursor\projects\c-wamp64-www-site-web-gombo"
    r"\agent-transcripts\6e54fd44-959a-44c5-9f83-6923a1f7910d"
    r"\6e54fd44-959a-44c5-9f83-6923a1f7910d.jsonl"
)
INDEX = ROOT / "index.html"

# Recuperer la plus grande version Write
best = ""
for line in TRANSCRIPT.read_text(encoding="utf-8").splitlines():
    try:
        obj = json.loads(line)
    except json.JSONDecodeError:
        continue
    for part in obj.get("message", {}).get("content", []):
        if isinstance(part, dict) and part.get("type") == "tool_use" and part.get("name") == "Write":
            inp = part.get("input") or {}
            if "index.html" in str(inp.get("path", "")).replace("\\", "/"):
                body = inp.get("contents") or ""
                if len(body) > len(best):
                    best = body

if len(best) < 5000:
    raise SystemExit("Pas de sauvegarde transcript utilisable.")

# Extraire blocs de sections du backup
def extract_section(html: str, section_id: str) -> str:
    m = re.search(
        rf'<section[^>]+id="{section_id}"[^>]*>.*?</section>',
        html,
        re.DOTALL,
    )
    return m.group(0) if m else ""


current = INDEX.read_text(encoding="utf-8")

# Garder entete moderne (jusqu'a fin hero)
hero_end = current.find('    </section>\n\n    <section class="section section--light" id="apropos">')
if hero_end == -1:
    hero_end = current.find('</section>\n\n    <section class="section section--light" id="apropos">')
if hero_end == -1:
    raise SystemExit("Marqueur fin hero introuvable.")

head = current[: hero_end + len("    </section>")]

# Garder queue a partir de FAQ
faq_start = current.find('    <section class="section section--light" id="faq">')
if faq_start == -1:
    raise SystemExit("Section FAQ introuvable.")
tail = current[faq_start:]

# Corps depuis backup transcript
sections = []
for sid in ("apropos", "services", "mission", "galerie", "temoignages"):
    block = extract_section(best, sid)
    if not block:
        print("WARN: section manquante", sid)
    else:
        sections.append(block)

body = "\n\n    ".join(sections)
merged = head + "\n\n    " + body + "\n\n    " + tail

INDEX.write_text(merged, encoding="utf-8", newline="\n")
print("OK", len(merged.splitlines()), "lignes")
