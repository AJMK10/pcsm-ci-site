# -*- coding: utf-8 -*-
import json
from pathlib import Path

transcript = Path(
    r"C:\Users\burinfort\.cursor\projects\c-wamp64-www-site-web-gombo"
    r"\agent-transcripts\6e54fd44-959a-44c5-9f83-6923a1f7910d"
    r"\6e54fd44-959a-44c5-9f83-6923a1f7910d.jsonl"
)
out = Path(__file__).resolve().parent.parent / "index.html"
best = ""

for line in transcript.read_text(encoding="utf-8").splitlines():
    try:
        obj = json.loads(line)
    except json.JSONDecodeError:
        continue
    content = obj.get("message", {}).get("content", [])
    if not isinstance(content, list):
        continue
    for part in content:
        if not isinstance(part, dict):
            continue
        if part.get("type") != "tool_use" or part.get("name") != "Write":
            continue
        inp = part.get("input") or {}
        path = inp.get("path", "").replace("\\", "/")
        if not path.endswith("index.html"):
            continue
        body = inp.get("contents") or ""
        if len(body) > len(best):
            best = body

if len(best) < 10000:
    raise SystemExit(f"Version transcript trop courte ({len(best)} caracteres).")

out.write_text(best, encoding="utf-8", newline="\n")
print(f"Recupere {len(best)} caracteres -> {out}")
