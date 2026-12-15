# Summit Deck

**In progress** · Frame builder · Revision 2

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Leave the three-tile south entrance open through the frame. The roof shelters the entrance and the west lookout.
The center torch is mounted on the north wall of the cavity, facing south. The glass above it sits flush.

## Construction order

1. **floor** (24) Center a five-by-five chalk floor north of the upper turn. Leave its center open.
2. **lamp** (2) Fit a torch beneath the opening and cap it with steel glass level with the chalk.
3. **step** (3) Run the three middle columns one block farther south to meet the boardwalk.
4. **posts** (12) Raise the four oak corner posts three blocks.
5. **ring** (16) Connect the posts across the top with a hollow square of chalk.
6. **seats** (2) Fit two cobble seats along the east side with their high backs to the east.
7. **eaves** (22) Extend the acacia edge two blocks west and one south over the entrance. Keep the east and north edges flush.
8. **roof** (20) Alternate plain and chiseled oak across the five by four field. Use plain oak at both ends of the south row.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `minecraft:planks` | 4 | variant=acacia | 22 |
| G | `chisel:glass` | 9 | variation=9 | 1 |
| I | `minecraft:log` | 0 | variant=oak, axis=y | 12 |
| K | `undergroundbiomes:sedimentary_stone` | 1 | type=chalk | 43 |
| O | `chisel:planks-oak` | 0 | variation=0 | 10 |
| P | `minecraft:planks` | 0 | variant=oak | 10 |
| S | `minecraft:stone_stairs` | 0 | facing=east, half=bottom, shape=straight | 2 |
| U | `minecraft:torch` | 3 | facing=south | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 27, 32, -9 | O | Replace this one temporary chiseled plank with plain oak. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +26

![Layer 26](layer-26.svg)

### Y +27

![Layer 27](layer-27.svg)

### Y +28

![Layer 28](layer-28.svg)

### Y +29

![Layer 29](layer-29.svg)

### Y +30

![Layer 30](layer-30.svg)

### Y +31

![Layer 31](layer-31.svg)

### Y +32

![Layer 32](layer-32.svg)
