# Channeling
> Which spell gives the most skill for your favour, and why the answer changes as you level.

## In short

- [wo] Skillgain grows evenly with **casting time**. A 30-second spell gives three times as much as a 10-second one.{ref:Player measurements on Wurm Online, November 2026.}
- [wo] From skill 20 up, only a result from **0 to 40** gives skill.{ref:Reported by a Wurm Online player, December 2026.} So the difficulty has to fit your skill.
- [code] **Vessel** gives by far the most skill for your favour, for every god, from an effective skill of about 35 up.
- [code] At low skill the cheap easy spells win: Light Token, Morning Fog and Opulence.

## Skill per second

[wo] One priest measured these gains at Channeling 62.5 to 63.2:{ref:Player measurements on Wurm Online, November 2026.}

| Spell | Difficulty | Casting | Skill per cast | Per second |
|---|---|---|---|---|
| Dispel | 20 | 5 s | 0.0043 | 0.00086 |
| Bless | 10 | 10 s | 0.0087 | 0.00087 |
| Truehit | 15 | 10 s | 0.0087 | 0.00087 |
| Web Armour | 60 | 20 s | 0.0172 | 0.00086 |
| Blessings of the Dark | 60 | 20 s | 0.0172 | 0.00086 |
| Break Altar | 50 | 30 s | 0.0258 | 0.00086 |
| Dark Messenger | 40 | 30 s | 0.0260 | 0.00087 |
| Vessel | 70 | 30 s | 0.0254 | 0.00085 |

The gain per second is the same for all of them. The difficulty only decides **how often** you get it. Vessel was cast at the highest skill, 63.2, which explains its slightly lower number.

## Best spells for your god

[code] The number says how many seconds of casting that give skill you get for 100 favour. Vessel is left out because every god has it, and so are spells that need 70 faith.

{CHANNEL_GODS}

The skill in the heading is your **effective** skill, see [below](#your-effective-skill).

## Vessel

- [wo] A cast uses **7.5 favour** if you start as soon as you have that much: 5 for the spell and 2.5 that go into the gem. It takes 30 seconds.{ref:Player measurements on Wurm Online, November 2026.}
- [code] With more favour left the gem takes more, up to its QL. For training, cast at 7.5 favour or use poor gems.
- [code] **The stored favour is not lost.** The gem gives back twice as much as you put in. You can collect a whole pile of gems and take the favour out later.
- [code] Taking the favour out lowers the QL of the gem by half of the favour you get. A gem below 1 QL is gone.
- [wo] A gem **below 10 QL** stores nothing, so a cast uses only 5 favour. The gem loses 3 QL with each cast. That still gives skill, so poor gems are good for training.{ref:Player measurements on Wurm Online, November 2026. The code of Wurm Unlimited does the same.}
- [code] A gem that already holds favour cannot be used again until you take the favour out.
- [code] The difficulty is 70, so it is slow at low skill: with an effective skill of 40 only one cast in ten gives skill, with 70 it is two in five. A failure costs only 1 favour, so you lose time, not favour.

## All spells

[code] Sorted by the value at skill 70. The numbers mean the same as above.

{CHANNEL_TABLE}

How it is counted:

- The chance for a result from 0 to 40 comes from the roll formula in [[Skillgain]].
- A failed cast costs only a **fifth** of the favour. That makes hard spells cheaper than they look.
- The table leaves out attack spells, because they roll against the target, and all spells with a **cooldown**, because for training you cast again and again.
- Spells for **PvP servers** are left out: Corrupt, Zombie Infestation and Land of the Dead do not work elsewhere, and Cleanse is only good against mycelium. Libila gets Strongwall only on PvP servers.
- Vessel counts as 7.5 favour. What you get back from the gems later is extra.
- Spells below 30 in every column are left out too.
- The casting time of a few spells may differ on Wurm Online. The table has the values of Wurm Unlimited.

**The time matters too.** If you have more favour than time, do not look at this table. All spells give the same skill per second, so choose one with the best chance: a difficulty a bit below your effective skill.

## Your effective skill

- [code] Your alignment gives a bonus: how far it is from 0, minus 49. So 99 or more gives 50 or a little more.
- [code] Faith bonus of your deed and a strong domain of your god add to it.
- [code] With a total bonus of 50, Channeling 63 works like about 72, and Channeling 80 like about 85.
- [code] Every link adds 3 to the difficulty.
- [wo] Two links cost no skillgain. Each further one takes 15% away, up to 90%.{ref:Official patch notes of Wurm Online, 11 August 2020.}

The [Grinder](https://wurmaper.github.io/wurm-grinder/) counts your chance with all of these bonuses.

## Still to check

- [open] Does a failed cast cost a fifth of the favour on Wurm Online too?
- [open] Does a gem give back twice the favour on Wurm Online?
- [open] Benediction seems to add its 5 power after the roll. Then results from 5 to 44 on the screen give skill.
