"""Reads weapon values from Wurm Unlimited sources into content/weapons.json.
Usage: python extract_weapons.py <folder of com/wurmonline/server>"""
import glob, json, os, re, sys

SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content', 'weapons.json')
# id: name shown, page in the item list ('' = no page), group
NAMES = {3: ('small axe', 'small axe', 1), 90: ('large axe', 'axe', 1), 87: ('huge axe', 'huge axe', 1), 80: ('short sword', 'short sword', 1),
         21: ('longsword', 'longsword', 1), 81: ('two handed sword', 'two handed sword', 1), 291: ('small maul', 'small maul', 1),
         292: ('medium maul', 'maul', 1), 290: ('large maul', 'large maul', 1), 705: ('long spear', 'long spear', 1), 707: ('spear (metal)', 'spear', 1),
         706: ('halberd', 'halberd', 1), 710: ('staff (metal)', 'staff (steel)', 1), 711: ('staff (wooden)', 'staff (wooden)', 1),
         267: ('sickle', 'sickle', 1), 268: ('scythe', 'scythe', 1), 314: ('huge club', '', 1), 1115: ('crowbar', 'crowbar', 1),
         567: ('belaying pin', 'belaying pin', 1), 93: ('butchering knife', 'butchering knife', 1), 792: ('sacrificial knife', 'sacrificial knife', 1),
         8: ('carving knife', 'carving knife', 0), 7: ('hatchet', 'hatchet', 0), 20: ('pickaxe', 'pickaxe', 0), 25: ('shovel', 'shovel', 0),
         27: ('rake', 'rake', 0), 24: ('saw', 'saw', 0), 62: ('hammer', 'hammer', 0), 63: ('mallet', 'mallet', 0), 390: ('awl', 'awl', 0),
         392: ('leather knife', 'leather knife', 0), 394: ('scissors', 'scissors', 0), 22: ('plank', 'plank', 0), 23: ('shaft', 'shaft', 0),
         685: ('crude knife', 'crude knife', 0), 687: ('crude pickaxe', 'crude pickaxe', 0), 690: ('crude shovel', 'crude shovel', 0),
         1011: ('crude axe', 'crude axe', 0)}


def read(*path):
    with open(os.path.join(SRC, *path), encoding='utf-8') as f:
        return f.read()


skills = dict(re.findall(r'new SkillTemplate\((\d+), "([^"]+)"', read('skills', 'SkillSystem.java')))
items = {}
for path in glob.glob(os.path.join(SRC, 'items', 'ItemTemplateCreator*.java')):
    with open(path, encoding='utf-8') as f:
        for m in re.finditer(r'createItemTemplate\((\d+), (.*?)\);', f.read(), re.S):
            items[int(m[1])] = ' '.join(m[2].split())
out = []
for args in re.findall(r'new Weapon\(([^)]*)\)', read('combat', 'WeaponCreator.java')):
    v = [float(x.strip().rstrip('f')) for x in args.split(',')]
    if int(v[0]) not in NAMES:
        continue
    name, page, real = NAMES[int(v[0])]
    text = items[int(v[0])]
    types = {int(x) for x in re.search(r'new short\[\] \{([^}]*)\}', text)[1].split(',')}
    # ..., size x, y, z, skill, armour table, model, difficulty, grams, material
    m = re.search(r'(\d+), (\d+), (\d+), (-?\d+), (?:MiscConstants\.EMPTY_BYTE_PRIMITIVE_ARRAY|new byte\[0\]), "[^"]*", [\d.]+f, (\d+)', text)
    if 16 in types or v[0] == 706:
        kind = 'slash or pierce'
    elif v[0] == 1115:
        kind = 'crush or pierce'
    else:
        kind = 'slash' if 2 in types else 'pierce' if 13 in types else 'crush'
    out.append({'name': name, 'page': page, 'weapon': real, 'skill': skills.get(m[4], ''), 'hands': 2 if 84 in types else 1, 'type': kind,
                'metal': int(22 in types), 'base': v[1], 'speed': v[2], 'crit': round(v[3] * 20, 2), 'reach': int(v[4]),
                'parry': round(v[6] * 100), 'penalty': v[7], 'kg': int(m[5]) / 1000})
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('[\n' + ',\n'.join(json.dumps(w) for w in sorted(out, key=lambda w: w['name'])) + '\n]\n')
print(len(out), 'of', len(NAMES), 'weapons')
