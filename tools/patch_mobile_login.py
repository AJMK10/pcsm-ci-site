# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "index.html"
t = p.read_text(encoding="utf-8")

mobile = (
    '            <li class="topbar__item--mobile-only">\n'
    '              <a href="http://62.210.131.72:9091/login.xhtml" class="topbar__link topbar__link--login" '
    'target="_blank" rel="noopener noreferrer" data-i18n="nav.login">\n'
    '                <i class="fas fa-right-to-bracket" aria-hidden="true"></i> '
    '<span>Se connecter</span>\n'
    "              </a>\n"
    "            </li>\n"
)

t = t.replace(
    '            <li class="topbar__item--mobile-only">\n             \n            </li>',
    mobile.strip() + "\n",
)
t = t.replace(
    "            <li class=\"topbar__item--mobile-only\">\n            </li>",
    mobile.strip(),
)

# Fix common ? from merge
fixes = [
    ("Côte d'Ivoire ? Depuis", "Côte d'Ivoire — Depuis"),
    ("main d'?uvre", "main d'œuvre"),
    ("PCSM-CI ? ", "PCSM-CI — "),
    ("migrant ? Abidjan", "migrant — Abidjan"),
    ("migration ? Yamoussoukro", "migration — Yamoussoukro"),
    ("Connexion ? Fiche", "Connexion — Fiche"),
    ("Migration ? Côte", "Migration — Côte"),
    ("Tous droits réservés", "Tous droits réservés"),  # noop guard
]
for a, b in fixes:
    if a != b:
        t = t.replace(a, b)
t = t.replace(" ? Tous droits", " — Tous droits")
t = t.replace("PCSM-CI ? Projet", "PCSM-CI — Projet")
t = t.replace("Localisation PCSM-CI ? Abidjan", "Localisation PCSM-CI — Abidjan")
t = t.replace("candidats ? la migration", "candidats à la migration")
t = t.replace("Candidat ? la migration", "Candidat à la migration")

p.write_text(t, encoding="utf-8", newline="\n")
print("Mobile login + accents OK")
