# Wheel Front

**Built** · Workshop · Revision 3

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The two waterfalls flank a narrow service corridor. The three open lanes at the east end lead to the [mill stair](../mill-stair/).
Replace one existing post block at a time. Keep both wheels turning and the water feeds open. Check the [reserved openings](keep.json) and [overhead power route](../press-canopy/power.json) first.
The corridor lighting fits below the existing power line. Use the full reference in a dry planning world. Inspect each support and water path before changing a live post.
Use the [Wheel Walk](../wheel-walk/) drawing for the step at the far end. The former glass stop and its upper torch have been removed.

## Construction order

1. **cap** (2) Seat the two concealed blocks behind the cornice, above the west post of each wheel.
2. **west** (8) Use silver Factory panels on both sides of the western waterfall.
3. **east** (8) Frame each bronze pair with dark Tyrian above and below. Leave the existing bases in place.
4. **light** (8) Replace the four post treads with steel glass. Recess a torch below each, attached to the north face of the aisle floor. Recover the four wall torches after checking the lights.
5. **lookout** (9) Frame the entrance between the silver posts. Mount the single east-facing torch in the passage. Leave the opening at the far end clear.
6. **returns** (6) Return the inverted komatiite cornice along both walls. Face the last pair north above the silver posts.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `undergroundbiomes:igneous_stone_stairs_east` | 14 | facing=east, half=top, shape=straight, type=komatiite | 2 |
| C | `chisel:cobblestone` | 7 | variation=7 | 1 |
| E | `chisel:tyrian` | 13 | variation=13 | 5 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| G | `chisel:glass` | 9 | variation=9 | 4 |
| L | `minecraft:torch` | 1 | facing=east | 1 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 14 | facing=north, half=top, shape=straight, type=komatiite | 2 |
| T | `minecraft:torch` | 4 | facing=north | 4 |
| V | `chisel:factory` | 15 | variation=15 | 16 |
| W | `undergroundbiomes:igneous_stone_stairs_west` | 14 | facing=west, half=top, shape=straight, type=komatiite | 2 |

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

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)
