# Relay Bay

**Built** · House lead · Revision 2

Anchor at the ladder rung level with the middle gallery floor at foot height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The two lanterns flank the original power pole beside the [cobble spring](../cobble-spring/). The north aisle runs uninterrupted from the spring to the next machine.
The [service clearances](keep.json) mark the live drops, floor openings and walking space. Check the wires before placing blocks. The pole and wiring are existing equipment.

## Construction order

1. **crown** (22) Hang two marble keys from the ceiling. Wrap the dark cornice around each one. Step back above the north panes for the cable run.
2. **sill** (6) Place the center block first, then extend the blue ends from it. Leave the conduit space beneath the north ends empty.
3. **lamp** (2) Stand a torch on each dark center block before enclosing the sides.
4. **glass** (10) Glaze the ends and cover the torch from above.
5. **case** (12) Fit the outside rib and glass strip. Keep the south corners below the cornice open to the stairs.
6. **pendants** (5) Add a blue ceiling block on the east to match the existing one on the west. Hang each Aqua Lamp from a bronze fitting. Recover the two torch stands once the lamps are lit.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 2 |
| B | `chisel:tyrian` | 11 | variation=11 | 17 |
| C | `chisel:glass` | 9 | variation=9 | 16 |
| E | `chisel:tyrian` | 13 | variation=13 | 16 |
| F | `chisel:factory` | 14 | variation=14 | 2 |
| M | `chisel:marble2` | 7 | variation=7 | 2 |
| R | `minecraft:torch` | 5 | facing=up | 2 |
| Y | `chisel:factory` | 6 | variation=6 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -15, 1, -8 | R | Recover after the hanging lamp is lit. |
| -15, 0, -8 | Y | Remove the striped stand once the torch is clear. |
| -7, 1, -8 | R | Recover after the hanging lamp is lit. |
| -7, 0, -8 | Y | Remove the striped stand once the torch is clear. |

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
