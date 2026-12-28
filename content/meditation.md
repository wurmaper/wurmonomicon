# Meditation
> Where the paths are, how the questions work and what each path gives.

## In short

- [code] You need Meditating 15 to start a path. Without a path the skill stops at 20.
- [code] Each path has its own kind of place. Only the right place gives you questions.
- [code] A wrong answer restarts the waiting time.
- All questions with answers are on [[Meditation questions]]. The texts you see during a session are on [[Meditation messages]].

## A session

[code]

- A session takes 110 to 130 seconds. After 5 seconds you may fail to relax, which ends it.
- To gain skill, move at least 10 tiles north, south, east or west from your last session.
- From skill 20 on, sessions less than 30 minutes apart give no skill.
- From skill 20 on, a counter also limits you to 5 sessions. It drops by one when more than 3 hours have passed since the last one that counted.
- A rare rug gives 10% more skill per rarity level.{ref:Wurm Unlimited server code, class Cults.}

## Where the paths are

Main article: [[Special tiles]]

[code] The game decides from the terrain around you, so the same tile can change its path when the terrain changes.

| Path | Place |
|---|---|
| Insanity | Underground, away from ore veins and cave exits |
| Power | Very high in the mountains, on rock or beside a steep drop |
| Love | Grass with flowers, close to water but not beside it |
| Knowledge | Beside water, on sand or by a steep height difference |
| Hate | Mycelium with some marsh, tundra, clay, tar or thorn bushes |

## Getting the next question

[code] At path level *L* you need three things:

- **Time:** `L × L / 2` days since your last answer, and never more than 18 days. Level 1 takes 1 day. The wait is halved if your skill is above `15 × L`.
- **Skill:** more than `10 × L - 30`. Above skill 90 this no longer matters.
- **A successful roll** against difficulty `10 × L + 1`. If it fails, no question appears and you can try again.

Answering wrong restarts the wait. Closing the question does not.{ref:Wurm Unlimited server code, class Cultist.}

## What the paths give

[code] The active abilities can be used every 18 hours, except where noted.

| Level | Love | Hate | Knowledge | Insanity | Power |
|---|---|---|---|---|---|
| 4 | Refresh a person | More damage to structures, 15 min | Creature information | Clean wounds, every hour | Ignore traps, 30 min |
| 7 | Enchant nature | More war damage, 15 min | Information about the area | Fill up without food | Create lava |
| 9 | Enemies leave you alone, 3 min | Spread fear, 3 min | Your items do not decay | Teleport, every hour | No elemental damage, 30 min |
| 11 | Faster healing | Immune to hostile spells | More skillgain | Less physical damage | No stamina use |

- [code] From level 12, every path can recall home. The wait is 12 hours and drops by one hour per level, down to 1 hour.
- [code] From level 13, every path has a strong close-range attack. The wait is 2 hours and drops by 6 minutes per level, down to 1 hour.

## Still to check

- [open] Wurm Online has changed some path abilities over the years. Which rows above are out of date?

## See also

- [[Special tiles]]
- [[Meditation questions]]
- [[Meditation messages]]
- [[Skillgain]]
