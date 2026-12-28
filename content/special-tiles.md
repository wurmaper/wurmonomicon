# Special tiles
> Where to meditate to get the question for your path, and how to change a tile from one path to another.

## In short

- [code] No tile belongs to a path for good. The game looks at the **terrain as it is now**, every time you meditate.{ref:Wurm Unlimited server code, class Cults.}
- [code] So you can make a special tile yourself, by changing the ground, the height or the flowers around it.
- [code] What counts is the area of 5 × 5 tiles with you in the middle, not only your own tile.

## Near and far

[code] The game looks at two places:

- **Near:** the 5 × 5 tiles around you, so 2 tiles each way from your own tile.
- **Far:** four single tiles, **exactly 20 tiles north, south, east and west** of you.

{FAR_MAP}

"Water at a far point" means that at least one of these four tiles is under water. Nothing between the near area and the far points is checked. Water 15 or 25 tiles away does not count, and neither does water 20 tiles away diagonally. Water must be more than 5 dirt deep.

- **Example for Love:** you sit on a dry meadow with flowers, and 20 tiles east of you is a lake. That is right. If the lake ends 18 tiles from you and the 20th tile is the other shore, that side does not count.
- **Example for Knowledge:** you sit on a beach with water next to you, and the sea also reaches the tile 20 tiles away. A small pond at your feet is not enough, unless a far point happens to be in other water.

**To check a place,** count 20 tiles in each of the four directions. If you miss the water by a little, move a few tiles and count again.

## Conditions for each path

[code] "Near" and "far" are explained above.

| Path | Near | Far | Height |
|---|---|---|---|
| **Knowledge** | Water, and either sand as the most common tile or a big height difference | Water at one of the points | Up to 2000 dirt above the sea |
| **Love** | No water, grass, at least 5 tiles with [[flowers]] | Water at one of the points | Up to 2000 |
| **Hate** | No water, mycelium as the most common tile, and either one marsh, tundra, clay or tar tile or at least 4 thorn bushes | Anything | Up to 2000 |
| **Power** | Rock or cliff as the most common tile, or a big drop. Nothing much higher around | Nothing more than 400 dirt higher | Above 2000 |
| **Insanity** | Underground, no ore vein and no cave exit | Anything | Any |

- **A big height difference** is more than 100 dirt near you, or more than 400 dirt at a far point.
- **On the surface your own tile must be almost flat.** Its corners may differ by 10 dirt at most.
- **Moss, clay or tundra** must not be the most common tile near you. That blocks every surface path.
- If a place fits both Hate and Love, it counts as Hate.

## Changing a tile

[code]

| From | To | What to do |
|---|---|---|
| Knowledge | Love | Sand to flower grass is **not enough**. The water also has to go: no tile near you may be under water, but one far point must be. Raise the shore, or move 3 tiles inland. |
| Love | Knowledge | Bring water within 2 tiles and make sand the most common tile. |
| Love | Nothing | Leave fewer than 5 flower tiles. |
| Any surface path | Power | Raise the place above 2000 dirt, with rock or a big drop near it. Above that height only Power is possible. |

## Building a Love tile

[code] The safest area is plain grass on all 25 tiles, with flowers on 5 of them or more. Trees, bushes, dirt and rock among the grass do no harm.

A few kinds of tile spoil it, because of a quirk in how the game picks the second most common tile. Even **one** tile of sand, gravel, stone slabs or reed near you is enough.

## How to tell that it works

[code]

- At the end of the session you see "This is indeed a special place." This is not shown for Insanity.
- If the place belongs to another path, you may read "You gain no inspiration here for your own path."
- The thought you see after 5 seconds can give the path away. See [[Meditation messages]].

The question itself also needs time and skill. See [[Meditation]].

## Still to check

- [open] Does the sand quirk for Love exist on Wurm Online? Test: a working Love tile, with one of the 25 tiles changed to sand.
- [open] Has anybody turned a tile from one path to another on Wurm Online?
