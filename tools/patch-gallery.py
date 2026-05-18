# -*- coding: utf-8 -*-
"""Restaure la section Nos activites (galerie) dans index.html."""
from pathlib import Path

INDEX = Path(__file__).resolve().parent.parent / "index.html"

o = "<" + "div"

GALLERY = f'''    <section class="section section--light" id="galerie">
      {o} class="container">
        {o} class="section__header reveal">
          <span class="section__tag" data-i18n="gallery.tag">Nos activités</span>
          <h2 data-i18n="gallery.h2">Nos activités en images</h2>
          <p data-i18n="gallery.intro">Sur le terrain et au sein des centrales syndicales : moments forts de l'action de la PCSM-CI en Côte d'Ivoire.</p>
        </motion>

        {o} class="gallery__filters reveal" role="tablist" aria-label="Filtrer les activités">
          <button type="button" class="gallery__filter is-active" data-filter="all" aria-selected="true" data-i18n="gallery.filterAll">Toutes</button>
          <button type="button" class="gallery__filter" data-filter="atelier" aria-selected="false">Ateliers</button>
          <button type="button" class="gallery__filter" data-filter="formation" aria-selected="false">Formations</button>
          <button type="button" class="gallery__filter" data-filter="rencontre" aria-selected="false">Rencontres</button>
          <button type="button" class="gallery__filter" data-filter="plaidoyer" aria-selected="false">Plaidoyer</button>
          <button type="button" class="gallery__filter" data-filter="assistance" aria-selected="false">Assistance</button>
          <button type="button" class="gallery__filter" data-filter="migration" aria-selected="false">Migration</button>
        </motion>

        {o} class="gallery__mosaic">
          <article class="gallery__card gallery__card--large reveal" tabindex="0" data-category="atelier">
            <img src="images/galerie/atelier-syndical.jpg" alt="Atelier syndical — mobilisation des travailleurs" width="900" height="700" loading="lazy" decoding="async">
            {o} class="gallery__card-body">
              <span class="gallery__card-tag"><i class="fas fa-handshake"></i> Atelier</span>
              <h3>Atelier syndical</h3>
              <p>Échanges et coordination entre organisations syndicales membres de la plateforme.</p>
              <span class="gallery__card-action"><i class="fas fa-expand"></i> Agrandir</span>
            </motion>
          </article>

          <article class="gallery__card reveal reveal--delay" tabindex="0" data-category="formation">
            <img src="images/galerie/formation.jpg" alt="Session de formation PCSM-CI" width="600" height="450" loading="lazy" decoding="async">
            {o} class="gallery__card-body">
              <span class="gallery__card-tag"><i class="fas fa-chalkboard-user"></i> Formation</span>
              <h3>Renforcement des capacités</h3>
              <p>Ateliers de sensibilisation sur les droits et la migration du travail.</p>
              <span class="gallery__card-action"><i class="fas fa-expand"></i> Agrandir</span>
            </motion>
          </article>

          <article class="gallery__card reveal reveal--delay-2" tabindex="0" data-category="rencontre">
            <img src="images/galerie/rencontre.jpg" alt="Rencontre avec les travailleurs" width="600" height="450" loading="lazy" decoding="async">
            {o} class="gallery__card-body">
              <span class="gallery__card-tag"><i class="fas fa-users"></i> Rencontre</span>
              <h3>Écoute sur le terrain</h3>
              <p>Accueil et orientation des travailleurs, migrants et candidats à la migration.</p>
              <span class="gallery__card-action"><i class="fas fa-expand"></i> Agrandir</span>
            </motion>
          </article>

          <article class="gallery__card reveal" tabindex="0" data-category="plaidoyer">
            <img src="images/galerie/plaidoyer.jpg" alt="Plaidoyer syndical PCSM-CI" width="600" height="450" loading="lazy" decoding="async">
            {o} class="gallery__card-body">
              <span class="gallery__card-tag"><i class="fas fa-microphone"></i> Plaidoyer</span>
              <h3>Voix des travailleurs</h3>
              <p>Actions de plaidoyer pour la défense des droits fondamentaux.</p>
              <span class="gallery__card-action"><i class="fas fa-expand"></i> Agrandir</span>
            </motion>
          </article>

          <article class="gallery__card reveal reveal--delay" tabindex="0" data-category="assistance">
            <img src="images/galerie/assistance.jpg" alt="Assistance juridique" width="600" height="450" loading="lazy" decoding="async">
            {o} class="gallery__card-body">
              <span class="gallery__card-tag"><i class="fas fa-scale-balanced"></i> Juridique</span>
              <h3>Assistance juridique</h3>
              <p>Accompagnement des travailleurs dans leurs démarches et recours.</p>
              <span class="gallery__card-action"><i class="fas fa-expand"></i> Agrandir</span>
            </motion>
          </article>

          <article class="gallery__card reveal reveal--delay-2" tabindex="0" data-category="migration">
            <img src="images/galerie/migration.jpg" alt="Migration du travail en Côte d'Ivoire" width="600" height="450" loading="lazy" decoding="async">
            {o} class="gallery__card-body">
              <span class="gallery__card-tag"><i class="fas fa-globe-africa"></i> Migration</span>
              <h3>Migration du travail</h3>
              <p>Information et préparation des candidats à une mobilité sécurisée.</p>
              <span class="gallery__card-action"><i class="fas fa-expand"></i> Agrandir</span>
            </motion>
          </article>
        </motion>

        <p class="gallery__note reveal">
          <i class="fas fa-camera" aria-hidden="true"></i>
          <span data-i18n="gallery.note">Ajoutez vos photos officielles dans le dossier <strong>images/galerie/</strong> (voir LISEZMOI.txt).</span>
        </p>
      </motion>

      {o} class="lightbox" id="lightbox" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Aperçu photo">
        <button type="button" class="lightbox__close" id="lightbox-close" aria-label="Fermer"><i class="fas fa-times"></i></button>
        <button type="button" class="lightbox__nav lightbox__nav--prev" id="lightbox-prev" aria-label="Photo précédente"><i class="fas fa-chevron-left"></i></button>
        <button type="button" class="lightbox__nav lightbox__nav--next" id="lightbox-next" aria-label="Photo suivante"><i class="fas fa-chevron-right"></i></button>
        <span class="lightbox__counter" id="lightbox-counter" aria-live="polite"></span>
        {o} class="lightbox__content" id="lightbox-content"></motion>
      </motion>
    </section>
'''

GALLERY = GALLERY.replace("</motion>", "</" + "motion>")
GALLERY = GALLERY.replace("</motion>", "</" + "div>")

text = INDEX.read_text(encoding="utf-8")
start = text.find('    <section class="section section--light" id="galerie">')
end = text.find('    <section class="section" id="temoignages">')
if start == -1 or end == -1:
    raise SystemExit("Section galerie introuvable")

text = text[:start] + GALLERY + "\n\n" + text[end:]
INDEX.write_text(text, encoding="utf-8", newline="\n")
print("OK")
