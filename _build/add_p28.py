#!/usr/bin/env python3
"""Add product 28 (The Solo Creator Carousel & Slide Deck Starter, free $0+) to the site and bump counts."""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-carousel-starter", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "carouselstarter-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "carouselstarter-640.webp"), "WEBP", quality=80, method=6)
    print("wrote carouselstarter covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Twenty-eight solo-creator toolkits: prompts, styles, LUTs, presets, captions, carousels, "
            "money, security, SVGs, notes, chords, invoices, storyboards, email.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc, 1)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions
    a = "a carousel &amp; slide deck kit. Twenty-seven products, three stores, one place to start."
    b = ("a carousel &amp; slide deck kit, a free carousel &amp; slide deck starter. "
         "Twenty-eight products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "an email newsletter kit, a free email newsletter starter and a carousel & slide deck kit — twenty-seven products"
    b = ("an email newsletter kit, a free email newsletter starter, a carousel & slide deck kit "
         "and a free carousel & slide deck starter — twenty-eight products")
    assert h.count(a) == 1, h.count(a)
    h = h.replace(a, b)
    assert h.count("<span><b>27</b> products</span>") == 1
    h = h.replace("<span><b>27</b> products</span>", "<span><b>28</b> products</span>")
    assert h.count("Updated <b>28 Dec 2026</b>") == 1

    # 4) catalog heading + filter counts
    h = h.replace('<h2 id="catalog-title">Twenty-seven tools, one stack.</h2>', '<h2 id="catalog-title">Twenty-eight tools, one stack.</h2>')
    h = h.replace('All <span class="filter__count" aria-hidden="true">27</span>', 'All <span class="filter__count" aria-hidden="true">28</span>')
    h = h.replace('id="filter-status" aria-live="polite">Showing 27 of 27</span>', 'id="filter-status" aria-live="polite">Showing 28 of 28</span>')
    old_car = '''      <button class="filter" type="button" data-filter="carousels" aria-pressed="false">
        Carousels <span class="filter__count" aria-hidden="true">01</span>
      </button>
'''
    new_car = '''      <button class="filter" type="button" data-filter="carousels" aria-pressed="false">
        Carousels <span class="filter__count" aria-hidden="true">02</span>
      </button>
'''
    assert h.count(old_car) == 1
    h = h.replace(old_car, new_car)

    # 5) JSON-LD: numberOfItems and the 28th item
    assert '\"numberOfItems\": 27,' in h
    h = h.replace('\"numberOfItems\": 27,', '\"numberOfItems\": 28,')
    tail = '''            \"offers\": { \"@type\": \"Offer\", \"price\": \"9\", \"priceCurrency\": \"USD\", \"availability\": \"https://schema.org/InStock\", \"url\": \"https://qelform.gumroad.com/l/carousel-slide-deck-kit\" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item28 = '''            \"offers\": { \"@type\": \"Offer\", \"price\": \"9\", \"priceCurrency\": \"USD\", \"availability\": \"https://schema.org/InStock\", \"url\": \"https://qelform.gumroad.com/l/carousel-slide-deck-kit\" }
          }
        },
        {
          \"@type\": \"ListItem\",
          \"position\": 28,
          \"item\": {
            \"@type\": \"Product\",
            \"name\": \"The Solo Creator Carousel & Slide Deck Starter\",
            \"description\": \"Four canvas slide layouts and an offline Carousel Starter Studio — 4:5 and 1:1 sizes, three themes, four accents, export every slide as a 1080×1350 PNG — plus one finished deck, twelve cover lines, eight closing asks and six guides.\",
            \"image\": \"https://qelform.github.io/assets/covers/carouselstarter-1280.webp\",
            \"brand\": { \"@type\": \"Brand\", \"name\": \"qelform\" },
            \"offers\": { \"@type\": \"Offer\", \"price\": \"0\", \"priceCurrency\": \"USD\", \"availability\": \"https://schema.org/InStock\", \"url\": \"https://qelform.gumroad.com/l/carousel-slide-deck-starter\" }
          }
        }
      ]'''
    h = h.replace(tail, item28)

    # 6) card 28 before the closing </ul> of the catalog grid
    end = '''\n    </ul>\n\n    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="carousels">
        <div class="card__media">
          <img src="assets/covers/carouselstarter-640.webp"
               srcset="assets/covers/carouselstarter-640.webp 640w, assets/covers/carouselstarter-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Carousel &amp; Slide Deck Starter: three 1080×1350 slides — 'How I plan a carousel in 20 minutes', 'Four slides, four jobs' and 'Save this for your next post' — beside the title 'Carousel Slide Deck Starter'.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">28</span> Carousels</span>
          <h3 class="card__title">The Solo Creator Carousel &amp; Slide Deck Starter</h3>
          <p class="card__desc">
            Four canvas slide layouts — cover title, numbered list, quote and closing CTA — and an
            offline Carousel Starter Studio that exports every slide as a 1080×1350 PNG. One
            finished deck, 12 cover lines, 8 closing asks and six guides.
          </p>
          <ul class="card__specs">
            <li>4 slide layouts</li>
            <li>Offline Carousel Studio</li>
            <li>1 deck · 4 example slides</li>
            <li>Free download</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>Free</b><span>$0+ · pay what you want</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/carousel-slide-deck-starter" target="_blank" rel="noopener">Download <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/c0pRD" target="_blank" rel="noopener">Payhip</a>
              <a href="https://whop.com/qelform/solo-creator-carousel-slide-deck-starter/" target="_blank" rel="noopener">Whop</a>
            </div>
          </div>
        </div>
      </li>
'''
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 7) README count (sitemap lastmod already 2026-12-28)
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read().replace("twenty-seven qelform products", "twenty-eight qelform products")
    open(rd, "w", encoding="utf-8").write(r)

    # 8) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 27, f'JSON-LD lists 27 products (found {len(items)})')",
                  "check(len(items) == 28, f'JSON-LD lists 28 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 27, f'27 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 28, f'28 cards in the grid (found {len(cards)})')")
    v = v.replace("('captions', 1), ('newsletters', 2), ('carousels', 1)]:", "('captions', 1), ('newsletters', 2), ('carousels', 2)]:")
    v = v.replace("('Captions', '01'), ('Newsletters', '02'), ('Carousels', '01')]:", "('Captions', '01'), ('Newsletters', '02'), ('Carousels', '02')]:")
    v = v.replace("check('All <span class=\\\"filter__count\\\" aria-hidden=\\\"true\\\">27</span>' in html, 'filter count for All is 27')",
                  "check('All <span class=\\\"filter__count\\\" aria-hidden=\\\"true\\\">28</span>' in html, 'filter count for All is 28')")
    v = v.replace("check('Showing 27 of 27' in html, 'filter status starts at Showing 27 of 27')",
                  "check('Showing 28 of 28' in html, 'filter status starts at Showing 28 of 28')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
