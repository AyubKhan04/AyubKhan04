"""Draws pixel Ayub (portrait and small sprite, day and night) as SVG files.

Everything is original art, placed pixel by pixel below. Standard library only.
Run:  python3 avatar.py <output folder>
"""
import math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'

SKIN, SKIN_HI, SKIN_D, SKIN_DD = '#d9a27c', '#e8b793', '#c0855f', '#a06a4a'
HAIR, HAIR_M, HAIR_HI = '#14141a', '#262730', '#3d404d'
STUBBLE, STUBBLE_D, TASH, LIP = '#94694f', '#654539', '#4a3431', '#bd7668'
SUIT, SUIT_HI, SUIT_D, SUIT_DD = '#2d3342', '#3e465a', '#222633', '#171a24'
SHIRT, SHIRT_D = '#f7f5f0', '#cfd2da'
TIE, TIE_HI, TIE_D = '#5a3160', '#7a4a80', '#3e2143'
EYE, WHITE = '#1b1b2a', '#fffaf2'


class Grid:
    def __init__(self, w, h):
        self.w, self.h, self.px = w, h, {}

    def r(self, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w):
                if 0 <= i < self.w and 0 <= j < self.h:
                    self.px[i, j] = c

    def paths(self, light=None):
        """One <path> per colour, with neighbouring pixels merged into runs."""
        by = {}
        for y in range(-1, self.h + 1):
            x = -1
            while x <= self.w:
                c = self.px.get((x, y))
                if c is None:
                    x += 1
                    continue
                c = light(x, y, c) if light else c
                n = 1
                while (x + n, y) in self.px:
                    d = self.px[x + n, y]
                    if (light(x + n, y, d) if light else d) != c:
                        break
                    n += 1
                by.setdefault(c, []).append(f'M{x} {y}h{n}v1h-{n}z')
                x += n
        return ''.join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by.items())


