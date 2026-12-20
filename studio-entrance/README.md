# Studio Entrance

**Built** · House lead · Revision 2

Anchor at the center of the nine seared floor tiles in the former casting bay. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [studio](../foundry-studio/) opens along the eastern edge of the [Workshop Crossing](../workshop-crossing/). The two plans share five surface tiles. Count them once. The six supports below still alternate between dark Tyrian and Factory vents.
The old hopper run and ladder have already been removed. The change list records that initial conversion. Preserve the northwest casting line.

## Construction order

1. **soffit** (6) Fit the supports from the gallery below. Keep the rail, tank access, cable run and light sources clear.
2. **paving** (6) Match the crossing along the western edge. Count from north to south. Fit one brick tile, two graphite panels, one lamp and one graphite panel. Keep the stone at the turn.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 6 | variation=6 | 1 |
| E | `chisel:tyrian` | 13 | variation=13 | 6 |
| F | `chisel:factory1` | 3 | variation=3 | 0 |
| H | `minecraft:chest` | 3 | facing=south | 0 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |
| N | `minecraft:hopper` | 2 | enabled=true, facing=north | 0 |
| R | `minecraft:ladder` | 2 | facing=north | 0 |
| T | `chisel:cobblestone` | 7 | variation=7 | 1 |
| V | `chisel:factory` | 13 | variation=13 | 3 |
| W | `minecraft:hopper` | 4 | enabled=true, facing=west | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 1, 4, -3 | R | Recover the unused ladder. Keep its backing pier. |
| 1, 3, -3 | R | Recover the unused ladder. Keep its backing pier. |
| 1, 2, -3 | R | Recover the unused ladder. Keep its backing pier. |
| -3, 1, 2 | F | Recover the old cover. Check the catch chest for any pieces. |
| -2, 0, 2 | W | Recover the empty hopper after the backing is in place. |
| -3, 0, 2 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, 1 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, 0 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, -1 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, -2 | H | Move the original rod to Casting Stores and recover the empty chest. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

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
