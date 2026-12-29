#!/usr/bin/env python3
"""Add product 30 (The Solo Creator Caption & Subtitle Starter, free $0+) to the site and bump counts.

Usage: python3 _build/add_p30.py
"""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-caption-starter", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")

GUMROAD_URL = "https://qelform.gumroad.com/l/caption-subtitle-starter"
PAYHIP_URL = "https://payhip.com/b/RDKY2"


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "captionstarter-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "captionstarter-640.webp"), "WEBP", quality=80, method=6)
    print("wrote captionstarter covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Thirty solo-creator toolkits: prompts, styles, LUTs, presets, captions, carousels, calendars, "
            "money, security, SVGs, notes, chords, invoices, email.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc, 1)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions (both appear twice)
    a = " and a content calendar &amp; launch timeline kit. Twenty-nine products, three stores, one place to start."
    b = (" and a content calendar &amp; launch timeline kit and a free caption &amp; subtitle starter. "
         "Thirty products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "a content calendar & launch timeline kit — twenty-nine products"
    b = "a content calendar & launch timeline kit, a free caption & subtitle starter — thirty products"
    assert h.count(a) == 1, h.count(a)
    h = h.replace(a, b)
    assert h.count("<span><b>29</b> products</span>") == 1
    h = h.replace("<span><b>29</b> products</span>", "<span><b>30</b> products</span>")
    assert h.count("Updated <b>29 Dec 2026</b>") == 1

    # 4) catalog heading + filter counts
    assert h.count('<h2 id="catalog-title">Twenty-nine tools, one stack.</h2>') == 1
    h = h.replace('<h2 id="catalog-title">Twenty-nine tools, one stack.</h2>', '<h2 id="catalog-title">Thirty tools, one stack.</h2>')
    assert h.count('All <span class="filter__count" aria-hidden="true">29</span>') == 1
    h = h.replace('All <span class="filter__count" aria-hidden="true">29</span>', 'All <span class="filter__count" aria-hidden="true">30</span>')
    assert h.count('id="filter-status" aria-live="polite">Showing 29 of 29</span>') == 1
    h = h.replace('id="filter-status" aria-live="polite">Showing 29 of 29</span>', 'id="filter-status" aria-live="polite">Showing 30 of 30</span>')

    # 5) Captions filter count 01 -> 02
    cap_old = '''      <button class="filter" type="button" data-filter="captions" aria-pressed="false">
        Captions <span class="filter__count" aria-hidden="true">01</span>
      </button>'''
    cap_new = cap_old.replace('aria-hidden="true">01</span>', 'aria-hidden="true">02</span>')
    assert h.count(cap_old) == 1
    h = h.replace(cap_old, cap_new)

    # 6) JSON-LD: numberOfItems and the 30th item
    assert '"numberOfItems": 29,' in h
    h = h.replace('"numberOfItems": 29,', '"numberOfItems": 30,')
    tail = '''            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/content-calendar-launch-timeline-kit" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item30 = '''            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/content-calendar-launch-timeline-kit" }
          }
        },
        {
          "@type": "ListItem",
          "position": 30,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Caption & Subtitle Starter",
            "description": "4 caption styles (Night Card, Warm Highlight, Sky Chip, Crisp Caps) and an offline Caption Starter Studio — load or paste SRT, VTT and ASS, edit cue text and timing, preview the look, export .srt, .vtt, .ass and .txt — plus two finished caption sets, a copy library and six guides; 37 files.",
            "image": "https://qelform.github.io/assets/covers/captionstarter-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/caption-subtitle-starter" }
          }
        }
      ]'''
    h = h.replace(tail, item30)

    # 7) card 30 before the closing </ul> of the catalog grid
    end = '''\n    </ul>\n\n    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="captions">
        <div class="card__media">
          <img src="assets/covers/captionstarter-640.webp"
               srcset="assets/covers/captionstarter-640.webp 640w, assets/covers/captionstarter-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Caption &amp; Subtitle Starter: two 9:16 caption frames, Night Card and Warm Highlight, beside the title Caption &amp; Subtitle Starter.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">30</span> Captions</span>
          <h3 class="card__title">The Solo Creator Caption &amp; Subtitle Starter</h3>
          <p class="card__desc">
            Four caption styles — Night Card, Warm Highlight, Sky Chip and Crisp Caps — and an
            offline Caption Starter Studio that loads SRT, VTT and ASS, edits cue text and timing,
            previews the look and exports real .srt, .vtt and .ass files. Two finished caption sets,
            a copy library and six guides.
          </p>
          <ul class="card__specs">
            <li>4 caption styles</li>
            <li>Offline SRT · VTT · ASS studio</li>
            <li>9:16 + 16:9 · cps badge</li>
            <li>Free download</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>Free</b><span>$0+ · pay what you want</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/caption-subtitle-starter" target="_blank" rel="noopener">Download <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/RDKY2" target="_blank" rel="noopener">Payhip</a>
            </div>
          </div>
        </div>
      </li>
'''
    h = h.replace(end, card + end)

    open(INDEX, "w", encoding="utf-8").write(h)

    # 8) README count + sitemap lastmod
    rd = os.path.join(ROOT, "README.md")
    r = open(rd, encoding="utf-8").read()
    if "twenty-nine qelform products" in r:
        r = r.replace("twenty-nine qelform products", "thirty qelform products")
    elif "29 qelform products" in r:
        r = r.replace("29 qelform products", "30 qelform products")
    open(rd, "w", encoding="utf-8").write(r)
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read().replace("<lastmod>2026-12-28</lastmod>", "<lastmod>2026-12-29</lastmod>")
    open(sm, "w", encoding="utf-8").write(s)

    # 9) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 29, f'JSON-LD lists 29 products (found {len(items)})')",
                  "check(len(items) == 30, f'JSON-LD lists 30 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 29, f'29 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 30, f'30 cards in the grid (found {len(cards)})')")
    v = v.replace("('captions', 1),", "('captions', 2),")
    v = v.replace("('Captions', '01'),", "('Captions', '02'),")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">29</span>' in html, 'filter count for All is 29')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">30</span>' in html, 'filter count for All is 30')")
    v = v.replace("check('Showing 29 of 29' in html, 'filter status starts at Showing 29 of 29')",
                  "check('Showing 30 of 30' in html, 'filter status starts at Showing 30 of 30')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


if __name__ == "__main__":
    main()
