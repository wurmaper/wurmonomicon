# Weapons
> Damage and speed of melee weapons, for the material, enchants and fighting style you choose.

[code] The table works out each weapon with the formulas from Wurm Unlimited.{ref:Wurm Unlimited server code, classes WeaponCreator, Weapon and CombatHandler.} Bloodthirst and the effective QL follow the newer rules of Wurm Online. Click a column to sort by it.

[open] **Base damage and speed may differ on Wurm Online.** In July 2020 the patch notes announced changes to weapons and armour and said these would stay undocumented.{ref:Official patch notes of Wurm Online, 25 July 2020, together with a new PvP server. They do not say whether other servers were changed too.}

{WEAPON_TABLE}

- **DPS** is damage per hit divided by swing time. **Setup gain** compares it with the same weapon in iron, without enchants, in normal style.
- **Damage** is before armour, dodging, parrying and misses. A health bar has 65,535 points. The damage roll is random, so this is the average.
- **Hostile creature** means nearly everything that attacks you: trolls, goblins, spiders, wolves, bears, dragons and so on. Silver and electrum are better against these.
- **Useful WoA** is how much Wind of Ages the weapon can still use with your settings. Power above that is wasted.
- Weapons made of wood or stone get no bonus from the chosen metal. **A long spear counts as wooden**, even with a metal tip.
- **Not in the table:** bows, bare hands and unique artifacts.
- **Not included in the numbers:** the fighting style's own damage bonus, critical hits, and bonuses from gods or meditation.

## Best setup for each weapon

[code] The weapon with the most DPS kills fastest. This is the best metal for each one, against a hostile creature, with QL 90, weapon skill 90 and body strength 30. Two-handed weapons use aggressive style, one-handed weapons normal style. For other values, choose "Best for each weapon" as the material in the table above.

{BEST_SETUPS}

- **Best one-handed weapon: an adamantine sickle.** Even without Wind of Ages it beats every other one-handed weapon that has Wind of Ages 100. The price is a rating penalty of 2, so in an even fight you hit about 4% less often and get hit about 3% more often. It also parries badly (20%).
- **Best two-handed weapons: huge axe and metal staff.** With Wind of Ages 100 they are almost equal. The staff parries much better (100% against 20%).
- **Fast weapons** (base speed 3 or less) want adamantine. **Slow weapons with Wind of Ages** want glimmersteel, but adamantine is less than 2% behind and wears down more slowly.
- Against hostile creatures silver gives the same DPS as adamantine. It wears down much faster.
- **Damage enchant:** [[Bloodthirst]] adds a percentage, so it does not change the order. At 10,000 it adds 30% to a weapon of 90 QL, the same as a Flaming Aura or Frostbrand of 90. A weapon you use a lot gets there by itself.

## Swing time

[code]

`time = base speed × material × (1 − skill/1000) + 0.5 − 0.5 × WoA/100`

