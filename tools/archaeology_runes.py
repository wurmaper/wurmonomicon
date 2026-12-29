"""Simulates runes and enchants on tools restored in archaeology, with the numbers of Wurm Unlimited.

Usage: python archaeology_runes.py <folder com/wurmonline/server of the decompiled server>
Prints rows for the table on the Runes page.
"""
import random, re, sys
from multiprocessing import Pool

N = 150000
read = lambda name: open('%s/items/%s.java' % (sys.argv[1], name), encoding='utf-8').read()
DROPS = [(int(i), [float(x.strip(' f')) for x in c.split(',')], int(k)) for i, c, k in
         re.findall(r'\(\(byte\)\(?(-?\d+)\)?, new float\[\] \{ ([^}]*) \}, new byte\[\] \{ (?:1, )?(\d) \}\)', read('FragmentUtilities'))]
MODS = {int(m[1]): {a: float(b) for a, b in re.findall(r'ModifierEffect\.(\w+), (-?[\d.]+)f', m[2])}
        for m in re.finditer(r'new RuneData\(\(byte\)\((-\d+)\)(.*?)runeDataMap\.put', read('RuneUtilities'), re.S)}
TOOL = [(i, c) for i, c, k in DROPS if k in (3, 6)]


def run(level):
    """level: how well the fragments are identified, 50 to 100"""
    rng, number, speed, gather, both, strong = random.Random(level), [0] * 6, 0, 0, 0, 0
    # the game reads its table one step too far for a 5th rune; here the 1st rune uses the 1st step
    steps = [([i for i, _ in TOOL], [c[k] for _, c in TOOL]) for k in range(5)]
    for _ in range(N):
        target = (level - 50) * 20
        closest = min((rng.randrange(1000) for _ in range(8)), key=lambda x: abs(target - x))
        n = min(5, max(1, int(closest / 200 + .5)))
        number[n] += 1
        runes = [r for r in {rng.choices(*steps[k])[0] for k in range(n)} if r < 0]
        u = sum(MODS[r].get('ENCH_USESPEED', 0) for r in runes)
        g = sum(MODS[r].get('ENCH_RESGATHERED', 0) for r in runes)
        speed, gather, both, strong = speed + (u > 0), gather + (g > 0), both + (u > 0 and g > 0), strong + (u > .09 and g > .09)
    p = lambda x: 100 * x / N
    usual = ' or '.join(str(n) for n in range(1, 6) if p(number[n]) > 20)
    return '| %d | %s | %.0f%% | %.0f%% | %.1f%% |' % (level, usual, p(speed), p(gather), p(both)), p(strong)


if __name__ == '__main__':
    with Pool(4) as pool:
        for row, strong in pool.imap(run, (60, 70, 80, 90, 100)):
            print(row, '   both at least 10%%: %.2f%%' % strong)
