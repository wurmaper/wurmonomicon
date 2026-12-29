# Bloodthirst
> A weapon enchant that grows with every kill, up to a power of 10,000.

## In short

- [wo] Every creature you kill adds its **combat rating** to the power.{ref:Official patch notes of Wurm Online, 10 March 2017.}
- [wo] Bred creatures and zombies add nothing.{ref:Official patch notes of Wurm Online, 28 September 2020.}
- [wo] Reaching 10,000 is not a problem for a weapon you use a lot.{ref:Player report, December 2026.}
- [code] At 10,000 it adds the same damage to every hit, about 9,000 points with a weapon of 90 QL. It is the best damage enchant for most weapons.

## How the power grows

- [wo] **Casting** gets you to about 1,000. A cast only counts if its power is higher than a tenth of the current power. Going to 1,000 is about as hard as a normal cast to 100.
- [wo] **Kills** do the rest. Up to 5,000 you get the full rating of the creature. From 5,000 to 7,500 this falls to half, and it stays at half up to 10,000.
- [wo] **Killing a player** gives 30.
- [code] The weapon with Bloodthirst has to strike the killing blow. Kills by your pet, a guard or a friend add nothing.
- [code] Killing guards adds nothing. Tamed creatures of other people give only half.

From 1,000 to 10,000 you need creatures with a total rating of about {BT_TOTAL}. More than two thirds of that is spent above 5,000.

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

[code] The bonus is `QL/100 × power`. It is added to the damage before the metal and body strength are counted, so adamantine makes it stronger too. The bonus is the same for a light and a heavy weapon, so light and fast weapons gain the most.

{BT_WEAPONS}

These numbers are for QL 90, body strength 30. Flaming Aura at power 100 adds 33% to every weapon. The last column shows the power at which Bloodthirst becomes better than that. For all weapons together, see [[Weapons]].

## Casting it

[code] Only a priest of Libila can cast it in Wurm Unlimited. It needs 31 faith and 50 favour, and has a difficulty of 60. It cannot be combined with Flaming Aura, Frostbrand, Rotting Touch, Essence Drain, Venom or Life Transfer. It goes together with Circle of Cunning and with Wind of Ages, Blessings of the Dark or Nimbleness.

## Still to check

- [open] Are the ratings of the creatures the same on Wurm Online? Test: examine the weapon before and after a kill, with the power below 5,000.
