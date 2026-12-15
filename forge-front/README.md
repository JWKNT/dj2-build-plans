# Forge Front

**Built** · House lead · Revision 1

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [stone line](../stone-line/) supersedes the south grille and uses its lower recess for the output drawer. Keep the hopper and drawer in place when restoring this front.

Face west from the [stone runner](../forge-runner/). The ironwork joins the [bench](../engineer-niche/) and the [forge apron](../forge-apron/). The bronze returns project one block into the aisle at ceiling height.
Keep the upper furnace faces exposed. Test the parts chest, heater and all three furnaces after fitting the surround.

## Construction order

1. **lamps** (2) Carve the two original glowstone blocks in place to match the gold lattice at the forge.
2. **trim** (8) Set silver on either side of the bench. Turn bronze over the lights. Use the existing ledge as backing.
3. **vents** (2) Fit a grille on each side of the forge. Keep the recesses below them open.
4. **feet** (6) Run dark Tyrian along the base of the furnace wall and under both lamp posts.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:andesite` | 7 | variation=7 | 0 |
| E | `chisel:tyrian` | 13 | variation=13 | 6 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| H | `minecraft:glowstone` | 0 |  | 0 |
| J | `chisel:factory` | 13 | variation=13 | 2 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `chisel:marble2` | 7 | variation=7 | 0 |
| S | `undergroundbiomes:metamorphic_stone` | 6 | type=soapstone | 0 |
| V | `chisel:factory` | 15 | variation=15 | 4 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 0, -9 | H | Reshape with the iron chisel in single mode. |
| 0, 0, -3 | H | Reshape with the iron chisel in single mode. |
| 0, -2, -9 | S | Replace the original stone with the matching panel. |
| 0, -1, -9 | M | Replace the original stone with the matching panel. |
| 1, 1, -9 | M | Replace the original stone with the matching panel. |
| 1, 1, -8 | M | Replace the original stone with the matching panel. |
| 1, 1, -4 | M | Replace the original stone with the matching panel. |
| 0, -2, -3 | S | Replace the original stone with the matching panel. |
| 0, -1, -3 | M | Replace the original stone with the matching panel. |
| 1, 1, -3 | M | Replace the original stone with the matching panel. |
| 0, -2, -2 | A | Replace the original stone with the matching panel. |
| 1, 1, -2 | A | Replace the original stone with the matching panel. |
| 0, -2, -1 | A | Replace the original stone with the matching panel. |
| 0, 0, -1 | A | Replace the original stone with the matching panel. |
| 0, -2, 1 | A | Replace the original stone with the matching panel. |
| 0, 0, 1 | A | Replace the original stone with the matching panel. |
| 0, -2, 2 | A | Replace the original stone with the matching panel. |
| 1, 1, 2 | A | Replace the original stone with the matching panel. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
