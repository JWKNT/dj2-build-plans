# Harvest Ceilings

**Built** · Reference · Revision 2

Anchor at the stone irrigation cap in the northern ceiling. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The north and south irrigation caps are ten blocks apart. The [return crossing](../cane-return/) shares the recessed light. Count it once.

## Construction order

1. **retain** (230) Reference only. Keep existing lamps, both irrigation caps and the farm above.
2. **recess** (1) At the west end of the shared border, recess a west-facing torch under the steel glass. Attach it to the blue block immediately east.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 58 |
| E | `chisel:tyrian` | 13 | variation=13 | 39 |
| J | `minecraft:torch` | 2 | facing=west | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 36 |
| M | `chisel:hardenedclay1` | 0 | variation=0 | 33 |
| S | `chisel:tyrian` | 15 | variation=15 | 62 |
| T | `chisel:cobblestone` | 7 | variation=7 | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -5, 1, 5 | E | Replace during the recess phase. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
