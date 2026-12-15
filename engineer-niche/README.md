# Engineer Niche

**Built** · House lead · Revision 2

Anchor at the center of the opening three blocks below the bronze key. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The open mill entrance replaces the old booth. Walk west from the key and turn right for the parts counter. Both stair lanes were walked in both directions. The twelve approach cells measured block light 11 to 14.
Use the [station offsets](station.json) for the workbench. The structure records the shell and empty chest only. Face north from the marble tiles and place the bench on the eastern part of the supporting tile at offset (−3, −1, −3). Its other half must form to the east.
Keep the overhead feed clear and keep the walkway open to the [press canopy](../press-canopy/).

## Construction order

1. **surround** (13) Keep the bronze key, grilles, paired posts and blue returns of the old surround.
2. **deck** (17) Extend the bridge from the north. Leave a flush Aqua Lamp between the two striped plates.
3. **counter** (1) Face the chest south and install the two-block workbench beside it by hand. Reopen both and verify every slot.
4. **support** (1) Bed the northern stair on a full stone block. Retain the support under the southern stair.
5. **stair** (2) Turn the reclaimed window stair upright beside the existing tread. Both rise east toward the hall.
6. **frame** (9) Rebuild the north jamb with recovered mill panels. Extend the lintel from the oven side and join the two blue caps with silver panels.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 10 |
| C | `chisel:cobblestone` | 7 | variation=7 | 7 |
| E | `chisel:tyrian` | 13 | variation=13 | 4 |
| F | `chisel:factory` | 14 | variation=14 | 3 |
| H | `minecraft:chest` | 3 | facing=south | 1 |
| I | `undergroundbiomes:igneous_stone_stairs_east` | 14 | facing=east, half=top, shape=straight, type=komatiite | 0 |
| J | `chisel:factory` | 13 | variation=13 | 2 |
| K | `chisel:factory1` | 3 | variation=3 | 1 |
| L | `divinerpg:aqua_lamp` | 0 |  | 1 |
| M | `chisel:marble2` | 7 | variation=7 | 2 |
| N | `undergroundbiomes:igneous_stone_stairs_east` | 6 | facing=east, half=bottom, shape=straight, type=komatiite | 2 |
| Q | `immersiveengineering:wooden_device0` | 2 | type=workbench | 0 |
| T | `minecraft:torch` | 3 | facing=south | 0 |
| U | `chisel:factory1` | 0 | variation=0 | 1 |
| V | `chisel:factory` | 15 | variation=15 | 4 |
| W | `chisel:cobblestone2` | 9 | variation=9 | 1 |
| X | `minecraft:chest` | 5 | facing=east | 0 |
| Y | `chisel:factory` | 6 | variation=6 | 2 |
| Z | `chisel:cobblestone2` | 0 | variation=0 | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 0, 1 | Q | Record and empty the workbench. Lift the master once. Its north half comes with it. |
| -1, 1, 1 | B | Open this lane after the deck is secure and the old station is clear. |
| -1, 0, 1 | Z | Open this lane after the deck is secure and the old station is clear. |
| -1, 1, 0 | B | Open this lane after the deck is secure and the old station is clear. |
| -1, 0, 0 | Z | Open this lane after the deck is secure and the old station is clear. |
| 0, 0, -1 | X | Record and empty the chest. Move it to the north counter and restore its contents. |
| -1, 1, -1 | B | Open this lane after the deck is secure and the old station is clear. |
| -1, 0, -1 | Z | Open this lane after the deck is secure and the old station is clear. |
| -3, 0, 1 | W | Recover for reuse after the deck and counter are secure. |
| -4, 1, 1 | I | Recover for reuse after the deck and counter are secure. |
| -4, 2, 1 | Z | Recover for reuse after the deck and counter are secure. |
| -5, 0, 1 | T | Recover for reuse after the deck and counter are secure. |
| -5, 1, 0 | V | Recover for reuse after the deck and counter are secure. |
| -5, 0, 0 | U | Recover for reuse after the deck and counter are secure. |
| -5, 2, 0 | V | Recover for reuse after the deck and counter are secure. |
| -5, -1, 0 | K | Recover for reuse after the deck and counter are secure. |
| -4, 0, 0 | Z | Recover for reuse after the deck and counter are secure. |
| -4, 1, 0 | Z | Recover for reuse after the deck and counter are secure. |
| -4, 2, 0 | Z | Recover for reuse after the deck and counter are secure. |
| -4, -1, 0 | Z | Recover for reuse after the deck and counter are secure. |
| -4, 0, -1 | Z | Recover for reuse after the deck and counter are secure. |
| -4, 1, -1 | Z | Recover for reuse after the deck and counter are secure. |
| -4, 2, -1 | Z | Recover for reuse after the deck and counter are secure. |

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

### Y +3

![Layer 3](layer-3.svg)
