"""Builds the Wurmonomicon site. Usage: py build.py  -> open docs/index.html"""
import hashlib, html, json, math, os, re, shutil

import channeling
import runes

ROOT = os.path.dirname(os.path.abspath(__file__))
# file name: categories shown at the bottom of the article
ARTICLES = {'index': [], 'skillgain': ['Mechanics'], 'repairing': ['Mechanics', 'Skills'], 'meditation': ['Mechanics'], 'special-tiles': ['Mechanics'],
            'meditation-questions': ['Mechanics'], 'meditation-messages': ['Mechanics'], 'beehives': ['Mechanics'], 'flowers': ['Mechanics'], 'weapons': ['Mechanics', 'Items'], 'bloodthirst': ['Spells', 'Mechanics'], 'sorcery': ['Spells', 'Mechanics'], 'channeling': ['Spells', 'Skills', 'Mechanics'], 'runes': ['Mechanics', 'Runes'], 'items': ['Items']}

LABELS = {'wo': 'Confirmed on WO', 'code': 'WU code', 'open': 'Unverified'}
# Percent of rolls that give skill; simulated with the roll formula from the skillgain article.
SG_DIFF = [1, 10, 20, 30, 40, 50, 60, 70, 80, 90]
SG = {10: [62, 51, 37, 24, 13, 6, 2, 1, 0, 0], 20: [53, 48, 41, 32, 22, 12, 6, 2, 1, 0], 30: [52, 53, 49, 41, 32, 21, 11, 5, 2, 0],
      40: [44, 50, 52, 49, 41, 31, 20, 11, 4, 1], 50: [32, 42, 50, 52, 49, 41, 31, 19, 10, 4], 60: [19, 29, 40, 49, 52, 49, 41, 30, 18, 8],
      70: [9, 17, 27, 38, 47, 51, 49, 42, 30, 17], 80: [4, 7, 15, 24, 35, 45, 50, 50, 41, 29], 90: [1, 3, 7, 13, 22, 32, 43, 50, 50, 41],
      99: [0, 1, 3, 6, 11, 20, 31, 42, 49, 49]}


def read(*path):
    with open(os.path.join(ROOT, *path), encoding='utf-8') as f:
        return f.read()


def write(name, text):
    with open(os.path.join(ROOT, 'docs', name), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(\w+)\*', r'<i>\1</i>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'<a href="red:">', '<a class="red" title="This page does not exist yet">', t)
    return re.sub(r'\[(wo|code|open)\]', lambda m: '<span class="tag %s">%s</span>' % (m[1], LABELS[m[1]]), t)


def plain(t):
    t = re.sub(r'\{ref:[^}]*\}', '', t)
    t = re.sub(r'\[(wo|code|open)\]', '', t)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    return re.sub(r'[*`|>]|^#+ |-{3,}', ' ', t)


def cap(t):
    return t[:1].upper() + t[1:]


def wiki(text, urls):
    """[[Page]] and [[Page|text]]; pages that do not exist yet become red links."""
    def one(m):
        page, label = m[1], m[2] or m[1]
        return '[%s](%s)' % (label, urls.get(page.lower(), 'red:'))
    return re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', one, text)


def footnotes(body):
    refs = []

    def one(m):
        if m[1] not in refs:
            refs.append(m[1])
        n = refs.index(m[1]) + 1
        return '<sup><a href="#ref-%d">[%d]</a></sup>' % (n, n)
    body = re.sub(r'\{ref:([^}]*)\}', one, body)
    if refs:
        body += '\n<h2 id="references">References</h2>\n<ol class="refs">%s</ol>' % ''.join('<li id="ref-%d">%s</li>' % (i + 1, r) for i, r in enumerate(refs))
    return body, bool(refs)


def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def table(lines):
    rows = [[c.strip() for c in l.strip('|').split('|')] for l in lines if not re.match(r'^\|[-|]+\|$', l)]
    row = lambda cells, tag: '<tr>' + ''.join('<%s>%s</%s>' % (tag, inline(c), tag) for c in cells) + '</tr>'
    return '<div class="scroll"><table><thead>%s</thead><tbody>%s</tbody></table></div>' % (row(rows[0], 'th'), ''.join(row(r, 'td') for r in rows[1:]))


