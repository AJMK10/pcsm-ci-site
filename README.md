# PCSM-CI — Site vitrine

Site web de la **Plateforme des Centrales Syndicales sur la Migration** (Côte d'Ivoire).

## Contenu

- `index.html` — Accueil
- `contact.html` — Contact
- `faq.html` — FAQ
- `css/`, `js/`, `images/` — Assets

## Installation locale (WAMP)

1. Copier le dossier dans `www` (ex. `wamp64/www/site web gombo`)
2. `composer install` (e-mails via PHPMailer)
3. Copier `config/mail.config.example.php` vers `config/mail.config.php` et configurer le SMTP
4. Ouvrir `http://localhost/site%20web%20gombo/`

## GitHub Pages (hébergement statique)

GitHub Pages affiche **HTML, CSS, JS et images** uniquement.

Les formulaires PHP (`api/contact.php`, newsletter) **ne fonctionnent pas** sur GitHub Pages. Pour les formulaires en production, utilisez un hébergeur PHP (WAMP, OVH, InfinityFree, etc.) ou un service de formulaires externe.

### Publier sur GitHub Pages

1. Créer un dépôt sur [github.com/new](https://github.com/new) (ex. `pcsm-ci-site`)
2. Dans le dossier du projet :

```bash
git init
git add .
git commit -m "Site vitrine PCSM-CI"
git branch -M main
git remote add origin https://github.com/VOTRE_COMPTE/pcsm-ci-site.git
git push -u origin main
```

3. Sur GitHub : **Settings → Pages → Source** : branche `main`, dossier `/ (root)`
4. Le site sera disponible à : `https://VOTRE_COMPTE.github.io/pcsm-ci-site/`

## Encodage UTF-8

En cas de caractères cassés après édition : double-clic sur `fix-encoding.bat` ou `python tools/enforce-utf8.py`
