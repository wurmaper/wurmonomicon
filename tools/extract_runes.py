"""Reads all runes from the Wurm Unlimited server code and writes content/runes.json.

Usage: python extract_runes.py <folder com/wurmonline/server of the decompiled server>
"""
import json, os, re, sys

server = sys.argv[1]
read = lambda *p: open(os.path.join(server, *p), encoding='utf-8').read()
METALS = ['brass', 'bronze', 'tin', 'adamantine', 'glimmersteel', 'gold', 'silver', 'steel', 'copper', 'iron', 'lead', 'zinc', 'seryll']
GODS = ['Magranon', 'Fo', 'Vynora', 'Libila', 'Jackal', 'The Scavenger']  # 13 runes each, from id -128
SPELLS = {439: 'Mole Senses', 253: 'Sunder', 275: 'Charm Animal', 282: 'Morning Fog', 444: 'Reveal Creatures', 251: 'Mend', 419: 'Locate Soul',
          421: 'Light Token', 422: 'Goat Shape', 250: 'Refresh'}

found = {}
for n, item_class in re.findall(r'\(\(byte\)\((-\d+)\), new float\[\] \{ [^}]* \}, new byte\[\] \{ (\d) \}\)', read('items', 'FragmentUtilities.java')):
    found[int(n)] = {3: 'tools', 4: 'containers', 5: 'vehicles', 6: 'all'}[int(item_class)]
runes = []
for m in re.finditer(r'new RuneData\(\(byte\)\((-\d+)\)(.*?)runeDataMap\.put', read('items', 'RuneUtilities.java'), re.S):
    n = int(m[1])
    rune = {'metal': 'electrum', 'god': 'Fo'} if n == -50 else {'metal': METALS[(n + 128) % 13], 'god': GODS[(n + 128) // 13]}
    rune['effects'] = {k: round(float(v) * 100, 1) for k, v in re.findall(r'ModifierEffect\.(\w+), (-?[\d.]+)f', m[2])}
    spell = re.search(r'getSpell\((\d+)\)', m[2])
    if spell:
        rune['spell'] = SPELLS[int(spell[1])]
    rune['any'] = 'setAnyTarget(true)' in m[2]
    rune['archaeology'] = found.get(n, '')
    if rune.get('spell') == 'Mend':
        rune['any'] = True  # Wurm Online, patch notes of 16 August 2022
    runes.append(rune)
assert len(runes) == 79
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'runes.json'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('[\n' + ',\n'.join(json.dumps(r) for r in runes) + '\n]\n')