def convert(text):
    """Small Markdown subset: headings, paragraphs, lists, tables, > summary, a line with only a label."""
    out, toc, title = [], [], ''
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = block.split('\n')
        if lines[0].startswith('# '):
            title = lines[0][2:]
            out.append('<h1>%s</h1>' % inline(title))
            lines = lines[1:]
            if not lines:
                continue
        if lines[0].startswith('> '):
            out.append('<p class="lead">%s</p>' % inline(lines[0][2:]))
        elif lines[0].startswith('## '):
            t = lines[0][3:]
            toc.append((slug(t), t))
            out.append('<h2 id="%s">%s</h2>' % (slug(t), inline(t)))
        elif lines[0].startswith('|'):
            out.append(table(lines))
        elif lines[0].startswith('- '):
            out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % inline(l[2:]) for l in lines))
        elif re.match(r'^`[^`]+`$', block):
            out.append('<p class="formula">%s</p>' % inline(block))
        else:
            out.append('<p>%s</p>' % inline(' '.join(lines)))
    return title, '\n'.join(out), toc


def skillgain_table():
    head = '| Effective skill | ' + ' | '.join('Diff. %d' % d for d in SG_DIFF) + ' |\n|---|'
    rows = ['| %d | ' % s + ' | '.join('**%d**' % v if v >= max(r) - 1 else str(v) for v in r) + ' |' for s, r in SG.items()]
    return '\n'.join([head] + rows)


CROPS = {'barley': 20, 'wheat': 30, 'rye': 10, 'oat': 15, 'corn': 40, 'pumpkin': 15, 'potato': 4, 'cotton': 7, 'wemp': 10, 'garlic': 70, 'onion': 60, 'reed': 20, 'rice': 80, 'strawberries': 60, 'carrots': 25, 'cabbage': 35, 'tomatoes': 45, 'sugar beet': 85, 'lettuce': 55, 'peas': 65, 'cucumber': 15}


def crop_table():
    return '| Crop | Difficulty |\n|---|---|\n' + '\n'.join('| %s | %d |' % (cap(n), d) for d, n in sorted((d, n) for n, d in CROPS.items()))


def hive_table():
    return '| QL of the hive | Tiles in each direction | Area |\n|---|---|---|\n' + '\n'.join(
        '| %s | %d | %d × %d |' % (n * n if n == 10 else '%d to %d' % (n * n, (n + 1) ** 2 - 1), n, 2 * n + 1, 2 * n + 1) for n in range(1, 11))


def hive_map():
    """Drawing of the area covered by a 56 QL hive; put in after the text is converted."""
    size, n, reach = 16, 19, 7
    mid = n // 2
    cells = ''.join('<rect x="%d" y="%d" width="%d" height="%d" class="%s"/>' % (x * size, y * size, size, size,
                    'hive' if x == y == mid else 'in' if max(abs(x - mid), abs(y - mid)) <= reach else 'out') for y in range(n) for x in range(n))
    return ('<figure><svg class="map" viewBox="0 0 %d %d" role="img" aria-label="Square of 15 by 15 tiles with the hive in the middle tile">%s</svg>'
            '<figcaption>Range of a hive of 56 QL. The dark tile is the hive.</figcaption></figure>') % (n * size, n * size, cells)


def far_map():
    """Drawing of the 5 x 5 area and the four far points; put in after the text is converted."""
    size, n, far = 10, 45, 20
    mid = n // 2
    parts = []
    for y in range(n):
        for x in range(n):
            dx, dy = x - mid, y - mid
            kind = ('hive' if dx == dy == 0 else 'in' if max(abs(dx), abs(dy)) <= 2
                    else 'far' if (abs(dx), abs(dy)) in ((far, 0), (0, far)) else 'out')
            parts.append('<rect x="%d" y="%d" width="%d" height="%d" class="%s"/>' % (x * size, y * size, size, size, kind))
    for name, dx, dy in (('N', 0, -1), ('S', 0, 1), ('W', -1, 0), ('E', 1, 0)):
        a, b = 3, far - 1
        c = (mid + .5) * size
        parts.append('<line x1="%g" y1="%g" x2="%g" y2="%g"/>' % (c + dx * a * size, c + dy * a * size, c + dx * b * size, c + dy * b * size))
        parts.append('<text x="%g" y="%g">%s</text>' % (c + dx * far * size + (22 if dy else 0), c + dy * far * size + (5 if dy else -12), name))
        parts.append('<text x="%g" y="%g">20</text>' % (c + dx * 11 * size + (18 if dy else 0), c + dy * 11 * size + (5 if dy else -10)))
    return ('<figure><svg class="map far-map" viewBox="0 0 %d %d" role="img" aria-label="You in the middle of an area of 5 by 5 tiles, '
            'and four single tiles 20 tiles away to the north, south, west and east">%s</svg><figcaption>Dark: your tile. Yellow: the near area. '
            'Blue: the four far points.</figcaption></figure>') % (n * size, n * size, ''.join(parts))


