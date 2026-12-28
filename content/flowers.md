# Flowers
> How flowers appear on grass, how they spread and how rare each colour is.

## In short

- [wo] Flowers **spread**. When grass grows onto bare dirt, it can copy the flower from the grass beside it. One player has run a plantation of the rarest flowers this way for more than half a year.{ref:Reported by a Wurm Online player, December 2026.}
- [code] New flowers appear by themselves only from the starfall of the Leaf to the Raven's starfall.
- [code] The rarest colour is one in a thousand new flowers.

## Growing your own

[code]

- Leave bare dirt next to grass that has the flower you want. Only the four tiles that share a side count.
- When grass spreads to the dirt, the game now and then copies the flower of a neighbour. This happens for every 11th grass neighbour it checks, counted over the whole server.
- More flower tiles around the dirt mean a better chance.
- This copying has no season limit.{ref:Wurm Unlimited server code, class TilePoller.}

## Rarity of the colours

[code] Each grass tile without a flower has a chance of about 1 in 300 per day to get one. The colour is then drawn:{ref:Wurm Unlimited server code, class Terraforming.}

| Flower | Chance |
|---|---|
| Yellow | 50.1% |
| Orange-red | 30% |
| Purple | 10% |
| White | 6.2% |
| Blue | 2.8% |
| Greenish-yellow | 0.8% |
| White-dotted | 0.1% |

## Autumn and winter

[code] From the starfall of Dancers to the starfall of the Digging no new flowers appear. Existing ones can vanish, with a chance of about 1 in 300 per day. Over a whole autumn and winter, about 21 real days, that is roughly 7% of your flowers.

## What flowers are good for

- [code] The path of Love needs at least 5 flower tiles nearby. See [[Special tiles]].
- [code] Grass with flowers gives bees more nectar. See [[Beehives and farming]].

## Still to check

- [open] How often does spreading grass copy a flower on Wurm Online?
