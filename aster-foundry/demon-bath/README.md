# Demon Bath

**Built** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Aster Foundry](../) and [Heavy Machinery](../../heavy-machinery/) share this small bath on the north edge of the road. Two gold lamps mark its side ledges. Use the front from the silver road.
The structure file is dry. After checking the solid floor, four Nether bricks, guard and surrounding fire clearance, place a single lava source at east 43, up 1, north 5. Never remove a side or the floor while the bath is full.

## Casting from the road

Stand on the road at east 43, up 1, north 3. Face north through the opening. Check that the lava source is still surrounded by all four bricks and the guard is intact.

1. Switch the item magnet off. Toss one gold ingot over the front brick into the center of the bath.
2. Wait for the conversion. If the ingot lands out of reach, use the magnet from the road and switch it off again. An active magnet can pull the gold back before it reaches the lava.
3. Check the item in your inventory before the next toss. Count only Demon Ingots. Leave the rim clear.

The last batch returned 12 Demon Ingots from 12 gold without stepping onto the rim.

## Construction order

1. **bed** (8) Span the gap between the two machine halls with two courses of black granite cobble flush with the road.
2. **shoulder** (4) Fit the corner bricks and the narrow east ledge.
3. **rim** (4) Set the back and both sides first. Exchange the single graphite rail tile for the front Nether brick.
4. **guard** (5) Wrap the back and both sides in Nether brick fence. Keep the center of the front open for the operator.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `minecraft:nether_brick` | 0 |  | 4 |
| C | `undergroundbiomes:igneous_cobble` | 1 | type=black_granite | 8 |
| E | `chisel:tyrian` | 13 | variation=13 | 0 |
| F | `minecraft:nether_brick_fence` | 0 |  | 5 |
| K | `undergroundbiomes:igneous_brick` | 1 | type=black_granite | 4 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 43, 1, -4 | E | Recover the graphite rail tile after completing the floor. Replace it with the front brick. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
