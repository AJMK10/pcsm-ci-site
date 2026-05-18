# -*- coding: utf-8 -*-
"""Cree contact.html et met a jour index.html (UTF-8)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
CONTACT = ROOT / "contact.html"

index = INDEX.read_text(encoding="utf-8")

start = index.find('    <section class="section" id="contact">')
end = index.find('    <section class="newsletter" id="newsletter">')
if start == -1 or end == -1:
    raise SystemExit("Sections contact/newsletter introuvables")

contact_block = index[start:end]

header, rest = index.split("  <main>", 1)
footer_part = rest.split("  <footer class=\"footer\">", 1)[1]
footer = '  <footer class="footer">' + footer_part

LOGIN_BTN = (
    '          <a href="http://62.210.131.72:9091/login.xhtml" class="topbar__login"\n'
    '            target="_blank" rel="noopener noreferrer" aria-label="Se connecter" title="Se connecter">\n'
    '            <i class="fas fa-right-to-bracket" aria-hidden="true"></i>\n'
    "          </a>\n"
)

ANCHORS = ("accueil", "apropos", "services", "mission", "galerie", "temoignages", "faq", "connexion")


def add_login(h: str) -> str:
    if "topbar__login" not in h:
        h = h.replace(
            '          <button type="button" class="topbar__toggle"',
            LOGIN_BTN + '          <button type="button" class="topbar__toggle"',
        )
    return h


def patch_nav_links(h: str, contact_active: bool) -> str:
    h = h.replace('href="#accueil" class="topbar__brand"', 'href="index.html" class="topbar__brand"')
    for a in ANCHORS:
        if a != "connexion":
            h = h.replace(f'href="#{a}"', f'href="index.html#{a}"')
    if contact_active:
        h = h.replace(
            '<li><a href="#contact" class="topbar__link" data-i18n="nav.contact">Contact</a></li>',
            '<li><a href="contact.html" class="topbar__link active" data-i18n="nav.contact">Contact</a></li>',
        )
        h = h.replace(
            '<li><a href="index.html#contact" class="topbar__link" data-i18n="nav.contact">Contact</a></li>',
            '<li><a href="contact.html" class="topbar__link active" data-i18n="nav.contact">Contact</a></li>',
        )
        h = h.replace(
            'class="topbar__link active" data-i18n="nav.home"',
            'class="topbar__link" data-i18n="nav.home"',
        )
    else:
        h = h.replace(
            '<li><a href="#contact" class="topbar__link" data-i18n="nav.contact">Contact</a></li>',
            '<li><a href="contact.html" class="topbar__link" data-i18n="nav.contact">Contact</a></li>',
        )
    return add_login(h)


def patch_footer(f: str) -> str:
    f = f.replace('href="#accueil"', 'href="index.html"')
    for a in ("accueil", "apropos", "services", "connexion"):
        f = f.replace(f'href="#{a}"', f'href="index.html#{a}"')
    f = f.replace('href="#contact"', 'href="contact.html"')
    return f


page_hero = """    <section class="page-hero">
      <motion class="container page-hero__inner reveal">
        <nav class="page-hero__breadcrumb" aria-label="Fil d'Ariane">
          <a href="index.html">Accueil</a>
          <span aria-hidden="true">/</span>
          <span>Contact</span>
        </nav>
        <h1>Restons en contact</h1>
        <p>Une question sur la migration du travail en Côte d'Ivoire ? Écrivez-nous ou contactez-nous via WhatsApp.</p>
      </div>
    </section>

"""
page_hero = page_hero.replace("<motion class=", "<motion class=").replace("<motion class=\"container", "<motion class=\"container")
page_hero = """    <section class="page-hero">
      <motion class="container page-hero__inner reveal">
"""
# fix page_hero properly
page_hero = """    <section class="page-hero">
      <div class="container page-hero__inner reveal">
        <nav class="page-hero__breadcrumb" aria-label="Fil d'Ariane">
          <a href="index.html">Accueil</a>
          <span aria-hidden="true">/</span>
          <span>Contact</span>
        </nav>
        <h1>Restons en contact</h1>
        <p>Une question sur la migration du travail en Côte d'Ivoire ? Écrivez-nous ou contactez-nous via WhatsApp.</p>
      </div>
    </section>

"""

head_c = patch_nav_links(header, contact_active=True)
head_c = head_c.replace(
    "<title>PCSM-CI | Plateforme des Centrales Syndicales sur la Migration</title>",
    "<title>Contact | PCSM-CI</title>",
)
head_c = head_c.replace(
    "content=\"PCSM-CI — Plateforme des Centrales Syndicales sur la Migration en Côte d'Ivoire. Accueil, écoute, orientation et défense des droits des travailleurs migrants.\"",
    "content=\"Contactez la PCSM-CI — formulaire, e-mail et localisation à Abidjan, Côte d'Ivoire.\"",
)

contact_html = (
    head_c
    + "  <main>\n"
    + page_hero
    + contact_block
    + "  </main>\n\n"
    + patch_footer(footer)
)
CONTACT.write_text(contact_html, encoding="utf-8", newline="\n")

new_index = index[:start] + index[end:]
new_index = patch_nav_links(new_index, contact_active=False)
new_index = new_index.replace(
    '<a href="#contact" class="btn btn--outline" data-i18n="hero.btnContact">Nous contacter</a>',
    '<a href="contact.html" class="btn btn--outline" data-i18n="hero.btnContact">Nous contacter</a>',
)
new_index = new_index.replace(
    '<li><a href="#contact">Contact</a></li>',
    '<li><a href="contact.html">Contact</a></li>',
)
INDEX.write_text(new_index, encoding="utf-8", newline="\n")
print("OK: contact.html + index.html")
