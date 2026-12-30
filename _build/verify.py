#!/usr/bin/env python3
"""Static checks for the qelform site: markup balance, catalog data, copy rules,
internal links and (optionally) external link status.

    python3 _build/verify.py            # local checks only
    python3 _build/verify.py --links    # also GET every external URL
"""
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta',
        'param', 'source', 'track', 'wbr'}
problems = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        problems.append(msg)
    print(('  ok   ' if cond else '  FAIL ') + msg)


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f'stray </{tag}> at {self.getpos()}')
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            self.errors.append(f'</{tag}> at {self.getpos()} closes <{self.stack[-1][0]}> opened at {self.stack[-1][1]}')
            # try to recover
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    del self.stack[i:]
                    break


print('== markup balance')
html = (ROOT / 'index.html').read_text(encoding='utf-8')
b = Balance()
b.feed(html)
check(not b.errors, 'index.html tags balance' + ('' if not b.errors else f': {b.errors[:3]}'))
check(not b.stack, f'index.html has no unclosed tags ({[t for t, _ in b.stack]})')

b2 = Balance()
b2.feed((ROOT / '404.html').read_text(encoding='utf-8'))
check(not b2.errors and not b2.stack, '404.html tags balance')

print('== css braces')
css = (ROOT / 'styles.css').read_text(encoding='utf-8')
check(css.count('{') == css.count('}'), f'styles.css braces balanced ({css.count("{")})')
check('@import' not in css, 'styles.css has no @import chain')

print('== head / seo')
title = re.search(r'<title>(.*?)</title>', html, re.S).group(1).strip()
desc = re.search(r'<meta name="description" content="(.*?)">', html, re.S).group(1).strip()
check(30 <= len(title) <= 62, f'title length {len(title)}: {title}')
check(120 <= len(desc) <= 165, f'description length {len(desc)}')
for needle in ['og:title', 'og:description', 'og:image', 'og:url', 'twitter:card',
               'canonical', 'application/ld+json', 'theme-color']:
    check(needle in html, f'head has {needle}')

print('== json-ld')
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
ld = json.loads(m.group(1))
items = [n for n in ld['@graph'] if n.get('@type') == 'ItemList'][0]['itemListElement']
check(len(items) == 31, f'JSON-LD lists 31 products (found {len(items)})')
for it in items:
    offer = it['item']['offers']
    check(offer['url'].startswith('https://qelform.gumroad.com/l/'), f"offer url {offer['url']}")
    check(offer['availability'].endswith('InStock'), f"in stock: {it['item']['name'][:40]}")

print('== catalog cards')
chunks = html.split('<li class="card" data-cat="')[1:]
cards = []
for chunk in chunks:
    cat = chunk.split('"', 1)[0]
    body = chunk.split('\n    </ul>')[0]
    cards.append((cat, body))
check(len(cards) == 31, f'31 cards in the grid (found {len(cards)})')
counts = {}
for cat, body in cards:
    counts[cat] = counts.get(cat, 0) + 1
    check('assets/covers/' in body, 'card has a cover image')
    check('qelform.gumroad.com/l/' in body, 'card has a Gumroad buy link')
    check('payhip.com/b/' in body, 'card has a Payhip link')
    check('whop.com/qelform/' in body, 'card has a Whop link')
print('   category counts:', counts)
for label, n in [('workflows', 3), ('video', 6), ('visual', 2), ('web', 2), ('productivity', 2), ('money', 1), ('music', 1), ('paperwork', 2), ('mockups', 1), ('storyboard', 1), ('brandguide', 1), ('mediakit', 1), ('captions', 2), ('newsletters', 2), ('carousels', 2), ('calendars', 1), ('career', 1)]:
    check(counts.get(label) == n, f'{label} count is {n}')
check('All <span class="filter__count" aria-hidden="true">31</span>' in html, 'filter count for All is 31')
for label, n in [('Workflows &amp; Security', '03'), ('Video &amp; Photo', '06'), ('Visual Systems', '02'), ('Web Templates', '02'), ('Notes &amp; Productivity', '02'), ('Money &amp; Tax', '01'), ('Music &amp; Sound', '01'), ('Client Paperwork', '02'), ('Device Mockups', '01'), ('Storyboards', '01'), ('Brand Guides', '01'), ('Media Kits', '01'), ('Captions', '02'), ('Newsletters', '02'), ('Carousels', '02'), ('Calendars', '01'), ('Career', '01')]:
    check(f'{label} <span class="filter__count" aria-hidden="true">{n}</span>' in html,
          f'filter count for {label} is {n}')
check('Showing 31 of 31' in html, 'filter status starts at Showing 31 of 31')

p31 = html.split('<span class="card__num">31</span>')[1].split('\n      </li>')[0]
check('10 editable .docx + offline Resume Studio' in p31, 'card 31 names the 10 editable .docx templates')
check('56 files · 1.2 MB' in p31, 'card 31 states 56 files and 1.2 MB')
ld31 = json.dumps(items[30], ensure_ascii=False)
check('editable .docx files for Microsoft Word and Google Docs' in ld31, 'JSON-LD 31 mentions editable .docx for Word and Google Docs')
check('56 files' in ld31, 'JSON-LD 31 states 56 files')
check('.docx' in ld31 and '45 files' not in ld31, 'JSON-LD 31 replaces the old 45 files count')

print('== bundle cards')
bchunks = html.split('<li class="card bundle-card">')[1:]
check(len(bchunks) == 4, f'4 bundle cards (found {len(bchunks)})')
for chunk in bchunks:
    body = chunk.split('<li class="card bundle-card">')[0]
    check('assets/covers/bundle-' in body, 'bundle card has a cover image')
    check('qelform.gumroad.com/l/' in body, 'bundle card has a Gumroad link')
    check('payhip.com/b/' in body, 'bundle card has a Payhip link')
check('id="bundles"' in html, 'bundles section present')

print('== copy rules')
banned = ['muguenelle', '뮈게넬', 'muguenelle-sys', '@gmail.com', 'gmail.com',
          'made with ai', 'made with AI', 'ai-generated', 'ai generated',
          'generated by ai']
low = html.lower()
for word in banned:
    check(word.lower() not in low, f'no "{word}" in page copy')
check(not re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', html), 'no email address on the page')

print('== external links')
links = sorted(set(re.findall(r'href="(https://[^"]+)"', html)))
print(f'   {len(links)} unique external links')
if '--links' in sys.argv:
    ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36'
    for url in links:
        try:
            req = urllib.request.Request(url, headers={'User-Agent': ua})
            with urllib.request.urlopen(req, timeout=25) as r:
                print(f'  ok   {r.status} {url}')
                checks += 1
        except Exception as e:
            print(f'  FAIL {url} -> {e}')
            problems.append(f'link {url}: {e}')
else:
    for url in links:
        print('   ', url)

print()
print(f'{checks - len(problems)}/{checks} checks passed')
if problems:
    print('PROBLEMS:')
    for p in problems:
        print(' -', p)
    sys.exit(1)
print('all good')
