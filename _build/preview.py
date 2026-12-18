#!/usr/bin/env python3
"""Render the site locally with headless Chromium and save screenshots.

This uses its own throwaway browser, never the shared browsing session.

    TMPDIR=/workspace/tmp PLAYWRIGHT_BROWSERS_PATH=/workspace/.pw \
        python3 _build/preview.py
"""
import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / '_build' / 'preview'
OUT.mkdir(parents=True, exist_ok=True)
PORT = 8861


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    httpd = socketserver.TCPServer(('127.0.0.1', PORT), handler)
    httpd.RequestHandlerClass.log_message = lambda *a, **k: None
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    httpd = serve()
    url = f'http://127.0.0.1:{PORT}/'
    console = []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=['--force-color-profile=srgb', '--font-render-hinting=none'])
        for name, width, height, full in [
            ('desktop', 1440, 960, True),
            ('desktop-fold', 1440, 960, False),
            ('tablet', 834, 1100, True),
            ('mobile', 390, 844, True),
            ('mobile-fold', 390, 844, False),
        ]:
            page = browser.new_page(viewport={'width': width, 'height': height},
                                    device_scale_factor=2 if width < 500 else 1)
            page.emulate_media(reduced_motion='reduce')
            page.on('console', lambda m: console.append((m.type, m.text)))
            page.on('pageerror', lambda e: console.append(('pageerror', str(e))))
            page.goto(url, wait_until='networkidle')
            # walk the page so IntersectionObserver reveals fire before a full-page shot
            page.evaluate('''async () => {
                const step = window.innerHeight * 0.75;
                for (let y = 0; y < document.body.scrollHeight; y += step) {
                    window.scrollTo(0, y);
                    await new Promise(r => setTimeout(r, 120));
                }
                window.scrollTo(0, 0);
            }''')
            page.wait_for_timeout(900)
            page.screenshot(path=str(OUT / f'{name}.png'), full_page=full)
            print('saved', OUT / f'{name}.png')

            if name == 'desktop':
                # catalog filter behaviour
                page.evaluate("window.scrollTo(0, 0)")
                page.click('button[data-filter="video"]')
                page.wait_for_timeout(500)
                visible = page.eval_on_selector_all('.card:not([hidden])', 'els => els.length')
                print('video filter visible cards:', visible)
                print('status text:', page.inner_text('#filter-status'))
                page.locator('#catalog').screenshot(path=str(OUT / 'catalog-video-filter.png'))
                page.click('button[data-filter="workflows"]')
                page.wait_for_timeout(400)
                print('workflows filter visible cards:',
                      page.eval_on_selector_all('.card:not([hidden])', 'els => els.length'))
                page.click('button[data-filter="all"]')
                page.wait_for_timeout(300)
                print('all filter visible cards:',
                      page.eval_on_selector_all('.card:not([hidden])', 'els => els.length'))
                page.locator('#catalog').screenshot(path=str(OUT / 'catalog-all.png'))
                page.locator('#shorts').screenshot(path=str(OUT / 'shorts.png'))
                page.locator('#channels').screenshot(path=str(OUT / 'channels.png'))

                # layout probes
                print('horizontal overflow (scrollW vs clientW):', page.evaluate(
                    'document.documentElement.scrollWidth, document.documentElement.clientWidth'))
                print('h1 font:', page.eval_on_selector('h1', 'e => getComputedStyle(e).fontFamily'))
                print('fonts loaded:', page.evaluate('document.fonts.status'))
                print('images broken:', page.evaluate(
                    "[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)"))
            if name == 'mobile':
                print('mobile overflow:', page.evaluate(
                    'document.documentElement.scrollWidth, document.documentElement.clientWidth'))
                page.click('button[data-filter="visual"]')
                page.wait_for_timeout(400)
                print('mobile visual filter cards:',
                      page.eval_on_selector_all('.card:not([hidden])', 'els => els.length'))
            page.close()
        browser.close()
    httpd.shutdown()
    print('console:', console[:10])


if __name__ == '__main__':
    main()
