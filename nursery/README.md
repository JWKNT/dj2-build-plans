# Nursery

**Proposed, hold edits** · Lead builder · Revision 1

Anchor at the soil directly beneath the oak. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The oak is at X 0 and the birch at X 13. Both are on Z 0. The connectors have three clear lanes at Z −1, 0 and +1. Use the side lanes to pass the trunks.
The access wall at X −11 belongs to the garden. Keep its entry, ladder and service lane clear. The structure contains only the designed hardscape. Trees can grow freely.
The block at (−4, +1, −2) is the existing chest. The front opens east. Preserve the container, contents and lid clearance.

## Construction order

1. **retain** (255) Verify before touching the connectors. Preserve the mature trees, the soil and the east-facing chest.
2. **extend** (10) Add the north floor from the underside or a safe end. Keep the old paths open.
3. **guard** (23) Fit both new rails and portal returns before clearing any of the previous glass. Budget fresh glass unless recovery is proven.
4. **repost** (1) Move the end torch one block up onto a new solid post. Keep the far edge protected.
5. **relight** (1) Check every walkable tile after the torch moves. Complete the change list only with the assigned builder present.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:chest` | 5 | facing=east | 1 |
| D | `minecraft:dirt` | 0 | variant=dirt, snowy=false | 2 |
| G | `minecraft:glass` | 0 |  | 61 |
| H | `minecraft:glowstone` | 0 |  | 4 |
| R | `minecraft:torch` | 5 | facing=up | 3 |
| T | `chisel:cobblestone` | 7 | variation=7 | 219 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -10, 1, -1 | G | Clear after new north rail is secure. |
| -10, 1, 3 | G | Clear after new south rail is secure. |
| -10, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| -9, 1, -1 | G | Clear after new north rail is secure. |
| -9, 1, 3 | G | Clear after new south rail is secure. |
| -9, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| -8, 1, -1 | G | Clear after new north rail is secure. |
| -8, 1, 3 | G | Clear after new south rail is secure. |
| -8, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| -7, 1, -1 | G | Clear after new north rail is secure. |
| -7, 1, 3 | G | Clear after new south rail is secure. |
| -7, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| -6, 1, -1 | G | Clear after new north rail is secure. |
| -6, 1, 3 | G | Clear after new south rail is secure. |
| -6, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| -5, 1, -1 | G | Clear after new north rail is secure. |
| -5, 1, 3 | G | Clear after new south rail is secure. |
| -5, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| 5, 1, -1 | G | Clear after new north rail is secure. |
| 5, 1, 3 | G | Clear after new south rail is secure. |
| 5, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| 6, 1, -1 | G | Clear after new north rail is secure. |
| 6, 1, 3 | G | Clear after new south rail is secure. |
| 6, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| 7, 1, -1 | G | Clear after new north rail is secure. |
| 7, 1, 3 | G | Clear after new south rail is secure. |
| 7, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| 8, 1, -1 | G | Clear after new north rail is secure. |
| 8, 1, 3 | G | Clear after new south rail is secure. |
| 8, 0, 3 | T | Recover after both replacement rails and the entire new walk are verified. |
| -4, 1, -1 | G | Clear the north side of the portal after both rails are secure. |
| 4, 1, -1 | G | Clear the north side of the portal after both rails are secure. |
| 9, 1, -1 | G | Clear the north side of the portal after both rails are secure. |
| 17, 1, 0 | R | Lift the torch, fit the end post and return the torch on top. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
