# Beehives and farming
> How far bees fly, what they do for your fields and what decides the harvest.

## In short

- [code] A hive of 100 QL covers **10 tiles in every direction**, plus its own tile.
- [code] Bees add to the harvest of fields in range, even when the hive is full of honey.
- [code] Only one hive works on each tile, so overlapping hives are wasted.
- [code] Raking matters more than bees. Do it five times, once per growth stage.

## Range of a hive

[code] The range grows only at these qualities. Anything in between changes nothing. Damage lowers the quality that counts.{ref:Wurm Unlimited server code, classes HiveZone and Zones.}

{HIVE_TABLE}

[wo] The row for 49 to 63 QL was checked in the game: a hive of 56 QL reached 7 tiles in every direction, a square of 15 × 15 tiles with the hive in the middle.{ref:Measured by a Wurm Online player, December 2026.}

{HIVE_MAP}

[code] If two hives reach the same tile, the one with more range left at that tile wins. If that is equal, the higher QL wins. The other hive gets nothing from the tile, even if the winner is full.

## What bees do for a field

[code] The game visits every tile about once a day. Outside winter, a hive with a queen uses one visit in three. The field then gains hidden points, depending on its growth stage:{ref:Wurm Unlimited server code, class TilePoller.}

| Growth stage | 0 | 1 | 2 | 3 | 4 | 5 (ripe) | 6 (ripe) | 7 (weeds) |
|---|---|---|---|---|---|---|---|---|
| Points per visit | 0 | 40 | 100 | 150 | 170 | 80 | 60 | 0 |

The type of crop does not matter. With one day per stage, a field collects about 150 points on average by the time it is ripe. That is worth roughly one extra item.

## Raking

[code]

- Each of the first five rakings gives 50 points, plus twice the result of your Farming roll. A failed roll still gives the 50.
- A rare rake adds 10 points per rarity level. If the action itself is rare, it adds 110 per level.
- A field can be raked once per growth stage. After the fifth time nothing more is added.
- The stored points stop at 2047, not counting the 50 per raking.{ref:Wurm Unlimited server code, class TileFieldBehaviour.}

## The harvest

[code] The number of items from one tile, for a ripe field:

`Farming / 15 + points / (100 - Farming / 15) / 1.5`

The second part is rounded down before adding, then the total is rounded down.

{YIELD_TABLE}

- Harvesting at stage 3 gives half, at stage 4 it gives 70%. Stages 5 and 6 both give everything.
- A ripe field moves on only one day in three on average, so there is usually some time before it turns to weeds.
- A rare scythe adds 50 points per rarity level, but only for barley, wheat, rye and oat.
- The difficulty of the crop does not change the number of items.{ref:Wurm Unlimited server code, class Terraforming.}

## Honey

[code] When a hive uses a visit, it earns nectar from that tile. The amount is multiplied by the season: 0.1 in the starfall of Diamonds, 1.5 from the Saw to the Leaf, 1.1 from the Bear to the Raven, 0.7 from Dancers to Silence. If the result is at least 5, the hive gets that many grams minus 4.

| Tile | Nectar before the season |
|---|---|
| Field, stage 4 | 17 |
| Field, stage 3 | 15 |
| Marsh | 7 to 11 |
| Trees and bushes | 1 to 8 for age, plus 4 to 8 for the season |
| Enchanted grass | 3 to 6 |
| Grass | 2 to 5, multiplied by 1.5 to 4.5 if it has [[flowers]] |

## Difficulty of crops

[code] Look for your best value in [[Skillgain]].{ref:Wurm Unlimited server code, class Crops.}

{CROP_TABLE}

## Still to check

- [open] The range has been checked at one quality only. A second one, such as 48 or 64 QL, would settle the formula.
- [open] The effect on the harvest has not been measured on Wurm Online yet. A good test: two equal fields, raked the same way, one inside and one outside the range of a hive.
