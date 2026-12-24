# Harvest Counter

**Built** · House lead · Revision 4

Anchor at the central drawer controller of the lower harvest counter. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The center light marks the controller. The two silver stripes line up with the lights behind the counter. The lower row holds seven crop drawers. The upper drawers hold wheat on the west and wheat seeds on the east.

The old cart unloader is retired. The space behind the beam stays open for inspection. Leave the [Ender IO feeds](../harvest-flumes/) accessible from the back, with all seven isolated faces disabled.

Each of the ten slots has a locked crop filter. The birch drawer at the east end holds Moonglow leaves above seeds. The template includes two empty drawer blocks. Preserve the existing inventories. For a new installation, set the [filters](filters.json) and lock them by hand.

## Construction order

1. **inlay** (2) Keep a marble inlay above each outer drawer.
2. **ends** (6) Fit the marble and blue uprights with the existing end lights one block forward.
3. **posts** (6) Align marble feet, gold centers and blue caps with the stairs. Leave the timber intact.
4. **drawers** (2) Keep both upper drawers facing north. Check their filters before reconnecting any storage.
5. **beam** (7) Center a gold light over the controller. Place silver over the two side lights and blue between the accents. Keep two blocks clear below.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 8 |
| L | `chisel:glowstone1` | 15 | variation=15 | 5 |
| M | `chisel:marble2` | 7 | variation=7 | 6 |
| S | `chisel:tyrian` | 15 | variation=15 | 2 |
| W | `storagedrawers:basicdrawers` | 0 | block=full1, variant=oak, facing=north | 2 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
