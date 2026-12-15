# Fishing Court

**In progress** · Lead builder · Revision 1

Anchor at the middle recessed light in the compass rose. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The three old guard blocks are outside the structure bounds. Keep them through construction. The new approach meets the old pavilion at the north end.
Leave two blocks of headroom above the deck. The two water layers represent final still sources. Fill them in stages by hand. Use the coordinates for planning and do not paste into the live base.

## Glass railing handoff

[Progress snapshot](progress.json) · 428 of 662 targets verified. All 98 deck positions and seven parapet lamps are in place. Seven rim blocks were checked before the lamps covered them. The walking loop has two clear blocks above every path tile. The lowest measured block light at foot height was 11 before the glass.

The east deck assignment is closed. The glazing builder has the 34 blue glass positions selected by `--handoff`. Wait for the material delivery and a private start message. Match key A, blue stained glass with metadata 11. Leave the seven lamps and the three pavilion guard blocks intact. Check every target before placing. Report any mismatch and leave both water layers to the lead.

## Construction order

1. **bracket** (18) Built. The support steps up from the existing lower terrace.
2. **mosaic** (201) Built. All 201 tiles were matched against the plan before covering them.
3. **sill** (9) Built. Retain the three-wide return stair while access is needed.
4. **foundation** (95) Built. The final stair tile is in place.
5. **deck** (98) Built and checked, including the flush lamp.
6. **parapet** (41) Enclose the exposed rim, verify light and headroom and check the full walking loop.
7. **water-base** (100) After testing the seal, make 100 still sources on the mosaic. Verify each cell.
8. **water-surface** (100) Fill the upper layer only after checking the lower level. Test casting, return routes and lighting.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `minecraft:stained_glass` | 11 | color=blue | 34 |
| B | `chisel:tyrian` | 11 | variation=11 | 105 |
| H | `minecraft:glowstone` | 0 |  | 0 |
| L | `chisel:glowstone1` | 15 | variation=15 | 17 |
| O | `chisel:planks-oak` | 0 | variation=0 | 45 |
| P | `minecraft:planks` | 0 | variant=oak | 11 |
| S | `chisel:tyrian` | 15 | variation=15 | 64 |
| T | `chisel:cobblestone` | 7 | variation=7 | 186 |
| W | `minecraft:water` | 0 | level=0 | 200 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 3, -8 | T | Open only after commissioning. Recover and store drops. |
| 0, 3, -8 | H | Open only after commissioning. Recover and store drops. |
| 1, 3, -8 | T | Open only after commissioning. Recover and store drops. |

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
