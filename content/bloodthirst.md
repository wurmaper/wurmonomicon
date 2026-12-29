# Bloodthirst
> A weapon enchant that grows with every kill, up to a power of 10,000.

## In short

- [wo] Every creature you kill adds its **combat rating** to the power.{ref:Official patch notes of Wurm Online, 10 March 2017.}
- [wo] Bred creatures and zombies add nothing.{ref:Official patch notes of Wurm Online, 28 September 2020.}
- [wo] Reaching 10,000 is not a problem for a weapon you use a lot.{ref:Player report, December 2026.}
- [wo] The damage bonus is a **percentage: up to 33% at 10,000**. It has worked this way on all servers since December 2018.{ref:Official patch notes of Wurm Online, December 2018.}

## How the power grows

- [wo] **Casting** gets you to about 1,000. A cast only counts if its power is higher than a tenth of the current power. Going to 1,000 is about as hard as a normal cast to 100.
- [wo] **Kills** do the rest. Each one adds its rating. This used to slow down above 5,000. That rule was removed for Epic in November 2017, and the Epic rules came to all servers in December 2018.{ref:Official patch notes of Wurm Online, 2 November 2017 and December 2018.}
- [wo] **Killing a player** gives 30.
- [code] The weapon with Bloodthirst has to strike the killing blow. Kills by your pet, a guard or a friend add nothing.
- [code] Killing guards adds nothing. Tamed creatures of other people give only half.

So from 1,000 to 10,000 you need creatures with a total rating of 9,000.

## Power for each creature

[code] The basic rating comes from Wurm Unlimited. Age and condition change it, see below. The last column counts aged creatures (× 1.2) without a condition, all of the same kind.

{BT_CREATURES}

## Age and condition

[code] Multiply the rating by both.

| Age | Rating |
|---|---|
| Young | × 0.9 |
| Adolescent | × 1 |
| Mature | × 1.1 |
| Aged | × 1.2 |
| Old | × 1.3 |
| Venerable | × 1.4 |

| Condition | Rating |
|---|---|
| Champion | × 6 |
| Greenish | × 3 |
| Raging | × 2 |
| Fierce | × 1.6 |
| Angry, hardened | × 1.3 |
| Alert, lurking, sly, scared | × 1 |
| Slow, diseased | × 0.5 |

**Example:** a venerable troll gives 12 × 1.4 = 16.8. A venerable champion troll gives 12 × 1.4 × 6 = 100.8.

## What it does for a weapon

[code] The bonus is `QL/100 × power / 30,000`, so the QL of the weapon counts too.

{BT_BONUS}

- **Weapons of the same QL gain the same percentage,** light or heavy.
- **Compared with Flaming Aura and Frostbrand:** Bloodthirst at 10,000 adds as much as a Flaming Aura whose power equals the QL of the weapon. On a weapon of 90 QL, that is a Flaming Aura of 90. Flaming Aura works in full from the first hit, while Bloodthirst needs the kills first.
- [wo] **Infection:** each hit has a chance of power / 100,000 to cause an infection wound, so 1 in 10 at a power of 10,000. This wound ignores the glance rate of armour. It heals or gets worse every minute, and gets worse quickly if nobody treats it.{ref:Official patch notes of Wurm Online, December 2018.}

Older guides, and Wurm Unlimited on normal servers, add a fixed amount of damage instead. That is no longer true on Wurm Online. For all weapons together, see [[Weapons]].

## Casting it

[code] Only a priest of Libila can cast it in Wurm Unlimited. It needs 31 faith and 50 favour, and has a difficulty of 60. It cannot be combined with Flaming Aura, Frostbrand, Rotting Touch, Essence Drain, Venom or Life Transfer. It goes together with Circle of Cunning and with Wind of Ages, Blessings of the Dark or Nimbleness. Mind Stealer and one Demise can be added too.

## Still to check

- [open] Are the ratings of the creatures the same on Wurm Online? Test: examine the weapon before and after a kill. A venerable troll should add 16.8.
- [open] Do kills really count in full above 5,000? Test: the same creature, once below 5,000 and once above 7,500.
