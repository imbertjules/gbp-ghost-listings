"""Shared language navigation for Ghost Listings pages."""

LOCALES = [
    ("EN", "./", "en"),
    ("FR", "fr.html", "fr"),
    ("DE", "de.html", "de"),
    ("ES", "es.html", "es"),
    ("IT", "it.html", "it"),
    ("NL", "nl.html", "nl"),
    ("PT-PT", "pt-pt.html", "pt-PT"),
    ("PT-BR", "pt-br.html", "pt-BR"),
    ("CS", "cs.html", "cs"),
    ("DA", "da.html", "da"),
    ("FI", "fi.html", "fi"),
    ("HR", "hr.html", "hr"),
    ("HU", "hu.html", "hu"),
    ("ID", "id.html", "id"),
    ("JA", "ja.html", "ja"),
    ("KO", "ko.html", "ko"),
    ("MS", "ms.html", "ms"),
    ("NB", "nb.html", "nb"),
    ("PL", "pl.html", "pl"),
    ("RU", "ru.html", "ru"),
    ("SK", "sk.html", "sk"),
    ("SL", "sl.html", "sl"),
    ("SV", "sv.html", "sv"),
    ("TH", "th.html", "th"),
    ("ZH-CN", "zh-cn.html", "zh-Hans"),
    ("ZH-TW", "zh-tw.html", "zh-Hant"),
    ("HE", "he.html", "he"),
    ("EL", "el.html", "el"),
]

BASE = "https://imbertjules.github.io/gbp-ghost-listings/"


def nav_html(current_href: str, aria_label: str = "Language") -> str:
    parts = []
    for label, href, _lang in LOCALES:
        if href == current_href:
            parts.append(f'<a href="{href}" aria-current="page">{label}</a>')
        else:
            parts.append(f'<a href="{href}">{label}</a>')
    inner = " · ".join(parts[:2]) + ' · <a href="langs.html">…</a>'
    return f'<nav class="langues" aria-label="{aria_label}">{inner}</nav>'