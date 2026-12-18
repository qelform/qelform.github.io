#!/usr/bin/env python3
"""Build the Open Graph image, favicons and touch icons for qelform.github.io.

Run from products/nerqeth-site/:
    python3 _build/make_og.py
"""
from PIL import Image, ImageDraw, ImageFont
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = (11, 15, 20)
FG = (245, 242, 235)
AMBER = (226, 168, 86)
MUTED = (140, 148, 158)
LINE = (34, 41, 50)

SG = str(ROOT / '_build' / 'SpaceGrotesk.ttf')
JB = str(ROOT / '_build' / 'JetBrainsMono.ttf')


def font(path, size, weight):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def grid(draw, w, h, step=40, offset=0):
    for x in range(offset, w, step):
        draw.line([(x, 0), (x, h)], fill=(16, 21, 27), width=1)
    for y in range(offset, h, step):
        draw.line([(0, y), (w, y)], fill=(16, 21, 27), width=1)


def ring_mark(size=300, stroke=10, inner=0.55, dot=True):
    """Amber orbit mark on transparent canvas."""
    s = size * 4
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pad = stroke * 4
    d.ellipse([pad, pad, s - pad, s - pad], outline=AMBER + (255,), width=stroke * 4)
    r = (s / 2 - pad) * inner
    c = s / 2
    d.ellipse([c - r, c - r, c + r, c + r], outline=AMBER + (110,), width=int(stroke * 2.4))
    if dot:
        rr = stroke * 6
        d.ellipse([c + r - rr * 0.2, c - rr, c + r + rr * 1.8, c + rr], fill=AMBER + (255,))
    return im.resize((size, size), Image.LANCZOS)


def make_og():
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    grid(d, W, H, 40)

    # amber corner glow, very subtle
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W - 380, -220, W + 220, 380], fill=AMBER + (26,))
    im = Image.alpha_composite(im.convert('RGBA'), glow).convert('RGB')
    d = ImageDraw.Draw(im)

    mark = ring_mark(250, 6)
    im.paste(mark, (W - 330, 70), mark)
    d = ImageDraw.Draw(im)

    f_label = font(JB, 21, 500)
    f_head = font(SG, 70, 700)
    f_sub = font(SG, 30, 500)
    f_foot = font(JB, 19, 400)

    x = 88
    d.line([(x, 96), (x + 46, 96)], fill=AMBER, width=4)
    d.text((x + 66, 84), 'NERQETH  ×  QELFORM', font=f_label, fill=MUTED)

    d.text((x, 150), 'The one-person', font=f_head, fill=FG)
    d.text((x, 228), 'studio, fully', font=f_head, fill=FG)
    d.text((x, 306), 'equipped.', font=f_head, fill=AMBER)

    d.text((x, 412), 'Prompt libraries · visual systems · cinematic looks · launch security',
           font=f_sub, fill=(200, 198, 190))

    d.line([(x, 500), (W - 88, 500)], fill=LINE, width=1)
    d.text((x, 524), '06 PRODUCTS', font=f_foot, fill=FG)
    d.text((x + 190, 524), 'GUMROAD  ·  PAYHIP  ·  WHOP', font=f_foot, fill=MUTED)
    d.text((W - 300, 524), 'qelform.github.io', font=f_foot, fill=AMBER)

    out = ROOT / 'assets' / 'og-cover.jpg'
    im.save(out, 'JPEG', quality=88, optimize=True, progressive=True)
    print(out, out.stat().st_size // 1024, 'KB')

    # 2x assets for social squares (not referenced yet, handy for posts)
    im.resize((630, 330), Image.LANCZOS).save(ROOT / 'assets' / 'og-cover-630.jpg', 'JPEG', quality=86)
    return im


def make_icons():
    # favicon.svg is handwritten; here are the PNG sizes crawlers and phones want.
    for size, name in ((32, 'favicon-32.png'), (180, 'apple-touch-icon.png'), (512, 'icon-512.png')):
        s = size * 4
        im = Image.new('RGB', (s, s), BG)
        d = ImageDraw.Draw(im)
        pad = int(s * 0.06)
        d.rounded_rectangle([pad, pad, s - pad, s - pad], radius=int(s * 0.22), fill=(15, 20, 26))
        stroke = max(2, int(s * 0.035))
        d.ellipse([s * 0.18, s * 0.18, s * 0.82, s * 0.82], outline=AMBER, width=stroke)
        f = font(SG, int(s * 0.44), 700)
        box = d.textbbox((0, 0), 'q', font=f)
        tw, th = box[2] - box[0], box[3] - box[1]
        d.text(((s - tw) / 2 - box[0], (s - th) / 2 - box[1] - s * 0.02), 'q', font=f, fill=FG)
        im.resize((size, size), Image.LANCZOS).save(ROOT / 'assets' / name, 'PNG', optimize=True)
        print(ROOT / 'assets' / name, (ROOT / 'assets' / name).stat().st_size // 1024, 'KB')


if __name__ == '__main__':
    make_og()
    make_icons()
