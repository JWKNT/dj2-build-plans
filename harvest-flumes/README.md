# Harvest Flumes

**In progress** · House lead · Revision 1

Anchor at the central drawer controller of the lower harvest counter. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Walk from the ladder to the [crop drawers](../harvest-counter/) on flat hempcrete. The clear service side of each beam faces the outer wall. Look up from that strip to check for items.
Bring 23 itemducts to start. Reuse 11 from the first aisle on the second and return the last 11 to stores. Both aisles together use 12 extra ducts, 24 blue Tyrian, 12 marble and 6 lamps.
The Java structure shows the added blocks only. It omits the existing equipment and floor. Place the ducts by hand for automatic connections.

## Construction order

1. **bridge** (34) Work on one side at a time. Join the two existing elbows with seventeen clear itemducts overhead. Check both arms of each joint. Recover the eleven straight floor sections only when the upper path is connected and the old path is empty.
2. **soffit** (22) Line the underside of each run in blue with paired marble bands and three recessed lights. Keep both end risers accessible.
3. **fascia** (20) Frame the inside face with three blue bays. Stop at the fourth marble block, before the rail curve.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 24 |
| I | `thermaldynamics:duct_32` | 0 | meta=0 | 34 |
| L | `chisel:glowstone1` | 15 | variation=15 | 6 |
| M | `chisel:marble2` | 7 | variation=7 | 12 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -9, -1, -9 | I | Recover after verifying the overhead route on this side |
| -9, -1, -8 | I | Recover after verifying the overhead route on this side |
| -9, -1, -7 | I | Recover after verifying the overhead route on this side |
| -9, -1, -6 | I | Recover after verifying the overhead route on this side |
| -9, -1, -5 | I | Recover after verifying the overhead route on this side |
| -9, -1, -4 | I | Recover after verifying the overhead route on this side |
| -9, -1, -3 | I | Recover after verifying the overhead route on this side |
| -9, -1, -2 | I | Recover after verifying the overhead route on this side |
| -9, -1, -1 | I | Recover after verifying the overhead route on this side |
| -9, -1, 0 | I | Recover after verifying the overhead route on this side |
| -9, -1, 1 | I | Recover after verifying the overhead route on this side |
| 9, -1, -9 | I | Recover after verifying the overhead route on this side |
| 9, -1, -8 | I | Recover after verifying the overhead route on this side |
| 9, -1, -7 | I | Recover after verifying the overhead route on this side |
| 9, -1, -6 | I | Recover after verifying the overhead route on this side |
| 9, -1, -5 | I | Recover after verifying the overhead route on this side |
| 9, -1, -4 | I | Recover after verifying the overhead route on this side |
| 9, -1, -3 | I | Recover after verifying the overhead route on this side |
| 9, -1, -2 | I | Recover after verifying the overhead route on this side |
| 9, -1, -1 | I | Recover after verifying the overhead route on this side |
| 9, -1, 0 | I | Recover after verifying the overhead route on this side |
| 9, -1, 1 | I | Recover after verifying the overhead route on this side |
| 9, 2, -3 | T | Remove before installing the east span |
| 9, 2, -1 | T | Remove before installing the east span |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
