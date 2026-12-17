# Ghost Listings — guide for coding assistants

Static product site for the Ghost Listings Dossier (an audit of competitor
listings on Google Maps), published as plain HTML pages in English, French and 26 other locales. There
is no framework and no package manifest: hand-written English and French pages,
plus a Python generator for the other locales. The i18n workflow is described
in `i18n/README.md`.

## Where things live

| Path | Role |
|---|---|
| `index.html`, `fr.html` | English and French product pages, written by hand |
| `sample.html` | English sample page; its `<head>` is reused by the generator |
| `i18n/locales/{code}.json` | source strings for each generated locale |
| `i18n/nav.py` | list of locales and the shared language navigation |
| `scripts/build_i18n.py` | generator (Python, standard library only) |
| `{locale}.html`, `sample-{locale}.html`, `langs.html` | generated pages |
| `store-listing/{code}.md` | generated store copy (title, short and long description) |
| `public/` | social preview image |
| `robots.txt` | crawler rules |

## Checking a change

There are no automated tests, no linter and no CI in this repository.

After editing a locale file, `i18n/nav.py` or the generator, regenerate from
the repository root:

```bash
python3 scripts/build_i18n.py
```

Then read `git diff`: only the files you meant to change should move. Open the
touched pages in a browser to check them; say so if you could not.

## Project rules

- Do not edit generated files by hand (`{locale}.html`, `sample-{locale}.html`,
  `langs.html`, `store-listing/*.md`): change `i18n/locales/{code}.json` or the
  generator, then rebuild and commit the output with the source.
- On `index.html` and `fr.html` the generator only rewrites the language
  shortcut; their body copy is edited by hand.
- A new language needs both a `i18n/locales/{code}.json` file and an entry in
  `LOCALES` in `i18n/nav.py`. Right-to-left locales set `"dir": "rtl"`.
- The checkout link, the site base URL and the preview image URL are constants
  at the top of `scripts/build_i18n.py`; change them there, not in the pages.
- `__pycache__/` and `*.pyc` are ignored by git.
- Commit messages are in English.
