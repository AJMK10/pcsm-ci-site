# -*- coding: utf-8 -*-
import re
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "index.html"
t = p.read_text(encoding="utf-8")
R = "\x9d"

t = t.replace(f"<span class=\"section__tag\">T{R}moignages</span>", '<span class="section__tag">Témoignages</span>')

good_p = (
    "<p>« Grâce à l'orientation de la PCSM-CI, j'ai pu faire valoir mes droits "
    "en tant que travailleur migrant. Une équipe à l'écoute et professionnelle. »</p>"
)
t = re.sub(
    r"<p>.*?orientation de la PCSM-CI, j'ai pu faire valoir mes droits.*?</p>",
    good_p,
    t,
    count=1,
    flags=re.DOTALL,
)

t = t.replace(f"Migrante de retour — Bouak{R}", "Migrante de retour — Bouaké")

p.write_text(t, encoding="utf-8", newline="\n")
print("OK, 0x9d:", t.count(R))
