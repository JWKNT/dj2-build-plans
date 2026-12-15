# Cane Return

**Built** · House lead · Revision 1

Anchor at the crafting table at the field edge. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The two lights replace stone. The four floor tiles show the existing path and require no new material.

## Construction order

1. **insets** (2) Recess lights into the upper course of stone, level with each other and aligned with the north arcade lights.
2. **crossing** (3) Retain the three existing oak blocks through the cane. The pier now stands one tile north of the crossing.
3. **turn** (1) Keep the sand at the turn. Harvest the cane above it and keep the drawer fronts accessible from the east.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| O | `chisel:planks-oak` | 0 | variation=0 | 3 |
| P | `minecraft:sand` | 0 | variant=sand | 1 |
| T | `chisel:cobblestone2` | 0 | variation=0 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -10, 1, 4 | T | insets |
| -10, 1, 10 | T | insets |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
