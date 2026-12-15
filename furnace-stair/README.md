# Furnace Stair

**In progress** · Lead builder · Revision 2

Anchor at the single oak drawer below the furnace-side rail. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This connects the foundry with the descending stone stair. Light the two rails from within and keep the view to the furnace open. The changes above the rail are listed separately from the final structure.

## Construction order

1. **furnace** (9) Salvage the five low panels over the stair head. Use the brass center and pale collars on the new handrails. Center the west light over the drawer.
2. **aisle** (6) Mirror the palette on the short side. Keep the wide aisle open and check the light on the stairs below.
3. **end** (6) Join the rails over the descending flight with two courses of blue Tyrian split by a dark center stripe.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 7 |
| C | `chisel:cobblestone2` | 0 | variation=0 | 0 |
| E | `chisel:tyrian` | 13 | variation=13 | 5 |
| F | `chisel:factory` | 14 | variation=14 | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| V | `chisel:factory` | 15 | variation=15 | 4 |
| Y | `minecraft:torch` | 5 | facing=up | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 4, -1 | V | Lower into the stair rails. Keep the ceiling above. |
| -1, 4, -2 | F | Lower into the stair rails. Keep the ceiling above. |
| -1, 4, -3 | V | Lower into the stair rails. Keep the ceiling above. |
| -3, 4, -3 | V | Lower into the stair rails. Keep the ceiling above. |
| -3, 4, -1 | V | Lower into the stair rails. Keep the ceiling above. |
| -2, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| -1, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 0, 2, 0 | Y | Recover when the replacement lamp is ready. |
| 0, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 1, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 2, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 3, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 4, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 5, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 6, 1, 0 | C | Replace one at a time. Restore the guard before opening another space. |
| 0, 2, -4 | Y | Recover when the replacement lamp is ready. |
| 0, 1, -4 | C | Replace one at a time. Restore the guard before opening another space. |
| 1, 1, -4 | C | Replace one at a time. Restore the guard before opening another space. |
| 2, 1, -4 | C | Replace one at a time. Restore the guard before opening another space. |
| 3, 2, -4 | Y | Recover when the replacement lamp is ready. |
| 3, 1, -4 | C | Replace one at a time. Restore the guard before opening another space. |
| 4, 1, -4 | C | Replace one at a time. Restore the guard before opening another space. |
| 5, 1, -4 | C | Replace one at a time. Restore the guard before opening another space. |
| 5, 1, -3 | C | Work on one column at a time. Leave the metal course below in place. |
| 5, 0, -3 | C | Work on one column at a time. Leave the metal course below in place. |
| 5, 1, -2 | C | Work on one column at a time. Leave the metal course below in place. |
| 5, 0, -2 | C | Work on one column at a time. Leave the metal course below in place. |
| 5, 1, -1 | C | Work on one column at a time. Leave the metal course below in place. |
| 5, 0, -1 | C | Work on one column at a time. Leave the metal course below in place. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
