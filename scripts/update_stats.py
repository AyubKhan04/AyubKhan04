"""Reads Ayub's public GitHub numbers and redraws the quest log cards.

GitHub Actions runs this every day (see .github/workflows/stats.yml).
It needs GITHUB_TOKEN, which Actions provides by itself. Standard library only.
If GitHub can't be reached, the script stops and the old cards stay as they are.
"""
import datetime as dt
import json, os, sys, time, urllib.error, urllib.request

import quests_card
from cardkit import THEMES

LOGIN = os.environ.get('GITHUB_REPOSITORY_OWNER') or 'AyubKhan04'
API = os.environ.get('GITHUB_GRAPHQL_URL') or 'https://api.github.com/graphql'

PROFILE = '''query($login: String!, $after: String) {
  user(login: $login) {
    contributionsCollection { contributionYears }
    repositories(first: 100, after: $after, ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { name isFork languages(first: 20, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}'''
YEAR = '''query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
  }
}'''


def ask(query, tries=3, **variables):
    """One GraphQL call, retried when GitHub has a temporary problem."""
    body = json.dumps({'query': query, 'variables': variables}).encode()
    for n in range(tries):
        req = urllib.request.Request(API, body, {
            'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'], 'Content-Type': 'application/json', 'User-Agent': 'profile-stats'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                answer = json.load(r)
            if answer.get('errors'):
                raise RuntimeError(answer['errors'][0].get('message', 'GitHub returned an error'))
            if not (answer.get('data') or {}).get('user'):
                raise RuntimeError(f'GitHub user {LOGIN} was not found')
            return answer['data']['user']
        except urllib.error.HTTPError as e:
            if e.code < 500 or n == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if n == tries - 1:
                raise
        time.sleep(5 * (n + 1))


def streak(days, today):
    """Days in a row with a contribution. A quiet today doesn't break it, because the day isn't over."""
    day = today if days.get(today.isoformat()) else today - dt.timedelta(1)
    n = 0
    while days.get(day.isoformat()):
        n += 1
        day -= dt.timedelta(1)
    return n


def top_languages(repos, keep=4):
    """Share of code by language, over public repos that aren't forks or this profile."""
    size = {}
    for r in repos:
        if r['isFork'] or r['name'].lower() == LOGIN.lower():
            continue
        for e in r['languages']['edges']:
            size[e['node']['name']] = size.get(e['node']['name'], 0) + e['size']
    total = sum(size.values())
    ranked = sorted(size.items(), key=lambda kv: -kv[1])[:keep]
    return [(name, round(100 * s / total)) for name, s in ranked if round(100 * s / total) >= 1]


def collect(today):
    user = ask(PROFILE, login=LOGIN, after=None)
    years = user['contributionsCollection']['contributionYears']
    page = user['repositories']
    count, repos = page['totalCount'], page['nodes']
    while page['pageInfo']['hasNextPage']:
        page = ask(PROFILE, login=LOGIN, after=page['pageInfo']['endCursor'])['repositories']
        repos += page['nodes']
    commits, this_year, days = 0, 0, {}
    for y in sorted({*years, today.year}):
        c = ask(YEAR, login=LOGIN, **{'from': f'{y}-01-01T00:00:00Z', 'to': f'{y}-12-31T23:59:59Z'})['contributionsCollection']
        commits += c['totalCommitContributions']
        if y == today.year:
            this_year = c['contributionCalendar']['totalContributions']
        for w in c['contributionCalendar']['weeks']:
            for d in w['contributionDays']:
                if d['date'].startswith(str(y)):
                    days[d['date']] = d['contributionCount']
    return dict(repos=count, commits=commits, contributions=this_year, streak=streak(days, today), languages=top_languages(repos))


def main():
    if not os.environ.get('GITHUB_TOKEN'):
        sys.exit('GITHUB_TOKEN is missing. Run this from GitHub Actions, or set a token first.')
    stats = collect(dt.datetime.now(dt.timezone.utc).date())
    print(json.dumps(stats))
    for mode in THEMES:
        print('drew', os.path.basename(quests_card.card(mode, stats)))


if __name__ == '__main__':
    main()
