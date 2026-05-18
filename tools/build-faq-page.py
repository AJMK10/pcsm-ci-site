# -*- coding: utf-8 -*-
"""Cree faq.html et met a jour index.html + contact.html."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
CONTACT = ROOT / "contact.html"
FAQ = ROOT / "faq.html"

index = INDEX.read_text(encoding="utf-8")

faq_start = index.find('        <section class="section section--light" id="faq">')
if faq_start == -1:
    faq_start = index.find('    <section class="section section--light" id="faq">')
faq_end = index.find('    <section class="section section--connect" id="connexion">')
if faq_start == -1 or faq_end == -1:
    raise SystemExit("Section FAQ introuvable")

faq_block = index[faq_start:faq_end].lstrip()
faq_block = faq_block.replace(
    "        <section",
    "    <section",
    1,
)
faq_block = faq_block.replace(
    "<p>Contactez-nous par e-mail à <a href=\"mailto:Plateformemigrations.ci@gmail.com\">Plateformemigrations.ci@gmail.com</a>, via le formulaire de contact ou le bouton WhatsApp.</p>",
    "<p>Contactez-nous par e-mail à <a href=\"mailto:Plateformemigrations.ci@gmail.com\">Plateformemigrations.ci@gmail.com</a>, via le <a href=\"contact.html\">formulaire de contact</a> ou le bouton WhatsApp.</p>",
)
faq_block = faq_block.replace(
    "<p>Notre plateforme est basée à <strong>Abidjan, Côte d'Ivoire</strong>. Consultez la carte ci-dessous pour nous localiser.</p>",
    "<p>Notre plateforme est basée à <strong>Abidjan, Côte d'Ivoire</strong>. Consultez la <a href=\"contact.html\">page contact</a> pour nous localiser sur la carte.</p>",
)
faq_block = faq_block.replace(
    "<p>Les centrales syndicales membres et les partenaires institutionnels peuvent nous contacter via le formulaire de contact pour explorer les modalités de collaboration.</p>",
    "<p>Les centrales syndicales membres et les partenaires institutionnels peuvent nous contacter via le <a href=\"contact.html\">formulaire de contact</a> pour explorer les modalités de collaboration.</p>",
)

header, rest = index.split("  <main>", 1)
footer_part = rest.split("  <footer class=\"footer\">", 1)[1]
footer = '  <footer class="footer">' + footer_part

LOGIN_BTN = (
    '          <a href="http://62.210.131.72:9091/login.xhtml" class="topbar__login"\n'
    '            target="_blank" rel="noopener noreferrer" aria-label="Se connecter" title="Se connecter">\n'
    '            <i class="fas fa-right-to-bracket" aria-hidden="true"></i>\n'
    "          </a>\n"
)

NAV_ANCHORS = ("accueil", "apropos", "services", "mission", "galerie", "temoignages")


def patch_header(h: str, active: str | None) -> str:
    h = h.replace('href="#accueil" class="topbar__brand"', 'href="index.html" class="topbar__brand"')
    for a in NAV_ANCHORS:
        h = h.replace(f'href="#{a}"', f'href="index.html#{a}"')
        h = h.replace(f'href="index.html#{a}" class="topbar__link active"', f'href="index.html#{a}" class="topbar__link"')
    h = h.replace(
        '<li><a href="index.html#faq" class="topbar__link" data-i18n="nav.faq">FAQ</a></li>',
        '<li><a href="faq.html" class="topbar__link" data-i18n="nav.faq">FAQ</a></li>',
    )
    h = h.replace(
        '<li><a href="#faq" class="topbar__link" data-i18n="nav.faq">FAQ</a></li>',
        '<li><a href="faq.html" class="topbar__link" data-i18n="nav.faq">FAQ</a></li>',
    )
    h = h.replace(
        '<li><a href="#contact" class="topbar__link" data-i18n="nav.contact">Contact</a></li>',
        '<li><a href="contact.html" class="topbar__link" data-i18n="nav.contact">Contact</a></li>',
    )
    if active == "faq":
        h = h.replace(
            '<li><a href="faq.html" class="topbar__link" data-i18n="nav.faq">FAQ</a></li>',
            '<li><a href="faq.html" class="topbar__link active" data-i18n="nav.faq">FAQ</a></li>',
        )
        h = h.replace(
            'class="topbar__link active" data-i18n="nav.home"',
            'class="topbar__link" data-i18n="nav.home"',
        )
    elif active == "contact":
        h = h.replace(
            '<li><a href="contact.html" class="topbar__link" data-i18n="nav.contact">Contact</a></li>',
            '<li><a href="contact.html" class="topbar__link active" data-i18n="nav.contact">Contact</a></li>',
        )
        h = h.replace(
            'class="topbar__link active" data-i18n="nav.home"',
            'class="topbar__link" data-i18n="nav.home"',
        )
    if "topbar__login" not in h:
        h = h.replace(
            '          <button type="button" class="topbar__toggle"',
            LOGIN_BTN + '          <button type="button" class="topbar__toggle"',
        )
    return h


def patch_footer(f: str) -> str:
    f = f.replace('href="#accueil"', 'href="index.html"')
    for a in ("accueil", "apropos", "services", "connexion"):
        f = f.replace(f'href="#{a}"', f'href="index.html#{a}"')
    f = f.replace('href="#contact"', 'href="contact.html"')
    if 'href="faq.html"' not in f:
        f = f.replace(
            '<li><a href="contact.html">Contact</a></li>',
            '<li><a href="faq.html">FAQ</a></li>\n            <li><a href="contact.html">Contact</a></li>',
        )
    return f


page_hero = """    <section class="page-hero">
      <div class="container page-hero__inner reveal">
        <nav class="page-hero__breadcrumb" aria-label="Fil d'Ariane">
          <a href="index.html">Accueil</a>
          <span aria-hidden="true">/</span>
          <span>FAQ</span>
        </nav>
        <h1>Questions fréquentes</h1>
        <p>Tout ce que vous devez savoir sur les services de la PCSM-CI et la migration du travail en Côte d'Ivoire.</p>
      </motion>
    </section>

