"""Makes content/spells.json from the Wurm Unlimited server code.
Usage: python tools/extract_spells.py <folder com/wurmonline/server>"""
import glob, json, os, re, sys

src = sys.argv[1]
read = lambda *p: open(os.path.join(src, *p), encoding='utf-8', errors='ignore').read()
generator = read('spells', 'SpellGenerator.java')
classes = dict(re.findall(r'Spells\.(SPELL_\w+) = new (\w+)\(\)', read('spells', 'Spells.java')))
gods = {}
for god, spell in re.findall(r'\b(fo|magranon|vynora|libila)\.addSpell\(Spells\.(\w+)\)', generator):
    gods.setdefault(classes[spell], []).append(god.capitalize())
for spell in re.findall(r'Spells\.(\w+)', re.search(r'SPELLS_COMMON = \{(.*?)\}', generator)[1]):
    gods[classes[spell]] = ['All']
gods[classes['SPELL_STRONGWALL']] = ['Magranon']  # Libila has it on PvP servers only
out = []
for path in glob.glob(os.path.join(src, 'spells', '*.java')):
    name, text = os.path.basename(path)[:-5], read(path)
    m = re.search(r'super\("([^"]+)", \d+, (\d+), (\d+), (\d+), (\d+), (\d+)L', text)
    if m and name in gods:
        out.append(dict(name=m[1], gods=gods[name], time=int(m[2]), favor=int(m[3]), difficulty=int(m[4]), faith=int(m[5]),
                        cooldown=int(m[6]) // 1000, offensive='offensive = true' in text))
out.sort(key=lambda s: s['name'])
json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'content', 'spells.json'), 'w'), indent=1)
print(len(out), 'spells')
