# Harashyn & Partners website

- `docs/` is the ready static site for harashyn.com, served by GitHub Pages.
- `src/content.py` holds the texts, `src/build.py` the page templates, `src/system.css` the design system.
- Rebuild after an edit: `python3 src/build.py`. No dependencies.

## Typing rules

`typeset()` in `src/build.py` applies these to every page:

- A heading with one sentence has no full stop. A heading with two sentences keeps them.
- Captions and text never leave a single word on the last line: at least two words wrap together.

Every primary button (`btn(..., 'dark')`) is yellow, `--cta` in `src/site.css`.

## Cookie consent and analytics

`src/consent/` holds the banner: `vendor.js` and `vendor.css` are vanilla-cookieconsent 3.3.1 (MIT) as published, `consent.js` is our setup, `consent.css` our tokens. The build joins them into `docs/consent.js` and `docs/consent.css`.

- Categories: essential, analytics (Google Analytics, PostHog), marketing and functional (no services today). Everything optional is off until the visitor allows it, everywhere in the world.
- The choice is kept in localStorage `hp_consent` for 182 days. Raise `REVISION` in `consent.js` when a category, service or purpose changes: visitors are asked again.
- Global Privacy Control counts as a refusal: no banner, everything optional off, unless the visitor turns a category on.
- Google Consent Mode v2 signals start as denied and follow the choice. The ad signals stay denied while no marketing service is connected (`ADS` in `consent.js`). Google and PostHog scripts are requested only after consent, and only on harashyn.com.
- Keys: `GA_ID`, `PH_KEY`, `SENTRY_DSN` in `src/build.py`. The Legal texts follow them.
- Texts are in English and Russian, by the browser's language. Dark colours apply when the page sets `data-theme="dark"`.

## Link page /connect

`src/connect.py` holds the links and texts of harashyn.com/connect, `src/connect.css` and `src/connect.js` its styles and click counting.

- Each link has an id. After consent, a click sends `connect_<id>` to Google Analytics and `connect_click` with `link` to PostHog.
- Put a source in the address on every profile, for example `harashyn.com/connect?utm_source=instagram&utm_medium=social`.

## Design system /design-system

`docs/design-system/` is the ready documentation page of the Harashyn & Partners Design System 2.12.01, in English and Russian. `src/build.py` does not build it. The source is `packages/hp` in the private repository `ai-studio-design-system`.

To update it, run `npm run hp:docs -- -- --site` there, copy `packages/hp/docs-dist/site/` over `docs/design-system/`, keep `fonts/`, and set the date `DS` in `src/build.py`.

## SEO

`src/seo.py` holds the search title and description of every page. Titles are up to 60 characters and carry the company name only on the home page; descriptions are 110 to 160 characters and unique. The build prints a warning when a rule is broken. It also writes the structured data, image sizes, `sitemap.xml` with the date of each page's last change, and `404.html`.

## Texts in Sanity

Case studies and recommendations are edited in Sanity Studio (project `2or1gk71`, dataset `production`, public). Everything else stays in `src/content.py`.

- `studio/` is the editor. `.github/workflows/deploy-studio.yml` publishes it to harashyn.sanity.studio; it needs the repository secret `SANITY_AUTH_TOKEN`.
- `.github/workflows/update-texts.yml` runs every 15 minutes, on a `repository_dispatch` event of type `sanity`, or by hand. It writes the published texts to `src/cms.json`, rebuilds and commits. No secret is needed for that.
- `src/cms.py` puts `src/cms.json` over `src/content.py`. A text that is empty in Sanity keeps the value from `content.py`. `python3 src/cms.py seed` writes the first set of texts for the editor.
