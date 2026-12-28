# Repairing
> Repair time, quality loss and how to train the skill.

## In short

- [code] You get about **one Repairing roll per second**. The difficulty is the item's creation difficulty.{ref:Wurm Unlimited server code, class Item.}
- [code] Every roll costs some quality. A better roll costs less.
- [code] Interrupting a repair and starting again nearly **doubles** the quality lost.
- [code] Repair often: ten small repairs cost about as much as one big one, but the item is never badly damaged.

## Repair time

[code]

Time in seconds, never less than 2:

`(damage + QL × damage / 100) × weight / 4 × (100 - success chance) / 10 × material`

- **Weight** is 2 for items of 200 to 299 kg, and 3 from 300 kg. Lighter items use 1.
- **Success chance** is your chance to roll above 0 against the item, in percent.

| Material | Time |
|---|---|
| Lead | × 1.1 |
| Copper | × 1.075 |
| Zinc, gold | × 1.05 |
| Tin | × 1.025 |
| Steel, bronze | × 0.975 |
| Glimmersteel, seryll | × 0.95 |
| Adamantine | × 0.9 |
| Everything else | × 1 |

The first second gives no roll, so a 10-second repair gives 9 rolls.{ref:Wurm Unlimited server code, class Item.}

## Quality loss

[code] Each roll removes this much quality:

`QL × damage / 100 × (100 - roll) / 125 / seconds / (rarity + 1) × rune`

- **Damage** is what is left at that moment.
- **Rarity** is 0 for a normal item, 1 for rare, 2 for supreme, 3 for fantastic. A rare item loses half as much, a fantastic one a quarter.
- **Rune** is 0.95 or 0.9 with a rune that reduces repair loss.{ref:Wurm Unlimited server code, class Item.}

[code] Average loss for one full repair, starting from skill 50, difficulty 20, damage 10 and QL 70. Each block changes one value.

| Repairing skill | 1 | 20 | 50 | 70 | 90 | 100 |
|---|---|---|---|---|---|---|
| QL lost | 3.34 | 2.85 | 2.14 | 1.32 | 0.79 | 0.64 |

| Damage | 1 | 5 | 10 | 25 | 50 | 90 |
|---|---|---|---|---|---|---|
| QL lost | 0.19 | 0.97 | 2.14 | 4.98 | 9.34 | 15.7 |

| Item QL | 10 | 30 | 50 | 70 | 90 | 100 |
|---|---|---|---|---|---|---|
| QL lost | 0.30 | 0.92 | 1.54 | 2.14 | 2.73 | 3.03 |

## Training the skill

- [code] Rolls between 0 and 40 count, as described in [[Skillgain]]. No tool or bonus is involved.
- [code] More damage and higher QL make a repair longer, so it has more rolls. The chance per roll stays the same.
- [code] The game lowers the quality of a new repairable item to one fifth of your skill. Some items are exempt, such as the [[mallet]], [[leggat]], [[file]] and [[carving knife]].
- [wo] An item on lava takes 1 damage every 15 minutes, whatever its quality.{ref:Reported by a Wurm Online player, December 2026. No test log yet.}
- [open] One player who reached 100 Repairing used, in turn: [[mallet]], [[satchel]], [[backpack]], [[large saddle seat]], [[chain jacket]], [[beautiful meditation rug]]. Their difficulty rises in that order in Wurm Unlimited, which fits the code.

Look up other candidates in the [[item table]], sorted by difficulty.

## Still to check

- [open] None of the formulas here have been measured on Wurm Online. An easy first test: repair an item with 10 damage and note the time and the QL before and after.

## See also

- [[Skillgain]]
- [[Item table]]
