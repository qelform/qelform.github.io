#!/usr/bin/env python3
"""Add product 25 (The Solo Creator Email Newsletter Kit, $9) to the site and bump counts."""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-email-kit", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "emailkit-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "emailkit-640.webp"), "WEBP", quality=80, method=6)
    print("wrote emailkit covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Twenty-five solo-creator toolkits: prompts, styles, LUTs, presets, captions, money, security, "
            "SVGs, notes, chords, invoices, storyboards, link-in-bio, email.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc, 1)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions
    a = "a caption &amp; subtitle kit, a free invoice &amp; quote starter and a free link-in-bio starter. Twenty-four products, three stores, one place to start."
    b = ("a caption &amp; subtitle kit, a free invoice &amp; quote starter, a free link-in-bio starter and an "
         "email newsletter kit. Twenty-five products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "a free invoice & quote starter and a free link-in-bio starter — twenty-four products"
    b = "a free invoice & quote starter, a free link-in-bio starter and an email newsletter kit — twenty-five products"
    assert h.count(a) == 1
    h = h.replace(a, b)
    assert h.count("<span><b>24</b> products</span>") == 1
    h = h.replace("<span><b>24</b> products</span>", "<span><b>25</b> products</span>")
    assert "Updated <b>26 Dec 2026</b>" in h
    h = h.replace("Updated <b>26 Dec 2026</b>", "Updated <b>27 Dec 2026</b>")

    # 4) catalog heading + filter counts
    h = h.replace('<h2 id="catalog-title">Twenty-four tools, one stack.</h2>', '<h2 id="catalog-title">Twenty-five tools, one stack.</h2>')
    h = h.replace('All <span class="filter__count" aria-hidden="true">24</span>', 'All <span class="filter__count" aria-hidden="true">25</span>')
    h = h.replace('id="filter-status" aria-live="polite">Showing 24 of 24</span>', 'id="filter-status" aria-live="polite">Showing 25 of 25</span>')

    # 5) new Newsletters filter after Captions
    cap = '''      <button class="filter" type="button" data-filter="captions" aria-pressed="false">
        Captions <span class="filter__count" aria-hidden="true">01</span>
      </button>'''
    assert h.count(cap) == 1
    h = h.replace(cap, cap + '''
      <button class="filter" type="button" data-filter="newsletters" aria-pressed="false">
        Newsletters <span class="filter__count" aria-hidden="true">01</span>
      </button>''')

    # 6) JSON-LD: numberOfItems and the 25th item
    assert '"numberOfItems": 24,' in h
    h = h.replace('"numberOfItems": 24,', '"numberOfItems": 25,')
    tail = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/invoice-quote-starter" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item25 = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/invoice-quote-starter" }
          }
        },
        {
          "@type": "ListItem",
          "position": 25,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Email Newsletter Kit",
            "description": "10 responsive HTML email templates (600 px, table-based, inline CSS, hidden preheader, mobile media query) — Welcome ×4, Weekly Issue, Launch ×3, Product Update, Winback — plus an offline Email Studio with subject and preview-text meters, accent colour, desktop / mobile preview, and HTML + plain-text export; 3 example files, 8 guides, zero network requests.",
            "image": "https://qelform.github.io/assets/covers/emailkit-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/email-newsletter-kit" }
          }
        }
      ]'''
    h = h.replace(tail, item25)

    # 7) card 25 before the closing </ul> of the catalog grid
    end = '''\n    </ul>\n\n    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="newsletters">
        <div class="card__media">
          <img src="assets/covers/emailkit-640.webp"
               srcset="assets/covers/emailkit-640.webp 640w, assets/covers/emailkit-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Email Newsletter Kit: two rendered emails — a welcome letter and a launch email with a blue hero — beside the title 'Email Newsletter Kit'.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">25</span> Newsletters</span>
          <h3 class="card__title">The Solo Creator Email Newsletter Kit</h3>
          <p class="card__desc">
            Ten responsive HTML emails for a four-email welcome sequence, a weekly issue, a three-email
            launch, a product update and a winback — plus an offline Email Studio that writes, previews
            desktop and mobile, and exports clean HTML and plain text.
          </p>
          <ul class="card__specs">
            <li>10 HTML email templates</li>
            <li>Offline Email Studio</li>
            <li>8 guides · 3 examples</li>
            <li>40 files · 1.0 MB</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>$9</b><span>one-time · instant download</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/email-newsletter-kit" target="_blank" rel="noopener">Buy <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/r5Iqx" target="_blank" rel="noopener">Payhip</a>
              <a href="https://whop.com/qelform/solo-creator-email-newsletter-kit/" target="_blank" rel="noopener">Whop</a>
            </div>
          </div>
        </div>
      </li>
'''
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 8) README count
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read().replace("twenty-four qelform products", "twenty-five qelform products")
    open(rd, "w", encoding="utf-8").write(r)

    # 9) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 24, f'JSON-LD lists 24 products (found {len(items)})')",
                  "check(len(items) == 25, f'JSON-LD lists 25 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 24, f'24 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 25, f'25 cards in the grid (found {len(cards)})')")
    v = v.replace("('captions', 1)]:", "('captions', 1), ('newsletters', 1)]:")
    v = v.replace("('Captions', '01')]:", "('Captions', '01'), ('Newsletters', '01')]:")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">24</span>' in html, 'filter count for All is 24')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">25</span>' in html, 'filter count for All is 25')")
    v = v.replace("check('Showing 24 of 24' in html, 'filter status starts at Showing 24 of 24')",
                  "check('Showing 25 of 25' in html, 'filter status starts at Showing 25 of 25')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
