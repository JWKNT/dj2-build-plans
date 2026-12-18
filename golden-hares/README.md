# Golden Hares

**Built** · House lead · Revision 1

Anchor at the west-facing gift chest beside the trophy alcove. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Four inlay patterns](hares.svg)
Use [the bit patterns](faces.json) after checking the four base blocks. The Java structure shows the blanks. Skip any finished inlay.
The sign, chest and trophies stay in place. Stand in the aisle for the west faces, then beside each lamp for the paw print. Use single-bit mode. Each pair exchanges 64 bits of graphite for 64 of gold. All four blocks should finish with 4,096 bits.

## Construction order

1. **floor** (2) Keep the two existing lamps. Each sits one step east of a plinth and one block lower.
2. **base** (2) Set the two graphite blocks. Work on one side at a time. Cut both motifs before swapping the bits.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:cobblestone` | 7 | variation=7 | 0 |
| E | `chisel:tyrian` | 13 | variation=13 | 2 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 0, -2 | B | Recover the old cobblestone plinth if it is still present. |
| 0, 0, 2 | B | Recover the old cobblestone plinth if it is still present. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
