"""Card 3: the skills inventory. Every icon is an original 10x10 drawing, not a company logo."""
from cardkit import THEMES, U, art, lantern, panel, plant, save, text, title, wood_card

PAL = {'k': '#2b2b36', 'w': '#ffffff', 'r': '#d9503f', 'o': '#e0913a', 'y': '#ffcf5c', 'g': '#57ad55', 'G': '#357a40',
       'b': '#4f9be8', 'B': '#2f62b0', 'c': '#7ad3e8', 'p': '#a06fd6', 'P': '#6d43a3', 'n': '#8a5a34', 's': '#c9d2e0',
       'S': '#7f8aa3', 'm': '#f09ab5'}
ROWS = [
    [('Python', 'snake'), ('SQL', 'table'), ('TypeScript', 'ts'), ('JavaScript', 'js'), ('C++', 'cpp')],
    [('Gemini', 'gem'), ('Claude', 'bubble'), ('TensorFlow', 'net'), ('Prompt eng.', 'scroll')],
    [('FastAPI', 'bolt'), ('Flask', 'flask'), ('Spring Boot', 'boot'), ('JWT', 'key')],
    [('React', 'atom'), ('Next.js', 'arrow'), ('Tailwind', 'wind')],
    [('Pandas', 'panda'), ('NumPy', 'cube'), ('Power BI', 'bars'), ('Excel', 'sheet')],
    [('PostgreSQL', 'db_b'), ('MySQL', 'db_o'), ('SQLite', 'db_c'), ('MongoDB', 'leaf')],
    [('Playwright', 'masks'), ('Postman', 'letter'), ('Git', 'branch'), ('GitHub Actions', 'gear'), ('Vercel', 'rocket')],
    [('Close CRM', 'phone'), ('Apollo', 'moonship'), ('Sales Nav', 'compass')],
]
ICONS = {
    'snake': '..gggg....|.gkgggg...|.ggggggg..|.rr..ggg..|.....ggG..|..gggggG..|.ggggGG...|.ggG....g.|.gggggggG.|..GGGGGG..',
    'table': 'BBBBBBBBBB|BbbBbbbbbB|BBBBBBBBBB|BwwBwwwwwB|BBBBBBBBBB|BwwBwwwwwB|BBBBBBBBBB|BwwBwwwwwB|BBBBBBBBBB|..........',
    'ts': 'BBBBBBBBBB|BBBBBBBBBB|BBBBBBBBBB|BwwwBBwwwB|BBwBBwBBBB|BBwBBBwwBB|BBwBBBBBwB|BBwBBwwwBB|BBBBBBBBBB|BBBBBBBBBB',
    'js': 'yyyyyyyyyy|yyyyyyyyyy|yyyyyyyyyy|yyykyykkky|yyykykyyyy|yyykyykkyy|ykykyyyyky|yykyykkkyy|yyyyyyyyyy|yyyyyyyyyy',
    'cpp': '..PPPPPP..|.PppppppP.|PppwwwpppP|PpwpppppwP|PpwppppwwP|PpwpppppwP|PppwwwpppP|PppppppppP|.PppppppP.|..PPPPPP..',
    'gem': '....cc....|....cc....|...cbbc...|..ccbbbb..|cccbbbbppp|cccbbbbppp|..bbbbpp..|...bbpp...|....pp....|....pp....',
    'bubble': '.oooooooo.|oooooooooo|oowwoowwoo|oowwoowwoo|oooooooooo|oowwwwwwoo|oooooooooo|.oooooooo.|...oo.....|..oo......',
    'net': 'oo......oo|oo.S..S.oo|..S.SS.S..|.S..oo..S.|S...oo...S|S...oo...S|.S..oo..S.|..S.SS.S..|oo.S..S.oo|oo......oo',
    'scroll': '.yyyyyyyy.|yynnnnnnyy|.yyyyyyyy.|.ykkkkkyy.|.yyyyyyyy.|.ykkkkkky.|.yyyyyyyy.|.ykkkyyyy.|yyyyyyyyyy|.nnnnnnnn.',
    'bolt': '.....gggg.|....gggg..|...gggg...|..gggg....|.gggggggg.|....gggG..|...ggG....|..ggG.....|.ggG......|.gG.......',
    'atom': '...bbbb...|..b....b..|bbb.bb.bbb|b..b..b..b|b.b.cc.b.b|b.b.cc.b.b|b..b..b..b|bbb.bb.bbb|..b....b..|...bbbb...',
    'arrow': '.kkkkkkkk.|kkkkkkkkkk|kkkkkwkkkk|kkkkkwwkkk|kwwwwwwwkk|kwwwwwwwkk|kkkkkwwkkk|kkkkkwkkkk|kkkkkkkkkk|.kkkkkkkk.',
    'wind': '....ccc...|...c...c..|.......c..|cccccccc..|..........|bbbbbbbbb.|.........b|..cccc...b|......c.b.|....cc..b.',
    'flask': '...ssss...|....ss....|....ss....|...s..s...|...s..s...|..sppppS..|.spppwppS.|.sppppppS.|spwpppppPS|sSSSSSSSSS',
    'panda': 'kk......kk|kkwwwwwwkk|.wwwwwwww.|wwkkwwkkww|wkkwwwwkkw|wwkwwwwkww|wwwwkkwwww|.wwwwwwww.|..wwkkww..|...wwww...',
    'cube': '....bb....|..bbccbb..|bbccccccbb|bBbbccbbbb|bBBBbbbbbb|bBBBbbbbbb|bBBBbbbbbb|.BBBbbbbb.|...BBbb...|..........',
    'bars': '.......yy.|.......yy.|....oo.yy.|....oo.yy.|....oo.yy.|.nn.oo.yy.|.nn.oo.yy.|.nn.oo.yy.|SSSSSSSSSS|..........',
    'sheet': 'GGGGGGGGGG|GggggggggG|GGGGGGGGGG|GwwGwwGwwG|GGGGGGGGGG|GwwGwwGwwG|GGGGGGGGGG|GwwGggGwwG|GGGGGGGGGG|..........',
    'leaf': '....gg....|...ggGg...|..gggGgg..|..gggGggg.|.ggggGggg.|.ggggGggg.|..gggGggg.|..gggGgg..|....nG....|....n.....',
    'boot': '.gg..gg...|.ggggGg...|...gG.....|.nnnnn....|.noonn....|.noonn....|.noonnnn..|.nooonnnn.|.nnnnnnnn.|.kkkkkkkk.',
    'key': '..yyyy....|.yyyyyy...|yyy..yyy..|yyy..yyy..|.yyyyyy...|..yyyyy...|.....oyy..|......oyyy|.....yyoyy|......y.oo',
    'masks': 'gggggg....|gkggkg....|ggggggrrrr|gkkkkgrkrk|.ggggrrrrr|..ggrrrrrr|....rrkkkr|....rkrrrk|.....rrrr.|..........',
    'letter': '..........|oooooooooo|oyoooooooo|ooyooooyoo|oooyooyooo|ooooyyoooo|oooooooooo|oooooooooo|oooooooooo|..........',
    'branch': '.rr....rr.|rrrr..rrrr|.rr....rr.|.nn....nn.|.nn...nn..|.nnnnnn...|.nn.......|.rr.......|rrrr......|.rr.......',
    'gear': '...ssss...|.s.ssss.s.|.ssssssss.|ssssSSssss|sssSggSsss|sssSggSsss|ssssSSssss|.ssssssss.|.s.ssss.s.|...ssss...',
    'rocket': '....ss....|...ssss...|...sbbs...|...sbbs...|...ssss...|..rssssr..|.rrssssrr.|.r.ssss.r.|....yy....|....oo....',
    'phone': '.GG.......|GGGG......|GGGG...g..|.GG...g.g.|.GGG...g.g|..GGG.....|...GGG.GG.|....GGGGGG|.....GGGGG|......GGG.',
    'moonship': '......yyy.|.....yyyyy|..b..yyyoy|.bbb.yoyyy|.bwb..yyy.|.bbb......|bbbbb.....|b.b.b.....|..r.......|..y.......',
    'compass': '...BBBB...|.BBwwwwBB.|.BwwwwrwB.|BwwwwrrwwB|BwwwrrwwwB|BwwwbbwwwB|BwwbbwwwwB|.BwbwwwwB.|.BBwwwwBB.|...BBBB...',
}
for _k, _a, _b in (('db_b', 'b', 'B'), ('db_o', 'o', 'n'), ('db_c', 'c', 'b')):
    ICONS[_k] = '|'.join(r.replace('1', _a).replace('2', _b) for r in
                         ('..111111..', '.11111111.', '.21111112.', '.12222221.', '.11111111.', '.21111112.', '.12222221.',
                          '.11111111.', '.21111112.', '..222222..'))
