# Nerqeth × qelform — official site

Static site for `https://qelform.github.io` — the hub for the twenty-three qelform products,
the YouTube Shorts, every channel, and the license/terms text.

No build step, no framework, no external requests. Drop the folder on any static host
and it runs.

## Files

```
index.html            the whole page (hero, catalog, bundles, shorts, channels, terms)
404.html              not-found page
styles.css            all styles (dark editorial theme, responsive)
app.js               catalog filter + scroll reveals, ~2 KB, no dependencies
assets/
  covers/             product covers, WebP at 1280 and 640 wide (18–60 KB each)
  shorts/             YouTube thumbnails, WebP at 800 and 400 wide
  fonts/              self-hosted Inter, Space Grotesk, JetBrains Mono (latin subsets) + OFL.txt
  favicon.svg         32 px-safe brand mark
  favicon-32.png  apple-touch-icon.png  icon-512.png
  og-cover.jpg        1200 × 630 social card (source: _build/make_og.py)
site.webmanifest  robots.txt  sitemap.xml  .nojekyll
_build/               generators (not needed to serve the site)
  make_og.py          rebuilds og-cover.jpg and the PNG icons
  SpaceGrotesk.ttf  JetBrainsMono.ttf  Inter.ttf   (source fonts for PIL)
```

## Deploying to GitHub Pages

Target: `https://qelform.github.io` — the repo **must** be named exactly
`qelform/qelform.github.io` for the root domain to work.

The folder is already a git repository with one commit on `main`. Deploy with:

```bash
bash products/nerqeth-site/_build/deploy.sh
```

or step by step:

```bash
cd products/nerqeth-site
gh repo create qelform/qelform.github.io --public \
  --description "Nerqeth × qelform — digital toolkits for solo creators" \
  --homepage "https://litt.ly/nerqeth"
git remote add origin https://github.com/qelform/qelform.github.io.git
git push -u origin main
gh api -X POST repos/qelform/qelform.github.io/pages \
  -f 'source[branch]=main' -f 'source[path]=/'
```

The site is plain HTML, so GitHub Pages needs no build action; `.nojekyll` stops
Jekyll from touching the files.

**Status 2026-12-18 (live):** the repository `qelform/qelform.github.io` was
created (public, empty) and the Pickle GitHub App was granted access to it, so
`main` pushes work. Pages is enabled on branch `main`, `/` (root) and the site
is live at <https://qelform.github.io/> (HTTP 200 verified 2026-12-18).
Note: the App token cannot call the Pages API (`403 Resource not accessible by
integration`), so enabling Pages for a brand-new repo is a one-time GitHub web
step (Settings → Pages → Deploy from a branch → `main` / `/`).

## Updating

- **New product** → copy a `<li class="card">` block in `index.html`, set `data-cat`
  to `workflows`, `video` or `visual`, update the filter counts, then add the product
  to the JSON-LD `ItemList` at the top of the file.
- **Covers** → resize to 1280 × 720, export WebP (quality ~78) into `assets/covers/`
  as `<slug>-1280.webp` and `<slug>-640.webp`.
- **Shorts** → thumbnails live in `assets/shorts/`; the two cards link to
  `youtube.com/shorts/<id>`.
- **Price or store link change** → update the card and the matching `Offer` in JSON-LD.
- **Bundles** → the `#bundles` section after the catalog holds four `<li class="card bundle-card">`
  cards (no `data-cat`, so the catalog filter and its counts ignore them). Gumroad is the
  main link and Payhip sits in `store-links`. Covers are `assets/covers/bundle-<name>-640/1280.webp`.
  Change one price → update the card price line, the `$X separately · save $Y (Z%)` line, and
  the matching Payhip price.

## Notes

- Brand rule: `Nerqeth` / `qelform` only — no personal names, no personal email
  addresses anywhere on the page.
- Product names include “AI” because the products are about working with AI models;
  the page never claims how anything was made.
- Every buy link points at a live store listing verified on 2026-12-18
  (Gumroad, Payhip, Whop).
- Fonts are self-hosted to keep the page free of third-party requests; the OFL
  license text ships beside them in `assets/fonts/OFL.txt`.
- The `.ttf` sources under `_build/` are git-ignored (1.2 MB, only needed to
  regenerate images). Fetch them again if needed:

```bash
cd _build
for f in "ofl/spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf" \
         "ofl/inter/Inter%5Bopsz,wght%5D.ttf" \
         "ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf"; do
  curl -sSLO "https://raw.githubusercontent.com/google/fonts/main/$f"
done
```
