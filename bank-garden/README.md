# Bank Garden

**Built** · Frame builder · Revision 1

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The terraces lie immediately south of the garden climb. Leave the diagonal sightline and the two breaks in the flower rows clear.

## Construction order

1. **wall** (24) Keep the three lamps in line. Only the middle wall has a second course, an andesite cap over chalk.
2. **beds** (48) Step the grass to meet the top of each wall. Leave the beds level along their full length.
3. **hedges** (14) Use persistent oak leaves. The low hedge has two gaps so both lower lamps stay visible from the landing.
4. **flowers** (32) Plant sixteen tall flowers. Each U marks the upper half of the flower directly below.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:andesite` | 7 | variation=7 | 16 |
| F | `minecraft:double_plant` | 0 | half=lower, variant=sunflower, facing=north | 9 |
| H | `minecraft:leaves` | 4 | check_decay=false, decayable=false, variant=oak | 14 |
| I | `minecraft:double_plant` | 1 | half=lower, variant=syringa, facing=north | 3 |
| K | `undergroundbiomes:sedimentary_stone` | 1 | type=chalk | 5 |
| L | `chisel:glowstone1` | 15 | variation=15 | 3 |
| N | `minecraft:double_plant` | 5 | half=lower, variant=paeonia, facing=north | 4 |
| Q | `minecraft:grass` | 0 | snowy=false | 48 |
| U | `minecraft:double_plant` | 10 | half=upper, variant=sunflower, facing=north | 16 |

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
