# -*- coding: utf-8 -*-
"""
Répare index.html (octets 0x9d / encodage cassé) et enregistre en UTF-8.
Usage : python tools/fix-index-encoding.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
R = "\x9d"  # octet corrompu fréquent après sauvegarde Windows incorrecte

REPLACEMENTS = [
    ("PCSM-CI " + R + " Plateforme", "PCSM-CI — Plateforme"),
    ("C" + R + "te d'Ivoire", "Côte d'Ivoire"),
    (R + " propos", "À propos"),
    ("T" + R + "moignages", "Témoignages"),
    ("Fran" + R + "ais", "Français"),
    ("main d'" + R + "uvre", "main d'œuvre"),
    ("d" + R + "di" + R + "e " + R + " la", "dédiée à la"),
    (R + "coutons", "écoutons"),
    ("d" + R + "fendons", "défendons"),
    ("D" + R + "couvrir", "Découvrir"),
    ("Ann" + R + "e de cr" + R + "ation", "Année de création"),
    ("propos" + R + "s", "proposés"),
    ("Candidats " + R + " la", "Candidats à la"),
    ("D" + R + "filer vers le bas", "Défiler vers le bas"),
    ("Pr" + R + "senter", "Présenter"),
    ("am" + R + "liorer", "améliorer"),
    ("exp" + R + "rience", "expérience"),
    ("PCSM-CI " + R + " Une", "PCSM-CI — Une"),
    ("cr" + R + R + "e en", "créée en"),
    ("th" + R + "matique", "thématique"),
    ("pr" + R + "senter", "présenter"),
    ("donn" + R + "es", "données"),
    ("mati" + R + "re", "matière"),
    ("D" + R + "fense", "Défense"),
    ("d" + R + "fense", "défense"),
    ("structur" + R, "structuré"),
    ("<h3>" + R + "coute</h3>", "<h3>Écoute</h3>"),
    ("d'" + R + "coute", "d'écoute"),
    ("comp" + R + "tentes", "compétentes"),
    ("sp" + R + "cialis" + R + "s", "spécialisés"),
    ("s" + R + "curis" + R + "e", "sécurisée"),
    ("d" + R + "fendant", "défendant"),
    ("int" + R + "r" + R + "ts", "intérêts"),
    ("unifi" + R + "e", "unifiée"),
    (R + " qu'il soit", "— qu'il soit"),
    ("b" + R + "n" + R + "ficie", "bénéficie"),
    ("qualit" + R, "qualité"),
    ("Solidarit" + R, "Solidarité"),
    ("au c" + R + "ur", "au cœur"),
    ("activit" + R + "s", "activités"),
    ("d" + R + "couvrez", "découvrez"),
    ("R" + R + "unions", "Réunions"),
    (R + "changes", "échanges"),
    ("coordonn" + R + "e", "coordinée"),
    ("capacit" + R + "s", "capacités"),
    ("<h3>" + R + "coute sur le terrain</h3>", "<h3>Écoute sur le terrain</h3>"),
    ("d" + R + "posez", "déposez"),
    ("pr" + R + "c" + R + "ente", "précédente"),
    ("accompagn" + R + "s", "accompagnés"),
    (R + " Gr" + R + "ce " + R, "« Grâce à"),
    (R + "quipe " + R + " l" + R + R + "coute", "équipe à l'écoute"),
    ("Kouam" + R + " M.", "Kouamé M."),
    ("trouv" + R + " un", "trouvé un"),
    ("pr" + R + "cieux", "précieux"),
    ("diff" + R + "rence", "différence"),
    ("pr" + R + "parer mon", "préparer mon"),
    ("d" + R + "part", "départ"),
    ("fr" + R + "quentes", "fréquentes"),
    ("b" + R + "n" + R + "ficier", "bénéficier"),
    ("adapt" + R + "e " + R, "adaptée à"),
    ("O" + R + " se trouve", "Où se trouve"),
    ("si" + R + "ge", "siège"),
    ("bas" + R + "e " + R, "basée à"),
    ("adh" + R + "rer", "adhérer"),
    ("modalit" + R + "s", "modalités"),
    ("Acc" + R + "dez", "Accédez"),
    ("espace s" + R + "curis" + R, "espace sécurisé"),
    ("connecter " + R + " votre", "connecter à votre"),
    ("connecter " + R + " la plateforme", "connecter à la plateforme"),
    ("Se connecter " + R + " la plateforme", "Se connecter à la plateforme"),
    ("PCSM-CI " + R + " Projet", "PCSM-CI — Projet"),
    (R + "crivez-nous", "Écrivez-nous"),
    ("r" + R + "pondrons", "répondrons"),
    ("d" + R + "lais", "délais"),
    ("pr" + R + "nom", "prénom"),
    ("T" + R + "l" + R + "phone", "Téléphone"),
    ("D" + R + "crivez", "Décrivez"),
    ("actualit" + R + "s", "actualités"),
    ("Migration " + R + " C" + R + "te", "Migration — Côte"),
    ("Connexion " + R + " Fiche", "Connexion — Fiche"),
    ("Tous droits r" + R + "serv" + R + "s", "Tous droits réservés"),
    ("R" + R + "alis" + R + " pour", "Réalisé pour"),
    ("Localisation PCSM-CI " + R + " Abidjan", "Localisation PCSM-CI — Abidjan"),
    ("Abidjan, C" + R + "te d'Ivoire " + R + " Depuis", "Abidjan, Côte d'Ivoire — Depuis"),
    ("syndical " + R + " concertation", "syndical — concertation"),
    ("e-mail " + R + " <a", "e-mail à <a"),
    ("Migrante de retour " + R + " Bouak" + R, "Migrante de retour — Bouaké"),
    ("migration " + R + " Yamoussoukro", "migration — Yamoussoukro"),
    ("professionnelle. " + R + "</p>", "professionnelle. »</p>"),
    ("candidats. " + R + "</p>", "candidats. »</p>"),
    ("diff" + R + "rence. " + R + "</p>", "différence. »</p>"),
    ("Pr" + R + "c" + R + "dent", "Précédent"),
    ("Filtrer les activit" + R + "s", "Filtrer les activités"),
    ("en C" + R + "te d'Ivoire et " + R + " l'international", "en Côte d'Ivoire et à l'international"),
    ("Travailleur migrant " + R + " Abidjan", "Travailleur migrant — Abidjan"),
    ("Acc" + R + "dez " + R + " la plateforme", "Accédez à la plateforme"),
    ("utiles " + R + " la protection", "utiles à la protection"),
    ("Une Côte d'Ivoire o" + R + " chaque", "Une Côte d'Ivoire où chaque"),
    ("respect" + R + "s", "respectés"),
    ("Domaine souhait" + R, "Domaine souhaité"),
    ("visibilit" + R + " aupr" + R + "s", "visibilité auprès"),
    ("visibilit" + R + " de", "visibilité de"),
]

EXTRA = [
    ("Accueil, " + R + "coute", "Accueil, écoute"),
    ("en Côte d'Ivoire et — l'international", "en Côte d'Ivoire et à l'international"),
    ("utiles — la protection", "utiles à la protection"),
    ("Accédez — la plateforme", "Accédez à la plateforme"),
    ("migrants — travers", "migrants à travers"),
    ("Une " + R + "quipe — l'écoute", "Une équipe à l'écoute"),
    ("Candidat — la migration —", "Candidat à la migration —"),
    ("candidats — la migration peuvent", "candidats à la migration peuvent"),
    ('<span data-i18n="hero.btnLogin"></span>', '<span data-i18n="hero.btnLogin">Se connecter</span>'),
    ("coordin" + R + "e sur", "coordonnée sur"),
    ("pr" + R + "c" + R + "dente", "précédente"),
    ("<p>" + R + " En tant", "<p>« En tant"),
    ("<p>\ufffd En tant", "<p>« En tant"),
    ("différence. \ufffd</p>", "différence. »</p>"),
    ("différence. " + R + "</p>", "différence. »</p>"),
    ("<p>" + R + " Les formations", "<p>« Les formations"),
    (R + "unions et " + R + "changes", "Réunions et échanges"),
    ("retour ? Bouak" + R, "retour — Bouaké"),
    ("<p>\ufffd Gr\ufffdce \ufffd l'orientation", "<p>« Grâce à l'orientation"),
    ("retour ? Bouak\ufffd", "retour — Bouaké"),
]


def load_text() -> str:
    raw = INDEX.read_bytes()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def fix(text: str) -> str:
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    text = text.replace(" " + R + " ", " — ")
    text = text.replace(R + " la ", "à la ")
    text = text.replace(R + " l'", "à l'")
    for old, new in EXTRA:
        text = text.replace(old, new)
    meta = (
        "PCSM-CI — Plateforme des Centrales Syndicales sur la Migration en Côte d'Ivoire. "
        "Accueil, écoute, orientation et défense des droits des travailleurs migrants."
    )
    text = text.replace(
        'content="PCSM-CI — Plateforme des Centrales Syndicales sur la Migration en Côte d\'Ivoire. Accueil, écoute, orientation et défense des droits des travailleurs migrants."',
        f'content="{meta}"',
    )
    return text


def main() -> None:
    """Repare index.html — preferez: python tools/enforce-utf8.py"""
    before = INDEX.read_bytes()
    text = load_text()
    count_before = text.count(R)
    text = fix(text)
    count_after = text.count(R)
    INDEX.write_text(text, encoding="utf-8", newline="\n")
    INDEX.read_text(encoding="utf-8")
    print(
        f"index.html repare : {len(before)} octets -> UTF-8, "
        f"caracteres corrompus : {count_before} -> {count_after}"
    )
    if count_after:
        for i, line in enumerate(text.splitlines(), 1):
            if R in line:
                print(f"  ligne {i}: {line[:120]!r}")
        raise SystemExit("Il reste des caracteres corrompus - completez REPLACEMENTS dans ce script.")


if __name__ == "__main__":
    main()
