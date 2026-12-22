"""Shared drawing kit for the profile cards: colours, wooden frame and pixel text.

Text is drawn as shapes, not as a web font, so it looks the same everywhere GitHub
shows an image. Letter shapes come from VT323 and Press Start 2P (SIL Open Font License).
Standard library only.
"""
import json, os, textwrap

from avatar import CSS, Grid

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.join(os.path.dirname(HERE), 'cards')
U = 4                 # one art pixel = 4 image pixels
W = 840               # card width

with open(os.path.join(HERE, 'font.json'), encoding='utf-8') as _f:
    FONT = json.load(_f)

THEMES = {
    'day': dict(edge='#4a2c17', wood='#a8713f', wood_hi='#c48a50', wood_d='#8a5a34', brass='#e0b45a',
                panel='#fff6df', panel_edge='#6e4526', panel_hi='#ffffff', panel_d='#ecd9b0',
                text='#3b2a4a', soft='#75617f', label='#a83f28', accent='#2f7d4a', title='#fff6df'),
    'night': dict(edge='#1d1220', wood='#4b3140', wood_hi='#644354', wood_d='#392433', brass='#d9a441',
                  panel='#1c2140', panel_edge='#120d1c', panel_hi='#313960', panel_d='#151933',
                  text='#f6ecd6', soft='#b3acc9', label='#ffcf5c', accent='#7ddc95', title='#ffe9b0'),
}


def width(s, size, font='body'):
    f = FONT[font]
    return sum(f['glyphs'].get(c, f['glyphs']['?'])[0] for c in s) * size / f['em']


def text(x, y, s, size, color, font='body', anchor='start'):
    """Text with its baseline at y."""
    f = FONT[font]
    k = size / f['em']
    if anchor == 'middle':
        x -= width(s, size, font) / 2
    elif anchor == 'end':
        x -= width(s, size, font)
    out, pen = [], 0
    for c in s:
        adv, d = f['glyphs'].get(c, f['glyphs']['?'])
        if d:
            out.append(f'<path transform="translate({pen})" d="{d}"/>')
        pen += adv
    return f'<g fill="{color}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f})">{"".join(out)}</g>'


def wrap(s, size, max_w):
    return textwrap.wrap(s, int(max_w / width('0', size)))


def art(grid, x=0, y=0, scale=U, light=None):
    return f'<g transform="translate({x} {y}) scale({scale})">{grid.paths(light)}</g>'


def wood_card(h, t):
    """Wooden board with a bevelled border, plank lines and brass corners. h in image pixels."""
    w, h = W // U, h // U
    g = Grid(w, h)
    g.r(0, 0, w, h, t['wood'])
    for y in range(2, h, 9):
        g.r(0, y + 8, w, 1, t['wood_d'])
        for k in range(5):
            x = (y * 37 + k * 53) % w
            g.r(x, y + 2 + (k * 3 + y) % 5, 7, 1, t['wood_hi'] if k % 2 else t['wood_d'])
    for i, c in enumerate((t['edge'], t['wood_hi'], t['wood_d'], t['edge'])):
        g.r(i, i, w - 2 * i, 1, c); g.r(i, i, 1, h - 2 * i, c)
        c2 = t['wood_d'] if i == 1 else c
        g.r(i, h - 1 - i, w - 2 * i, 1, c2); g.r(w - 1 - i, i, 1, h - 2 * i, c2)
    for x in (1, w - 4):
        for y in (1, h - 4):
            g.r(x, y, 3, 3, t['brass']); g.r(x + 1, y + 1, 1, 1, t['edge'])
    return g


def panel(g, x, y, w, h, t):
    """Paper panel, in image pixels that are multiples of U."""
    x, y, w, h = (v // U for v in (x, y, w, h))
    g.r(x + 1, y, w - 2, h, t['panel_edge']); g.r(x, y + 1, w, h - 2, t['panel_edge'])
    g.r(x + 1, y + 1, w - 2, h - 2, t['panel'])
    g.r(x + 1, y + 1, w - 2, 1, t['panel_hi']); g.r(x + 1, y + h - 2, w - 2, 1, t['panel_d'])


def lantern(g, x, y, night):
    g.r(x + 3, y, 1, 2, '#2b2b36'); g.r(x + 1, y + 2, 5, 1, '#3a3a48'); g.r(x, y + 3, 7, 6, '#2b2b36')
    g.r(x + 1, y + 3, 5, 5, '#ffcf5c' if night else '#e9e2c8')
    g.r(x + 2, y + 4, 3, 4, '#fff3b8' if night else '#fffdf0'); g.r(x, y + 9, 7, 1, '#3a3a48')


def plant(g, x, y):
    for a, b, w, h, c in ((3, 2, 2, 4, '#3f8f47'), (1, 3, 2, 1, '#57ad55'), (0, 2, 1, 1, '#57ad55'), (5, 3, 2, 1, '#3f8f47'),
                          (7, 2, 1, 1, '#3f8f47'), (3, 0, 1, 2, '#57ad55'), (4, 1, 1, 1, '#57ad55')):
        g.r(x + a, y + b, w, h, c)
    g.r(x + 1, y + 6, 6, 1, '#d9734a'); g.r(x + 2, y + 7, 4, 3, '#c05f3a')


def title(s, t):
    return text(W / 2 + 3, 51, s, 24, t['edge'], 'head', 'middle') + text(W / 2, 48, s, 24, t['title'], 'head', 'middle')


def save(name, mode, h, label, body):
    label = label.replace('&', '&amp;')
    p = os.path.join(CARDS, f'{name}-{mode}.svg')
    os.makedirs(CARDS, exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" '
                f'aria-label="{label}"><title>{label}</title><style>{CSS}</style>'
                f'<g shape-rendering="crispEdges">{body}</g></svg>\n')
    return p
