#!/usr/bin/env python3
"""Add product 24 (The Solo Creator Invoice & Quote Starter, $0 free starter) to the site and bump counts."""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-invoice-starter", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "invoicestarter-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "invoicestarter-640.webp"), "WEBP", quality=80, method=6)
    print("wrote invoicestarter covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Twenty-four solo-creator toolkits: prompts, styles, LUTs, presets, captions, money, "
            "security, SVGs, notes, chords, invoices, mockups, storyboards, link-in-bio.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions
    a = "a caption &amp; subtitle kit and a free link-in-bio starter. Twenty-three products, three stores, one place to start."
    b = ("a caption &amp; subtitle kit, a free invoice &amp; quote starter and a free link-in-bio starter. "
         "Twenty-four products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "a caption & subtitle kit and a free link-in-bio starter — twenty-three products"
    b = "a caption & subtitle kit, a free invoice & quote starter and a free link-in-bio starter — twenty-four products"
    assert h.count(a) == 1
    h = h.replace(a, b)
    assert h.count("<span><b>23</b> products</span>") == 1
    h = h.replace("<span><b>23</b> products</span>", "<span><b>24</b> products</span>")
    assert "Updated <b>26 Dec 2026</b>" in h

    # 4) catalog heading + filter counts
    h = h.replace('<h2 id="catalog-title">Twenty-three tools, one stack.</h2>', '<h2 id="catalog-title">Twenty-four tools, one stack.</h2>')
    h = h.replace('All <span class="filter__count" aria-hidden="true">23</span>', 'All <span class="filter__count" aria-hidden="true">24</span>')
    h = h.replace('id="filter-status" aria-live="polite">Showing 23 of 23</span>', 'id="filter-status" aria-live="polite">Showing 24 of 24</span>')

    # 5) Client Paperwork filter count 01 -> 02 (existing filter, reused)
    a = '''      <button class="filter" type="button" data-filter="paperwork" aria-pressed="false">
        Client Paperwork <span class="filter__count" aria-hidden="true">01</span>
      </button>'''
    b = '''      <button class="filter" type="button" data-filter="paperwork" aria-pressed="false">
        Client Paperwork <span class="filter__count" aria-hidden="true">02</span>
      </button>'''
    assert h.count(a) == 1
    h = h.replace(a, b)

    # 6) JSON-LD: numberOfItems and the 24th item
    assert '"numberOfItems": 23,' in h
    h = h.replace('"numberOfItems": 23,', '"numberOfItems": 24,')
    tail = '''            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/caption-subtitle-kit" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item24 = '''            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/caption-subtitle-kit" }
          }
        },
        {
          "@type": "ListItem",
          "position": 24,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Invoice & Quote Starter",
            "description": "3 print-ready A4 documents — invoice, quote and one-page proposal — plus an offline Invoice Studio with a live A4 preview, 5 currencies, 4 accents, logo upload, discount, tax, deposit and balance due; 3 worked example PDFs, 7 guides, fonts embedded, zero network requests.",
            "image": "https://qelform.github.io/assets/covers/invoicestarter-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/invoice-quote-starter" }
          }
        }
      ]'''
    h = h.replace(tail, item24)

    # 7) card 24 before the closing </ul> of the catalog grid
    end = '''
    </ul>

    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="paperwork">
        <div class="card__media">
          <img src="assets/covers/invoicestarter-640.webp"
               srcset="assets/covers/invoicestarter-640.webp 640w, assets/covers/invoicestarter-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Invoice &amp; Quote Starter: three white A4 pages — a quote, a one-page proposal and an invoice — beside the title 'Invoice &amp; Quote Starter'.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">24</span> Client Paperwork</span>
          <h3 class="card__title">The Solo Creator Invoice &amp; Quote Starter</h3>
          <p class="card__desc">
            Three print-ready A4 documents — Invoice (Ledger Line), Quote (Fixed Price) and a
            one-page Proposal — plus an offline Invoice Studio that works out qty × rate, discount,
            tax, deposit and the balance due, then prints or exports a self-contained HTML file.
          </p>
          <ul class="card__specs">
            <li>3 A4 HTML templates</li>
            <li>Offline Invoice Studio</li>
            <li>3 example PDFs · 7 guides</li>
            <li>30 files · 1.6 MB</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>Free</b><span>$0+ · pay what you want</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/invoice-quote-starter" target="_blank" rel="noopener">Get <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/dLUio" target="_blank" rel="noopener">Payhip</a>
              <a href="https://whop.com/qelform/solo-creator-invoice-quote-starter/" target="_blank" rel="noopener">Whop</a>
            </div>
          </div>
        </div>
      </li>
'''
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 8) README count
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read().replace("twenty-three qelform products", "twenty-four qelform products")
    open(rd, "w", encoding="utf-8").write(r)

    # 9) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 23, f'JSON-LD lists 23 products (found {len(items)})')",
                  "check(len(items) == 24, f'JSON-LD lists 24 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 23, f'23 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 24, f'24 cards in the grid (found {len(cards)})')")
    v = v.replace("('paperwork', 1)", "('paperwork', 2)")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">23</span>' in html, 'filter count for All is 23')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">24</span>' in html, 'filter count for All is 24')")
    v = v.replace("('Client Paperwork', '01')", "('Client Paperwork', '02')")
    v = v.replace("check('Showing 23 of 23' in html, 'filter status starts at Showing 23 of 23')",
                  "check('Showing 24 of 24' in html, 'filter status starts at Showing 24 of 24')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