- Weapon skill makes you up to 10% faster.
- Aggressive style makes **two-handed** weapons 10% faster. One-handed weapons gain no speed from it.
- Defensive style adds 1 second to every swing.
- [wo] **No swing is ever faster than 3 seconds.** See [Fast weapons](#fast-weapons).
- With stamina almost empty, each swing takes 1 second longer.
- Frantic Charge takes up to 10% off the time, but only if the weapon has no Wind of Ages.

## Fast weapons

[code] Small axes, short swords, small mauls, sickles, crowbars and knives are already close to the limit of 3 seconds. Extra speed is mostly wasted on them. This is how much Wind of Ages power they can use, in normal style:

{FAST_WEAPONS}

What to do with such a weapon:

- **Do not make it from glimmersteel for the speed.** Adamantine and seryll do more, and silver does too against hostile creatures.
- **Skip Wind of Ages and Blessings of the Dark, and cast Nimbleness instead.** Nimbleness cannot be combined with either of them, so it only fits when there is no Wind of Ages.
- **Always add Circle of Cunning,** also for normal hunting. You fight anyway, so take the extra skill. It goes together with Nimbleness and with every damage enchant. Only Blessings of the Dark makes it pointless, because that is Wind of Ages and Circle of Cunning in one.

Nimbleness of 100 gives 3.3 combat rating. In an even fight, with 20 rating on both sides, you hit about 5% more often and get hit about 5% less often. Against a much weaker target it does less.

**If only damage counts,** an iron small axe at skill 90 still gains 7.7% from the first 46 power of Wind of Ages. Anything above that does nothing.

## Damage

[code]

`damage = 1000 × base × (QL/100 × (1 + strength/300) × roll + 2.4 × (1 − (1 − QL/100)²))`

- The roll is between 0.5 and 1. The QL here is the QL after damage, so repair your weapon.
- [wo] **Below 70 QL a weapon counts as better than it is.** For example 10 QL counts as 34.7, 30 QL as 50.4 and 50 QL as 61.2. From 70 QL on nothing changes.{ref:Official patch notes of Wurm Online, 3 March 2020.}
- The result is multiplied by the material and by `1 + (strength − 20)/200`.
- Weapon skill below 50 costs up to 20% of the damage. Above 50 it adds no damage, only speed.
- Aggressive style can add up to 25% more damage, depending on the aggressive fighting skill and a roll. The table leaves this out.
- Defensive style takes away 20% to 50% of the damage.
- **Rarity adds no damage and no speed,** but it is still worth it. See [Wear and rarity](#wear-and-rarity).

## Materials

[wo] The effects of the metals are in the official patch notes.{ref:Official patch notes of Wurm Online, 8 March 2018.} The three axe columns are calculated from them.

{WEAPON_MATERIALS}

The three axe columns show the DPS compared with iron, against a hostile creature, with no Wind of Ages, in normal style, at skill 90. Glimmersteel helps fast weapons less because of the limit of 3 seconds.

- **Wear** is how fast the weapon itself takes damage when you hit.
- **Parrying:** with a silver or tin weapon you wait a little longer between parries, with empyrean a little less.
- **Empyrean** is not in Wurm Unlimited. Its numbers come from Wurmpedia and nobody has checked them. The other metals in that list match the code.
- Iron and steel have the same DPS. Steel wears down 20% more slowly and does 2.5% more damage to the armour of the target.
- Copper and lead add a poison wound of 30% and 75% of the hit. That does not make up for their low damage.

## Enchants

[code]

| Enchant | Effect at power 100 |
|---|---|
| Wind of Ages, Blessings of the Dark | 0.5 seconds faster swing |
| Flaming Aura, Frostbrand | Extra wound of 33% of the hit |
| Rotting Touch | 20% more damage and an infection. Your weapon wears down twice as fast |
| Essence Drain | Extra wound of 10% of the hit, and heals you |
| [[Bloodthirst]] | [wo] At 10,000: up to 33% more damage and a 10% chance of an infection |
| Venom | [wo] All damage becomes poison. 80% of normal damage at power 0, 100% at power 100{ref:Official patch notes of Wurm Online, 28 April 2026.} |
| Nimbleness | 3.3 points of combat rating, so you hit more often and get hit less. No damage |
| Animal, Monster, Human or Legendary Demise | [wo] 3% more damage to that kind of creature, at any power{ref:Official patch notes of Wurm Online, December 2018. Monster means trolls, goblins and so on, Human also means guards, Legendary means uniques.} |
| Mind Stealer | May take a little skill from some creatures you hit. No damage |

A weapon can hold one enchant from the damage group (Flaming Aura, Frostbrand, Rotting Touch, Essence Drain, Bloodthirst, Venom, Life Transfer) and one from the speed group (Wind of Ages, Blessings of the Dark, Nimbleness). Circle of Cunning can be added to any of them except Blessings of the Dark, which already contains it.

Mind Stealer and **one** Demise can be added to all of these. For hunting, add the Demise that fits what you hunt: Monster Demise for trolls and goblins, Animal Demise for bears, lions and cats.

Bloodthirst grows with every creature you kill.

## Wear and rarity

[code] A rare weapon is always better than a normal one. It wears down more slowly, and it loses less QL when you [[Repairing|repair]] it:

| Rarity | Wear in combat | QL lost in a repair | Both together | Critical hit chance |
|---|---|---|---|---|
| Normal | 100% | 100% | 100% | × 1 |
| Rare | 90% | 50% | 45% | × 1.1 |
| Supreme | 81% | 33% | 27% | × 1.3 |
| Fantastic | 73% | 25% | 18% | × 1.5 |

So over the same number of hits a rare weapon loses less than half as much QL. That means less improving, and more damage, because damage depends on QL.

A weapon with low QL also wears down faster. At 50 QL it takes twice as much damage as at 100 QL.

## Runes

[code] **No rune changes the damage or the swing time.** The combat code never looks at them, and that includes runes with "usage speed". Some runes help in other ways:

- **Skill level on skill checks:** better rolls when you parry with the weapon.
- **Reduced weight:** a lighter weapon is easier to parry with. This is a small effect.
- **Reduced damage taken** or **reduced decay:** the weapon wears down more slowly, so it keeps its QL longer.

All runes are listed on the page [[Runes]].

## Critical hits

- [wo] Since 11 March 2021 critical hits also work against creatures. They do 150% of the damage.{ref:Official patch notes of Wurm Online, 11 March 2021.}
- [code] In Wurm Unlimited they only worked against players.
- [code] The chance is at most 2% for a weapon you can make (short sword). On average that adds 1% damage, so do not choose a weapon for it.

## Reach, parrying and rating penalty

[code]

- **Reach** sets the best distance to the target: 1 metre plus 0.3 metres for each point. If you are off by more than 1 metre, you lose 1 point of combat rating, and by more than 2 metres, 2 points.
- **Parry %** is the chance that a parry is tried at all. After that you still need a roll. Swords parry about twice as easily as other weapons of the same weight, and light weapons parry more easily than heavy ones.
- **Rating penalty** is taken from your combat rating while you hold the weapon. Combat rating decides how often you hit and how often you get hit. The penalty does not touch the damage, the swing time, your skill or the skillgain.
- The sickle, the scythe and the huge club have a penalty of 2, the butchering knife 1, and most tools 2 to 5. Nimbleness of 60 makes up for a penalty of 2.
- The same number has a second use outside combat. When you create an item with a weapon in hand, you only train the skill of that weapon if it has a penalty. So a carving knife or a hatchet gains skill from creating items, and a small axe does not.

## Changes on Wurm Online

- [wo] On PvP servers a sickle or a scythe swings 1 second slower against other players.{ref:Official patch notes of Wurm Online, 22 December 2023.} The table does not include this.

## Still to check

- [open] Empyrean: damage to hostile creatures, parrying and wear.
- [open] Base damage of the huge club. The code says 8, an old player spreadsheet says 7.
- [open] Are base damage and base speed still the same on Wurm Online? The patch notes from 2016 to 2026 that we searched mention no numbers, only the undocumented changes of July 2020. Test for the speed: time many hits with a slow weapon and compare with the Swing column.