# damage, swing time, damage to hostile creatures, extra poison wound
METALS = {'Iron': (1, 1, 1, 0), 'Steel': (1, 1, 1, 0), 'Adamantine': (1.1, 1, 1, 0), 'Glimmersteel': (1, .9, 1, 0), 'Seryll': (1.05, .95, 1, 0),
          'Silver': (1, 1, 1.1, 0), 'Empyrean': (1, 1, 1.075, 0), 'Electrum': (1, 1.025, 1.05, 0), 'Gold': (.975, 1.05, 1, 0), 'Brass': (.99, 1, 1, 0), 'Bronze': (.985, 1, 1, 0),
          'Tin': (.925, .96, 1, 0), 'Zinc': (.9, .95, 1, 0), 'Copper': (.65, 1, 1, .3), 'Lead': (.5, 1, 1, .75)}


# how fast the weapon itself wears down
WEAR = {'Steel': .8, 'Adamantine': .4, 'Glimmersteel': .6, 'Seryll': .5, 'Silver': 1.025, 'Electrum': .9, 'Gold': 1.2, 'Brass': .95, 'Bronze': .9,
        'Tin': 1.2, 'Zinc': 1.25, 'Copper': 1.15, 'Lead': 1.3}
PARRY = {'Empyrean': 1.05, 'Silver': .975, 'Tin': .95}


def weapon_materials():
    def gain(speed, m):
        time = lambda k: max(3, speed * k * .91 + .5)
        return (m[0] * m[2] * (1 + m[3]) / time(m[1]) * time(1) - 1) * 100
    sign = lambda v: '0' if abs(v) < .05 else ('%+.1f%%' % v).replace('-', '\u2212').replace('.0%', '%')
    rows = ['| %s | ' % ('[open] Empyrean' if n == 'Empyrean' else n) + ' | '.join([sign((m[0] - 1) * 100), sign((m[1] - 1) * 100), sign((m[2] - 1) * 100)] + [sign(gain(s, m)) for s in (3, 4, 6)] + ['?' if n == 'Empyrean' else sign((WEAR.get(n, 1) - 1) * 100), sign((PARRY.get(n, 1) - 1) * 100)]) + ' |' for n, m in METALS.items()]
    return '| Material | Damage | Base swing time | Damage to hostile creatures | Small axe | Large axe | Huge axe | Wear | Parrying |\n|---|---|---|---|---|---|---|---|---|\n' + '\n'.join(rows)


HIT = 1000 * (.9 * 1.1 * .75 + 2.4 * .99)  # damage for 1 point of base damage at QL 90 and 30 body strength


def best_setups():
    """Best metal and damage enchant for each weapon at QL 90, skill 90 and 30 body strength, against a hostile creature."""
    def dps(w, m, woa):
        time = (w['speed'] * m[1] * .91 + .5 - .5 * woa / 100) * (.9 if w['hands'] == 2 else 1)
        return HIT * w['base'] * m[0] * m[2] * (1 + m[3]) * 1.05 / max(3, time)
    rows = []
    for w in json.loads(read('content', 'weapons.json')):
        if not w['weapon']:
            continue
        cells = []
        for woa in (0, 100):
            top = 0
            for n, m in (METALS if w['metal'] else {'any': METALS['Iron']}).items():
                if dps(w, m, woa) > top + 1e-6:
                    top, name = dps(w, m, woa), n
            cells += [name, '{:,.0f}'.format(top)]
        # Bloodthirst: QL/100 x power/30000
        rows.append((-top, '| %s | %d | %s | **%s** |' % (cap(w['name']), w['hands'], ' | '.join(cells), '{:,.0f}'.format(top * 1.3))))
    return ('| Weapon | Hands | Best metal, no WoA | DPS | Best metal, WoA 100 | DPS | With Bloodthirst 10,000 too |\n|---|---|---|---|---|---|---|\n'
            + '\n'.join(r for _, r in sorted(rows)))


