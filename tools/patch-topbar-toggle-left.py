# -*- coding: utf-8 -*-
"""Place le bouton menu a gauche dans le header."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOGGLE = (
    '        <button type="button" class="topbar__toggle" id="nav-toggle" '
    'aria-label="Ouvrir le menu" aria-expanded="false">\n'
    "          <span></span><span></span><span></span>\n"
    "        </button>\n"
)

for name in ("index.html", "contact.html", "faq.html"):
    p = ROOT / name
    t = p.read_text(encoding="utf-8")
    if TOGGLE.strip() in t.replace("\n", " "):
        # deja en place au debut?
        if '<div class="container topbar__shell">\n' + TOGGLE.split("\n")[0] in t:
            print(name, "deja OK")
            continue
    # retirer toggle de topbar__end
    import re
    t = re.sub(
        r"\s*<button type=\"button\" class=\"topbar__toggle\"[^>]*>.*?</button>\s*",
        "\n",
        t,
        count=1,
        flags=re.S,
    )
    t = t.replace(
        '<div class="container topbar__shell">\n',
        '<div class="container topbar__shell">\n' + TOGGLE,
        1,
    )
    p.write_text(t, encoding="utf-8", newline="\n")
    print(name, "patche")
