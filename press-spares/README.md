# Press Spares

**Built** · Workshop · Revision 2

Anchor at the iron output chest of the metal press. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The spare cabinet has been retired. Both air cells mark required clearance. No materials are needed. Collect orders at [West Dispatch](../west-dispatch/).

## Construction order

1. **clearance** (2) Remove the sign, confirm the spare chest is empty and recover it. Keep the space open under the output row.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:chest` | 5 | facing=east | 0 |
| X | `minecraft:air` | 0 |  | 2 |
| Y | `minecraft:wall_sign` | 5 | facing=east | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 1, -1, 0 | Y | Recover the former label. |
| 0, -1, 0 | C | Recover the empty spare chest. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)
