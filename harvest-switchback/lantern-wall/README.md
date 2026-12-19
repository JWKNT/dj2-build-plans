# Lantern Wall

**Built** · House lead · Revision 1

Anchor at the flush lamp opposite the first open window east of the harvest ladder. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![The two faces from inside the aisle](faces.svg)

Follow the lower aisle north from the [Harvest Switchback](../). The small lamp marks the turn beyond the north end. The wall sits one block behind the old posts to give both lanes a clear run.
Looking east, read the pattern from north on the left to south on the right. The two lamps sit below the branching silver lines.

```
SSBBBBBSS
BBSBBBSBB
BBBSBSBBB
BSBBSBBSB
GSGSBSGSG
BABBSBBAB
```

The west arch frames the wall from the machine bay. Its opening is three blocks wide and four high. The two outer blue blocks above the old rails sit one block beyond the arch on either side.

Checked all 73 placements and both lanes. The 24 floor tiles have at least three clear blocks overhead. Foot light ranges from 11 to 14.

## Construction order

1. **light** (5) Replace the three floor torches and the two torches on the marble posts one at a time. Keep the lights behind the windows in place.
2. **wall** (52) Face east from the lower aisle. Work from the ceiling down one column at a time. Recut four recovered glass blocks as steel glass for the windows.
3. **arch** (16) Face west. Build down from the ceiling to each lamp. Attach each blue shoulder to the side of the upright. Set the silver lintel four blocks above the walking surface.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 5 |
| B | `chisel:tyrian` | 11 | variation=11 | 41 |
| G | `chisel:glass` | 9 | variation=9 | 4 |
| I | `chisel:tyrian` | 0 | variation=0 | 0 |
| P | `minecraft:torch` | 5 | facing=up | 0 |
| Q | `minecraft:glass` | 0 |  | 0 |
| S | `chisel:tyrian` | 15 | variation=15 | 23 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 2, -5, -8 | I | Lift the raw panel with a pick. |
| 2, -6, -8 | Q | Recover with Silk Touch. |
| 2, -5, -2 | I | Lift the raw panel with a pick. |
| 2, -6, -2 | Q | Recover with Silk Touch. |
| 1, -6, -11 | Q | Recover with Silk Touch. |
| 2, -6, -12 | Q | Recover with Silk Touch. |
| 3, -5, -9 | Q | Recover with Silk Touch. |
| 3, -6, -9 | Q | Recover with Silk Touch. |
| 3, -5, -8 | I | Lift the raw panel with a pick. |
| 3, -5, -7 | I | Lift the raw panel with a pick. |
| 3, -6, -7 | Q | Recover with Silk Touch. |
| 3, -5, -6 | I | Lift the raw panel with a pick. |
| 3, -5, -3 | I | Lift the raw panel with a pick. |
| 3, -6, -3 | Q | Recover with Silk Touch. |
| 3, -5, -1 | I | Lift the raw panel with a pick. |
| 3, -6, -1 | Q | Recover with Silk Touch. |
| 1, -6, -12 | P | Swap the torch for an Aqua Lamp. |
| 3, -6, -8 | P | Swap the torch for an Aqua Lamp. |
| 3, -6, -2 | P | Swap the torch for an Aqua Lamp. |
| 0, -5, -7 | P | Swap the torch for an Aqua Lamp. |
| 0, -5, -3 | P | Swap the torch for an Aqua Lamp. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)

### Y -4

![Layer -4](layer--4.svg)

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)