def bt_creatures():
    num = lambda v: '%g' % round(v, 1)
    rows = ['| %s | %s | %s to %s | %s |' % (cap(c['name']), num(c['cr']), num(c['cr'] * .9), num(c['cr'] * 1.4), '{:,}'.format(math.ceil(9000 / (c['cr'] * 1.2) - 1e-9)))
            for c in json.loads(read('content', 'creatures.json')) if c['name'] != 'Zombie']
    return '| Creature | Rating | Power per kill | Kills from 1,000 to 10,000 |\n|---|---|---|---|\n' + '\n'.join(rows)


def bt_bonus():
    rows = ['| {:,} | '.format(p) + ' | '.join('+%.1f%%' % (q * p / 30000) for q in (70, 80, 90, 100)) + ' | %g%% |' % (p / 1000) for p in (100, 1000, 2500, 5000, 7500, 10000)]
    return '| Power | 70 QL | 80 QL | 90 QL | 100 QL | Chance of infection |\n|---|---|---|---|---|---|\n' + '\n'.join(rows)


def fast_table():
    def need(speed, skill):
        v = math.ceil(max(0, speed * (1 - skill / 1000) + .5 - 3) / .5 * 100 - 1e-6)
        return 'all' if v > 100 else 'up to %d' % v if v else '**none**'
    rows = [('Base speed 2: butchering and sacrificial knife', 2), ('Base speed 3: small axe, short sword, small maul, sickle, crowbar', 3),
            ('The same weapons in glimmersteel', 2.7), ('Base speed 4: large axe, longsword, metal staff', 4), ('The same weapons in glimmersteel', 3.6)]
    return '| Weapon | Skill 50 | Skill 70 | Skill 90 | Skill 100 |\n|---|---|---|---|---|\n' + '\n'.join(
        '| %s | ' % n + ' | '.join(need(v, s) for s in (50, 70, 90, 100)) + ' |' for n, v in rows)


def yield_table():
    points = [0, 250, 750, 1250, 2297]
    rows = ['| %d | ' % f + ' | '.join(str(int(f / 15 + int(p / (100 - f / 15) / 1.5))) for p in points) + ' |' for f in (30, 50, 70, 90, 100)]
    return '| Farming | ' + ' | '.join('%d points' % p for p in points) + ' |\n' + '|---' * 6 + '|\n' + '\n'.join(rows)


def meditation(kind):
    data = json.loads(read('content', 'meditation.json'))
    out = []
    if kind == 'messages':
        for name, texts in [('General list', data['waiting']['Any'])] + [('Path of ' + p, data['waiting'][p]) for p in data['paths']]:
            out.append('## %s\n\n%s' % (name, '\n'.join('- ' + t.strip() for t in texts)))
    else:
        for p, questions in data['paths'].items():
            rows = ['| %d | %s | **%s** | %s |' % (q['level'], q['question'], q['answers'][q['correct']].strip(),
                    ' / '.join(a.strip() for n, a in enumerate(q['answers']) if n != q['correct'])) for q in questions]
            out.append('## Path of %s\n\n| Level | Question | Answer | Wrong answers |\n|---|---|---|---|\n%s' % (p, '\n'.join(rows)))
    return '\n\n'.join(out)


def item_link(i):
    return '[[%s]]' % cap(i['name'])


def item_page(i, by_name, uses):
    name, skill = i['name'], ' or '.join('[[%s]]' % skill_title(s, by_name) for s in i['skills'])
    ways = '\n'.join('| ' + ' | '.join('[[%s]]' % cap(x) if x in by_name else x for x in w) + ' |' for w in i['ways'])
    t = ['# ' + cap(name), '[code] **%s** is a craftable item, made with %s.' % (cap(name), skill),
         '## Creation', 'Combine these two items to start. Larger items then ask for more materials, which are not listed here yet.',
         '| Use | On |\n|---|---|\n' + ways]
    if name in uses:
        t += ['## Used to make', '\n'.join('- [[%s]]' % cap(u) for u in sorted(uses[name]))]
    t += runes.item_part(i)
    if name.startswith('rune of'):
        t.append('This is one of 66 runes you can make. See [[Runes]] for all of them.')
    t += ['## Improving and repairing', 'Improving uses %s. [[Repairing]] rolls against difficulty %g.' % ('the creation skill, ' + skill if len(i['skills']) == 1 else 'a creation skill', i['difficulty'])]
    box = [('Difficulty', '%g' % i['difficulty']), ('Weight', '%g kg' % i['kg']), ('Material', i['material']), ('Creation skill', skill)]
    if i['tool']:
        box.append(('Used with skill', '[[%s]]' % skill_title(i['tool'], by_name)))
    return '\n\n'.join(t), box


