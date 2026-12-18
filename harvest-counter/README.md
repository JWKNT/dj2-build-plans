# Harvest Counter

**Built** · House lead · Revision 3

Anchor at the drawer controller in the middle of the seven crop drawers, facing north under the harvest tracks. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [twin stairs](../harvest-wings/) frame nine drawers. The seven original drawers are below the service panels. The upper pair gives wheat and wheat seeds separate destinations beside the controller.
Flip a panel up against the ceiling for service. The four hoppers run from the west end to the center. Return each cover to vertical after use. In the block data, vertical means open.
The [drawer settings](filters.json) require manual setup after placement. The structure omits stored items. The installer reported that inserting two of each item through the controller increased each matching drawer by two.

## Construction order

1. **hatches** (7) Hinge the covers along the top of the north faces. Crouch while attaching them to the hoppers. Check that each hatch swings without disturbing the rail above.
2. **inlay** (2) Keep the marble inlays above the two outer drawers.
3. **ends** (6) Place a marble foot and a blue block beyond each end of the drawer bank. Fit a lamp above the walkway in line with each foot.
4. **posts** (6) Replace the two dark posts behind the stair bases with marble feet, illuminated centers and blue caps. Preserve the wood lintel.
5. **drawers** (2) Place two full-depth single oak drawers either side of the controller. Reserve the west one for wheat and the east one for wheat seeds. Lock both filters and test the controller.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 4 |
| D | `minecraft:log2` | 1 | axis=y, variant=dark_oak | 0 |
| G | `chisel:hardenedclay1` | 0 | variation=0 | 0 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| M | `chisel:marble2` | 7 | variation=7 | 6 |
| O | `minecraft:trapdoor` | 12 | facing=north, half=top, open=true | 1 |
| S | `quark:birch_trapdoor` | 12 | facing=north, half=top, open=true | 6 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |
| W | `storagedrawers:basicdrawers` | 0 | block=full1, variant=oak, facing=north | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -3, -1, -2 | T | Replace with M during posts |
| -3, 0, -2 | D | Replace with L during posts |
| -3, 0, 0 | G | Replace with M during inlay |
| -3, 1, -2 | D | Replace with B during posts |
| 3, -1, -2 | T | Replace with M during posts |
| 3, 0, -2 | D | Replace with L during posts |
| 3, 0, 0 | G | Replace with M during inlay |
| 3, 1, -2 | D | Replace with B during posts |
| -1, 0, 0 | B | Recover the blue panel for storage. Install a north-facing oak drawer. |
| 1, 0, 0 | B | Recover the blue panel for storage. Install a north-facing oak drawer. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
