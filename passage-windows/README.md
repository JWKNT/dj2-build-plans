# Passage Windows

**Built** · House lead · Revision 1

Anchor at the northern of the two lower east-facing stone brick steps at the grand stair landing. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Align with the [east passage](../east-passage/). Both windows face south. Keep the XP deck controls and the north turn accessible.

## Construction order

1. **parapet** (7) Preserve the whole sill and all three Factory bases above the drop.
2. **posts** (12) Frame the west corner first. Lift the other two torches one at a time. Check floor light after each change. Raise graphite uprights and cap with blue.
3. **west** (8) Fit a two by two light of Ornate Steel glass immediately above the graphite sill. Add a silver lintel and continue the blue band.
4. **east** (8) Repeat at the deck end. Check the side turn, both walking lanes and the view through the glass.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:factory` | 15 | variation=15 | 3 |
| B | `chisel:tyrian` | 11 | variation=11 | 7 |
| E | `chisel:tyrian` | 13 | variation=13 | 13 |
| R | `minecraft:torch` | 5 | facing=up | 0 |
| S | `chisel:tyrian` | 15 | variation=15 | 4 |
| V | `chisel:glass` | 6 | variation=6 | 8 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 3, 2, 2 | R | Recover the torch before raising the upright. |
| 6, 2, 2 | R | Recover the torch before raising the upright. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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
