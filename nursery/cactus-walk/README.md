# Cactus Walk

**Built** · House lead · Revision 1

Anchor at the soil directly beneath the oak. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [cactus house](../../cactus-court/#cactus-house) is the final lighting layer. Its 11 Neon blocks replace the torches shown on the original walk.

A loop between the oak and birch courts of the [Nursery](../). The rear aisle overlooks the cactus channel and turns back toward the trees at the two blue diamonds.
After installation, the 92 open walking positions measured 9–12 block light. The sixteen growing positions measured 9–12. Both plots use water from the collector through its existing glass wall.
Use sixteen plain dirt blocks for the tilled soil. The structure records hydrated farmland. Plant eight beetroot seeds and eight Mystical World aubergine seeds by hand. The crops are omitted so their growth stages can vary.
To open the collection chest, stand in the Nursery aisle three blocks north of it and aim below the glass. Reach each bed from the limestone beside it and keep the soil clear of foot traffic.

![Visitor guide to the two garden beds](guide.svg)

## Construction order

1. **walk** (135) Begin at the birch court. Carry the limestone aisle past the east side of the collector and around its back to the oak court. Keep a clear strip three blocks wide on the rear crossing.
2. **rail** (54) Guard the outer edge as the path grows. Use gold-edged glass between blue torch posts. The existing tank glass borders the inside of the turn.
3. **entry** (4) Fit two pairs of black granite stairs, ascending south. Check both lanes of each entrance in both directions.
4. **bed** (16) Till the sixteen dirt blocks. Plant beetroot in the west and aubergine in the east. Confirm that the water in the existing collector hydrates both beds.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `atum:limestone` | 0 | contains_scarab=false | 69 |
| D | `minecraft:farmland` | 7 | moisture=7 | 16 |
| G | `chisel:glass` | 4 | variation=4 | 32 |
| J | `chisel:tyrian` | 11 | variation=11 | 32 |
| K | `undergroundbiomes:igneous_cobble` | 1 | type=black_granite | 45 |
| S | `undergroundbiomes:igneous_stone_stairs_south` | 1 | type=black_granite, facing=south, half=bottom, shape=straight | 4 |
| T | `minecraft:torch` | 5 | facing=up | 11 |
| V | `minecraft:glass` | 0 |  | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 2, 1, 4 | V | Recover the plain glass with Silk Touch once the adjacent landing and rails are complete. Fit the stair on the original paving. |
| 3, 1, 4 | V | Recover the plain glass with Silk Touch once the adjacent landing and rails are complete. Fit the stair on the original paving. |
| 15, 1, 4 | V | Recover the plain glass with Silk Touch once the adjacent landing and rails are complete. Fit the stair on the original paving. |
| 16, 1, 4 | V | Recover the plain glass with Silk Touch once the adjacent landing and rails are complete. Fit the stair on the original paving. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)
