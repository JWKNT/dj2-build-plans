# Spring Hood

**Built** · House lead · Revision 1

Anchor at the andesite block that replaced the hopper, one block down and one south of the north Aqua Lamp. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Spring hood from the machine aisle](hood.svg)

The hood fits above the former [cobble spring](../cobble-spring/). Its two end steps remain open for service. The metalwork uses 18 reclaimed Factory Blocks. The two circuits over the aisle repeat the colors of the lamp windows.

Both fixtures measured 14 block light. The former torch position measured 10 after removal. The [floor survey](light.json) covers 58 clear locations with a minimum reading of 8. Leave the separate torch farther along the diesel aisle in place until that section has its own lighting.

## Construction order

1. **beam** (6) Fit the two bronze ends and two pale columns, then the vent pair under the existing ceiling.
2. **hood** (6) Place the two grinder faces below the vents. Drop the gold circuit pair above the lava window and the blue pair above water.
3. **ties** (6) Bridge two blocks east at both ends. Fit the matching circuit below each outer end. Leave three blocks clear over the walkway.
4. **lighting** (2) Attach the torches facing west under the crossbars. Check the light before lifting the old floor torch.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| D | `chisel:factory` | 12 | variation=12 | 2 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| H | `chisel:factory` | 10 | variation=10 | 3 |
| J | `minecraft:torch` | 2 | facing=west | 2 |
| Q | `chisel:factory1` | 0 | variation=0 | 3 |
| R | `chisel:factory1` | 3 | variation=3 | 2 |
| T | `minecraft:torch` | 5 | facing=up | 0 |
| V | `chisel:factory` | 15 | variation=15 | 4 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 3, 0, -2 | T | Lift after the two overhead lights are on. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)
