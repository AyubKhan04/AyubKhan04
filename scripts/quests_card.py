"""Card 2: quest log, live XP bars and achievements.

update_stats.py calls card(mode, stats) every day. Edit the words below to change the card.
"""
from avatar import Grid
from cardkit import THEMES, U, art, lantern, panel, plant, save, text, title, width, wood_card

QUESTS = [
    ('sword', 'ACTIVE', ["Founder's Office Intern", 'Zudu AI · Sep 2026–present', 'AI voice-agent QA,', 'Playwright automation']),
    ('check', 'COMPLETED', ['AI/ML Intern', 'Harpy Aerospace · 2024', 'TensorFlow recommenders']),
    ('target', 'OPEN QUEST', ['Data Analyst or', 'AI Engineer role']),
]
# Tech first, non-tech last.
ACHIEVEMENTS = [
    '2 deployed full-stack apps', '250+ automated tests', 'LLM apps (Gemini and Claude)', 'ML recommendation models',
    'Multilingual QA (EN, HI, TA)', '880+ leads sourced', '590+ CXO cold calls',
]
BARS = [('repos', 'Public repos', '#4f9be8'), ('commits', 'Total commits', '#57ad55'),
        ('contributions', 'Contributions this year', '#e0913a'), ('streak', 'Current streak', '#e0604f')]
LANG_COLOURS = ('#4f9be8', '#e0b43a', '#b06fd0', '#57ad55')
SHORT = {'Jupyter Notebook': 'Jupyter'}
STEPS = (5, 10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000, 25000, 50000, 100000)
H = 784


def icon(g, kind, x, y, t):
    if kind == 'sword':
        for i in range(6):
            g.r(x + 2 + i, y + 5 - i, 1, 1, '#c9d2e0'); g.r(x + 1 + i, y + 5 - i, 1, 1, '#8d99b3')
        g.r(x, y + 4, 1, 1, '#e0b45a'); g.r(x + 1, y + 5, 1, 1, '#e0b45a'); g.r(x + 2, y + 6, 1, 1, '#e0b45a'); g.r(x, y + 6, 1, 1, '#8a5a34')
    elif kind == 'check':
        g.r(x, y, 7, 7, '#3f8f47')
        for a, b in ((1, 3), (2, 4), (3, 3), (4, 2), (5, 1)):
            g.r(x + a, y + b, 1, 2 if a < 5 else 1, '#ffffff')
    elif kind == 'target':
        g.r(x + 1, y, 5, 7, '#d9503f'); g.r(x, y + 1, 7, 5, '#d9503f'); g.r(x + 1, y + 1, 5, 5, '#ffffff')
        g.r(x + 2, y + 2, 3, 3, '#d9503f'); g.r(x + 3, y + 3, 1, 1, '#ffffff')
    elif kind == 'trophy':
        g.r(x + 1, y, 5, 3, '#ffcf5c'); g.r(x, y, 1, 2, '#e0a030'); g.r(x + 6, y, 1, 2, '#e0a030')
        g.r(x + 2, y + 3, 3, 1, '#e0a030'); g.r(x + 3, y + 4, 1, 1, '#e0a030'); g.r(x + 2, y + 5, 3, 1, '#b07a24'); g.r(x + 2, y, 1, 2, '#fff3b8')


def goal(v):
    return next((s for s in STEPS if v < s), STEPS[-1])


def bar(g, x, y, w, v, colour, t):
    """Fills towards the next milestone."""
    g.r(x, y, w, 5, t['panel_edge']); g.r(x + 1, y + 1, w - 2, 3, t['panel_d'])
    if v:
        n = max(1, min(w - 2, round((w - 2) * v / goal(v))))
        g.r(x + 1, y + 1, n, 3, colour)


def card(mode, stats=None):
    """stats: repos, commits, contributions, streak (numbers) and languages [(name, percent), ...]."""
    stats = stats or {}
    t, night = THEMES[mode], mode == 'night'
    g = wood_card(H, t)
    top, mid = 72, 520
    panel(g, 28, top, 384, mid - top, t)
    panel(g, 428, top, 384, mid - top, t)
    panel(g, 28, mid + 16, 784, H - 28 - mid - 16, t)
    lantern(g, 9, 4, night)
    plant(g, 193, 5)
    out = title('QUEST LOG', t)

    y = top + 40
    for kind, head, lines in QUESTS:
        icon(g, kind, 11, (y - 24) // U, t)
        out += text(84, y, head, 20, t['label'], 'head')
        y += 33
        for i, s in enumerate(lines):
            out += text(44, y, s, 28, t['text'] if i == 0 or kind == 'target' else t['soft'])
            y += 28
        y += 25

    y = top + 40
    out += text(444, y, 'XP BARS', 20, t['label'], 'head')
    y += 36
    for key, label, colour in BARS:
        v = stats.get(key)
        shown = '-' if v is None else f'{v:,}' + ((' day' if v == 1 else ' days') if key == 'streak' else '')
        out += text(444, y, label, 27, t['text']) + text(796, y, shown, 27, t['text'], anchor='end')
        bar(g, 111, (y + 8) // U, 88, v or 0, colour, t)
        y += 62
    out += text(444, y + 4, 'Top languages', 27, t['text'])
    y += 12
    langs = stats.get('languages') or []
    g.r(111, y // U, 88, 5, t['panel_edge']); g.r(112, y // U + 1, 86, 3, t['panel_d'])
    x, total = 112, sum(p for _, p in langs) or 1
    for i, (name, pct) in enumerate(langs[:4]):
        n = 198 - x if i == len(langs[:4]) - 1 else max(2, round(86 * pct / total))
        g.r(x, y // U + 1, n, 3, LANG_COLOURS[i]); x += n
        cx, cy = (444, 628)[i % 2], y + 48 + (i // 2) * 30
        g.r(cx // U, (cy - 14) // U, 3, 3, LANG_COLOURS[i])
        out += text(cx + 18, cy, f'{SHORT.get(name, name)[:10]} {pct}%', 25, t['text'])
    if not langs:
        out += text(444, y + 48, 'Updates every day', 25, t['soft'])

    y = mid + 16 + 40
    icon(g, 'trophy', 11, (y - 24) // U, t)
    out += text(84, y, 'ACHIEVEMENTS', 20, t['label'], 'head')
    y += 38
    for i, s in enumerate(ACHIEVEMENTS):
        col, row = divmod(i, 4)
        x, yy = (44, 396)[col], y + row * 34
        g.r(x // U, (yy - 16) // U, 3, 3, '#e0a030'); g.r(x // U + 1, (yy - 16) // U - 1, 1, 5, '#e0a030')
        g.r(x // U - 1, (yy - 16) // U + 1, 5, 1, '#e0a030'); g.r(x // U + 1, (yy - 16) // U + 1, 1, 1, '#fff3b8')
        out += text(x + 24, yy, s, 27 if width(s, 27) < 380 else 25, t['text'])
    return save('quests', mode, H, 'Quest log, live GitHub stats and achievements', art(g) + out)


if __name__ == '__main__':
    for m in THEMES:
        print(card(m))
