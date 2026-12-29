#!/usr/bin/env python3
"""Add product 29 (The Solo Creator Content Calendar & Launch Timeline Kit, $9) to the site and bump counts.

Usage: python3 _build/add_p29.py <payhip_id>
"""
import os
import re
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-content-calendar-kit", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")

GUMROAD_URL = "https://qelform.gumroad.com/l/content-calendar-launch-timeline-kit"
WHOP_URL = "https://whop.com/qelform/solo-creator-content-calendar-launch-timeline-kit/"


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "contentcal-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "contentcal-640.webp"), "WEBP", quality=80, method=6)
    print("wrote contentcal covers")


def main():
    assert len(sys.argv) == 2, "usage: add_p29.py <payhip_id>"
    payhip_id = sys.argv[1].strip()
    assert payhip_id, "payhip id required"
    payhip_url = "https://payhip.com/b/%s" % payhip_id

    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Twenty-nine solo-creator toolkits: prompts, styles, LUTs, presets, captions, carousels, calendars, "
            "money, security, SVGs, notes, chords, invoices, email.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc, 1)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions (both appear twice)
    a = "a carousel &amp; slide deck kit, a free carousel &amp; slide deck starter. Twenty-eight products, three stores, one place to start."
    b = ("a carousel &amp; slide deck kit, a free carousel &amp; slide deck starter and a content calendar &amp; launch timeline kit. "
         "Twenty-nine products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "a carousel & slide deck kit and a free carousel & slide deck starter — twenty-eight products"
    b = ("a carousel & slide deck kit, a free carousel & slide deck starter and a content calendar & launch timeline kit "
         "— twenty-nine products")
    assert h.count(a) == 1, h.count(a)
    h = h.replace(a, b)
    assert h.count("<span><b>28</b> products</span>") == 1
    h = h.replace("<span><b>28</b> products</span>", "<span><b>29</b> products</span>")
    assert h.count("Updated <b>28 Dec 2026</b>") == 1
    h = h.replace("Updated <b>28 Dec 2026</b>", "Updated <b>29 Dec 2026</b>")

    # 4) catalog heading + filter counts
    assert h.count('<h2 id="catalog-title">Twenty-eight tools, one stack.</h2>') == 1
    h = h.replace('<h2 id="catalog-title">Twenty-eight tools, one stack.</h2>', '<h2 id="catalog-title">Twenty-nine tools, one stack.</h2>')
    assert h.count('All <span class="filter__count" aria-hidden="true">28</span>') == 1
    h = h.replace('All <span class="filter__count" aria-hidden="true">28</span>', 'All <span class="filter__count" aria-hidden="true">29</span>')
    assert h.count('id="filter-status" aria-live="polite">Showing 28 of 28</span>') == 1
    h = h.replace('id="filter-status" aria-live="polite">Showing 28 of 28</span>', 'id="filter-status" aria-live="polite">Showing 29 of 29</span>')

    # 5) new Calendars filter after Carousels
    car = '''      <button class="filter" type="button" data-filter="carousels" aria-pressed="false">
        Carousels <span class="filter__count" aria-hidden="true">02</span>
      </button>
'''
    assert h.count(car) == 1
    cal_filter = car + '''      <button class="filter" type="button" data-filter="calendars" aria-pressed="false">
        Calendars <span class="filter__count" aria-hidden="true">01</span>
      </button>
'''
    h = h.replace(car, cal_filter)

    # 6) JSON-LD: numberOfItems and the 29th item
    assert '"numberOfItems": 28,' in h
    h = h.replace('"numberOfItems": 28,', '"numberOfItems": 29,')
    tail = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/carousel-slide-deck-starter" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item29 = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/carousel-slide-deck-starter" }
          }
        },
        {
          "@type": "ListItem",
          "position": 29,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Content Calendar & Launch Timeline Kit",
            "description": "An offline Content Calendar Studio — a month grid with post editor and a launch timeline dated from T-60 to T+30 — with five month recipes, three launch recipes, six content pillars, three finished example months, six copy libraries and seven guides; exports 1080×1350 month and timeline PNGs plus CSV and JSON.",
            "image": "https://qelform.github.io/assets/covers/contentcal-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/content-calendar-launch-timeline-kit" }
          }
        }
      ]'''
    h = h.replace(tail, item29)

    # 7) card 29 before the closing </ul> of the catalog grid
    end = '''\n    </ul>\n\n    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="calendars">
        <div class="card__media">
          <img src="assets/covers/contentcal-640.webp"
               srcset="assets/covers/contentcal-640.webp 640w, assets/covers/contentcal-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Content Calendar &amp; Launch Timeline Kit: a March 2027 month grid with colour-coded post chips, an April paper-theme month and a launch timeline from T-21 to T+3.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">29</span> Calendars</span>
          <h3 class="card__title">The Solo Creator Content Calendar &amp; Launch Timeline Kit</h3>
          <p class="card__desc">
            A Monday–Sunday month grid and a T-minus launch timeline in one offline studio: 5 month recipes,
            3 launch recipes, six content pillars and tasks dated from T-60 to T+30. Export a 1080×1350 month
            PNG, a timeline PNG and clean CSV — plus three finished example months, six copy libraries and seven guides.
          </p>
          <ul class="card__specs">
            <li>Month grid + launch timeline</li>
            <li>Offline Calendar Studio</li>
            <li>5 month · 3 launch recipes</li>
            <li>39 files · 1.3 MB</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>$9</b><span>one-time · 1080×1350 PNG + CSV</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/content-calendar-launch-timeline-kit" target="_blank" rel="noopener">Get <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="PAYHIP_URL" target="_blank" rel="noopener">Payhip</a>
              <a href="WHOP_URL" target="_blank" rel="noopener">Whop</a>
            </div>
          </div>
        </div>
      </li>
'''.replace("PAYHIP_URL", payhip_url).replace("WHOP_URL", WHOP_URL)
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 8) README count + sitemap lastmod
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read().replace("twenty-eight qelform products", "twenty-nine qelform products")
    open(rd, "w", encoding="utf-8").write(r)
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read().replace("<lastmod>2026-12-28</lastmod>", "<lastmod>2026-12-29</lastmod>")
    open(sm, "w", encoding="utf-8").write(s)

    # 9) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 28, f'JSON-LD lists 28 products (found {len(items)})')",
                  "check(len(items) == 29, f'JSON-LD lists 29 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 28, f'28 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 29, f'29 cards in the grid (found {len(cards)})')")
    v = v.replace("('captions', 1), ('newsletters', 2), ('carousels', 2)]:",
                  "('captions', 1), ('newsletters', 2), ('carousels', 2), ('calendars', 1)]:")
    v = v.replace("('Captions', '01'), ('Newsletters', '02'), ('Carousels', '02')]:",
                  "('Captions', '01'), ('Newsletters', '02'), ('Carousels', '02'), ('Calendars', '01')]:")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">28</span>' in html, 'filter count for All is 28')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">29</span>' in html, 'filter count for All is 29')")
    v = v.replace("check('Showing 28 of 28' in html, 'filter status starts at Showing 28 of 28')",
                  "check('Showing 29 of 29' in html, 'filter status starts at Showing 29 of 29')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