"""
page_hero = page_hero.replace("</motion>\n    </section>", "</motion>\n    </section>").replace(
    "      </motion>\n    </section>",
    "      </motion>\n    </section>",
)
page_hero = """    <section class="page-hero">
      <div class="container page-hero__inner reveal">
        <nav class="page-hero__breadcrumb" aria-label="Fil d'Ariane">
          <a href="index.html">Accueil</a>
          <span aria-hidden="true">/</span>
          <span>FAQ</span>
        </nav>
        <h1>Questions fréquentes</h1>
        <p>Tout ce que vous devez savoir sur les services de la PCSM-CI et la migration du travail en Côte d'Ivoire.</p>
      </div>
    </section>

"""

head_f = patch_header(header, active="faq")
head_f = head_f.replace(
    "<title>PCSM-CI | Plateforme des Centrales Syndicales sur la Migration</title>",
    "<title>FAQ | PCSM-CI</title>",
)
head_f = head_f.replace(
    "content=\"PCSM-CI — Plateforme des Centrales Syndicales sur la Migration en Côte d'Ivoire. Accueil, écoute, orientation et défense des droits des travailleurs migrants.\"",
    "content=\"FAQ PCSM-CI — réponses aux questions sur la migration du travail, l'accueil et l'accompagnement syndical en Côte d'Ivoire.\"",
)

faq_html = head_f + "  <main>\n" + page_hero + faq_block + "  </main>\n\n" + patch_footer(footer)
FAQ.write_text(faq_html, encoding="utf-8", newline="\n")

new_index = index[:faq_start] + index[faq_end:]
new_index = patch_header(new_index, active=None)
INDEX.write_text(new_index, encoding="utf-8", newline="\n")

if CONTACT.exists():
    contact = CONTACT.read_text(encoding="utf-8")
    contact = contact.replace(
        '<li><a href="index.html#faq" class="topbar__link" data-i18n="nav.faq">FAQ</a></li>',
        '<li><a href="faq.html" class="topbar__link" data-i18n="nav.faq">FAQ</a></li>',
    )
    if "faq.html" not in contact.split("footer__links", 1)[-1][:800]:
        contact = contact.replace(
            '<li><a href="contact.html">Contact</a></li>',
            '<li><a href="faq.html">FAQ</a></li>\n            <li><a href="contact.html">Contact</a></li>',
            1,
        )
    CONTACT.write_text(contact, encoding="utf-8", newline="\n")

print("OK: faq.html cree, index.html et contact.html mis a jour")
