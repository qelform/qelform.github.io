#!/usr/bin/env python3
"""Add product 27 (The Solo Creator Carousel & Slide Deck Kit, $9) to the site and bump counts."""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-carousel-kit", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "carouselkit-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "carouselkit-640.webp"), "WEBP", quality=80, method=6)
    print("wrote carouselkit covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Twenty-seven solo-creator toolkits: prompts, styles, LUTs, presets, captions, carousels, "
            "money, security, SVGs, notes, chords, invoices, storyboards, email.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc, 1)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions
    a = ("an email newsletter kit and a free email newsletter starter. Twenty-six products, three stores, one place to start.")
    b = ("an email newsletter kit, a free email newsletter starter and a carousel &amp; slide deck kit. "
         "Twenty-seven products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "an email newsletter kit and a free email newsletter starter — twenty-six products"
    b = "an email newsletter kit, a free email newsletter starter and a carousel & slide deck kit — twenty-seven products"
    assert h.count(a) == 1, h.count(a)
    h = h.replace(a, b)
    assert h.count("<span><b>26</b> products</span>") == 1
    h = h.replace("<span><b>26</b> products</span>", "<span><b>27</b> products</span>")
    assert h.count("Updated <b>27 Dec 2026</b>") == 1
    h = h.replace("Updated <b>27 Dec 2026</b>", "Updated <b>28 Dec 2026</b>")

    # 4) catalog heading + filter counts
    h = h.replace('<h2 id="catalog-title">Twenty-six tools, one stack.</h2>', '<h2 id="catalog-title">Twenty-seven tools, one stack.</h2>')
    h = h.replace('All <span class="filter__count" aria-hidden="true">26</span>', 'All <span class="filter__count" aria-hidden="true">27</span>')
    h = h.replace('id="filter-status" aria-live="polite">Showing 26 of 26</span>', 'id="filter-status" aria-live="polite">Showing 27 of 27</span>')

    # 5) new Carousels filter after Newsletters
    news = '''      <button class="filter" type="button" data-filter="newsletters" aria-pressed="false">
        Newsletters <span class="filter__count" aria-hidden="true">02</span>
      </button>
'''
    assert h.count(news) == 1
    carousel_filter = news + '''      <button class="filter" type="button" data-filter="carousels" aria-pressed="false">
        Carousels <span class="filter__count" aria-hidden="true">01</span>
      </button>
'''
    h = h.replace(news, carousel_filter)

    # 6) JSON-LD: numberOfItems and the 27th item
    assert '"numberOfItems": 26,' in h
    h = h.replace('"numberOfItems": 26,', '"numberOfItems": 27,')
    tail = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/email-newsletter-starter" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item27 = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/email-newsletter-starter" }
          }
        },
        {
          "@type": "ListItem",
          "position": 27,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Carousel & Slide Deck Kit",
            "description": "Ten canvas slide layouts and an offline Carousel Studio — 4:5, 1:1 and 9:16 sizes, four themes, six accents, photo upload, export every slide as a 1080×1350 PNG — plus three finished decks, twelve carousel structures, forty cover lines and seven guides.",
            "image": "https://qelform.github.io/assets/covers/carouselkit-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/carousel-slide-deck-kit" }
          }
        }
      ]'''
    h = h.replace(tail, item27)

    # 7) card 27 before the closing </ul> of the catalog grid
    end = '''\n    </ul>\n\n    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="carousels">
        <div class="card__media">
          <img src="assets/covers/carouselkit-640.webp"
               srcset="assets/covers/carouselkit-640.webp 640w, assets/covers/carouselkit-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Carousel &amp; Slide Deck Kit: three finished 1080×1350 carousel slides — a dark list slide, a paper photo slide and a forest checklist — beside the title 'Carousel Slide Deck Kit'.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">27</span> Carousels</span>
          <h3 class="card__title">The Solo Creator Carousel &amp; Slide Deck Kit</h3>
          <p class="card__desc">
            Ten canvas slide layouts and an offline Carousel Studio: type the copy, pick a theme and
            accent, then export every slide as a 1080×1350 PNG — plus three finished decks, 12
            structures, 40 cover lines and seven guides.
          </p>
          <ul class="card__specs">
            <li>10 slide layouts</li>
            <li>Offline Carousel Studio</li>
            <li>3 decks · 18 example slides</li>
            <li>54 files · 3.3 MB</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>$9</b><span>one-time · 4:5, 1:1, 9:16 PNG</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/carousel-slide-deck-kit" target="_blank" rel="noopener">Get <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/OhSby" target="_blank" rel="noopener">Payhip</a>
              <a href="https://whop.com/qelform/solo-creator-carousel-slide-deck-kit/" target="_blank" rel="noopener">Whop</a>
            </div>
          </div>
        </div>
      </li>
'''
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 8) README count + sitemap lastmod
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read().replace("twenty-six qelform products", "twenty-seven qelform products")
    open(rd, "w", encoding="utf-8").write(r)
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read().replace("<lastmod>2026-12-27</lastmod>", "<lastmod>2026-12-28</lastmod>")
    open(sm, "w", encoding="utf-8").write(s)

    # 9) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 26, f'JSON-LD lists 26 products (found {len(items)})')",
                  "check(len(items) == 27, f'JSON-LD lists 27 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 26, f'26 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 27, f'27 cards in the grid (found {len(cards)})')")
    v = v.replace("('captions', 1), ('newsletters', 2)]:", "('captions', 1), ('newsletters', 2), ('carousels', 1)]:")
    v = v.replace("('Captions', '01'), ('Newsletters', '02')]:", "('Captions', '01'), ('Newsletters', '02'), ('Carousels', '01')]:")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">26</span>' in html, 'filter count for All is 26')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">27</span>' in html, 'filter count for All is 27')")
    v = v.replace("check('Showing 26 of 26' in html, 'filter status starts at Showing 26 of 26')",
                  "check('Showing 27 of 27' in html, 'filter status starts at Showing 27 of 27')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
