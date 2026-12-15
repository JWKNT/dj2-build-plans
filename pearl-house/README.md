# Pearl House

**In progress** · House builder · Revision 2

Anchor at the center Big Tile of the ground floor. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The two north rows are built and lit. Continue south with the 111 remaining Big Tiles. Work from the center outward on each row. Pause for lights after south offsets −2, 0 and +3. Verify air, support and light before each extension. Leave everything above the floor to the next timber design.

Use `lookup.py pearl-house X Y Z --handoff` for just the released positions. The elevation below shows the previous exterior proposal.

![Exterior from both approaches](elevation.svg)
An open marble arch faces north. The upper room steps back to reveal a west terrace, with a glazed lantern rising over the opposite end. The footprint is 13 × 11 and the tip is 22 blocks above the floor tile.
This revision replaces the small tower. Check the revision, origin and phase with the lead before working. Terrain supports are site specific and outside the blueprint. Preserve the shore and leave existing installations accessible.
Use the entrance at (0, +1, −4). The ladder is at (+3, +1…+5, +3) and the balcony door at (−2, +6, 0). Ladder items have metadata 0 in hand. The plan records their facing after installation.
I is marble with Big Tile finish. Convert a full grid of Underground Biomes marble stone to Chisel marble before shaping.

## The Half-Past Tea Room

![Tea room furnishing study](tea-room.svg)

Concept for the lower hall, viewed from the entrance. Keep a route around the low table to the ladder. A four-place tea setting, red and white flowers and a checker rug frame the clock. The [Tokyo dining room reference](https://cdn.gltjp.com/en/directory/item/11225/) inspired the oversized timepiece. Furnishings are still being planned and are outside the construction layers.

The [lamp walk and supporting piers](../pearl-piers/) use the same origin.

## Construction order

1. **plinth** (131) Stake out the 13 × 11 platform with three tiles omitted at each corner. The north and south edges are nine wide. Survey shoreline supports before starting. Leave the portal route open. Supplies by key are 131 T.
2. **hall** (242) Set the entrance ribs and glazed walls. Stack the south ladder on the north face of the wall at (+3, +1…+5, +4). Close the cedar-colored oak floor around it. Supplies by key are 14 B, 20 G, 126 I, 5 K, 13 L, 50 O, 14 S.
3. **loggia** (230) Raise the west parapet, then the upstairs room. Leave the one-wide west balcony door open. Put in the luminous ceiling before working higher. Supplies by key are 14 B, 29 G, 114 I, 16 L, 57 S.
4. **spire** (132) Raise the eastern lantern from its roof ring. Step each flying rib inward from the eaves. Complete the four prongs around the central light. Remove temporary access and check lighting and sight lines from shore. Supplies by key are 11 B, 20 G, 80 I, 12 L, 9 S.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 39 |
| G | `minecraft:glass` | 0 |  | 69 |
| I | `chisel:marble2` | 7 | variation=7 | 320 |
| K | `minecraft:ladder` | 2 | facing=north | 5 |
| L | `chisel:glowstone1` | 15 | variation=15 | 41 |
| O | `chisel:planks-oak` | 0 | variation=0 | 50 |
| S | `chisel:tyrian` | 15 | variation=15 | 80 |
| T | `chisel:cobblestone` | 7 | variation=7 | 131 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)

### Y +7

![Layer 7](layer-7.svg)

### Y +8

![Layer 8](layer-8.svg)

### Y +9

![Layer 9](layer-9.svg)

### Y +10

![Layer 10](layer-10.svg)

### Y +11

![Layer 11](layer-11.svg)

### Y +12

![Layer 12](layer-12.svg)

### Y +13

![Layer 13](layer-13.svg)

### Y +14

![Layer 14](layer-14.svg)

### Y +15

![Layer 15](layer-15.svg)

### Y +16

![Layer 16](layer-16.svg)

### Y +17

![Layer 17](layer-17.svg)

### Y +18

![Layer 18](layer-18.svg)

### Y +19

![Layer 19](layer-19.svg)

### Y +20

![Layer 20](layer-20.svg)

### Y +21

![Layer 21](layer-21.svg)

### Y +22

![Layer 22](layer-22.svg)
