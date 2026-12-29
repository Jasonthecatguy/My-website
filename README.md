# Jasonthecatguy

Website for Jasonthecatguy, Nigeria's No. 1 voice in the cat community.

A single-page static site (`index.html` + `img/`). No build step.

## Pages
- Home: `index.html`
- Buy a cat: `index.html#buy-a-cat`
- Book a consultation: `index.html#book`
- New to cat parenting: `index.html#new-to-cats`

## Hosting
Served with GitHub Pages from the `main` branch root.

## Individual cat pages
After adding or removing cats in `BREED_CATS` (index.html), run `python3 tools/build_cat_pages.py`. It creates a real page for each cat (e.g. /cats/british-shorthair/bsh-01/) and updates sitemap.xml, so Google never sees "Not found (404)".
