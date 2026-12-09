# Ghost Listings i18n

Product pages follow the existing static-HTML pattern (`index.html`, `fr.html`, `{locale}.html`).

Source strings live in `i18n/locales/{code}.json`. Regenerate pages after edits:

```bash
python3 scripts/build_i18n.py
```

This writes `{locale}.html`, `sample-{locale}.html`, `langs.html`, `store-listing/{code}.md`, and updates the language shortcut on `index.html` / `fr.html` (body copy unchanged).