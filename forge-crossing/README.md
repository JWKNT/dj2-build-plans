# Forge Crossing

**Built** · Workshop · Revision 2

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The new stone star joins the [Forge Runner](../forge-runner/) to the black and white rosette. Use the existing forge as the origin.
Carve the floor without lifting a tile. From Big Tile, step back once for Arrayed Bricks or twice for Braid. Step forward once for Small Tiles.
Carry four silver Factory panels, two bronze Factory panels, five blue Tyrian and two Workshop Lamps. Keep the glazed light well in the [Forge Ceiling](../forge-ceiling/).
The [walk survey](walk.json) covers 48 positions. Block light at foot level ranges from 10 to 14.

## Construction order

1. **star** (18) Set the small tile center between the two existing floor lamps, one block south. Reuse the existing braid on the northeast diagonal. Extend the south edge to the stair rail.
2. **sill** (3) Carry the three central stripes across the narrow threshold at the foot of the press approach.
3. **ceiling** (13) Extend the two silver ribs around a pair of Workshop Lamps. Continue the bronze band between two blue edges, wrapping the south edge one block farther east.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 6 | variation=6 | 11 |
| B | `chisel:tyrian` | 11 | variation=11 | 5 |
| F | `chisel:factory` | 14 | variation=14 | 2 |
| R | `chisel:cobblestone` | 5 | variation=5 | 3 |
| S | `chisel:cobblestone` | 8 | variation=8 | 7 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |
| V | `chisel:factory` | 15 | variation=15 | 4 |
| W | `divinerpg:workshop_lamp` | 0 |  | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, -3, -7 | T | Carve in place with an iron chisel in single mode. |
| 0, -3, -6 | T | Carve in place with an iron chisel in single mode. |
| 0, -3, -5 | T | Carve in place with an iron chisel in single mode. |
| 4, -3, -7 | T | Carve in place with an iron chisel in single mode. |
| 4, -3, -5 | T | Carve in place with an iron chisel in single mode. |
| 4, -3, -3 | T | Carve in place with an iron chisel in single mode. |
| 5, -3, -7 | T | Carve in place with an iron chisel in single mode. |
| 5, -3, -6 | T | Carve in place with an iron chisel in single mode. |
| 5, -3, -5 | T | Carve in place with an iron chisel in single mode. |
| 5, -3, -4 | T | Carve in place with an iron chisel in single mode. |
| 5, -3, -3 | T | Carve in place with an iron chisel in single mode. |
| 6, -3, -7 | T | Carve in place with an iron chisel in single mode. |
| 6, -3, -6 | T | Carve in place with an iron chisel in single mode. |
| 6, -3, -5 | T | Carve in place with an iron chisel in single mode. |
| 6, -3, -4 | T | Carve in place with an iron chisel in single mode. |
| 6, -3, -3 | T | Carve in place with an iron chisel in single mode. |
| 7, -3, -5 | T | Carve in place with an iron chisel in single mode. |
| 7, -3, -4 | T | Carve in place with an iron chisel in single mode. |
| 7, -3, -3 | T | Carve in place with an iron chisel in single mode. |
| 8, -3, -5 | T | Carve in place with an iron chisel in single mode. |
| 8, -3, -3 | T | Carve in place with an iron chisel in single mode. |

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
