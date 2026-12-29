"""Reads the combat rating of creatures from Wurm Unlimited sources into content/creatures.json.
Usage: python extract_creatures.py <folder of com/wurmonline/server>"""
import json, os, re, sys

with open(os.path.join(sys.argv[1], 'creatures', 'CreatureTemplateCreator.java'), encoding='utf-8') as f:
    src = f.read()
# People, guards and things that nobody hunts
SKIP = r'(?i)^(human|salesman|guard.*|spirit .*|.* tower guard|bartender|santa claus|evil santa|tormentor|guide|child|npc .*|wagon creature|weapon test dummy|fish|joe the stupe|easter bunny)$'
names = {int(i): n for i, n in re.findall(r'createCreatureTemplate\((\d+), "([^"]+)"', src)}
bodies = {m[1]: m[2] for m in re.finditer(r'void (create\w+)\([^)]*\)[^{\n]*\{(.*?)\n    \}', src, re.S)}
method = {}
for cond, name in re.findall(r'if \((id == \d+(?: \|\| id == \d+)*)\) \{\s*(create\w+)\(', src):
    for i in re.findall(r'\d+', cond):
        method[int(i)] = name
out, missing = [], []
for i, n in names.items():
    if re.match(SKIP, n):
        continue
    if i not in method:
        missing.append(n)
        continue
    m = re.search(r'setBaseCombatRating\(([\d.]+)f?\)', bodies[method[i]])
    out.append({'name': n, 'cr': float(m[1]) if m else 1.0})
out.sort(key=lambda c: (-c['cr'], c['name']))
with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content', 'creatures.json'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('[\n' + ',\n'.join(json.dumps(c) for c in out) + '\n]\n')
print(len(out), 'creatures; without a template method:', missing)
