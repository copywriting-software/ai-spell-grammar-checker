# CLI reference, dataset schemas, and workflows

Technical documentation for `ai-spell-grammar-checker` (`tools/grammar_lint.py` and `data/`).

## Running `grammar_lint.py`

```bash
python3 tools/grammar_lint.py examples/sample_email.txt
```

Options:
- `file`: Path to .txt or .md file

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_web_apps.csv` (45 rows): `web_app, category, app_pain_point`
- `data/02_confused_words.csv` (40 rows): `word_1, word_2, quick_rule`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [SpellBlitz: Spell & AI Grammar](https://chromewebstore.google.com/detail/lhfmlnmpomkeehcmfhjoebjgpngbakfn?utm_source=github&utm_medium=docs&utm_campaign=ai-spell-grammar-checker) from the Chrome Web Store.