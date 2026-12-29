"""Tables of the Channeling article: how much casting time that gives skill you get for your favour."""
import json, math, os

SPELLS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content', 'spells.json'), encoding='utf-8'))
LEVELS = (30, 50, 70, 90)
GODS = ('Fo', 'Libila', 'Magranon', 'Vynora')


def below(x):
    return (1 + math.erf(x / 2 ** .5)) / 2


def chances(skill, diff):
    """Share of rolls from 0 to 40 and share of failures, with the roll formula from the skillgain article."""
    centre = (skill ** 3 - diff ** 3) / 50000 + skill - diff
    width = 30 - abs(skill - diff) / 4
    wide, narrow, room = width + abs(centre) / 6, abs(width - abs(centre) / 6) or 1e-9, max(100 - abs(centre), 0)
    total = good = fail = 0
    for i in range(-1000, 1000):
        r = i / 10 + .05
        p = math.exp(-((r - centre) / wide) ** 2 / 2)
        p *= 1 - below((r - room - centre) / narrow) if centre > 0 else below((r + room - centre) / narrow)
        total += p
        fail += p if r < 0 else 0
        good += p if 0 <= r < 40 else 0
    return good / total, fail / total


def cost(spell):
    # Vessel also moves at least 2.5 favour into the gem.
    return 7.5 if spell['name'] == 'Vessel' else spell['favor']


def value(spell, skill):
    good, fail = chances(skill, spell['difficulty'])
    return 100 * spell['time'] * good / (cost(spell) * (1 - fail) + spell['favor'] / 5 * fail)


# Corrupt only works on PvP servers, Cleanse needs mycelium.
PVP = ('Corrupt', 'Cleanse')
# Attack spells roll against the target, and a cooldown rules out casting again and again.
USABLE = [dict(s, value={l: value(s, l) for l in LEVELS}) for s in SPELLS
          if not s['offensive'] and not s['cooldown'] and s['name'] not in PVP and s['time'] >= 5 and s['favor'] <= 100]


def spell_table():
    out = '| Spell | God | Faith | Difficulty | Favour | Casting | %s |\n|%s\n' % (' | '.join('Skill %d' % l for l in LEVELS), '---|' * 10)
    for s in sorted(USABLE, key=lambda s: (-s['value'][70], s['name'])):
        if max(s['value'].values()) < 30:
            continue
        out += '| %s | %s | %d | %d | %g | %d s | %s |\n' % (s['name'], ', '.join(s['gods']), s['faith'], s['difficulty'], cost(s), s['time'],
                                                          ' | '.join('%.0f' % s['value'][l] for l in LEVELS))
    return out


def god_table():
    out = '| God | %s |\n|%s\n' % (' | '.join('Skill %d' % l for l in LEVELS), '---|' * 5)
    for god in GODS:
        cells = []
        for l in LEVELS:
            best = sorted((s for s in USABLE if god in s['gods'] and s['faith'] < 70), key=lambda s: (-round(s['value'][l]), s['name']))[:2]
            cells.append(', '.join('%s (%.0f)' % (s['name'], s['value'][l]) for s in best))
        out += '| %s | %s |\n' % (god, ' | '.join(cells))
    return out
