# Wurmonomicon

A small wiki about the mechanics of **Wurm Online**: formulas, rolls and numbers, each labelled with its source.

**[Read it online](https://wurmaper.github.io/wurmonomicon/)**

This is an early draft. If you find a mistake, please [open an issue](https://github.com/wurmaper/wurmonomicon/issues). It helps most to say how you checked it in the game.

## Changing the wiki

- Articles are text files in `content/`. `[[Page]]` links to another page, and `[wo]`, `[code]` and `[open]` are the source labels.
- `python build.py` (Python 3.8 or newer) rebuilds the website in `docs/`.
- `content/weapons.json` holds the weapon values, made by `tools/extract_weapons.py`.
- `content/runes.json` holds the runes, made by `tools/extract_runes.py`, and `runes.py` builds their pages.
- `content/spells.json` holds the spells, made by `tools/extract_spells.py`, and `channeling.py` builds their tables.
- `content/items.json` holds the item data taken from Wurm Unlimited.

Unofficial fan project, not affiliated with the makers of Wurm Online.