def rgb(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def night_light(cx, cy, reach):
    """Cool moonlit room with warm lantern light falling off in hard pixel bands."""
    def f(x, y, c):
        d = math.hypot(x - cx, y - cy) / reach
        k = max(0, 1 - d)
        k = round(k * 9) / 9
        cool, warm = (.50, .52, .74), (1.08, .94, .74)
        out = [min(255, round(v * (a + (b - a) * k))) for v, a, b in zip(rgb(c), cool, warm)]
        return '#%02x%02x%02x' % tuple(out)
    return f


# ---------------------------------------------------------------- portrait
def room(g, night):
    for y in range(64):                                   # plank wall
        row = y // 8
        g.r(0, y, 64, 1, '#d9a86c' if row % 2 else '#d3a165')
        if y % 8 == 7:
            g.r(0, y, 64, 1, '#b98550')
    for x, y in ((24, 2), (46, 10), (12, 34), (55, 34), (20, 42), (50, 50), (38, 2)):
        g.r(x, y, 3, 1, '#c4915a')
    for row in range(8):
        g.r((13 + row * 23) % 60, row * 8, 1, 7, '#b98550')


def window(night):
    g = Grid(64, 64)
    g.r(6, 8, 14, 17, '#6e4526')
    g.r(5, 25, 16, 2, '#8a5a34')
    if night:
        g.r(7, 9, 12, 15, '#1a2350'); g.r(7, 18, 12, 6, '#243067')
        g.r(14, 11, 3, 3, '#f4efcf'); g.r(14, 11, 1, 1, '#1a2350')
        g.r(7, 22, 12, 2, '#14281f'); g.r(9, 21, 3, 1, '#14281f')
    else:
        g.r(7, 9, 12, 15, '#8fd3f5'); g.r(7, 17, 12, 7, '#b8e5fa')
        g.r(8, 10, 3, 3, '#ffe27a')
        g.r(14, 13, 4, 1, '#ffffff'); g.r(13, 14, 6, 1, '#ffffff')
        g.r(7, 22, 12, 2, '#6cb552'); g.r(9, 21, 4, 1, '#6cb552')
    g.r(12, 9, 1, 15, '#6e4526'); g.r(7, 16, 12, 1, '#6e4526')
    return g


def plant(g):
    g.r(5, 41, 14, 2, '#8a5a34'); g.r(5, 43, 14, 1, '#6e4526')
    g.r(8, 36, 8, 1, '#d9734a'); g.r(9, 37, 6, 4, '#c05f3a'); g.r(13, 37, 2, 4, '#a14c2d')
    for x, y, w, h, c in ((11, 30, 2, 6, '#3f8f47'), (8, 31, 3, 2, '#57ad55'), (7, 30, 2, 1, '#57ad55'),
                          (13, 31, 3, 2, '#3f8f47'), (15, 30, 2, 1, '#3f8f47'), (9, 34, 2, 1, '#57ad55'),
                          (13, 34, 3, 1, '#3f8f47'), (11, 28, 1, 2, '#57ad55'), (12, 29, 1, 1, '#57ad55')):
        g.r(x, y, w, h, c)


def lantern(g, night):
    g.r(52, 4, 1, 5, '#2b2b36'); g.r(50, 9, 5, 1, '#3a3a48'); g.r(49, 10, 7, 1, '#2b2b36')
    g.r(49, 11, 7, 9, '#2b2b36')
    if night:
        g.r(50, 11, 5, 8, '#ffcf5c'); g.r(51, 13, 3, 5, '#fff3b8')
    else:
        g.r(50, 11, 5, 8, '#e9e2c8'); g.r(50, 11, 1, 8, '#fffdf0'); g.r(52, 15, 1, 4, '#cbbf98')
    g.r(48, 20, 9, 1, '#3a3a48')


def ayub(g):
    cx = 32
    def m(y, half, c, h=1):                               # mirrored row
        g.r(cx - half, y, half * 2, h, c)
    # neck
    m(41, 5, SKIN_D, 7); m(41, 5, SKIN_DD, 2)
    # suit
    for y, half in ((46, 9), (47, 13), (48, 16), (49, 18), (50, 19), (51, 20)):
        m(y, half, SUIT)
    m(52, 21, SUIT, 12)
    for x, y, w in ((23, 46, 3), (19, 47, 4), (16, 48, 3), (14, 49, 2), (13, 50, 1), (12, 51, 1)):
        g.r(x, y, w, 1, SUIT_HI)
    g.r(11, 52, 1, 12, SUIT_HI)
    g.r(16, 56, 1, 8, SUIT_DD); g.r(47, 56, 1, 8, SUIT_DD)
    g.r(48, 52, 5, 12, SUIT_D)
    # shirt
    for i in range(16):
        half = max(1, 7 - i // 2)
        m(46 + i, half, SHIRT)
    m(45, 5, SKIN_D); m(46, 4, SKIN_D); m(47, 2, SKIN_D)
    g.r(25, 45, 2, 3, SHIRT); g.r(37, 45, 2, 3, SHIRT)      # collar
    g.r(27, 47, 2, 2, SHIRT); g.r(35, 47, 2, 2, SHIRT)
    g.r(28, 49, 2, 1, SHIRT_D); g.r(34, 49, 2, 1, SHIRT_D)
    g.r(36, 50, 1, 4, SHIRT_D); g.r(35, 54, 1, 3, SHIRT_D)
    # tie
    g.r(30, 48, 4, 3, TIE); g.r(30, 48, 1, 3, TIE_HI); g.r(33, 48, 1, 3, TIE_D); m(51, 1, TIE_D)
    g.r(30, 52, 4, 12, TIE); g.r(30, 52, 1, 9, TIE_HI); g.r(33, 52, 1, 12, TIE_D)
    for y in (54, 57, 60):
        g.r(31, y, 1, 1, TIE_HI); g.r(32, y + 1, 1, 1, TIE_HI)
    # lapels
    for i in range(14):
        half = max(2, 8 - i // 2)
        a, b = cx - half - 3, cx + half
        g.r(a, 47 + i, 3, 1, SUIT_D); g.r(b, 47 + i, 3, 1, SUIT_DD)
        g.r(a - 1, 47 + i, 1, 1, SUIT_HI); g.r(b + 3, 47 + i, 1, 1, SUIT_DD)
    g.r(20, 51, 2, 1, SUIT); g.r(42, 51, 2, 1, SUIT)       # lapel notch
    m(61, 2, SUIT_D, 3)
    g.r(41, 56, 5, 1, SUIT_DD); g.r(42, 54, 3, 2, SHIRT); g.r(43, 53, 1, 1, SHIRT)  # pocket square
    # ears
    g.r(19, 25, 3, 8, SKIN); g.r(19, 26, 1, 5, SKIN_D); g.r(20, 27, 1, 4, SKIN_DD); g.r(20, 32, 1, 1, SKIN_D)
    g.r(42, 25, 3, 8, SKIN_D); g.r(43, 27, 1, 4, SKIN_DD); g.r(44, 25, 1, 1, SKIN_DD)
    # face: broad forehead, full rounded jaw
    for y in range(12, 36):
        m(y, 11, SKIN)
    for y, half in ((36, 10), (37, 10), (38, 9), (39, 8), (40, 7), (41, 5)):
        m(y, half, SKIN)
    g.r(41, 18, 2, 15, SKIN_D)
    g.r(26, 19, 6, 1, SKIN_HI); g.r(23, 29, 4, 2, SKIN_HI); g.r(37, 29, 3, 1, SKIN_HI)
    # short stubble along the jaw, darker at the edge
    for y, half, w in ((30, 11, 1), (31, 11, 1), (32, 11, 2), (33, 11, 2), (34, 11, 3), (35, 11, 3), (36, 10, 3), (37, 10, 5),
                       (38, 9, 9), (39, 8, 8), (40, 7, 7), (41, 5, 5)):
        g.r(cx - half, y, w, 1, STUBBLE); g.r(cx + half - w, y, w, 1, STUBBLE)
    for y, half, w in ((33, 11, 1), (34, 11, 1), (35, 11, 1), (36, 10, 1), (37, 10, 2), (38, 9, 2), (39, 8, 3), (40, 7, 7), (41, 5, 5)):
        g.r(cx - half, y, w, 1, STUBBLE_D); g.r(cx + half - w, y, w, 1, STUBBLE_D)
    # nose: straight bridge, wide base
    g.r(33, 24, 1, 5, SKIN_D); g.r(31, 24, 1, 5, SKIN_HI)
    g.r(28, 29, 8, 2, SKIN); g.r(28, 29, 1, 2, SKIN_D); g.r(35, 29, 1, 2, SKIN_DD); g.r(30, 28, 3, 2, SKIN_HI)
    g.r(29, 31, 6, 1, SKIN_D); g.r(29, 31, 1, 1, SKIN_DD); g.r(34, 31, 1, 1, SKIN_DD)
    # dark mustache, turned down at the ends, with a clear gap from the beard
    g.r(28, 32, 3, 1, TASH); g.r(33, 32, 3, 1, TASH); g.r(27, 33, 10, 1, TASH); g.r(26, 34, 2, 1, STUBBLE_D); g.r(36, 34, 2, 1, STUBBLE_D)
    # mouth and the small patch under it
    g.r(28, 34, 1, 1, '#7d4540'); g.r(35, 34, 1, 1, '#7d4540'); g.r(29, 35, 6, 1, '#7d4540'); g.r(30, 36, 4, 1, LIP); g.r(29, 34, 6, 1, LIP); g.r(31, 38, 2, 1, STUBBLE_D)
    # thick, nearly straight brows
    g.r(25, 21, 4, 1, HAIR); g.r(23, 22, 7, 1, HAIR)
    g.r(35, 21, 4, 1, HAIR); g.r(34, 22, 7, 1, HAIR)
    # eyes
    for x in (25, 34):
        g.r(x, 24, 5, 1, HAIR); g.r(x, 25, 5, 2, WHITE)
        g.r(x + 1, 25, 3, 2, '#3a241d'); g.r(x + 2, 25, 1, 2, EYE); g.r(x + 1, 25, 1, 1, '#ffffff')
        g.r(x + 1, 27, 3, 1, SKIN_D)
    # short black hair: low, textured top swept to one side, low hairline, faded sides
    for y, a, b in ((7, 27, 38), (8, 25, 40), (9, 23, 42), (10, 22, 43), (11, 21, 44), (12, 20, 44), (13, 20, 45),
                    (14, 20, 45), (15, 20, 45), (16, 20, 45)):
        g.r(a, y, b - a, 1, HAIR)
    g.r(28, 6, 2, 1, HAIR); g.r(32, 6, 3, 1, HAIR); g.r(37, 7, 2, 1, HAIR); g.r(21, 10, 1, 1, HAIR)
    g.r(20, 17, 5, 1, HAIR); g.r(27, 17, 2, 1, HAIR); g.r(32, 17, 12, 1, HAIR); g.r(35, 18, 2, 1, HAIR); g.r(39, 18, 5, 1, HAIR)
    g.r(19, 14, 1, 8, HAIR); g.r(44, 15, 1, 7, HAIR)
    g.r(20, 18, 3, 3, HAIR); g.r(41, 18, 3, 3, HAIR); g.r(20, 21, 2, 2, HAIR); g.r(42, 21, 2, 2, HAIR)
    g.r(21, 23, 1, 3, HAIR_M); g.r(42, 23, 1, 3, HAIR_M); g.r(21, 26, 1, 5, STUBBLE_D); g.r(42, 26, 1, 5, STUBBLE_D)
    for x, y, w in ((29, 8, 4), (27, 9, 2), (26, 10, 1), (35, 9, 3), (33, 10, 2), (32, 11, 1), (40, 11, 2), (39, 12, 1)):
        g.r(x, y, w, 1, HAIR_HI)
    for x, y, w in ((24, 12, 2), (23, 13, 2), (29, 12, 2), (28, 13, 2), (27, 14, 1), (33, 14, 2), (32, 15, 1), (37, 14, 2), (36, 15, 1),
                    (42, 13, 2), (41, 14, 1), (21, 16, 1), (42, 18, 1)):
        g.r(x, y, w, 1, HAIR_M)


def blink_pixels():
    g = Grid(64, 64)
    for x in (25, 34):
        g.r(x, 24, 5, 5, SKIN); g.r(x, 26, 5, 1, HAIR); g.r(x + 1, 27, 3, 1, SKIN_D)
    return g


def frame():
    g = Grid(64, 64)
    for i, c in enumerate(('#4a2c17', '#8a5a34', '#a8713f', '#4a2c17')):
        for x, y, w, h in ((i, i, 64 - 2 * i, 1), (i, 63 - i, 64 - 2 * i, 1), (i, i, 1, 64 - 2 * i), (63 - i, i, 1, 64 - 2 * i)):
            g.r(x, y, w, h, c)
    for x in (1, 61):
        for y in (1, 61):
            g.r(x, y, 2, 2, '#e0b45a')
    return g


CSS = ('.b{opacity:0;animation:b 4.6s step-end infinite}@keyframes b{0%,100%{opacity:0}94%{opacity:1}97.5%{opacity:0}}'
       '.f{animation:f 2.8s step-end infinite}@keyframes f{0%,100%{opacity:1}45%{opacity:.75}52%{opacity:1}80%{opacity:.85}}'
       '@media(prefers-reduced-motion:reduce){.b,.f{animation:none}}')


def svg(w, h, scale, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * scale}" height="{h * scale}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{title}"><title>{title}</title>'
            f'<style>{CSS}</style>{body}</svg>\n')


def portrait_body(night):
    light = night_light(52, 15, 66) if night else None
    g = Grid(64, 64)
    room(g, night)
    pot = Grid(64, 64); plant(pot)
    back = g.paths(light)
    man = Grid(64, 64); ayub(man)
    lamp = Grid(64, 64); lantern(lamp, night)
    body = back + window(night).paths()
    if night:
        stars = Grid(64, 64)
        for x, y in ((9, 11), (10, 18), (16, 19), (8, 15)):
            stars.r(x, y, 1, 1, '#ffffff')
        halo = Grid(64, 64)
        for y in range(4, 32):
            for x in range(38, 60):
                if math.hypot(x - 52, y - 15) < 9.5:
                    halo.r(x, y, 1, 1, '#ffcf5c')
        body += f'<g class="f">{stars.paths()}</g><g opacity=".22"><g class="f">{halo.paths()}</g></g>'
    else:                                                  # sunbeam from the window
        beam = Grid(64, 64)
        for y in range(27, 60):
            beam.r(8 + (y - 27) // 2, y, 13, 1, '#fff1b0')
        body += f'<g opacity=".28">{beam.paths()}</g>'
    body += pot.paths(light) + lamp.paths() + man.paths(light) + f'<g class="b">{blink_pixels().paths(light)}</g>' + frame().paths(light)
    return body


def portrait(night):
    t = 'night' if night else 'day'
    return svg(64, 64, 6, f'Pixel portrait of Ayub Khan in a dark suit, {t}', portrait_body(night))


# ---------------------------------------------------------------- small sprite (matches the portfolio town)
def sprite(night):
    g = Grid(16, 24); r = g.r
    hair, skin, d = HAIR, SKIN, SKIN_D
    r(4, 19, 3, 4, SUIT_D); r(9, 19, 3, 4, SUIT_D); r(4, 23, 3, 1, '#0e0e12'); r(9, 23, 3, 1, '#0e0e12')
    r(3, 12, 10, 7, SUIT); r(3, 18, 10, 1, SUIT_DD)
    r(2, 12, 1, 6, SUIT_DD); r(13, 12, 1, 6, SUIT_DD); r(2, 18, 1, 1, skin); r(13, 18, 1, 1, skin)
    r(5, 12, 6, 1, SHIRT); r(6, 13, 4, 2, SHIRT); r(7, 15, 2, 1, SHIRT); r(7, 12, 2, 5, TIE)
    r(5, 13, 1, 4, SUIT_DD); r(10, 13, 1, 4, SUIT_DD)
    r(4, 3, 8, 8, skin); r(3, 6, 1, 2, skin); r(12, 6, 1, 2, skin)
    r(5, 6, 2, 1, hair); r(9, 6, 2, 1, hair); r(6, 7, 1, 1, EYE); r(9, 7, 1, 1, EYE)
    r(7, 8, 2, 1, d); r(6, 9, 4, 1, TASH); r(7, 10, 2, 1, LIP)
    r(4, 9, 1, 2, STUBBLE); r(11, 9, 1, 2, STUBBLE); r(5, 10, 1, 1, STUBBLE); r(10, 10, 1, 1, STUBBLE); r(5, 11, 6, 1, STUBBLE_D)
    r(5, 1, 6, 1, hair); r(4, 2, 8, 1, hair); r(3, 3, 10, 1, hair); r(3, 4, 1, 2, hair); r(12, 4, 1, 2, hair); r(9, 4, 3, 1, hair)
    r(6, 2, 2, 1, HAIR_HI); r(9, 2, 1, 1, HAIR_HI); r(5, 3, 1, 1, HAIR_HI)
    lids = Grid(16, 24); lids.r(6, 7, 1, 1, d); lids.r(9, 7, 1, 1, d)
    if night:                                              # soft rim so the dark suit shows on a dark page
        rim = [(x + i, y + j) for x, y in g.px for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + i, y + j) not in g.px]
        for x, y in rim:
            g.px[x, y] = '#6b7596'
    light = night_light(19, 4, 40) if night else None
    t = 'night' if night else 'day'
    return svg(18, 26, 10, f'Small pixel sprite of Ayub Khan, {t}', '<g transform="translate(1 1)">' + g.paths(light) + f'<g class="b">{lids.paths(light)}</g></g>')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (('portrait', portrait), ('sprite', sprite)):
        for night in (False, True):
            p = os.path.join(OUT, f'ayub-{name}-{"night" if night else "day"}.svg')
            with open(p, 'w', encoding='utf-8') as f:
                f.write(fn(night))
            print(p, os.path.getsize(p))
