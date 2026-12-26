#!/usr/bin/env python3
"""Add product 23 (The Solo Creator Caption & Subtitle Kit) to the site and bump counts."""
import json
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-caption-kit", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "captionkit-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "captionkit-640.webp"), "WEBP", quality=80, method=6)
    print("wrote captionkit covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Twenty-three solo-creator toolkits: prompts, styles, LUTs, presets, captions, money, "
            "security, SVGs, notes, chords, paperwork, mockups, storyboards, link-in-bio.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions
    a = "a media kit &amp; rate card kit and a free link-in-bio starter. Twenty-two products, three stores, one place to start."
    b = "a media kit &amp; rate card kit, a caption &amp; subtitle kit and a free link-in-bio starter. Twenty-three products, three stores, one place to start."
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "a media kit & rate card kit and a free link-in-bio starter — twenty-two products"
    b = "a media kit & rate card kit, a caption & subtitle kit and a free link-in-bio starter — twenty-three products"
    assert h.count(a) == 1
    h = h.replace(a, b)
    assert h.count("<span><b>22</b> products</span>") == 1
    h = h.replace("<span><b>22</b> products</span>", "<span><b>23</b> products</span>")
    h = h.replace("Updated <b>25 Dec 2026</b>", "Updated <b>26 Dec 2026</b>")

    # 4) catalog heading + filter counts
    h = h.replace('<h2 id="catalog-title">Twenty-two tools, one stack.</h2>', '<h2 id="catalog-title">Twenty-three tools, one stack.</h2>')
    h = h.replace('All <span class="filter__count" aria-hidden="true">22</span>', 'All <span class="filter__count" aria-hidden="true">23</span>')
    h = h.replace('id="filter-status" aria-live="polite">Showing 22 of 22</span>', 'id="filter-status" aria-live="polite">Showing 23 of 23</span>')

    # 5) new filter button after Media Kits
    anchor = '''      <button class="filter" type="button" data-filter="mediakit" aria-pressed="false">
        Media Kits <span class="filter__count" aria-hidden="true">01</span>
      </button>
'''
    assert h.count(anchor) == 1
    newbtn = anchor + '''      <button class="filter" type="button" data-filter="captions" aria-pressed="false">
        Captions <span class="filter__count" aria-hidden="true">01</span>
      </button>
'''
    h = h.replace(anchor, newbtn)

    # 6) JSON-LD: numberOfItems and the 23rd item
    assert '"numberOfItems": 22,' in h
    h = h.replace('"numberOfItems": 22,', '"numberOfItems": 23,')
    tail = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/link-in-bio-starter" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item23 = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/link-in-bio-starter" }
          }
        },
        {
          "@type": "ListItem",
          "position": 23,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Caption & Subtitle Kit",
            "description": "12 caption styles (.ass) — Bold Pop to Ember Impact — plus an offline Caption Studio that splits a script into timed cards, previews 9:16 / 1:1 / 16:9 and exports SRT, VTT, ASS and TXT, a 45-second burned-in MP4 example and 7 guides.",
            "image": "https://qelform.github.io/assets/covers/captionkit-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/caption-subtitle-kit" }
          }
        }
      ]'''
    h = h.replace(tail, item23)

    # 7) card 23 before the closing </ul> of the catalog grid
    end = '''
    </ul>

    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="captions">
        <div class="card__media">
          <img src="assets/covers/captionkit-640.webp"
               srcset="assets/covers/captionkit-640.webp 640w, assets/covers/captionkit-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Caption &amp; Subtitle Kit: three vertical frames showing Bold Pop, White Block and Minimal Top captions over a dusk bokeh backdrop, beside the title 'Captions that look designed.'">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">23</span> Captions</span>
          <h3 class="card__title">The Solo Creator Caption &amp; Subtitle Kit</h3>
          <p class="card__desc">
            Twelve caption styles and an offline Caption Studio: paste a script or an SRT/VTT, get
            timed cards at your reading speed, preview 9:16, 1:1 or 16:9, and export SRT, VTT, ASS
            and TXT — with a 45-second burned-in example and 7 guides.
          </p>
          <ul class="card__specs">
            <li>12 .ass caption styles</li>
            <li>Offline Caption Studio</li>
            <li>45 s example · 7 guides</li>
            <li>45 files · 4.0 MB</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>$9</b><span>one-time · instant download</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/caption-subtitle-kit" target="_blank" rel="noopener">Buy <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/7L2pD" target="_blank" rel="noopener">Payhip</a>
              <a href="https://whop.com/qelform/solo-creator-caption-subtitle-kit/" target="_blank" rel="noopener">Whop</a>
            </div>
          </div>
        </div>
      </li>
'''
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 8) sitemap lastmod
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read().replace("<lastmod>2026-12-25</lastmod>", "<lastmod>2026-12-26</lastmod>")
    open(sm, "w", encoding="utf-8").write(s)

    # 9) README count
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read().replace("twenty-two qelform products", "twenty-three qelform products")
    open(rd, "w", encoding="utf-8").write(r)

    # 10) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 22, f'JSON-LD lists 22 products (found {len(items)})')",
                  "check(len(items) == 23, f'JSON-LD lists 23 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 22, f'22 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 23, f'23 cards in the grid (found {len(cards)})')")
    v = v.replace("('brandguide', 1), ('mediakit', 1)]", "('brandguide', 1), ('mediakit', 1), ('captions', 1)]")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">22</span>' in html, 'filter count for All is 22')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">23</span>' in html, 'filter count for All is 23')")
    v = v.replace("('Brand Guides', '01'), ('Media Kits', '01')]", "('Brand Guides', '01'), ('Media Kits', '01'), ('Captions', '01')]")
    v = v.replace("check('Showing 22 of 22' in html, 'filter status starts at Showing 22 of 22')",
                  "check('Showing 23 of 23' in html, 'filter status starts at Showing 23 of 23')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