TOP, CELL_W, CELL_H = 72, 152, 96
H = TOP + 12 + CELL_H * len(ROWS) + 8 + 28


def card(mode):
    t, night = THEMES[mode], mode == 'night'
    slot, edge = ('#2d3462', '#454e86') if night else ('#ecd9b0', '#c9ad78')
    g = wood_card(H, t)
    panel(g, 28, TOP, 784, H - 28 - TOP, t)
    lantern(g, 9, 4, night)
    plant(g, 193, 5)
    out = title('INVENTORY', t)
    for r, row in enumerate(ROWS):
        for c in range(5):
            x, y = 40 + c * CELL_W, TOP + 12 + r * CELL_H
            gx, gy = (x + 44) // U, y // U
            g.r(gx, gy, 16, 14, edge); g.r(gx + 1, gy + 1, 14, 12, slot)
            if c >= len(row):
                continue                                   # empty slot
            name, key = row[c]
            for j, line in enumerate(ICONS[key].split('|')):
                assert len(line) == 10, (key, j, line)
                for i, ch in enumerate(line):
                    if ch != '.':
                        g.r(gx + 3 + i, gy + 2 + j, 1, 1, PAL[ch])
            out += text(x + 76, y + 78, name, 26, t['text'], anchor='middle')
    return save('inventory', mode, H, 'Skills inventory: ' + ', '.join(n for row in ROWS for n, _ in row), art(g) + out)


if __name__ == '__main__':
    for m in THEMES:
        print(card(m))
