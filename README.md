# Cryotap's Apps

The website for Cryotap's apps, served by GitHub Pages from the root of this repository
(`cryotap.github.io`). It is plain static HTML, so there is nothing to build on GitHub.

| Page | URL |
|---|---|
| App list | `/` (`index.html`) |
| Rusty | `/Rusty.html`, legal and support pages in `/rusty/` |
| FerroFiles | `/FerroFiles.html`, legal and support pages in `/ferrofiles/` |
| Rusting | `/Rusting.html`, legal and support pages in `/rusting/` |

`/privacy.html`, `/terms.html`, `/data-safety.html` and `/support.html` redirect to Rusty's pages so
older store links keep working. `app-ads.txt` and the Google verification file stay at the root.

## Changing the site

Pages are generated. Edit `tools/apps.py` (the app list) or the page text in `tools/content/<app>/`,
then run `python3 tools/build.py` and commit the result. Page names are case-sensitive on GitHub Pages.
