"""Card 1: the character sheet. Edit the text below, then run: python3 character_card.py"""
from avatar import portrait_body
from cardkit import THEMES, W, art, lantern, panel, plant, save, text, title, wood_card, wrap

QUOTE = 'Building with data, shipping with code.'
NAME = 'Ayub Khan'
FIELDS = [
    ('Class', ['Data Analyst & AI Engineer']),
    ('Main stack', ['Python · SQL · FastAPI · React', 'Next.js · Gemini/Claude APIs']),
    ('Specialty', ['LLM apps · ML recommenders', 'data pipelines · QA automation']),
    ('Guild', ["Zudu AI (Founder's Office)"]),
    ('Home', ['Chennai, India']),
    ('Level', ['B.Tech AI & DS, 2026', 'MIT, Anna University']),
]
H, TOP, SIZE, LINE, GAP = 484, 72, 28, 29, 10


def card(mode):
    t, night = THEMES[mode], mode == 'night'
    g = wood_card(H, t)
    bottom = H - 28
    panel(g, 300, TOP, 512, bottom - TOP, t)               # details
    panel(g, 28, TOP + 268, 256, bottom - TOP - 268, t)    # quote
    lantern(g, 9, 4, night)
    plant(g, 193, 5)
    body = art(g) + title('CHARACTER SHEET', t)
    body += f'<g transform="translate(28 {TOP}) scale(4)">{portrait_body(night)}</g>'
    y = TOP + 48
    body += text(320, y, NAME.upper(), 28, t['text'], 'head')
    y += 40
    for label, lines in FIELDS:
        body += text(320, y, label, SIZE, t['label'])
        for s in lines:
            body += text(446, y, s, SIZE, t['text'])
            y += LINE
        y += GAP
    q = wrap('“' + QUOTE + '”', 28, 240)
    cy = (TOP + 268 + bottom) / 2 - (len(q) - 1) * 14 + 8
    for i, s in enumerate(q):
        body += text(156, cy + i * 28, s, 28, t['text'], anchor='middle')
    return save('character', mode, H, f'{NAME}, {FIELDS[0][1][0]}: character sheet', body)


if __name__ == '__main__':
    for m in THEMES:
        print(card(m))
