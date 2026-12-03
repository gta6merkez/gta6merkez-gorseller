from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

import os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'
W, H = 1080, 1350
ULTRA = (38, 52, 214)
NAVY = (16, 22, 92)
ORANGE = (255, 122, 31)
CREAM = (245, 238, 226)
FOG = (200, 206, 255)


def f(n, s):
    return ImageFont.truetype(F + n, s)


SER = lambda s: f('Fraunces-Black.ttf', s)
BOLD = lambda s: f('SpaceGrotesk-Bold.ttf', s)
MED = lambda s: f('SpaceGrotesk-Medium.ttf', s)


def tracked(d, xy, t, fo, fill, tr=6):
    x, y = xy
    for ch in t:
        d.text((x, y), ch, font=fo, fill=fill)
        x += d.textlength(ch, font=fo) + tr
    return x


def tw(d, t, fo, tr=6):
    return sum(d.textlength(c, font=fo) + tr for c in t) - tr


def wrap(d, text, fo, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=fo) <= maxw:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def fit(im, w, h, fx=0.5, fy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx)
    y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def grade(im, bright=1.0):
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Color(im).enhance(1.06)
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))


def topbar(im, tag):
    d = ImageDraw.Draw(im)
    d.ellipse((64, 72, 80, 88), fill=ORANGE)
    tracked(d, (94, 66), 'GTA 6 MERKEZ', BOLD(25), CREAM, 7)
    fo = BOLD(25)
    w = tw(d, tag, fo, 7)
    x1 = W - 64
    x0 = x1 - w - 70
    d.rectangle((x0, 56, x1, 106), fill=ULTRA)
    d.rectangle((x0 + 22, 76, x0 + 32, 86), fill=ORANGE)
    tracked(d, (x0 + 44, 66), tag, fo, CREAM, 7)


def fade_to_navy(im, start, end):
    ov = Image.new('RGB', im.size, NAVY)
    m = Image.new('L', im.size, 0)
    md = ImageDraw.Draw(m)
    for y in range(start, im.height):
        a = 255 if y >= end else int(255 * ((y - start) / (end - start)) ** 1.2)
        md.line([(0, y), (im.width, y)], fill=a)
    return Image.composite(ov, im, m)


def top_shade(im, h=200, a=150):
    m = Image.new('L', im.size, 0)
    md = ImageDraw.Draw(m)
    for y in range(h):
        md.line([(0, y), (im.width, y)], fill=int(a * (1 - y / h)))
    return Image.composite(Image.new('RGB', im.size, (8, 10, 40)), im, m)


def kaydir(d):
    tracked(d, (872, 1266), 'KAYDIR →', BOLD(26), ORANGE, 3)


def text_block(d, y, label, title, body=None, steps=None, title_size=80, body_size=34):
    tracked(d, (64, y), label, BOLD(26), ORANGE, 7)
    y += 52
    for ln in wrap(d, title, SER(title_size), 950):
        d.text((64, y), ln, font=SER(title_size), fill=CREAM)
        y += int(title_size * 1.08)
    y += 18
    d.rectangle((64, y, 184, y + 8), fill=ORANGE)
    y += 40
    if body:
        for ln in wrap(d, body, MED(body_size), 950):
            d.text((64, y), ln, font=MED(body_size), fill=CREAM)
            y += int(body_size * 1.36)
    if steps:
        for i, s in enumerate(steps):
            num = s[0] if isinstance(s, tuple) else str(i + 1)
            txt = s[1] if isinstance(s, tuple) else s
            d.text((64, y - 2), num, font=BOLD(40), fill=ORANGE)
            lines = wrap(d, txt, MED(body_size), 880)
            for ln in lines:
                d.text((122, y), ln, font=MED(body_size), fill=CREAM)
                y += int(body_size * 1.3)
            y += 20
    return y


def photo_slide(src, tag, label, title, body=None, steps=None, fx=0.5, fy=0.5, bright=1.0, title_size=80, img_h=780):
    bg = Image.new('RGB', (W, H), NAVY)
    ph = grade(fit(src, W, img_h, fx, fy), bright)
    bg.paste(ph, (0, 0))
    bg = fade_to_navy(bg, img_h - 200, img_h)
    bg = top_shade(bg)
    topbar(bg, tag)
    d = ImageDraw.Draw(bg)
    text_block(d, img_h + 20, label, title, body, steps, title_size)
    kaydir(d)
    return bg


def ring(d, x, y, r=46, w=10):
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), outline=CREAM, width=4)
    d.ellipse((x - r, y - r, x + r, y + r), outline=ORANGE, width=w)


