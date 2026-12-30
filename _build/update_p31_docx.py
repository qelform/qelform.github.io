#!/usr/bin/env python3
"""Update the product 31 card and JSON-LD for the editable .docx upgrade (2026-12-30)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "index.html")


def main():
    h = open(INDEX, encoding="utf-8").read()

    old_ld = ('"description": "10 ATS-ready templates — 6 single-column resume layouts (Atlas, Meridian, Ledger, '
              'Signal, Courier, Halcyon) and 4 cover letter templates — in an offline Resume Studio with a live A4 '
              'preview and page estimate, a keyword match check against any pasted job posting, plain-text and '
              'print-ready HTML export, Print / Save PDF and .json projects; two worked applications (HTML, one-page '
              'A4 PDF and TXT), six CSV libraries (60 action verbs, 20 bullet formulas, 48 ATS keywords, 15 openers, '
              '10 closers, 12 section titles) and seven guides; 45 files.",')
    new_ld = ('"description": "10 ATS-ready templates as editable .docx files for Microsoft Word and Google Docs '
              '(6 single-column resume layouts — Atlas, Meridian, Ledger, Signal, Courier, Halcyon — and 4 cover letter '
              'templates) plus an offline Resume Studio with a live A4 preview and page estimate, a keyword match check '
              'against any pasted job posting, plain-text and print-ready HTML export, Print / Save PDF and .json '
              'projects; two worked applications (HTML, one-page A4 PDF and TXT), six CSV libraries (60 action verbs, '
              '20 bullet formulas, 48 ATS keywords, 15 openers, 10 closers, 12 section titles) and seven guides; 56 files.",')
    assert h.count(old_ld) == 1, h.count(old_ld)
    h = h.replace(old_ld, new_ld)

    old_desc = '''            Ten ATS-ready templates — six single-column resumes and four cover letters — in one offline
            Resume Studio: live A4 preview with a page estimate, a keyword match check against any pasted
            job posting, and .txt, print-ready HTML and PDF export. Two worked applications, six CSV
            libraries and seven guides.
          </p>
          <ul class="card__specs">
            <li>6 resume + 4 letter templates</li>
            <li>Offline Resume Studio · keyword match</li>
            <li>TXT · HTML · one-page A4 PDF</li>
            <li>45 files · 0.8 MB</li>
          </ul>'''
    new_desc = '''            Ten ATS-ready templates — six single-column resumes and four cover letters — as editable
            .docx files for Microsoft Word and Google Docs, plus one offline Resume Studio: live A4
            preview with a page estimate, a keyword match check against any pasted job posting, and
            .txt, print-ready HTML and PDF export. Two worked applications, six CSV libraries and seven guides.
          </p>
          <ul class="card__specs">
            <li>10 editable .docx + offline Resume Studio</li>
            <li>Word · Google Docs · keyword match</li>
            <li>.docx · TXT · HTML · one-page A4 PDF</li>
            <li>56 files · 1.2 MB</li>
          </ul>'''
    assert h.count(old_desc) == 1, h.count(old_desc)
    h = h.replace(old_desc, new_desc)

    old_price = '<p class="card__price"><b>$9</b><span>one-time · TXT + HTML + PDF</span></p>'
    new_price = '<p class="card__price"><b>$9</b><span>one-time · .docx + TXT + HTML + PDF</span></p>'
    assert h.count(old_price) == 1, h.count(old_price)
    h = h.replace(old_price, new_price)

    open(INDEX, "w", encoding="utf-8").write(h)

    vp = os.path.join(ROOT, "_build", "verify.py")
    v = open(vp, encoding="utf-8").read()
    marker = "print('== bundle cards')"
    if "editable .docx card copy" not in v:
        add = '''p31 = html.split('<span class="card__num">31</span>')[1].split('</li>')[0]
check('10 editable .docx + offline Resume Studio' in p31, 'card 31 names the 10 editable .docx templates')
check('56 files · 1.2 MB' in p31, 'card 31 states 56 files and 1.2 MB')
ld31 = json.dumps(items[30], ensure_ascii=False)
check('editable .docx files for Microsoft Word and Google Docs' in ld31, 'JSON-LD 31 mentions editable .docx for Word and Google Docs')
check('56 files' in ld31, 'JSON-LD 31 states 56 files')
check('.docx' in ld31 and '45 files' not in ld31, 'JSON-LD 31 replaces the old 45 files count')

'''
        assert v.count(marker) == 1
        v = v.replace(marker, add + marker)
        open(vp, "w", encoding="utf-8").write(v)
    print("p31 card + JSON-LD updated")


if __name__ == "__main__":
    main()
