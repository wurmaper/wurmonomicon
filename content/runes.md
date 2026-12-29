# Runes
> What every rune does, which one fits which tool, and why the best tools come from archaeology.

## In short

- [wo] A rune comes from a rift material and a lump of metal. The metal and the god decide the effect.{ref:Official patch notes of Wurm Online, 2016, when runes were added.}
- [code] You can attach only **one** rune yourself. Attaching another one replaces it.
- [wo] Items restored in **archaeology** can have up to 5 runes at once.{ref:Official patch notes of Wurm Online, 16 August 2022.} Those are the best tools in the game, see [below](#archaeology-several-runes-on-one-item).
- **For most tools** choose usage speed: [[Glimmersteel rune of Libila]]. For ore and logs choose gathered QL: [[Bronze rune of Libila]].

## All runes

[code] Click a rune for its details. The columns are the gods, the rows are the metals.{ref:Wurm Unlimited server code, class RuneUtilities. The patch notes of Wurm Online give the same number of runes, 65, and later added the electrum rune.}

{RUNE_TABLE}

## Best rune for each tool

{RUNE_TOOLS}

The page of each tool, for example [[Pickaxe]], lists more runes and says why.

## Best rune for each effect

{RUNE_EFFECTS}

## Making and attaching runes

- [wo] The rift material decides where a rune can go: **rift wood** for wooden items, **rift crystal** for metal items, **rift stone** for stone, pottery, cloth and leather. Some runes fit everything. Their pages say so.
- [wo] The skill is Fine carpentry for rift wood, Jewelry smithing for rift crystal and Stone cutting for rift stone.
- [code] Runes of your own god are much easier to make once you have 20 faith. Without a god, or below 20 faith, the same bonus goes to runes of Jackal.
- [code] Attaching rolls Soul depth against a difficulty of 65 minus the QL of the rune. Damage on the rune makes it harder. The QL also helps the roll directly, so **make runes of high QL**. The menu shows the chance.
- [code] If attaching fails, the rune is lost. The item is safe.
- [code] The QL of the rune does not change the effect.
- [wo] Gloves with a rune help when you use bare hands, for example on resource nodes or when you improve clay items. Each glove counts for half.{ref:Official patch notes of Wurm Online, 5 December 2023.}

**A rune does not have to stay forever.** Use one for improving or enchanting first, then replace it with one for daily use.

## Usage speed in caves

[code] For most actions a rune of 10% saves 9% of the time. Mining a cave wall is different, both for tunnels and for ore veins. It always takes at least 2.5 seconds, and only the time above that gets shorter. The table assumes full stamina:

{VEIN_TABLE}

So the better you get, the less usage speed does in a cave, and gathered QL becomes the more important part. [open] Is this the same on Wurm Online? Test: compare the time shown for the same vein with two pickaxes of the same QL and enchant, one with the rune and one without.

## Archaeology: several runes on one item

An item you put together from fragments can have several runes and enchants from the start. That makes it better than anything you can craft.

- [code] **Different runes with the same effect add up.** For example 10% usage speed from Libila, 5% from Vynora and 10% from The Scavenger make 25%. The same rune never counts twice.
- [code] **Do not attach a rune to it.** If the item has exactly one rune, the new one replaces it. With two or more runes you get no option to attach one.
- [code] **Only whole tools get runes for tools.** A restored pickaxe head is not a tool in the code, so it does not get usage speed or gathered QL. Look for fragments of the whole pickaxe.
- [wo] Tools that are also weapons, such as a pickaxe or a hatchet, now count as tools. Before August 2022 they got runes for weapons.{ref:Official patch notes of Wurm Online, 16 August 2022.}

## How to get more runes

- [code] The number of runes and enchants depends on **how well the fragments are identified**, not on their QL. Below 50 out of 100 you get none.
- [wo] The wrong tool, a failed identify and a failed combine all lower the chance for runes. Fragments that are identified at once give a better chance.{ref:Official patch notes of Wurm Online, 16 August 2022.}
- [code] The right tool is a stone chisel at first and a metal brush later.

## How likely is a perfect tool?

[code] This comes from a simulation of 150,000 restored tools for each row. Runes and enchants are drawn at random, one after another:

| Identified | Usual number of runes and enchants | Has usage speed | Has gathered QL | Has both |
|---|---|---|---|---|
| 60 | 1 | 12% | 14% | 0.2% |
| 70 | 2 | 20% | 20% | 2.3% |
| 80 | 3 | 27% | 23% | 4.6% |
| 90 | 4 | 33% | 23% | 5.8% |
| 100 | 4 or 5 | 36% | 24% | 6.9% |

The table uses the numbers of Wurm Unlimited. [wo] Wurm Online has since made runes slightly easier to get and enchants about half as common, so your chances should be somewhat better.{ref:Official patch notes of Wurm Online, 16 August 2022.}

Fewer than 1 in 100 tools have at least 10% of both. A tool with any amount of both is already a very good find.

## The perfect pickaxe

A pickaxe with **usage speed and gathered QL** is an end-game tool. It is worth the best you can add:

1. **A strange bone.** [code] It gives the item the rarity of the bone. The runes and enchants stay. The bone does nothing if the item already has the same or a higher rarity.
2. **Enchants,** such as Wind of Ages and Circle of Cunning. If the item already has some, new casts can raise them.
3. **Improving** to a high QL.

[code] What rarity does for a pickaxe:

| | Rare | Supreme | Fantastic |
|---|---|---|---|
| Enchants last | 5 times as long | 10 times as long | 15 times as long |
| Wear | -10% | -19% | -27% |
| QL lost in a repair | half | a third | a quarter |
| Time on a cave wall or vein above the first 2.5 seconds | -10% | -30% | -50% |

It also raises the QL of ore a little. For most other actions rarity saves almost no time.

A strange bone cannot be taken back, so use it on a tool you want to keep.

## Runes of The Scavenger

[code] Nobody can make these 13 runes. They only come on restored items, and each has two strong effects.

{SCAVENGER_TABLE}

## Changes on Wurm Online

[wo] The official patch notes changed or fixed these runes:

- Decay runes did the opposite of what they should until July 2026. Runes against damage taken no longer count for decay.{ref:Official patch notes of Wurm Online, 23 July 2026.}
- Fuel runes now work on fireplaces.{ref:Official patch notes of Wurm Online, 10 March 2026.}
- Enchant success runes lower the difficulty of the cast, and Mend runes fit every material.{ref:Official patch notes of Wurm Online, 16 August 2022.}
- Runes that change size or volume need an empty item that is not inside another one.{ref:Official patch notes of Wurm Online, 15 June 2022.}
- Runes for gathered QL cannot lift ore and logs above your skill level. An imbue still can.{ref:Official patch notes of Wurm Online, 29 December 2020.}
- Runes for skill checks give a share of what is missing to 100 instead of a fixed bonus.{ref:Official patch notes of Wurm Online, 20 September 2018.}
- Runes, enchants and rarity move from a tool head or blade to the finished tool. If both parts have some, only the active part counts.{ref:Official patch notes of Wurm Online, 2018 and 2019.}

## Still to check

- [open] Does a restored pickaxe head get runes for tools on Wurm Online?
- [open] Do several runes with the same effect add up on Wurm Online? Test: compare the action time of a tool with two usage speed runes with one that has a single rune.
