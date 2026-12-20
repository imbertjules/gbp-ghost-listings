#!/usr/bin/env python3
"""Generate localized product and sample HTML from i18n/locales/*.json."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALES_DIR = ROOT / "i18n" / "locales"
STORE_DIR = ROOT / "store-listing"

CHECKOUT = "https://buy.polar.sh/polar_cl_AaYm5HCPBTFqudWGUHDA3Arn5LeWpDTi5T1W91SdFzR"
OG_IMAGE = "https://imbertjules.github.io/gbp-ghost-listings/public/ghost-og-image.png"
BASE_URL = "https://imbertjules.github.io/gbp-ghost-listings/"

MATOMO_SNIPPET = """<!-- Matomo -->
<script>
  var _paq = window._paq = window._paq || [];
  _paq.push(['disableCookies']);
  _paq.push(['trackPageView']);
  _paq.push(['enableLinkTracking']);
  (function() {
    var u = "https://matomo.idfluent.com/";
    _paq.push(['setTrackerUrl', u + 'matomo.php']);
    _paq.push(['setSiteId', '27']);
    var d = document, g = d.createElement('script'), s = d.getElementsByTagName('script')[0];
    g.async = true; g.src = u + 'matomo.js'; s.parentNode.insertBefore(g, s);
  })();
</script>
<!-- End Matomo Code -->"""

SENTRY_SNIPPET = """<script src="https://browser.sentry-cdn.com/11.28.0/bundle.tracing.min.js" crossorigin="anonymous"></script>
<script>
  if (window.Sentry) {
    Sentry.init({
      dsn: "https://f2438064546546078b560cf5e6256dac@o4512617199697920.ingest.de.sentry.io/4512630862315600",
      environment: "production",
      release: "gbp-ghost-listings@2026-12-20",
      tracesSampleRate: 0.1,
      ignoreErrors: ["ResizeObserver loop limit exceeded", "Non-Error promise rejection captured"],
    });
  }
</script>
"""

def _extract_style(html: str) -> str:
    start = html.index("<style>")
    end = html.index("</style>") + len("</style>")
    return html[start:end] + "\n"


def _sample_head(html: str) -> str:
    end = html.index("</head>") + len("</head>")
    return html[:end] + "\n"


SAMPLE_HEAD = _sample_head((ROOT / "sample.html").read_text(encoding="utf-8"))

sys.path.insert(0, str(ROOT / "i18n"))
from nav import LOCALES, nav_html  # noqa: E402


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def rtl_extra(html_dir: str) -> str:
    if html_dir != "rtl":
        return ""
    return """
  body{direction:rtl}
  header.site .wrap{flex-direction:row-reverse}
  ul,ol{padding-right:1.15rem;padding-left:0}
  th,td{text-align:right}
  .note{border-left:none;border-right:3px solid var(--alerte);border-radius:8px 0 0 8px}
  blockquote{border-left:none;border-right:3px solid var(--trait)}
"""


def load_locale(code: str) -> dict:
    path = LOCALES_DIR / f"{code}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def bullets(t: dict) -> str:
    bb = t["buy_bullets"]
    if isinstance(bb, list):
        return " · ".join(bb)
    return bb


def product_page(t: dict) -> str:
    code = t["code"]
    html_lang = t["html_lang"]
    html_dir = t.get("dir", "ltr")
    page_file = t["page_file"]
    sample_file = t["sample_file"]
    canon = BASE_URL + page_file
    cur_href = page_file if code != "en" else "./"
    aria = t.get("nav_aria", "Language")

    nav = nav_html(cur_href if code != "en" else "./", aria)

    rtl = rtl_extra(html_dir)

    return f"""<!DOCTYPE html>
