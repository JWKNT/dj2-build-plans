# Garden Climb

**In progress** · Frame builder · Revision 1

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Two blocks wide. Keep the south eave route open. Clear the south row at offsets (1, 0, 14) and (5, 2, 14) before fitting the steps.

## Construction order

1. **walk** (12) Prepare both rows. Leave the two lamps from the beach landing flush with the path.
2. **steps** (8) Install four paired eastbound steps. Walk each row up and down.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| R | `minecraft:stone_stairs` | 0 | facing=east, half=bottom, shape=straight | 8 |
| T | `chisel:cobblestone` | 7 | variation=7 | 12 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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
