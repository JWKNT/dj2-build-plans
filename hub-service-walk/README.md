# Hub Service Walk

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This [hall](../me-hub/) service entrance follows the lower gallery. The fourteen new steps run level at -6. Each side has a solid guard. The three yellow lattice lamps guide the way to the service hatch.
The end rail in the main hall shell at (4, -5, 6) becomes a doorway after both sides have floors and guards. Keep it closed until then. The opening in the original gallery is at (4, -5, 21).
Use the upper floor center as the anchor. The separate five-block graphite post takes a west-facing ladder at (4, -5 through -1, 3). The ladder, hatch and insulated wiring are equipment. Keep the floor cover until the ladder works in both directions.

## Construction order

1. **walk** (14) Open the old gallery rail at (4, -5, 21). Lay the first lattice lamp immediately. Build north and check the light before every step.
2. **edge** (28) Extend both graphite edges. Keep the insulated branch above the walk clear.
3. **guard** (28) Raise both rails. Close off the north end until the service gallery is usable.
4. **ladder post** (5) Build upward from the gallery deck. The ladder fits directly west of this support.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 61 |
| L | `chisel:glowstone1` | 15 | variation=15 | 3 |
| S | `chisel:tyrian` | 15 | variation=15 | 11 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 4, -5, 21 | E | Before the first lamp |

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
