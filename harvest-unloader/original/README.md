# Harvest Unloader

**Retired. Historical record only. See the [current counter](../../harvest-counter/).** · House lead · Revision 1

Anchor at the westernmost hopper below the north return track. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Park the cart on the east brake before lifting any rail. Shear the acacia screen from the aisle. Check the entire line before releasing the brake and restarting the cart southbound.
The first measured lap took about a minute. Fourteen aubergines and two seeds cleared while a berry was collected.

## Construction order

1. **track** (4) Seat each dropper rail directly above an enabled hopper. Keep both outer rails straight and the six adjacent bends intact.
2. **canopy** (4) After collecting any old rails in the last hopper, restore the four persistent acacia leaves under the beam.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `minecraft:leaves2` | 4 | variant=acacia, decayable=false, check_decay=false | 4 |
| D | `tconstruct:wood_rail_trapdoor` | 1 | shape=east_west | 4 |
| R | `minecraft:rail` | 1 | shape=east_west | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 1, 0 | R | Replace the straight rail over its hopper while the cart is parked. |
| 1, 1, 0 | R | Replace the straight rail over its hopper while the cart is parked. |
| 2, 1, 0 | R | Replace the straight rail over its hopper while the cart is parked. |
| 3, 1, 0 | R | Replace the straight rail over its hopper while the cart is parked. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Layer 1](layer-1.svg)
