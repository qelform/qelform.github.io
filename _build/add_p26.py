#!/usr/bin/env python3
"""Add product 26 (The Solo Creator Email Newsletter Starter, free) to the site and bump counts."""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-email-starter", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "emailstarter-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "emailstarter-640.webp"), "WEBP", quality=80, method=6)
    print("wrote emailstarter covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Twenty-six solo-creator toolkits: prompts, styles, LUTs, presets, captions, money, security, "
            "SVGs, notes, chords, invoices, storyboards, link-in-bio, email.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc, 1)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions
    a = "a free link-in-bio starter and an email newsletter kit. Twenty-five products, three stores, one place to start."
    b = ("a free link-in-bio starter, an email newsletter kit and a free email newsletter starter. "
         "Twenty-six products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "a free link-in-bio starter and an email newsletter kit — twenty-five products"
    b = "a free link-in-bio starter, an email newsletter kit and a free email newsletter starter — twenty-six products"
    assert h.count(a) == 1
    h = h.replace(a, b)
    assert h.count("<span><b>25</b> products</span>") == 1
    h = h.replace("<span><b>25</b> products</span>", "<span><b>26</b> products</span>")
    assert "Updated <b>27 Dec 2026</b>" in h

    # 4) catalog heading + filter counts
    h = h.replace('<h2 id="catalog-title">Twenty-five tools, one stack.</h2>', '<h2 id="catalog-title">Twenty-six tools, one stack.</h2>')
    h = h.replace('All <span class="filter__count" aria-hidden="true">25</span>', 'All <span class="filter__count" aria-hidden="true">26</span>')
    h = h.replace('id="filter-status" aria-live="polite">Showing 25 of 25</span>', 'id="filter-status" aria-live="polite">Showing 26 of 26</span>')

    # 5) Newsletters filter 01 -> 02
    old_news = 'Newsletters <span class="filter__count" aria-hidden="true">01</span>'
    assert h.count(old_news) == 1
    h = h.replace(old_news, 'Newsletters <span class="filter__count" aria-hidden="true">02</span>')

    # 6) JSON-LD: numberOfItems and the 26th item
    assert '"numberOfItems": 25,' in h
    h = h.replace('"numberOfItems": 25,', '"numberOfItems": 26,')
    tail = '''            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/email-newsletter-kit" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item26 = '''            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/email-newsletter-kit" }
          }
        },
        {
          "@type": "ListItem",
          "position": 26,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Email Newsletter Starter",
            "description": "3 responsive HTML email templates — Hello Letter, Weekly Three and Offer Note — plus an offline Newsletter Studio with subject and preview-text meters, accent colour with auto contrast, desktop / mobile preview, and HTML + plain-text export; 2 example files, 6 guides, zero network requests.",
            "image": "https://qelform.github.io/assets/covers/emailstarter-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/email-newsletter-starter" }
          }
        }
      ]'''
    h = h.replace(tail, item26)

    # 7) card 26 before the closing </ul> of the catalog grid
    end = '''\n    </ul>\n\n    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="newsletters">
        <div class="card__media">
          <img src="assets/covers/emailstarter-640.webp"
               srcset="assets/covers/emailstarter-640.webp 640w, assets/covers/emailstarter-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Email Newsletter Starter: two rendered emails — a Hello Letter on cream paper and an Offer Note with a receipt card — beside the title 'Email Newsletter Starter'.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">26</span> Newsletters</span>
          <h3 class="card__title">The Solo Creator Email Newsletter Starter</h3>
          <p class="card__desc">
            A free starter for the Email Newsletter Kit: three responsive HTML emails — a Hello Letter,
            a Weekly Three roundup and an Offer Note — plus an offline Newsletter Studio that previews
            desktop and mobile and exports clean HTML and plain text.
          </p>
          <ul class="card__specs">
            <li>3 HTML email templates</li>
            <li>Offline Newsletter Studio</li>
            <li>2 examples · 6 guides</li>
            <li>27 files · 0.8 MB</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>Free</b><span>$0+ · pay what you want</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/email-newsletter-starter" target="_blank" rel="noopener">Get <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/BSOuK" target="_blank" rel="noopener">Payhip</a>
              <a href="https://whop.com/qelform/solo-creator-email-newsletter-starter/" target="_blank" rel="noopener">Whop</a>
            </div>
          </div>
        </div>
      </li>
'''
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 8) README count
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read().replace("twenty-five qelform products", "twenty-six qelform products")
    open(rd, "w", encoding="utf-8").write(r)

    # 9) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 25, f'JSON-LD lists 25 products (found {len(items)})')",
                  "check(len(items) == 26, f'JSON-LD lists 26 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 25, f'25 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 26, f'26 cards in the grid (found {len(cards)})')")
    v = v.replace("('captions', 1), ('newsletters', 1)]:", "('captions', 1), ('newsletters', 2)]:")
    v = v.replace("('Captions', '01'), ('Newsletters', '01')]:", "('Captions', '01'), ('Newsletters', '02')]:")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">25</span>' in html, 'filter count for All is 25')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">26</span>' in html, 'filter count for All is 26')")
    v = v.replace("check('Showing 25 of 25' in html, 'filter status starts at Showing 25 of 25')",
                  "check('Showing 26 of 26' in html, 'filter status starts at Showing 26 of 26')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
