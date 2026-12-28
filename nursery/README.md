# Nursery

**Built** · Lead builder · Revision 4

Anchor at the soil directly beneath the oak. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

## Finished rails

[Current glass and corner lamps](glazing.json) · [Java structure](glazing.nbt)

Apply this layer after the two garden walks. It replaces 51 plain glass blocks with Steel-Framed Glass and four corner lights with Neon. Keep the north openings and south stairs clear. At east 6, south 0 the path now has a flush floor lamp. Leave the space above it open. The floor lamp is outside this glass and corner light template.

The same layer includes the [Cactus Court](../cactus-court/) ring. Both walks measured at least 9 block light in the builder’s final check. The original layouts below show the construction sequence.

[Orchard Walk](orchard-walk/) adds four working oaks to the north. Use the two blue entrances on the north side of the courts. The four panels at these openings have been removed.

[Harvest Arches](harvest-arches/) face the orchard above the northern rail. The matching lights upstairs mark the Roots room.

[Cactus Walk](cactus-walk/) connects the two courts around the water channel. The two garden stairs replace four blocks of the south rail shown in the original plan below.

Built and inspected. The construction sequence and change list below are historical. Preserve the finished paths. All 39 lane cells measured at least 10 block light.
For routine operation, trim natural leaves that block the two side lanes. Harvest the oak or birch on its own plot and replant the same species after each harvest. Reserve a sapling before cutting. Keep the raised acacia hedges intact.
The oak is at X 0 and the birch at X 13. Both are on Z 0. Paths are three blocks wide at Z −1, 0 and +1. Use the side lanes to pass each trunk.
The glass lines at Z −2 and +2 frame a lit hedge on each side. Use acacia leaf items with metadata 0. The placed persistent leaf state uses metadata 4.
The garden access wall at X −11 lies outside this project. Keep the ladder and service lane clear. The chest at (−4, +1, −2) opens east. Preserve the inventory and lid clearance.
The changes below describe the transition from the original off-center paths. Skip completed changes. The trees are living features and are omitted from the structure.
Keep both approach cells clear at X 10 and 11, Z 4. The collection chest is one step farther south.

## Construction order

1. **retain** (263) Keep the trees, soil, old southern ledges and east-facing chest. Restore the temporary access glass on the birch pad.
2. **extend** (20) Fit the north floors from the ends. Keep traffic out of the work area. Preserve the old rails while installing each new shelf.
3. **guard** (23) Fit the north and south rails plus the portal returns before clearing the former lane. Set aside one extra glass block for temporary access.
4. **plant** (20) Lamp each end of all four shelves. Set persistent acacia leaves between the lamps. Fit the north trim before sealing the north rail.
5. **repost** (1) Replace the end torch with a solid base. Check the far edge.
6. **relight** (1) Return the torch above its post and check every walkable tile after dark.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:chest` | 5 | facing=east | 1 |
| D | `minecraft:dirt` | 0 | variant=dirt, snowy=false | 2 |
| F | `minecraft:leaves2` | 4 | variant=acacia, decayable=false, check_decay=false | 12 |
| G | `minecraft:glass` | 0 |  | 59 |
| H | `minecraft:glowstone` | 0 |  | 4 |
| L | `chisel:glowstone1` | 15 | variation=15 | 8 |
| R | `minecraft:torch` | 5 | facing=up | 3 |
| T | `chisel:cobblestone` | 7 | variation=7 | 239 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -10, 1, -1 | G | Clear after both new rails are secure. |
| -9, 1, -1 | G | Clear after both new rails are secure. |
| -8, 1, -1 | G | Clear after both new rails are secure. |
| -7, 1, -1 | G | Clear after both new rails are secure. |
| -6, 1, -1 | G | Clear after both new rails are secure. |
| -5, 1, -1 | G | Clear after both new rails are secure. |
| 5, 1, -1 | G | Clear after both new rails are secure. |
| 6, 1, -1 | G | Clear after both new rails are secure. |
| 7, 1, -1 | G | Clear after both new rails are secure. |
| 8, 1, -1 | G | Clear after both new rails are secure. |
| -4, 1, -1 | G | Clear after both new rails are secure. |
| 4, 1, -1 | G | Clear after both new rails are secure. |
| 9, 1, -1 | G | Clear after both new rails are secure. |
| -10, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| -9, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| -8, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| -7, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| -6, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| -5, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| 5, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| 6, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| 7, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| 8, 1, 3 | G | Replace from behind the new south rail. Preserve the stone beneath. |
| 9, 1, -2 | G | Temporary access from the birch pad. Restore this pane immediately after sealing the new north rail. |
| 17, 1, 0 | R | Lift the torch, fit the end post and return the torch on top. |
| 10, 1, 4 | G | Open the south approach after the cactus court deck and glass perimeter are secure. |
| 11, 1, 4 | G | Open the south approach after the cactus court deck and glass perimeter are secure. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
