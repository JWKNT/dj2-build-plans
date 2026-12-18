# Astrolabe Garden

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller in Aster Hall. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Paving and north ring](garden.svg)

A blue diamond marks the middle of the court. Four beds frame the three paths through the diamond. The three center lanes line up with the opening in the ring.
The ring stands on the third row from the north. From [Granite Descent](../granite-descent/) the valley shows through the middle.

## Construction order

1. **paving** (177) Build out from Granite Descent along the middle lane. Set the soil flush with the limestone and fit the lights in pairs.
2. **edge** (37) Close both sides as the court widens. Keep a line of sight over the low rail.
3. **ring** (33) Build the two feet on the north prismarine arcs. Step out to the sides of the circle. Join both halves over the middle lane.
4. **planting** (56) Plant seven sunflowers in each bed. Each flower makes both halves shown on the drawings.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 16 |
| D | `minecraft:dirt` | 0 | variant=dirt, snowy=false | 28 |
| E | `chisel:tyrian` | 13 | variation=13 | 31 |
| F | `minecraft:double_plant` | 0 | half=lower, variant=sunflower, facing=north | 28 |
| K | `atum:limestone` | 0 |  | 125 |
| L | `divinerpg:aqua_lamp` | 0 |  | 8 |
| P | `minecraft:prismarine` | 0 | variant=prismarine | 39 |
| U | `minecraft:double_plant` | 10 | half=upper, variant=sunflower, facing=north | 28 |
| W | `chisel:marble2` | 7 | variation=7 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -27, -2, -29 | E | Open after guarding the new landing. Keep both corner blocks. |
| -26, -2, -29 | W | Open after guarding the new landing. Keep both corner blocks. |
| -25, -2, -29 | E | Open after guarding the new landing. Keep both corner blocks. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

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

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)
