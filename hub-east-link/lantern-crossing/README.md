# Lantern Crossing

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Twin Hearths](twin-hearths/) now occupy the outer two lanes on each side at east 17 through 20. The [Grid Power bench](twin-hearths/#grid-power-bench) follows at east 22 and 23 on the south side. Keep the three middle lanes open. The survey below predates the hearths and bench.

This revision widens the [east link](../) and the west end of the [Foundry](../../aster-foundry/). Apply the change list to both original plans. Leave the dark floor strips in place as guides through the hall gate.
The six rows at east 17 through 22 now have seven walking lanes. All 42 positions had three blocks of headroom and block light from 10 to 14 when checked. The opening into the hall is five wide. Keep the middle three lanes open during repairs.
Both gold lamps came from the old rails. The [service walk](../../foundry-service-walk/) runs directly below the south lane. Leave the relay, silver arm and all three wires in place.

![Elevation at east 20 and deck from above](profile.svg)

## Construction order

1. **floor** (22) Work one side at a time from east 22 back toward the hall. Extend the silver beside the old rail. Place the graphite footing along the outer edge before advancing.
2. **rail** (12) Set each rail as its footing goes in. Pair the cyan insets around the dark lamp post. Open the old rail only after the outer one is continuous.
3. **lamp** (2) Move each gold lamp two blocks out and one block up to the top of its post.
4. **arch** (20) Raise the two sides together. Set the center last. Keep staging clear of the three center lanes.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 1 |
| C | `minecraft:concrete` | 9 | color=cyan | 8 |
| E | `chisel:tyrian` | 13 | variation=13 | 26 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| S | `chisel:tyrian` | 15 | variation=15 | 19 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 22, 1, -3 | S | Open the end of the side lane first. Reuse the silver. |
| 21, 1, -2 | S | Lift after securing the same side with the new rail. Reuse the Tyrian. |
| 20, 1, -2 | L | Move the lamp to the new post on the same side using Silk Touch. |
| 19, 1, -2 | E | Lift after securing the same side with the new rail. Reuse the Tyrian. |
| 18, 1, -2 | E | Lift after securing the same side with the new rail. Reuse the Tyrian. |
| 17, 1, -2 | E | Lift after securing the same side with the new rail. Reuse the Tyrian. |
| 22, 1, 3 | S | Open the end of the side lane first. Reuse the silver. |
| 21, 1, 2 | S | Lift after securing the same side with the new rail. Reuse the Tyrian. |
| 20, 1, 2 | L | Move the lamp to the new post on the same side using Silk Touch. |
| 19, 1, 2 | E | Lift after securing the same side with the new rail. Reuse the Tyrian. |
| 18, 1, 2 | E | Lift after securing the same side with the new rail. Reuse the Tyrian. |
| 17, 1, 2 | E | Lift after securing the same side with the new rail. Reuse the Tyrian. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)

### Y +7

![Layer 7](layer-7.svg)

### Y +8

![Layer 8](layer-8.svg)
