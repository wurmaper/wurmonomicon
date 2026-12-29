# Skillgain
> Which rolls give skill, and what difficulty to look for.

## In short

- [wo] From skill 20 up, only a roll **between 0 and 40** gives skill. A failure gives nothing, and neither does a very good result.{ref:Reported by a Wurm Online player, December 2026. No test log yet.}
- [wo] Below skill 20, **every success** gives skill.{ref:Reported by a Wurm Online player, December 2026. No test log yet.}
- [code] At best, 52 to 53% of rolls land between 0 and 40. No setup does better.
- [code] From skill 40 up, the best difficulty is clearly **below** your effective skill.

## The roll

[code]

Most actions compare your effective skill with a difficulty. The game then draws a random result between -100 and 100. Below 0 is a failure.

The result follows a bell curve. With skill *s* and difficulty *d*:

- the centre is `(s³ - d³) / 50000 + (s - d)`
- the width is `30 - |s - d| / 4`

The further apart *s* and *d* are, the narrower the curve. At equal values the centre is 0, so half of the rolls fail.{ref:Wurm Unlimited server code, class Skill.}

## Chance of skillgain

[code] Share of rolls that give skill, in percent. "Effective skill" already includes the tool and bonuses. The best values in each row are bold.

{SKILLGAIN_TABLE}

The row for skill 10 uses the below-20 rule, so there the easiest action always wins. It assumes that your real skill is below 20, not only the effective one.

## Effective skill

[code]

A tool pulls your skill towards its quality (QL):

- QL at or below your skill: `(skill + QL) / 2`
- QL above your skill: `skill + skill × (QL - skill) / 100`{ref:Wurm Unlimited server code, class Skill.}

Bonuses from other skills are added after that. A total bonus *b* (70 at most) on an effective skill *e* adds the smaller of `e` and `(100 + e) / 2 - e`, multiplied by `b / 100`.

A bad tool lowers your effective skill. At high skill that can bring rolls back under 40.

## How much one roll gives

- [code] The size of the gain depends on your skill level, not on the result. A roll of 1 gives as much as a roll of 39.{ref:Wurm Unlimited server code, class Skill.}
- [wo] The difficulty does not change the size either, only the chance.{ref:Player measurements on Wurm Online, November 2026, spells of difficulty 10 to 70.}
- [wo] The gain **grows evenly with time**: a 30-second action gives three times as much as a 10-second one. See the [measurements](channeling.html#skill-per-second).{ref:Player measurements on Wurm Online, November 2026, spells of 5 to 30 seconds.}
- [code] Wurm Unlimited often uses a fixed time instead, so its skill per hour does not carry over.

## Channeling

Main article: [[Channeling]]

- [wo] Only results from 0 to 40 give skill.{ref:Reported by a Wurm Online player, December 2026. No test log yet.}
- [wo] Up to 2 linked priests cost nothing. Each further one reduces skillgain by 15%, up to 90%.{ref:<a href="https://store.steampowered.com/news/posts/?appids=1179680&amp;enddate=1598495179">Wurm Online patch notes, 11 August 2020</a>.}
- [open] Players recommend a difficulty 10 to 15 away from your Channeling skill.
- [open] Benediction seems to add its 5 power after the roll. If so, the power you see must be between 5 and 44 for skillgain. This rests on a single cast.

## Still to check

- [open] Is a roll of exactly 40 in or out? The code excludes it.
- [open] The measurements of time come from Channeling. Is it the same for other skills?

## See also

- [[Repairing]]
- [[Body stamina]]
- [[Alcohol and difficulty]]
- [[Item table]]

Try your own numbers in the [Grinder](https://wurmaper.github.io/wurm-grinder/).
