# Library Vault

**Built** · House lead · Revision 1

Anchor at the floor block directly beneath the enchanting table by the upper bookshelves. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Sun and moon looking up from the workshop](sun-moon.svg)

Start at the [library loggia](../library-loggia/). The rib above the book separates the frames. Both panels sit flush with that rib. The sun marks the library end. The moon marks the stair toward the fields.

The structure contains 32 full blocks. For the eight relief tiles use the [bit patterns](sun-moon.json). The relief occupies the top sixteenth of the air below the limestone. Keep the other fifteen layers clear.

Facing south, look straight up. The top edge is north and the left edge is east. Place 272 graphite Tyrian bits first, then 198 cyan concrete bits. All 2,048 positions were checked against the installed ceiling.

## Construction order

1. **corners** (8) Set Celtic terracotta at each corner of the two frames. Leave the limestone rib untouched.
2. **frame** (16) Fit pairs of Ornate terracotta along the four sides of each square.
3. **panels** (8) Fill both centers with smooth limestone. Add the sun on the east and moon on the west using the underside drawing.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| K | `chisel:hardenedclay1` | 7 | variation=7 | 8 |
| O | `chisel:hardenedclay1` | 1 | variation=1 | 16 |
| P | `chisel:limestone2` | 7 | variation=7 | 8 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +5

![Layer 5](layer-5.svg)