<html lang="{html_lang}"{" dir=\"rtl\"" if html_dir == "rtl" else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t["title"])}</title>
<meta name="description" content="{esc(t["meta_description"])}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(t["title"])}">
<meta property="og:description" content="{esc(t["meta_description"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_IMAGE}">
<link rel="canonical" href="{canon}">
<style>
  :root{{
    --ink:#12161c; --ink-2:#3b4657; --gris:#6b7a8f; --trait:#e2e7ee;
    --papier:#fbfbf9; --carte:#fff; --accent:#0b5c4a; --accent-bg:#eaf4f0; --alerte:#8a3b12; --alerte-bg:#fdf1e9;
    --radius:10px;
  }}
  *{{box-sizing:border-box}}
  html{{-webkit-text-size-adjust:100%}}
  body{{margin:0;background:var(--papier);color:var(--ink);
    font:17px/1.62 "Iowan Old Style","Palatino Linotype",Georgia,serif}}
  .wrap{{max-width:52rem;margin:0 auto;padding:0 1.25rem}}
  header.site{{border-bottom:1px solid var(--trait);background:#fff}}
  header.site .wrap{{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:.8rem 1.25rem}}
  .marque{{font:600 .95rem/1.2 system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:.02em}}
  .langues{{font:500 .85rem/1 system-ui,sans-serif}}
  .langues a{{color:var(--gris);text-decoration:none;padding:.35rem .2rem}}
  .langues a[aria-current]{{color:var(--ink);font-weight:700}}
  h1{{font-size:clamp(1.8rem,4.6vw,2.7rem);line-height:1.16;margin:2.4rem 0 .8rem;letter-spacing:-.01em}}
  h2{{font-size:clamp(1.25rem,2.6vw,1.55rem);line-height:1.25;margin:2.8rem 0 .7rem}}
  h3{{font:600 1.02rem/1.35 system-ui,sans-serif;margin:1.6rem 0 .4rem}}
  p{{margin:.7rem 0}}
  .chapo{{font-size:1.12rem;color:var(--ink-2);max-width:44rem}}
  .fil{{font:500 .82rem/1.4 system-ui,sans-serif;color:var(--gris);text-transform:uppercase;letter-spacing:.09em;margin:2rem 0 0}}
  .carte{{background:var(--carte);border:1px solid var(--trait);border-radius:var(--radius);padding:1.15rem 1.25rem;margin:1.2rem 0}}
  .grille{{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))}}
  .grille .carte{{margin:0}}
  ul,ol{{padding-left:1.15rem}}
  li{{margin:.4rem 0}}
  .chiffres{{display:grid;grid-template-columns:repeat(auto-fit,minmax(8rem,1fr));gap:.9rem;margin:1.4rem 0}}
  .chiffre{{background:var(--carte);border:1px solid var(--trait);border-radius:var(--radius);padding:1rem}}
  .chiffre b{{display:block;font:700 2rem/1 system-ui,sans-serif;color:var(--accent);letter-spacing:-.02em}}
  .chiffre span{{display:block;font:500 .84rem/1.35 system-ui,sans-serif;color:var(--gris);margin-top:.45rem}}
  .acheter{{background:var(--carte);border:1px solid var(--trait);border-radius:14px;padding:1.6rem 1.35rem;margin:2rem 0;text-align:center}}
  .acheter .prix{{font:700 2.6rem/1 system-ui,sans-serif;letter-spacing:-.03em;margin:0}}
  .acheter .prix small{{font:500 .95rem/1 system-ui,sans-serif;color:var(--gris);letter-spacing:0}}
  .bouton{{display:inline-block;margin:1rem 0 .6rem;padding:.95rem 2rem;border-radius:8px;
    background:var(--accent);color:#fff;text-decoration:none;
    font:600 1.05rem/1 system-ui,sans-serif;border:2px solid var(--accent)}}
  .bouton:hover{{background:#08473a;border-color:#08473a}}
  .petit{{font:.86rem/1.55 system-ui,sans-serif;color:var(--gris)}}
  .note{{border-left:3px solid var(--alerte);background:var(--alerte-bg);padding:.85rem 1.1rem;border-radius:0 8px 8px 0;margin:1.3rem 0}}
  footer{{border-top:1px solid var(--trait);margin-top:3.5rem;padding:1.6rem 0 2.6rem;font-size:.85rem;color:var(--gris)}}
  footer a{{color:var(--ink-2)}}
  a{{color:var(--accent)}}
  @media (max-width:32rem){{ body{{font-size:16px}} .acheter .prix{{font-size:2.1rem}} }}
{rtl}
</style>
{SENTRY_SNIPPET}{MATOMO_SNIPPET}
</head>
<body>

<header class="site">
  <div class="wrap">
    <span class="marque">{t["marque"]}</span>
    {nav}
  </div>
</header>

<main class="wrap">

  <p class="fil">{t["fil"]}</p>

  <h1>{t["h1"]}</h1>

  <p class="chapo">{t["chapo"]}</p>

  <div class="acheter" id="acheter">
    <p class="prix">$79 <small>· {t["price_once"]}</small></p>
    <p class="petit">{bullets(t)}</p>
    <a class="bouton" id="cta" href="{CHECKOUT}" rel="noopener">{t["cta"]}</a>
    <p class="petit" role="status" id="cta-etat">{t["cta_status"]}</p>
    <p class="petit">{t["cta_polar"]}</p>
  </div>

  <h2>{t["h2_receive"]}</h2>
  <div class="grille">
    <div class="carte">
      <h3>{t["card1_h"]}</h3>
      <p>{t["card1_p"]}</p>
    </div>
    <div class="carte">
      <h3>{t["card2_h"]}</h3>
      <p>{t["card2_p"]}</p>
    </div>
    <div class="carte">
      <h3>{t["card3_h"]}</h3>
      <p>{t["card3_p"]}</p>
    </div>
    <div class="carte">
      <h3>{t["card4_h"]}</h3>
      <p>{t["card4_p"]}</p>
    </div>
  </div>

  <h2>{t["h2_promise"]}</h2>
  <p>{t["promise_intro"]}</p>

  <div class="chiffres">
    <div class="chiffre"><b>25</b><span>{t["stat1"]}</span></div>
    <div class="chiffre"><b>10</b><span>{t["stat2"]}</span></div>
    <div class="chiffre"><b>4</b><span>{t["stat3"]}</span></div>
    <div class="chiffre"><b>26 min</b><span>{t["stat4"]}</span></div>
  </div>

  <div class="note">
    <p>{t["note_p"]}</p>
  </div>

  <p>{t["rules_p"]}</p>

  <h2>{t["h2_not"]}</h2>
  <ul>
    <li>{t["not1"]}</li>
    <li>{t["not2"]}</li>
    <li>{t["not3"]}</li>
    <li>{t["not4"]}</li>
  </ul>

  <h2>{t["h2_shape"]}</h2>
  <p><a href="{sample_file}">{t["shape_link"]} →</a> {t["shape_p"]}</p>

  <h2>{t["h2_48h"]}</h2>
  <ol>
    <li>{t["step1"]}</li>
    <li>{t["step2"]}</li>
    <li>{t["step3"]}</li>
  </ol>

  <h2>{t["h2_faq"]}</h2>
  <h3>{t["faq_legal_h"]}</h3>
  <p>{t["faq_legal_p"]}</p>
  <h3>{t["faq_who_h"]}</h3>
  <p>{t["faq_who_p"]}</p>
  <h3>{t["faq_comp_h"]}</h3>
  <p>{t["faq_comp_p"]}</p>
  <h3>{t["faq_city_h"]}</h3>
  <p>{t["faq_city_p"]}</p>
  <h3>{t["faq_nothing_h"]}</h3>
  <p>{t["faq_nothing_p"]}</p>

  <div class="acheter">
    <p class="prix">$79 <small>· {t["price_once"]}</small></p>
    <a class="bouton" href="{CHECKOUT}" rel="noopener">{t["cta"]}</a>
    <p class="petit">{t["cta2_note"]}</p>
  </div>

  <h2 id="mentions">{t["h2_publisher"]}</h2>
  <p class="petit">{t["publisher_p"]}</p>

</main>

<footer>
  <div class="wrap">
    <p>{t["footer_p"]}<br>
    {t["footer_sample_line"]}
    <a href="./">{t["footer_en"]}</a> · <a href="fr.html">{t["footer_fr"]}</a> · <a href="{sample_file}">{t["footer_sample"]}</a></p>
  </div>
</footer>

</body>
</html>
"""


def sample_page(t: dict, sample_body: str) -> str:
    html_lang = t["html_lang"]
    html_dir = t.get("dir", "ltr")
    page_file = t["page_file"]
    sample_file = t["sample_file"]
    s = t["sample"]
    rtl = rtl_extra(html_dir)
    head = SAMPLE_HEAD
    html_open = f'<html lang="{html_lang}"' + (' dir="rtl">' if html_dir == "rtl" else ">")
    head = re.sub(r"<html[^>]*>", html_open, head, count=1)
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(s['h1'])}</title>", head, count=1)
    if "chapo" in s:
        head = re.sub(
            r'<meta name="description" content="[^"]*">',
            f'<meta name="description" content="{esc(s["chapo"][:300])}">',
            head,
            count=1,
        )
    head = head.replace(
        f"{BASE_URL}sample.html",
        f"{BASE_URL}{sample_file}",
    )
    if rtl:
        head = head.replace("</style>", rtl + "</style>")
    nav_label = s.get("nav_back", "Back to the dossier")
    return f"""{head}<body>

<header class="site">
  <div class="wrap">
    <span class="marque">{s["marque"]}</span>
    <nav class="langues"><a href="{page_file}">{nav_label}</a> · <a href="./">EN</a> · <a href="fr.html">FR</a></nav>
  </div>
</header>

<main class="wrap">

  <p class="fil">{s["fil"]}</p>
  <h1>{s["h1"]}</h1>

  <p class="chapo">{s["chapo"]}</p>

  <div class="note">
    <p>{s["read_first"]}</p>
  </div>

{sample_body}

  <p class="petit" style="margin-top:2rem"><a href="{page_file}">{s["back_cta"]}</a></p>

</main>

<footer>
  <div class="wrap">
    <p>{s["footer_p"]}</p>
  </div>
</footer>

</body>
</html>
"""


def sample_body_translated(t: dict) -> str:
    s = t["sample"]
    return f"""  <h2>{s["h2_rank"]}</h2>
  <p class="petit">{s["rank_intro"]}</p>

  <div class="note">
    <p>{s["rank_summary"]}</p>
  </div>

  <h2>{s["h2_sheet"]}</h2>
  <p class="petit">{s["sheet_intro"]}</p>

  <h2>{s["h2_omitted"]}</h2>
  <p>{s["omitted_intro"]}</p>
  <ul>
    <li>{s["omitted1"]}</li>
    <li>{s["omitted2"]}</li>
  </ul>
  <p class="petit">{s["omitted_note"]}</p>

  <h2>{s["h2_not_done"]}</h2>
  <p>{s["not_done"]}</p>

  <p class="petit"><a href="sample.html">{s["full_sample_en"]}</a></p>"""


def write_store_listing(t: dict) -> None:
    store = t.get("store")
    if not store:
        return
    STORE_DIR.mkdir(parents=True, exist_ok=True)
    path = STORE_DIR / f"{t['code']}.md"
    path.write_text(
        f"# Title\n\n{store['title']}\n\n# Short description\n\n{store['short']}\n\n# Long description\n\n{store['long']}\n",
        encoding="utf-8",
    )


def langs_page() -> str:
    links = []
    for label, href, _ in LOCALES:
        links.append(f'<li><a href="{href}">{label}</a></li>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ghost Listings Dossier — languages</title>
<link rel="canonical" href="{BASE_URL}langs.html">
<style>
  body{{font:17px/1.5 system-ui,sans-serif;max-width:40rem;margin:2rem auto;padding:0 1rem}}
  h1{{font-size:1.5rem}}
  ul{{columns:2;gap:2rem}}
  a{{color:#0b5c4a}}
</style>
{SENTRY_SNIPPET}{MATOMO_SNIPPET}
</head>
<body>
<h1>Ghost Listings Dossier</h1>
<p>Product page languages:</p>
<ul>
{"".join(links)}
</ul>
<p><a href="./">Back to English</a></p>
</body>
</html>
"""


def patch_en_fr_nav() -> None:
    en_nav_old = '<nav class="langues" aria-label="Language"><a href="./" aria-current="page">EN</a> · <a href="fr.html">FR</a></nav>'
    en_nav_new = '<nav class="langues" aria-label="Language"><a href="./" aria-current="page">EN</a> · <a href="fr.html">FR</a> · <a href="langs.html">…</a></nav>'
    fr_nav_old = '<nav class="langues" aria-label="Langue"><a href="./">EN</a> · <a href="fr.html" aria-current="page">FR</a></nav>'
    fr_nav_new = '<nav class="langues" aria-label="Langue"><a href="./">EN</a> · <a href="fr.html" aria-current="page">FR</a> · <a href="langs.html">…</a></nav>'
    for path, old, new in [
        (ROOT / "index.html", en_nav_old, en_nav_new),
        (ROOT / "fr.html", fr_nav_old, fr_nav_new),
    ]:
        text = path.read_text(encoding="utf-8")
        if new in text:
            continue
        if old not in text:
            raise SystemExit(f"nav pattern missing in {path}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8")


def main() -> None:
    codes = sorted(p.stem for p in LOCALES_DIR.glob("*.json"))
    if not codes:
        raise SystemExit("No locale JSON files in i18n/locales/")
    for code in codes:
        t = load_locale(code)
        t.setdefault("code", code)
        out = ROOT / t["page_file"]
        out.write_text(product_page(t), encoding="utf-8")
        sample_out = ROOT / t["sample_file"]
        sample_out.write_text(sample_page(t, sample_body_translated(t)), encoding="utf-8")
        write_store_listing(t)
        print("wrote", t["page_file"], t["sample_file"])
    (ROOT / "langs.html").write_text(langs_page(), encoding="utf-8")
    patch_en_fr_nav()
    print("done", len(codes), "locales")


if __name__ == "__main__":
    main()