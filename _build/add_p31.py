#!/usr/bin/env python3
"""Add product 31 (The Solo Creator Resume & Cover Letter Kit, $9) to the site and bump counts.

Usage: python3 _build/add_p31.py
"""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "qelform-resume-cover-letter-kit", "06-cover", "cover-1280x720.png")
COVERS = os.path.join(ROOT, "assets", "covers")
INDEX = os.path.join(ROOT, "index.html")

GUMROAD_URL = "https://qelform.gumroad.com/l/resume-cover-letter-kit"
PAYHIP_URL = "https://payhip.com/b/xeJ1i"
WHOP_URL = "https://whop.com/qelform/solo-creator-resume-cover-letter-kit/"


def webp():
    im = Image.open(SRC).convert("RGB")
    assert im.size == (1280, 720)
    im.save(os.path.join(COVERS, "resumekit-1280.webp"), "WEBP", quality=78, method=6)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(COVERS, "resumekit-640.webp"), "WEBP", quality=80, method=6)
    print("wrote resumekit covers")


def main():
    webp()
    h = open(INDEX, encoding="utf-8").read()

    # 1) meta description (120-165 chars)
    desc = ("Thirty-one solo-creator toolkits: prompts, styles, LUTs, presets, captions, carousels, calendars, "
            "resumes, money, security, SVGs, notes, chords, invoices, email.")
    assert 120 <= len(desc) <= 165, len(desc)
    old = re.search(r'<meta name="description" content="([^"]*)">', h).group(1)
    h = h.replace('<meta name="description" content="%s">' % old,
                  '<meta name="description" content="%s">' % desc, 1)
    assert h.count(desc) == 1

    # 2) og / twitter descriptions (both appear twice)
    a = " and a content calendar &amp; launch timeline kit and a free caption &amp; subtitle starter. Thirty products, three stores, one place to start."
    b = (" and a content calendar &amp; launch timeline kit, a free caption &amp; subtitle starter and a resume &amp; "
         "cover letter kit. Thirty-one products, three stores, one place to start.")
    assert h.count(a) == 2, h.count(a)
    h = h.replace(a, b)

    # 3) hero lead + facts
    a = "a content calendar & launch timeline kit, a free caption & subtitle starter — thirty products"
    b = "a content calendar & launch timeline kit, a free caption & subtitle starter and a resume & cover letter kit — thirty-one products"
    assert h.count(a) == 1, h.count(a)
    h = h.replace(a, b)
    assert h.count("<span><b>30</b> products</span>") == 1
    h = h.replace("<span><b>30</b> products</span>", "<span><b>31</b> products</span>")
    assert h.count("Updated <b>29 Dec 2026</b>") == 1
    h = h.replace("Updated <b>29 Dec 2026</b>", "Updated <b>30 Dec 2026</b>")

    # 4) catalog heading + filter counts
    assert h.count('<h2 id="catalog-title">Thirty tools, one stack.</h2>') == 1
    h = h.replace('<h2 id="catalog-title">Thirty tools, one stack.</h2>',
                  '<h2 id="catalog-title">Thirty-one tools, one stack.</h2>')
    assert h.count('All <span class="filter__count" aria-hidden="true">30</span>') == 1
    h = h.replace('All <span class="filter__count" aria-hidden="true">30</span>',
                  'All <span class="filter__count" aria-hidden="true">31</span>')
    assert h.count('id="filter-status" aria-live="polite">Showing 30 of 30</span>') == 1
    h = h.replace('id="filter-status" aria-live="polite">Showing 30 of 30</span>',
                  'id="filter-status" aria-live="polite">Showing 31 of 31</span>')

    # 5) new Career filter after Calendars
    cal = '''      <button class="filter" type="button" data-filter="calendars" aria-pressed="false">
        Calendars <span class="filter__count" aria-hidden="true">01</span>
      </button>
'''
    career = cal + '''      <button class="filter" type="button" data-filter="career" aria-pressed="false">
        Career <span class="filter__count" aria-hidden="true">01</span>
      </button>
'''
    assert h.count(cal) == 1
    h = h.replace(cal, career)

    # 6) JSON-LD: numberOfItems and the 31st item
    assert '"numberOfItems": 30,' in h
    h = h.replace('"numberOfItems": 30,', '"numberOfItems": 31,')
    tail = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/caption-subtitle-starter" }
          }
        }
      ]'''
    assert h.count(tail) == 1
    item31 = '''            "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/caption-subtitle-starter" }
          }
        },
        {
          "@type": "ListItem",
          "position": 31,
          "item": {
            "@type": "Product",
            "name": "The Solo Creator Resume & Cover Letter Kit",
            "description": "10 ATS-ready templates — 6 single-column resume layouts (Atlas, Meridian, Ledger, Signal, Courier, Halcyon) and 4 cover letter templates — in an offline Resume Studio with a live A4 preview and page estimate, a keyword match check against any pasted job posting, plain-text and print-ready HTML export, Print / Save PDF and .json projects; two worked applications (HTML, one-page A4 PDF and TXT), six CSV libraries (60 action verbs, 20 bullet formulas, 48 ATS keywords, 15 openers, 10 closers, 12 section titles) and seven guides; 45 files.",
            "image": "https://qelform.github.io/assets/covers/resumekit-1280.webp",
            "brand": { "@type": "Brand", "name": "qelform" },
            "offers": { "@type": "Offer", "price": "9", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://qelform.gumroad.com/l/resume-cover-letter-kit" }
          }
        }
      ]'''
    h = h.replace(tail, item31)

    # 7) card 31 before the closing </ul> of the catalog grid
    end = '''\n    </ul>\n\n    <p class="catalog-note">Prices in USD · instant download · no subscription · same files on all three stores</p>'''
    assert h.count(end) == 1
    card = '''
      <li class="card" data-cat="career">
        <div class="card__media">
          <img src="assets/covers/resumekit-640.webp"
               srcset="assets/covers/resumekit-640.webp 640w, assets/covers/resumekit-1280.webp 1280w"
               sizes="(max-width: 760px) 92vw, (max-width: 1100px) 46vw, 380px"
               width="640" height="360" loading="lazy" decoding="async"
               alt="Cover of The Solo Creator Resume & Cover Letter Kit: an A4 resume page and a matching cover letter page beside the title Resume &amp; Cover Letter Kit.">
        </div>
        <div class="card__body">
          <span class="card__kicker"><span class="card__num">31</span> Career</span>
          <h3 class="card__title">The Solo Creator Resume &amp; Cover Letter Kit</h3>
          <p class="card__desc">
            Ten ATS-ready templates — six single-column resumes and four cover letters — in one offline
            Resume Studio: live A4 preview with a page estimate, a keyword match check against any pasted
            job posting, and .txt, print-ready HTML and PDF export. Two worked applications, six CSV
            libraries and seven guides.
          </p>
          <ul class="card__specs">
            <li>6 resume + 4 letter templates</li>
            <li>Offline Resume Studio · keyword match</li>
            <li>TXT · HTML · one-page A4 PDF</li>
            <li>45 files · 0.8 MB</li>
          </ul>
          <div class="card__foot">
            <p class="card__price"><b>$9</b><span>one-time · TXT + HTML + PDF</span></p>
            <div class="card__buy">
              <a class="btn btn--primary btn--small" href="https://qelform.gumroad.com/l/resume-cover-letter-kit" target="_blank" rel="noopener">Get <span class="btn__arrow" aria-hidden="true">↗</span></a>
            </div>
            <div class="store-links">
              <span class="store-links__label">Also on</span>
              <a href="https://payhip.com/b/xeJ1i" target="_blank" rel="noopener">Payhip</a>
              <a href="https://whop.com/qelform/solo-creator-resume-cover-letter-kit/" target="_blank" rel="noopener">Whop</a>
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
    if "thirty qelform products" in r:
        r = r.replace("thirty qelform products", "thirty-one qelform products")
    elif "30 qelform products" in r:
        r = r.replace("30 qelform products", "31 qelform products")
    open(rd, "w", encoding="utf-8").write(r)
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read().replace("<lastmod>2026-12-29</lastmod>", "<lastmod>2026-12-30</lastmod>")
    open(sm, "w", encoding="utf-8").write(s)

    # 9) verify.py expectations
    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    v = v.replace("check(len(items) == 30, f'JSON-LD lists 30 products (found {len(items)})')",
                  "check(len(items) == 31, f'JSON-LD lists 31 products (found {len(items)})')")
    v = v.replace("check(len(cards) == 30, f'30 cards in the grid (found {len(cards)})')",
                  "check(len(cards) == 31, f'31 cards in the grid (found {len(cards)})')")
    v = v.replace("('calendars', 1)]:", "('calendars', 1), ('career', 1)]:")
    v = v.replace("('Calendars', '01')]:", "('Calendars', '01'), ('Career', '01')]:")
    v = v.replace("check('All <span class=\"filter__count\" aria-hidden=\"true\">30</span>' in html, 'filter count for All is 30')",
                  "check('All <span class=\"filter__count\" aria-hidden=\"true\">31</span>' in html, 'filter count for All is 31')")
    v = v.replace("check('Showing 30 of 30' in html, 'filter status starts at Showing 30 of 30')",
                  "check('Showing 31 of 31' in html, 'filter status starts at Showing 31 of 31')")
    open(vp, "w", encoding="utf-8").write(v)
    print("site updated")


def set_payhip(pid):
    """Replace the placeholder Payhip id once the Payhip product exists."""
    for path in (INDEX, os.path.join(ROOT, "_build", "add_p31.py")):
        t = open(path, encoding="utf-8").read()
        t = t.replace("https://payhip.com/b/xeJ1i", "https://payhip.com/b/" + pid)
        open(path, "w", encoding="utf-8").write(t)
    print("payhip id set:", pid)


if __name__ == "__main__":
    main()
