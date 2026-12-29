"""Builds the rune pages and the "Useful runes" part of item pages from content/runes.json."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
RUNES = json.load(open(os.path.join(ROOT, 'content', 'runes.json'), encoding='utf-8'))
GODS = ['Magranon', 'Fo', 'Vynora', 'Libila', 'Jackal', 'The Scavenger']
METALS = ['iron', 'steel', 'copper', 'tin', 'lead', 'zinc', 'gold', 'silver', 'brass', 'bronze', 'electrum', 'adamantine', 'glimmersteel', 'seryll']
JUL26 = '{ref:Official patch notes of Wurm Online, 23 July 2026.}'

# short name, what it does, what it is good for
EFFECTS = {
    'ENCH_USESPEED': ('Usage speed', '[code] Actions with the item get shorter. The time is divided by 1.05 or 1.10, so 10%% means 9%% less time. When you mine a cave wall or an ore vein, only a part of the time gets shorter, see [[Runes]]. Felling trees and swinging a weapon do not get faster at all.', 'Tools you use for many short actions: digging, crafting, improving, butchering, tending fields. For training a skill it helps less, because a longer action gives more skill.'),
    'ENCH_RESGATHERED': ('Gathered QL', '[code] The QL of what you gather with the item is multiplied by 1.05 or 1.10. This works for mining, digging, felling trees, butchering, shearing, picking sprouts and flowers, cutting grass, harvesting trees, bushes and trellises, and grain cut with a scythe.\n\n[wo] In mining and woodcutting the result cannot get above your skill level this way.{ref:Official patch notes of Wurm Online, 29 December 2020.}', 'The pickaxe, hatchet, shovel, sickle, scissors and butchering knife.'),
    'ENCH_SKILLCHECKBONUS': ('Skill checks', '[wo] Your effective skill rises by 5%% or 10%% of what is missing to 100.{ref:Official patch notes of Wurm Online, 20 September 2018.} With an effective skill of 30, a rune of 10%% gives +7. With 90 it gives only +1.', 'Tools you use with a low skill, for better rolls. Your real skill stays the same. For training it can help or harm, because it moves your rolls up, see [[Skillgain]].'),
    'ENCH_FARMYIELD': ('Farm yield', '[code] A chance of 5%% or 10%% for something extra:\n\n- Tending a field with a rake: 100 more harvest points and one more tending counted, up to the usual limit of 5.\n- Harvesting trees, bushes and trellises with a sickle, milking with a bucket, and picking grubs: one more item.', 'The rake and the sickle, and the bucket you use for milking. See [[Beehives and farming]] for what harvest points do.'),
    'ENCH_VEHCSPEED': ('Vehicle speed', '[code] The top speed of the vehicle itself rises by this much. This is not the same as the final speed, which also depends on animals or wind.', 'Carts, wagons, transporters and boats. The [vehicle speed calculator](https://wurmaper.github.io/wurm-vehicle-max-speed-calculator/) shows what it changes for vehicles pulled by animals.'),
    'ENCH_WIND': ('Wind effect', '[code] The wind has a stronger effect on the boat, by this percentage.', 'Sailing boats. It does nothing for carts and wagons.'),
    'ENCH_VOLUME': ('Volume', '[code] The space inside changes by this percentage.\n\n[wo] The rune can only be added or removed while the container is empty and not inside something else.{ref:Official patch notes of Wurm Online, 15 June 2022.}', 'More volume: chests, barrels, backpacks and other containers. Less volume has no real use.'),
    'ENCH_INTERNAL_DECAY': ('Decay of contents', '[code] Things inside the container decay more slowly.', 'Containers for food and other things that rot.'),
    'ENCH_SIZE': ('Size', '[code] The item gets larger or smaller, on every side.\n\n[wo] The rune can only be added or removed while the item is empty and not inside something else.{ref:Official patch notes of Wurm Online, 15 June 2022.}', 'Smaller: an item that has to fit into a container. Larger: mostly looks, but a larger container also has more room.'),
    'ENCH_WEIGHT': ('Weight', '[code] The item weighs less by this percentage.', 'Things you carry all day: armour, weapons, tools, backpacks.'),
    'ENCH_DAMAGETAKEN': ('Damage taken', '[wo] The item takes less damage from use. Damage from decay does not count.' + JUL26, 'Things that wear down quickly: weapons, shields, armour, and tools you use all day.'),
    'ENCH_DECAY': ('Decay', '[wo] The item takes less damage from decay. Until July 2026 a bug made it do the opposite.' + JUL26, 'Things that stand outside or that you rarely use.'),
    'ENCH_REPAIRQL': ('Repair loss', '[code] The item loses less QL when you repair it. The loss is multiplied by 0.95 or 0.90, see [[Repairing]].', 'Good items that you repair often, such as weapons, armour and expensive tools.'),
    'ENCH_IMPQL': ('Improving gain', '[code] Every successful improve of this item adds more QL.', 'An item you want to bring from low to high QL. Later you can replace the rune.'),
    'ENCH_IMPPERCENT': ('Improving chance', '[code] You can improve the item slightly above the usual limit for your skill, and improving works a little better near that limit. Normally the limit is your skill plus 23%% of what is missing to 100. A rune of 10%% makes that 25.4%%.', 'The last steps to a very high QL. With a skill of 90 the limit rises by only 0.2 QL.'),
    'ENCH_RARITYIMP': ('Rarity chance', '[code] It multiplies the chance that a rare moment while improving makes the item rare. The usual 20%% becomes 21%% with a rune of 5%%, and 22%% with 10%%. The rare moment itself does not come more often.', 'Items you improve again and again in the hope for rarity. The gain is small.'),
    'ENCH_ENCHANTABILITY': ('Enchant success', '[wo] Casts on this item get easier. Since August 2022 the rune lowers the difficulty of the cast.{ref:Official patch notes of Wurm Online, 16 August 2022.}', 'An item that is about to get enchants. Cast first, then replace the rune with one for daily use.'),
    'ENCH_SHATTERRES': ('Shatter resistance', '[code] The item is less likely to be damaged or destroyed by a bad cast.', 'Enchanting an item you do not want to lose, such as a rare one.'),
    'ENCH_ENCHRETENTION': ('Enchant retention', '[code] Enchants on the item lose power more slowly, by about this percentage.', 'Tools with strong enchants. Rarity does much more: a rare item keeps enchants 5 times as long, a supreme one 10 times, a fantastic one 15 times.'),
    'ENCH_FUELUSE': ('Fuel use', '[code] A chance of 5%% or 10%% that no fuel is burned at each step, so the fuel lasts longer.\n\n[wo] It works for fireplaces since March 2026. Before that it burned more.{ref:Official patch notes of Wurm Online, 10 March 2026.}', 'Forges, ovens, kilns, smelters and lamps.'),
    'ENCH_GLOW': ('Glow', '[code] The item gives light. It cannot be put on lamps, forges and ovens.', 'Having light without holding a lamp: put it on something you always carry.'),
    'SINGLE_COLOR': ('Random colour', '[wo] Gives the item a random colour. The colour is set when the rune is made, and you can see it when you examine the rune.{ref:Official patch notes of Wurm Online, 2019.}', 'Colouring without dye.'),
    'SINGLE_CHANGE_AGE': ('Younger creature', '[wo] Makes one creature younger. It does not work on pregnant creatures.{ref:Official patch notes of Wurm Online, 5 July 2018.}', 'Keeping a good breeding animal alive for longer.'),
}
EFFECTS = {k: tuple(t.replace('%%', '%') for t in v) for k, v in EFFECTS.items()}
SPELLS = {'Mole Senses': 'Shows ores and the depth of the rock around you.', 'Sunder': 'Damages an item.', 'Charm Animal': 'Makes a tameable animal your companion.',
          'Morning Fog': 'Protects from thorns and lava.', 'Reveal Creatures': 'Shows creatures nearby.', 'Mend': 'Removes damage from an item and takes some QL for it.',
          'Locate Soul': 'Finds a player or corpses.', 'Light Token': 'Makes a small item that gives bright light.', 'Goat Shape': 'Makes climbing easier.', 'Refresh': 'Refills stamina. You cannot use it while moving.'}
SOURCE = {'wood': ('rift wood', 'Fine carpentry'), 'metal': ('rift crystal', 'Jewelry smithing'), 'other': ('rift stone shard', 'Stone cutting')}
FOUND = {'all': 'every kind of item', 'tools': 'tools', 'containers': 'containers', 'vehicles': 'vehicles'}

# item: effects in order of use, and one sentence about them
U, G, S, F = 'ENCH_USESPEED', 'ENCH_RESGATHERED', 'ENCH_SKILLCHECKBONUS', 'ENCH_FARMYIELD'
ADVICE = {}
def advise(names, effects, note=''):
    for n in names.split(', '):
        ADVICE[n] = (effects, note)
advise('pickaxe', [G, U, S], 'Gathered QL comes first for ore. Usage speed is best for levelling and surface mining. On cave walls and ore veins it saves less time the better your skill is.')
advise('shovel', [U, G, S], 'Usage speed for levelling and paving. Gathered QL only matters if you need good clay, sand or tar.')
advise('dredge', [U, G, S], 'Gathered QL matters if you need good clay or sand.')
advise('hatchet', [G, U, S], 'Gathered QL raises the QL of the logs when you fell trees. Usage speed does not make felling faster, only crafting such as kindling and planks.')
advise('rake', [F, U, S], 'Farm yield can add harvest points when you tend a field. Usage speed makes tending faster.')
advise('sickle', [F, G, U], 'Farm yield can give one more item from trees, bushes and trellises.')
advise('scythe', [G, S], 'Gathered QL raises the QL of grain. In the code of Wurm Unlimited the time of a harvest ignores usage speed.')
advise('butchering knife', [G, U, S], 'Gathered QL raises the QL of meat and other parts, but never above the QL of the corpse.')
advise('scissors', [G, U, S], 'Gathered QL raises the QL of wool.')
advise('carving knife, saw', [U, S], 'Usage speed makes crafting faster. Skill checks help to make things while your skill is still low.')
advise('hammer, mallet, file, awl, leather knife, needle (iron), needle (copper), clay shaper, spatula, whetstone, pliers, rope tool, spindle, mortar and pestle', [U, S], 'Usage speed makes crafting and improving faster. Skill checks give better rolls with a low skill.')
advise('stone chisel, metal brush', [U, S], 'Usage speed makes improving, and identifying fragments in archaeology, faster. Skill checks give better rolls with a low skill.')
advise('trowel', [S, U], 'Skill checks help to find fragments in archaeology and to make things from mortar. Usage speed makes both faster.')
advise('grooming brush', [U], 'Usage speed makes grooming faster.')
advise('small bucket', [F, 'ENCH_VOLUME'], 'Farm yield has a chance to give more milk.')
advise('large cart, wagon, creature transporter, ship transporter', ['ENCH_VEHCSPEED'], 'Vehicle speed is the only effect that makes it faster. Wind does nothing here.')
advise('small rowing boat', ['ENCH_VEHCSPEED'], 'Wind does nothing for a boat without a sail.')
advise('small sailing boat, corbita, cog, knarr, caravel', ['ENCH_VEHCSPEED', 'ENCH_WIND'], 'Vehicle speed helps in every wind. Wind effect helps only while the wind blows your way.')
advise('forge, oven, kiln, smelter, campfire, open fireplace', ['ENCH_FUELUSE'], 'Longer burning is the only effect that matters much here.')
CATEGORY = {
    'storage': (['ENCH_VOLUME', 'ENCH_INTERNAL_DECAY'], 'More volume is useful for everything. For food and herbs, slower decay is better.'),
    'bags': (['ENCH_VOLUME', 'ENCH_WEIGHT', 'ENCH_INTERNAL_DECAY'], ''),
    'weapons': (['ENCH_DAMAGETAKEN', 'ENCH_REPAIRQL', S], 'No rune changes the damage or the swing time, see [[Weapons]].'),
    'shields': (['ENCH_DAMAGETAKEN', 'ENCH_REPAIRQL', 'ENCH_WEIGHT'], ''),
    'armour': (['ENCH_DAMAGETAKEN', 'ENCH_REPAIRQL', 'ENCH_WEIGHT'], ''),
    'animal equipment': (['ENCH_DAMAGETAKEN', 'ENCH_REPAIRQL'], ''),
    'lights and lamps': (['ENCH_FUELUSE'], 'Runes with a glow cannot be put on lamps.'),
}
SKIP = {'bow rack', 'armour stand', 'weapons rack', 'polearms rack', 'fishing rod rack', 'trash heap', 'chicken coop', 'creature cage', 'candle', 'torch', 'lamp head', 'hanging lamp head', 'imperial lamp head', 'coffin'}


def cap(t):
    return t[0].upper() + t[1:]


def name(r):
    return '%s rune of %s' % (cap(r['metal']), r['god'])


def amount(k, v):
    if k == 'ENCH_GLOW':
        return {10: 'slight', 25: 'okay', 40: 'decent'}[int(v)] + ' glow'
    if k.startswith('SINGLE_'):
        return EFFECTS[k][0]
    minus = k in ('ENCH_DAMAGETAKEN', 'ENCH_DECAY', 'ENCH_REPAIRQL', 'ENCH_FUELUSE', 'ENCH_INTERNAL_DECAY')
    return '%s %s%g%%' % (EFFECTS[k][0], '-' if minus or v < 0 and k != 'ENCH_SHATTERRES' else '+', abs(v))


def short(r):
    return cap(', '.join(amount(k, v) for k, v in r['effects'].items()) or 'Casts ' + r['spell'])


def with_effect(k, sign=1):
    good = lambda r: r['effects'].get(k, 0) and (k not in ('ENCH_SIZE', 'ENCH_VOLUME') or r['effects'][k] * sign > 0)
    return sorted((r for r in RUNES if good(r)), key=lambda r: (r['god'] == 'The Scavenger', -abs(r['effects'][k]), len(r['effects'])))


def big_table():
    cell = {(r['metal'], r['god']): '[[%s|%s]]' % (name(r), short(r)) for r in RUNES}
    rows = ['| **%s** | ' % cap(m) + ' | '.join(cell.get((m, g), '') for g in GODS[:5]) + ' |' for m in METALS]
    return '| | %s |\n|---%s|\n' % (' | '.join(GODS[:5]), '|---' * 5) + '\n'.join(rows)


def scavenger_table():
    return '| Rune | Effect |\n|---|---|\n' + '\n'.join('| [[%s|%s]] | %s |' % (name(r), cap(r['metal']), short(r)) for m in METALS for r in RUNES if (r['metal'], r['god']) == (m, 'The Scavenger'))


def effect_table():
    rows = []
    for k, e in sorted(EFFECTS.items(), key=lambda x: x[1][0]):
        best = [r for r in with_effect(k, -1 if k == 'ENCH_SIZE' else 1) if r['god'] != 'The Scavenger']
        top = [r for r in best if abs(r['effects'][k]) == abs(best[0]['effects'][k])]
        rows.append('| %s | %s | %s |' % (e[0], e[2].split('. ')[0].rstrip('.') + '.', ', '.join('[[%s]]' % name(r) for r in top)))
    return '| Effect | Good for | Strongest rune you can make |\n|---|---|---|\n' + '\n'.join(rows)


def tool_table():
    rows = []
    for n in ('pickaxe', 'hatchet', 'shovel', 'rake', 'sickle', 'scythe', 'butchering knife', 'scissors', 'carving knife', 'saw', 'hammer', 'trowel', 'grooming brush', 'large cart', 'knarr', 'forge', 'backpack', 'longsword'):
        effects = ADVICE[n][0] if n in ADVICE else CATEGORY['bags' if n == 'backpack' else 'weapons'][0]
        first = [with_effect(k)[0] for k in effects[:2]]
        cells = ['%s: [[%s]]' % (EFFECTS[k][0], name(r)) for k, r in zip(effects, first)] + ['']
        rows.append('| [[%s]] | %s | %s |' % (cap(n), cells[0], cells[1]))
    return '| Item | First choice | Second choice |\n|---|---|---|\n' + '\n'.join(rows)


def vein_table():
    rows = []
    for skill in (30, 50, 70, 90):
        cells = []
        for woa in (0, 1):
            t = [(100 - skill) * 2.25 * (1 - .5 * woa) / rune + 25 for rune in (1, 1.1)]
            cells += ['%.1f s' % (t[0] / 10), '%.1f s' % (t[1] / 10), '-%.0f%%' % (100 - 100 * t[1] / t[0])]
        rows.append('| %d | %s |' % (skill, ' | '.join(cells)))
    return '| Effective skill | No rune | Usage speed 10% | Saved | WoA 100 | WoA 100 and rune | Saved |\n|---|---|---|---|---|---|---|\n' + '\n'.join(rows)


def rune_page(r):
    """text, infobox"""
    n, scav, single = name(r), r['god'] == 'The Scavenger', 'spell' in r or any(k.startswith('SINGLE') for k in r['effects'])
    t = ['# ' + n, '[code] **%s**%s' % (short(r), '. It is used up when you use it.' if single else '. It stays on the item it is attached to.')]
    if scav:
        t.append('Players cannot make this rune. It only comes on items restored from [[Runes|archaeology]] fragments.')
    t.append('## What it does')
    if 'spell' in r:
        t.append('[code] Casts **%s** once, with a power of 50. %s' % (r['spell'], SPELLS[r['spell']]))
    for k, v in r['effects'].items():
        t.append(('**%s.** ' % amount(k, v) if len(r['effects']) > 1 else '') + EFFECTS[k][1])
    if scav and r['metal'] == 'seryll':
        t.append('[code] In Wurm Unlimited the shatter part has the wrong sign, so it makes shattering slightly more likely. [open] Nobody has checked this on Wurm Online.')
    if r['effects']:
        t += ['## Good for', '\n'.join('- **%s:** %s' % (EFFECTS[k][0], EFFECTS[k][2]) for k in r['effects'])]
        items = [i for i, (e, _) in ADVICE.items() if e[0] in r['effects'] or len(e) > 1 and e[1] in r['effects']] if not single else []
        items = [i for i in items if all(r['effects'].get(k, 0) >= 0 or k in ('ENCH_DAMAGETAKEN', 'ENCH_REPAIRQL') for k in ADVICE[i][0])]
        if items:
            t.append('Items to think of: ' + ', '.join('[[%s]]' % cap(i) for i in items) + '.')
    if not scav:
        t += ['## Making it', '[wo] Use a rift material on a lump of %s and choose %s.%s' % (r['metal'], r['god'], ' The rift material decides which items it works on.' if not r['any'] and (not single or r.get('spell') == 'Sunder' or 'SINGLE_COLOR' in r['effects']) else '')]
        lump = r['metal'] + ' lump'
        where = ('any item',) * 3 if r['any'] else ('wooden items', 'metal items', 'items of stone, pottery, cloth and leather')
        t.append('| Use | On | Skill | %s |\n|---|---|---|---|\n' % ('Can be used on' if single else 'Can be attached to')
                 + '\n'.join('| %s | %s | [[%s]] | %s |' % (cap(s[0]), lump, s[1], w) for s, w in zip(SOURCE.values(), where if not single or r.get('spell') in ('Mend', 'Sunder') or 'SINGLE_COLOR' in r['effects'] else ('one creature',) * 3 if not r.get('spell') else ('whatever the spell can be cast on',) * 3)))
        if r['any']:
            t.append('This rune fits every material, so use the rift material you have most of.')
    if r['archaeology'] and not scav:
        t += ['## In archaeology', '[code] It can also come on %s that you restore from fragments. There it can be one of several runes, see [[Runes]].' % FOUND[r['archaeology']]]
    other = []
    for k, v in r['effects'].items():
        same = [x for x in with_effect(k, 1 if v > 0 else -1) if x is not r]
        if same:
            other.append('- **%s:** %s' % (EFFECTS[k][0], ', '.join('[[%s]] (%s)' % (name(x), amount(k, x['effects'][k]).split()[-1] if k != 'ENCH_GLOW' else amount(k, x['effects'][k]).split()[0]) for x in same)))
    if other:
        t += ['## Other runes with the same effect', '\n'.join(other)]
    box = [('Metal', cap(r['metal'])), ('God', r['god']), ('Effect', short(r)), ('Fits', 'every material' if r['any'] else 'one creature' if 'SINGLE_CHANGE_AGE' in r['effects'] else 'whatever the spell can be cast on' if single and r.get('spell') != 'Sunder' and 'SINGLE_COLOR' not in r['effects'] else 'depends on the rift material' if not scav else 'comes with the item'),
           ('Use', 'once' if single else 'attached'), ('In archaeology', FOUND.get(r['archaeology'], 'no'))]
    return '\n\n'.join(t), box


def item_part(i):
    """The part about runes on an item page, or nothing."""
    effects, note = ADVICE.get(i['name']) or (CATEGORY.get(i['category'], (None, '')) if i['name'] not in SKIP else (None, ''))
    if not effects:
        return []
    kind = 'wood' if i['material'] in ('wooden', 'wood') else 'other' if i['material'] in ('stone', 'marble', 'cotton', 'leather', 'clay', 'pottery', 'wool', 'sandstone', 'slate') else 'metal'
    rows = []
    for k in effects:
        good = [r for r in with_effect(k, -1 if k == 'ENCH_SIZE' else 1) if r['god'] != 'The Scavenger' and not (k != 'ENCH_VOLUME' and r['effects'].get('ENCH_VOLUME', 0) < 0)]
        rows.append('| %s | %s |' % (EFFECTS[k][0], ', '.join('[[%s]] (%g%%)' % (name(r), abs(r['effects'][k])) for r in good[:3])))
    out = ['## Useful runes', '[code] ' + (note or 'These runes help most.'), '| Effect | Runes, best first |\n|---|---|\n' + '\n'.join(rows)]
    if i['material']:
        out.append('This item is usually made of %s, so make the rune from **%s**. Runes that fit every material can be made from any rift material. See [[Runes]].' % ({'wooden': 'wood', 'cotton': 'cloth'}.get(i['material'], i['material']), SOURCE[kind][0]))
    else:
        out.append('Which rift material you need depends on what the item is made of, see [[Runes]].')
    if i['name'] in ('pickaxe', 'shovel', 'rake', 'sickle', 'scythe', 'butchering knife', 'carving knife', 'hammer', 'file', 'saw', 'trowel', 'scissors', 'stone chisel', 'hatchet'):
        out.append('**The best ones come from archaeology,** because a restored tool can have several runes at once. See [several runes on one item](runes.html#archaeology-several-runes-on-one-item).')
    return out
