# Harvest Pantry

**Built** · House lead · Revision 2

Anchor at the center floor tile of Aster Hall under the main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![North elevation](north.svg)
The bread drawer faces the workshop. Collect a meal by left-clicking a food icon. Right-click the same square with food to refill it. Keep the space in front of the drawer open.
The [bit pattern](relief.json) is the finishing pass after the full blocks. A dot marks air. Look south and read from the left. Take 84 bits from the front of each lamp in a diamond. Fit those 168 bits to the faces of the three graphite panels, one bit deep. The grain heads mirror each other.
The Java structure has the 18 new full blocks before carving. The two graphite feet already in the hall, the relief and the food are separate. The oak drawer is equipment. The four finishes come from the existing hall palette.

## Construction order

1. **counter** (3) Extend the two existing graphite feet westward by three blocks. The railing stays intact.
2. **serving** (5) Aim south from the north aisle. Set the full four-compartment oak drawer between the two magenta squares, with silver outside.
3. **frieze** (5) Start at the cyan column on the east and work west. Place three graphite panels between two lamps. Make the gold relief after fitting the upper trim.
4. **cornice** (5) Work west from the same column. Place two silver blocks on each side of the graphite keystone.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| D | `storagedrawers:basicdrawers` | 2 | block=full4, facing=north, variant=oak | 1 |
| E | `chisel:tyrian` | 13 | variation=13 | 7 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `minecraft:concrete` | 2 | color=magenta | 2 |
| S | `chisel:tyrian` | 15 | variation=15 | 6 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)
