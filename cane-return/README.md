# Cane Return

**Built** · House lead · Revision 2

Anchor at the crafting table at the field edge. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [cane gallery](../cane-gallery/) supports the west lamp. The [harvest ceiling](../harvest-ceilings/) includes the east lamp. Both plans show the same east torch. Count it once.
Light along the eight-block crossing measured 11 to 13. The builder reported the west torch facing east. Its mount hid it from the lower aisle.

## Construction order

1. **insets** (2) Recess lights into the upper course of stone, level with each other and aligned with the north arcade lights.
2. **crossing** (4) Inlay two flush steel glass blocks with two oak blocks between them.
3. **turn** (1) Keep the sand at the turn. Harvest the cane above it and keep the drawer fronts accessible from the east.
4. **recess** (2) Work from below. Attach the west torch to the east face of the blue beam, and the east torch to the west face of its support.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| G | `chisel:glass` | 9 | variation=9 | 2 |
| I | `minecraft:torch` | 1 | facing=east | 1 |
| J | `minecraft:torch` | 2 | facing=west | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| O | `chisel:planks-oak` | 0 | variation=0 | 2 |
| P | `minecraft:sand` | 0 | variant=sand | 1 |
| T | `chisel:cobblestone2` | 0 | variation=0 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -10, 1, 4 | T | insets |
| -10, 1, 10 | T | insets |
| -8, -1, 12 | O | Replace during the crossing phase. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