def skill_title(s, by_name):
    return s + ' (skill)' if s.lower() in by_name else s


def item_rows(items):
    return '| Item | Difficulty | Weight (kg) |\n|---|---|---|\n' + '\n'.join('| %s | %g | %g |' % (item_link(i), i['difficulty'], i['kg']) for i in sorted(items, key=lambda i: (i['difficulty'], i['name'])))


def rune_marks():
    return (('{RUNE_TABLE}', runes.big_table), ('{RUNE_TOOLS}', runes.tool_table), ('{RUNE_EFFECTS}', runes.effect_table),
            ('{SCAVENGER_TABLE}', runes.scavenger_table), ('{VEIN_TABLE}', runes.vein_table))


def main():
    items = json.loads(read('content', 'items.json'))
    by_name = {i['name'].lower(): i for i in items}
    uses, cats = {}, {}
    for i in items:
        i['url'] = 'item-%s.html' % slug(i['name'])
        cats.setdefault(cap(i['category']), []).append(i)
        for w in i['ways']:
            for x in w:
                if x != i['name']:
                    uses.setdefault(x, set()).add(i['name'])
    skills = sorted({s for i in items for s in i['skills'] + [i['tool']] if s})

    pages = []  # file, title, text, infobox, categories
    for name, c in ARTICLES.items():
        text = read('content', name + '.md').replace('{ITEMS}', str(len(items))).replace('{SKILLS}', str(len(skills)))
        for mark, make in (('{CROP_TABLE}', crop_table), ('{HIVE_TABLE}', hive_table), ('{YIELD_TABLE}', yield_table), ('{WEAPON_MATERIALS}', weapon_materials), ('{FAST_WEAPONS}', fast_table), ('{BEST_SETUPS}', best_setups), ('{BT_CREATURES}', bt_creatures), ('{BT_BONUS}', bt_bonus), ('{CHANNEL_TABLE}', channeling.spell_table), ('{CHANNEL_GODS}', channeling.god_table), *rune_marks(),
                           ('{MED_QUESTIONS}', lambda: meditation('questions')), ('{MED_MESSAGES}', lambda: meditation('messages'))):
            if mark in text:
                text = text.replace(mark, make())
        pages.append([name + '.html', re.match('# (.+)', text)[1], text, [], c])
    known = {p[1].lower() for p in pages}
    for s in skills:
        if s.lower() in known:
            continue
        made, used = [i for i in items if s in i['skills']], [i for i in items if i['tool'] == s]
        t = ['# ' + skill_title(s, by_name), '[code] **%s** is a skill. This page is generated from item data; nobody has written an article yet.' % s]
        if made:
            t += ['## Items made with this skill', 'The easiest come first. See [[Skillgain]] for the difficulty to look for.', item_rows(made)]
        if used:
            t += ['## Items used with this skill', item_rows(used)]
        pages.append(['skill-%s.html' % slug(s), skill_title(s, by_name), '\n\n'.join(t), [], ['Skills']])
    for i in items:
        text, box = item_page(i, by_name, uses)
        pages.append([i['url'], cap(i['name']), text, box, ['Items', cap(i['category'])]])
    for r in runes.RUNES:
        text, box = runes.rune_page(r)
        pages.append(['rune-%s-%s.html' % (r['metal'], slug(r['god'])), runes.name(r), text, box, ['Runes']])
    for c, members in list(cats.items()):
        pages.append(['category-%s.html' % slug(c), 'Category: ' + c, '# Category: %s\n\n%s' % (c, item_rows(members)), [], ['Items']])
    for c in ('Mechanics', 'Spells', 'Runes', 'Skills', 'Items'):
        members = [p[1] for p in pages if c in p[4] and (c != 'Items' or p[0].startswith('category-') or p[0] == 'items.html')]
        pages.append(['category-%s.html' % slug(c), 'Category: ' + c, '# Category: %s\n\n%s' % (c, '\n'.join('- [[%s]]' % m for m in sorted(members))), [], []])
    letters = {}
    for p in pages:
        if not p[0].startswith('category-'):
            letters.setdefault(p[1][0].upper(), []).append(p[1])
    pages.append(['all-pages.html', 'All pages', '# All pages\n\n' + '\n\n'.join('## %s\n\n%s' % (l, '\n'.join('- [[%s]]' % t for t in sorted(letters[l]))) for l in sorted(letters)), [], []])

    urls = {p[1].lower(): p[0] for p in pages}
    assert len(urls) == len(pages) == len({p[0] for p in pages}), 'two pages share a name'

    site = os.path.join(ROOT, 'docs')
    shutil.copytree(os.path.join(ROOT, 'assets'), site, dirs_exist_ok=True)
    for f in os.listdir(site):  # pages that no longer exist
        if f.endswith('.html') and f not in urls.values():
            os.remove(os.path.join(site, f))
    # new address for scripts and styles whenever they change, so browsers do not show old copies
    version = hashlib.md5(''.join(read(d, f) for d in ('assets', 'content') for f in sorted(os.listdir(os.path.join(ROOT, d)))).encode()).hexdigest()[:8]
    layout, search = read('layout.html').replace('{V}', version), []
    for file, title, text, box, categories in pages:
        text = wiki(text, urls)
        if file[:-5] in ARTICLES:
            for part in re.split(r'\n(?=## )', text.replace('{SKILLGAIN_TABLE}', '').replace('{ITEM_TABLE}', '').replace('{HIVE_MAP}', '').replace('{FAR_MAP}', '').replace('{WEAPON_TABLE}', '')):
                h = re.match(r'## (.+)', part)
                search.append([title, h[1] if h else '', file + ('#' + slug(h[1]) if h else ''), ' '.join(plain(part).split())])
        elif file.startswith('skill-'):
            search.append([title, '', file, 'Skill'])
        elif file.startswith('rune-'):
            search.append([title, '', file, dict(box)['Effect']])
        _, body, toc = convert(text.replace('{SKILLGAIN_TABLE}', skillgain_table()))
        body, refs = footnotes(body)
        if refs:
            toc.append(('references', 'References'))
        body = body.replace('<p>{ITEM_TABLE}</p>', read('item_table.html') if file == 'items.html' else '')
        body = body.replace('<p>{HIVE_MAP}</p>', hive_map()).replace('<p>{FAR_MAP}</p>', far_map())
        body = body.replace('<p>{WEAPON_TABLE}</p>', read('weapon_table.html') if file == 'weapons.html' else '')
        if file == 'all-pages.html':
            body = '<div class="columns">' + body + '</div>'
        elif len(toc) > 3 and file != 'index.html':
            contents = '<details class="toc" open><summary>Contents</summary><ol>%s</ol></details>' % ''.join('<li><a href="#%s">%s</a></li>' % t for t in toc)
            body = body.replace('<h2', contents + '\n<h2', 1)
        if box:
            rows = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (k, inline(wiki(v, urls))) for k, v in box if v)
            body = body.replace('</h1>', '</h1>\n<table class="infobox"><caption>%s</caption>%s</table>' % (title, rows), 1)
        if categories:
            body += '\n<p class="cats">Categories: %s</p>' % ' | '.join('<a href="category-%s.html">%s</a>' % (slug(c), c) for c in categories)
        page = title if file == 'index.html' else title + ' - Wurmonomicon'
        write(file, layout.replace('{TITLE}', page).replace('{BODY}', body).replace('href="%s"' % file, 'href="%s" aria-current="page"' % file))
    dump = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
    weapons = json.loads(read('content', 'weapons.json'))
    for w in weapons:
        w['url'] = by_name[w.pop('page')]['url'] if w['page'] else ''
    write('data.js', 'var PAGES=%s;\nvar ITEMS=%s;\nvar WEAPONS=%s;\nvar METALS=%s;\n' % (dump(search), dump(items), dump(weapons), dump(METALS)))
    write('.nojekyll', '')
    print('built', len(pages), 'pages')


main()
