# Mill Soffit

**In progress** · House lead · Revision 1

Anchor at the ladder rung level with the middle gallery floor at foot height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The overhead machine gallery stays open. Work from the service floor. Reclaim all timber, including the top slabs, and keep the embedded lights.

## Construction order

1. **retained** (3) Keep three inset lights in the beam. Leave the two low lanterns and their plinths in place.
2. **spine** (14) Join the three lights with copper panels and darker sockets.
3. **returns** (4) Extend a blue circuit tile north above each socket pair.
4. **recess** (17) Run a graphite band behind the beam. Align five silver keys with the door centers above.
5. **edge** (17) Align blue circuits with the keys. Put blue Tyrian alongside them and silver between the pairs.
6. **posts** (4) Link both lanterns to the beam with two pale metal blocks apiece.
7. **brackets** (6) Fit the four dark outer brackets and the two blue inner brackets last.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `minecraft:wooden_slab` | 8 | half=top, variant=oak | 0 |
| B | `chisel:tyrian` | 11 | variation=11 | 6 |
| C | `chisel:factory1` | 0 | variation=0 | 9 |
| D | `minecraft:log` | 0 | axis=y, variant=oak | 0 |
| E | `chisel:tyrian` | 13 | variation=13 | 12 |
| H | `minecraft:glowstone` | 0 |  | 3 |
| J | `chisel:factory` | 15 | variation=15 | 4 |
| P | `minecraft:planks` | 0 | variant=oak | 0 |
| S | `chisel:tyrian` | 15 | variation=15 | 13 |
| U | `chisel:factory` | 14 | variation=14 | 10 |
| V | `chisel:factory1` | 3 | variation=3 | 8 |
| Y | `minecraft:planks` | 2 | variant=birch | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -15, -1, -5 | P | Recover timber |
| -12, -1, -5 | P | Recover timber |
| -8, -1, -5 | P | Recover timber |
| -5, -1, -5 | P | Recover timber |
| -15, -1, -3 | P | Recover timber |
| -15, -3, -4 | D | Recover timber |
| -15, -2, -4 | D | Recover timber |
| -15, -1, -4 | D | Recover timber |
| -5, -1, -3 | P | Recover timber |
| -5, -3, -4 | D | Recover timber |
| -5, -2, -4 | D | Recover timber |
| -5, -1, -4 | D | Recover timber |
| -16, -2, -4 | A | Recover timber |
| -14, -2, -4 | A | Recover timber |
| -11, -2, -4 | A | Recover timber |
| -9, -2, -4 | A | Recover timber |
| -6, -2, -4 | A | Recover timber |
| -4, -2, -4 | A | Recover timber |
| -17, -1, -4 | Y | Recover timber |
| -16, -1, -4 | Y | Recover timber |
| -14, -1, -4 | Y | Recover timber |
| -13, -1, -4 | Y | Recover timber |
| -12, -1, -4 | Y | Recover timber |
| -11, -1, -4 | Y | Recover timber |
| -9, -1, -4 | Y | Recover timber |
| -8, -1, -4 | Y | Recover timber |
| -7, -1, -4 | Y | Recover timber |
| -6, -1, -4 | Y | Recover timber |
| -4, -1, -4 | Y | Recover timber |
| -3, -1, -4 | Y | Recover timber |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)
