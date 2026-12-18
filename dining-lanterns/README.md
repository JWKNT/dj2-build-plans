# Dining Lanterns

**Built** · House lead · Revision 1

Anchor at the center section of the five-block dining table, at tabletop block height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Look up from the middle of the long table. Each of the two square windows has a single gold center and eight steel-framed panes. The roof pattern continues the colors of the [studio crossing](../studio-skylight/).
The six birch chairs, five joined table sections, serving table and timber posts stay in place. Keep the passages on both sides of the chairs open.
All 72 target blocks matched the final survey. The 51 open dining tiles measured 8 to 12 block light. The 45 roof tiles measured 10 to 14. Keep the outer post torches until replacement lighting covers the aisles.

## Construction order

1. **frame** (30) Keep the original birch frame around the two roof openings and the birch between the prismarine ends.
2. **crown** (9) Recess four corner lights and two center lights. Join the long birch sides with the three prismarine bricks on the center line.
3. **glass** (16) Replace each glass block individually, keeping a solid ledge on the side you stand on.
4. **beams** (17) Open the two short recesses above the central chairs. Set the four lights on the room axes and finish the beam ends in prismarine.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `minecraft:planks` | 2 | variant=birch | 30 |
| G | `chisel:glass` | 9 | variation=9 | 16 |
| H | `minecraft:torch` | 2 | facing=west | 0 |
| L | `chisel:glowstone1` | 15 | variation=15 | 10 |
| P | `minecraft:prismarine` | 1 | variant=prismarine_bricks | 16 |
| R | `minecraft:torch` | 5 | facing=up | 0 |
| T | `minecraft:hardened_clay` | 0 |  | 0 |
| V | `minecraft:glass` | 0 |  | 0 |
| W | `minecraft:stained_hardened_clay` | 0 | color=white | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -3, 7, -2 | R | Recover the torch. |
| -3, 7, 2 | R | Recover the torch. |
| 3, 7, -2 | R | Recover the torch. |
| 3, 7, 2 | R | Recover the torch. |
| -4, 6, -2 | T | Replace with a carved light. |
| -4, 6, 2 | T | Replace with a carved light. |
| -3, 6, -1 | V | Replace with steel-framed glass. |
| -3, 6, 0 | V | Replace with steel-framed glass. |
| -3, 6, 1 | V | Replace with steel-framed glass. |
| -2, 6, -1 | V | Replace with steel-framed glass. |
| -2, 6, 0 | W | Replace with a carved light. |
| -2, 6, 1 | V | Replace with steel-framed glass. |
| -1, 6, -1 | V | Replace with steel-framed glass. |
| -1, 6, 0 | V | Replace with steel-framed glass. |
| -1, 6, 1 | V | Replace with steel-framed glass. |
| 0, 6, -1 | W | Replace with a prismarine brick. |
| 0, 6, 0 | T | Replace with a prismarine brick. |
| 0, 6, 1 | W | Replace with a prismarine brick. |
| 1, 6, -1 | V | Replace with steel-framed glass. |
| 1, 6, 0 | V | Replace with steel-framed glass. |
| 1, 6, 1 | V | Replace with steel-framed glass. |
| 2, 6, -1 | V | Replace with steel-framed glass. |
| 2, 6, 0 | W | Replace with a carved light. |
| 2, 6, 1 | V | Replace with steel-framed glass. |
| 3, 6, -1 | V | Replace with steel-framed glass. |
| 3, 6, 0 | V | Replace with steel-framed glass. |
| 3, 6, 1 | V | Replace with steel-framed glass. |
| 4, 6, -2 | T | Replace with a carved light. |
| 4, 6, 2 | T | Replace with a carved light. |
| -4, 5, -1 | W | Replace with a prismarine brick. |
| -4, 5, 1 | W | Replace with a prismarine brick. |
| -3, 5, -2 | T | Replace with a prismarine brick. |
| -3, 5, 2 | T | Replace with a prismarine brick. |
| -1, 5, -2 | T | Replace with a prismarine brick. |
| -1, 5, 2 | T | Replace with a prismarine brick. |
| 1, 5, -2 | T | Replace with a prismarine brick. |
| 1, 5, 2 | T | Replace with a prismarine brick. |
| 3, 5, -2 | T | Replace with a prismarine brick. |
| 3, 5, 2 | T | Replace with a prismarine brick. |
| 4, 5, -1 | W | Replace with a prismarine brick. |
| 4, 5, 1 | W | Replace with a prismarine brick. |
| -4, 5, 0 | B | Replace with a carved light. |
| 4, 5, 0 | B | Replace with a carved light. |
| 0, 4, -3 | W | Replace with a carved light. |
| 0, 4, -2 | W | Open the recess in front of the new beam light. |
| 0, 4, 2 | W | Open the recess in front of the new beam light. |
| 0, 4, 3 | W | Replace with a carved light. |
| 4, 4, -1 | H | Recover the torch. |
| 4, 4, 1 | H | Recover the torch. |
| 5, 3, 0 | T | Replace with a prismarine brick. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)
