# Twin Hearths

**Built** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Two banks of three Fire Mills face each other across [Lantern Crossing](../). From the hall, look for the orange flame symbols just before the turn to Cloud Walk.
The structure file marks the six mill positions. Place the mills by hand for ownership. It omits live fire. Verify power sharing in game after installation. The center path stays three blocks wide.

## Grid Power bench

[Bench overlay](grid-bench.json) · [Java structure](grid-bench.nbt)

Follow the south bank of Fire Mills east to the square window beside the Foundry sign. Face south from the striped tile. The Resonator is straight ahead and the Manual Mill is on the left. The old northeast corner of the hall is clear.

| Machine | East | Up | South | Live check |
| --- | ---: | ---: | ---: | --- |
| Resonator | 22 | 1 | 3 | Processed one Osglolapis into Lunar Reactive Dust. All three slots were empty afterward. |
| Manual Mill | 23 | 1 | 3 | Cranking raised the shared supply from 36 to 51 GP. |

The bench overlay starts at east 21, up 1, south 3. Move each machine by hand to keep it on the shared power grid. Confirm the machine's own power line appears below the grid total. The client can show an inactive block even after a successful processing test.

Build the window on the existing south rail at south 4. Read each row from west to east. The window needs four graphite Tyrian, four silver Tyrian and four glass blocks. Leave the lamp under the glass and the wires beneath the deck in place.

| Up | East 21 | East 22 | East 23 | East 24 |
| ---: | --- | --- | --- | --- |
| 4 | Graphite | Silver | Silver | Graphite |
| 3 | Silver | Glass | Glass | Silver |
| 2 | Graphite | Glass | Glass | Graphite |

Keep the three center lanes and the strip in front of the bench open. The 16 approach tiles measured 11 to 14 block light, with three clear blocks above each tile.

## Construction order

1. **back** (6) Set steel-framed glass on each existing rail.
2. **bed** (6) Lay three netherrack blocks against each window.
3. **mills** (6) Attach the first Fire Mill to the west column. Extend the row east. Leave one empty space directly below each mill.
4. **ends** (10) Set black granite along the front and on the east return. Add a silver end cap on each side.
5. **front** (6) Leave the three middle lanes clear. Check each firebox for flammable blocks, cables and players. Ignite each bed with flint and steel and seal the front with glass as you go.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `undergroundbiomes:igneous_cobble` | 1 | type=black_granite | 8 |
| G | `chisel:glass` | 9 | variation=9 | 12 |
| M | `extrautils2:passivegenerator` | 5 | active=false, generatortype=fire | 6 |
| N | `minecraft:netherrack` | 0 |  | 6 |
| P | `chisel:tyrian` | 15 | variation=15 | 2 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)
