# -*- coding: utf-8 -*-
import json
from pathlib import Path

transcript = Path(
    r"C:\Users\burinfort\.cursor\projects\c-wamp64-www-site-web-gombo"
    r"\agent-transcripts\6e54fd44-959a-44c5-9f83-6923a1f7910d"
    r"\6e54fd44-959a-44c5-9f83-6923a1f7910d.jsonl"
)

candidates = []

for line in transcript.read_text(encoding="utf-8").splitlines():
    try:
        obj = json.loads(line)
    except json.JSONDecodeError:
        continue
    for part in obj.get("message", {}).get("content", []):
        if not isinstance(part, dict) or part.get("type") != "tool_use":
            continue
        name = part.get("name")
        inp = part.get("input") or {}
        path = str(inp.get("path", "")).replace("\\", "/")
        if "index.html" not in path:
            continue
        if name == "Write":
            body = inp.get("contents") or ""
            candidates.append(("Write", len(body), "site-header" in body, "topbar__login" in body, "hero-bg" in body))
        elif name == "StrReplace":
            new = inp.get("new_string") or ""
            if len(new) > 5000:
                candidates.append(("StrReplace", len(new), "site-header" in new, "topbar__login" in new, "hero-bg" in new))

for c in sorted(candidates, key=lambda x: x[1], reverse=True)[:15]:
    print(c)
