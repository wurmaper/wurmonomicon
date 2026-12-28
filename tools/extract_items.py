"""Builds content/items.json from a decompiled Wurm Unlimited server.
Usage: python extract_items.py <path to .../com/wurmonline/server>"""
import glob, json, os, re, sys

SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'items.json')
SIZES = {1: 'tiny', 2: 'small', 4: 'large', 5: 'huge'}


def read(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        return f.read()


def calls(text, name):
    """Yields the argument list of every call name(...)."""
    for m in re.finditer(name + r'\(', text):
        args, cur, depth, quoted, i = [], '', 0, False, m.end()
        while True:
            c = text[i]
            if quoted:
                cur += c
                if c == '\\':
                    i += 1
                    cur += text[i]
                elif c == '"':
                    quoted = False
            elif c == '"':
                quoted = True
                cur += c
            elif c == ')' and depth == 0:
                args.append(cur.strip())
                break
            elif c == ',' and depth == 0:
                args.append(cur.strip())
                cur = ''
            else:
                depth += (c in '({[') - (c in ')}]')
                cur += c
            i += 1
        yield args


skills = {int(n): s for n, s in re.findall(r'new SkillTemplate\((\d+), "([^"]+)"', read(SRC + '/skills/SkillSystem.java'))}

materials = {int(n): 'wooden' if m.startswith('WOOD') else m.lower() for m, n in
             re.findall(r'MATERIAL_(\w+) = (\d+);', read(SRC + '/../shared/constants/ItemMaterials.java')) if m not in ('MAX', 'UNDEFINED')}

items = {}
for path in glob.glob(SRC + '/items/ItemTemplateCreator*.java'):
    for a in calls(read(path), 'createItemTemplate'):
        if not a[0].isdigit():
            continue
        size = 3
        if not a[1].startswith('"'):
            size = int(a.pop(1))
        name = json.loads(a[1])
        if size in SIZES:
            name = SIZES[size] + ' ' + name
        num = lambda s: float(re.sub(r'[fFLd]$', '', re.sub(r'\([a-z]+\)', '', s)))
        try:
            tool = int(num(a[16]))
            items[int(a[0])] = dict(name=name, difficulty=max(1, num(a[19])), kg=num(a[20]) / 1000, material=materials.get(int(num(a[21])), ''), tool=skills.get(tool, ''))
        except (ValueError, IndexError) as e:
            print('skipped', a[0], a[1], e)

def label(i):
    """'lump' alone says nothing, so lumps and sheets get their material."""
    if i not in items:
        return '?'
    it = items[i]
    return (it['material'] + ' ' + it['name']).strip() if it['name'] in ('lump', 'sheet') else it['name']


makes = {}
for a in calls(read(SRC + '/items/CreationEntryCreator.java'), r'create(?:Simple|Advanced|AdvancedMetalic)Entry'):
    if not all(x.isdigit() for x in a[:4]):
        continue
    skill, source, target, made = map(int, a[:4])
    category = next((x.split('.')[1] for x in a if x.startswith('CreationCategories.')), '')
    makes.setdefault(made, []).append((skill, source, target, category))

rows = []
for made, ways in makes.items():
    if made not in items or 'DO NOT USE' in items[made]['name'].upper():
        continue
    it, first = items[made], ways[0]
    seen = []
    for _, s, t, _ in ways:
        w = [label(s), label(t)]
        if w not in seen:
            seen.append(w)
    rows.append(dict(name=label(made), material=it['material'], difficulty=round(it['difficulty'], 1), kg=it['kg'], skill=skills.get(first[0], '?'),
                     skills=sorted({skills.get(w[0], '?') for w in ways}), tool=it['tool'], ways=seen, category=first[3].replace('_', ' ').lower()))
names = [r['name'] for r in rows]
for r in rows:
    if names.count(r['name']) > 1:
        r['name'] += ' (%s)' % r['material']
rows.sort(key=lambda r: (r['name'], r['difficulty']))
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(rows, f, ensure_ascii=False, indent=0)
print(len(items), 'templates,', len(rows), 'craftable items')