def pin_label(d, x, y, text, side='right', size=28):
    fo = BOLD(size)
    w = d.textlength(text, font=fo)
    pad = 12
    if side == 'right':
        bx = x + 58
    else:
        bx = x - 58 - w - 2 * pad
    by = y - size // 2 - pad
    d.rectangle((bx, by, bx + w + 2 * pad, by + size + 2 * pad + 4), fill=NAVY)
    d.rectangle((bx, by, bx + 6, by + size + 2 * pad + 4), fill=ORANGE)
    d.text((bx + pad + 4, by + pad - 2), text, font=fo, fill=CREAM)


def map_slide(mapimg, tag, title, steps, marks=(), fx=0.5, fy=0.5, map_h=760, body=None, title_size=66):
    """marks: list of (x, y, text, side) in map-panel coordinates (0..W, 0..map_h)."""
    bg = Image.new('RGB', (W, H), NAVY)
    m = fit(mapimg, W, map_h, fx, fy)
    bg.paste(m, (0, 140))
    d = ImageDraw.Draw(bg)
    for mk in marks:
        x, y, t = mk[0], mk[1] + 140, mk[2]
        side = mk[3] if len(mk) > 3 else 'right'
        r = mk[4] if len(mk) > 4 else 46
        ring(d, x, y, r)
        if t:
            pin_label(d, x, y, t, side)
    d.rectangle((40, 160, 40 + 208, 206), fill=ORANGE)
    d.ellipse((56, 177, 68, 189), fill=NAVY)
    tracked(d, (78, 168), 'HARİTADA', BOLD(25), NAVY, 7)
    topbar(bg, tag)
    y = 140 + map_h + 34
    for ln in wrap(d, title, SER(title_size), 950):
        d.text((64, y), ln, font=SER(title_size), fill=CREAM)
        y += int(title_size * 1.1)
    y += 10
    d.rectangle((64, y, 184, y + 8), fill=ORANGE)
    y += 34
    if body:
        for ln in wrap(d, body, MED(32), 950):
            d.text((64, y), ln, font=MED(32), fill=CREAM)
            y += 44
    for i, s in enumerate(steps):
        d.text((64, y - 2), str(i + 1), font=BOLD(38), fill=ORANGE)
        for ln in wrap(d, s, MED(32), 880):
            d.text((122, y), ln, font=MED(32), fill=CREAM)
            y += 42
        y += 14
    kaydir(d)
    return bg


def split_slide(top, bot, tag, top_lab, top_name, bot_lab, bot_name, price=None, tfx=0.5, tfy=0.5, bfx=0.5, bfy=0.5):
    bg = Image.new('RGB', (W, H), NAVY)
    bg.paste(grade(fit(top, W, 670, tfx, tfy)), (0, 0))
    bg.paste(grade(fit(bot, W, 670, bfx, bfy)), (0, 680))
    bg = top_shade(bg)
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 670, W, 680), fill=ORANGE)

    def lab(y, a, b, light):
        fo = BOLD(26)
        w = tw(d, a, fo, 7)
        d.rectangle((40, y, 40 + w + 34, y + 50), fill=CREAM if light else ULTRA)
        tracked(d, (57, y + 10), a, fo, NAVY if light else CREAM, 7)
        fo2 = BOLD(30)
        w2 = d.textlength(b, font=fo2)
        d.rectangle((40, y + 52, 40 + w2 + 30, y + 102), fill=NAVY)
        d.text((55, y + 60), b, font=fo2, fill=CREAM)

    lab(560, top_lab, top_name, False)
    lab(1236, bot_lab, bot_name, True)
    if price:
        fo = BOLD(30)
        w = d.textlength(price, font=fo)
        d.rectangle((W - 40 - w - 30, 1236, W - 40, 1282), fill=ORANGE)
        d.text((W - 40 - w - 15, 1242), price, font=fo, fill=NAVY)
    topbar(bg, tag)
    return bg


def ab_slide(src, tag, q, a, b, fy=0.5, bright=0.8):
    bg = Image.new('RGB', (W, H), NAVY)
    ph = grade(fit(src, W, 900, 0.5, fy), bright)
    bg.paste(ph, (0, 0))
    bg = fade_to_navy(bg, 300, 860)
    bg = top_shade(bg)
    topbar(bg, tag)
    d = ImageDraw.Draw(bg)
    tracked(d, (64, 708), 'SENİN CEVABIN', BOLD(26), ORANGE, 7)
    y = 760
    for ln in wrap(d, q, SER(84), 950):
        d.text((64, y), ln, font=SER(84), fill=CREAM)
        y += 92
    d.rectangle((64, y + 14, 184, y + 22), fill=ORANGE)
    y = max(y + 50, 980)
    for L, t in (('A', a), ('B', b)):
        d.rectangle((64, y, W - 64, y + 116), outline=FOG, width=3)
        d.text((96, y + 22), L, font=SER(56), fill=ORANGE)
        d.text((162, y + 34), t, font=BOLD(40), fill=CREAM)
        y += 140
    return bg
