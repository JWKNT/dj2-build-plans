# Harvest Flumes

**Built** · House lead · Revision 3

Anchor at the central drawer controller of the lower harvest counter. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Farm feeds and access](wiring.svg)

The two lit posts mark the turn to the [harvest counter](../harvest-counter/). The white [farm lift](../hub-service-walk/farming/) is under the east beam. The structure contains only the 48 finish blocks. Preserve the working installation in every gap.

## Diesel feeds

Read the [57 conduit locations and port settings](wiring.json) from the drawer controller. Both extractions face north at height −1. They share one exposed Ender IO line. The rise is behind the seed drawer. The two arms drop one block at the machines.

| Channel | Drawer | Destination | Insert face |
|---|---|---|---|
| Brown | Aubergine seeds, one west | West squeezer | East |
| Purple | Aubergines, one east | East fermenter | West |

Preserve the cyan extraction and the continuing line to the south. The seven disabled faces stay isolated. INPUT extracts from the inventory and OUTPUT inserts. Keep all runs bare, with no covers or facades.

After the refit, all 57 bundles retained their settings. Block light increased at 30 of 343 walking spaces in the lower gallery. The lowest reading was 8.

## Construction order

1. **soffit** (22) Trace the two outside runs. Each has three golden lights and two marble bands.
2. **fascia** (20) Set the upper bands one block inward. Keep the cable beneath accessible.
3. **posts** (6) On each side, stack silver Tyrian, Golden Neon and blue Tyrian under the existing timber. Leave the lift approach clear.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 26 |
| L | `chisel:glowstone1` | 15 | variation=15 | 8 |
| M | `chisel:marble2` | 7 | variation=7 | 12 |
| S | `chisel:tyrian` | 15 | variation=15 | 2 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
