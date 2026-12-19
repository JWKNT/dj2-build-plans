# Twin Hearths

**Built** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Two banks of three Fire Mills face each other across [Lantern Crossing](../). From the hall, look for the orange flame symbols just before the turn to Cloud Walk.
The structure file marks the six mill positions. Place the mills by hand for ownership. It omits live fire. Verify power sharing in game after installation. The center path stays three blocks wide.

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
