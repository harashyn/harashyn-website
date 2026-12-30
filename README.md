# Harashyn & Partners website

- `docs/` is the ready static site for harashyn.com, served by GitHub Pages.
- `src/content.py` holds the texts, `src/build.py` the page templates, `src/system.css` the design system.
- Rebuild after an edit: `python3 src/build.py`. No dependencies.

## Typing rules

`typeset()` in `src/build.py` applies these to every page:

- A heading with one sentence has no full stop. A heading with two sentences keeps them.
- Captions and text never leave a single word on the last line: at least two words wrap together.

Every primary button (`btn(..., 'dark')`) is yellow, `--cta` in `src/site.css`.

## Google Analytics

`GA_ID` in `src/build.py` puts Google Analytics on every page and switches the Privacy Policy and Cookie Notice to the matching text. Visitors in Europe (by time zone) are asked first; everyone can turn it off in the Cookie Notice. Only harashyn.com is counted, not local copies.
