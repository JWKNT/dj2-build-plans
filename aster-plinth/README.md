# Aster Plinth

**Built** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This five-by-five plinth supports the 44-block main frame in [Aster Hall](../me-hub/). The lower south edge has five live controllers. The other 39 positions remain available for expansion. Keep the subnet separate.
See [access and connections](ports.json) for the six occupied cable positions and eight open spaces at the top of the well. The structure file contains finishes only. Preserve the live equipment. The three south panels are Tyrian facades on the transport line. The east panels hide the [drive branch](../aster-drive-bank/).
For future connections from below, remove individual trim blocks under the relevant controller. Start at the magenta key for access from the north. Keep the four approaches clear.

## Construction order

1. **inlay** (9) The central lamp lights the open well. The east cyan tile fits under the drive feed.
2. **foot** (14) Start with the four lamps. Pair silver panels across each side. Keep both floor feeds intact.
3. **rim** (13) Set cyan caps above the lamps. The magenta key faces north. The other three midpoints are graphite, including cable facades.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 12 |
| E | `chisel:tyrian` | 13 | variation=13 | 10 |
| L | `chisel:glowstone1` | 15 | variation=15 | 5 |
| M | `minecraft:concrete` | 2 | color=magenta | 1 |
| S | `chisel:tyrian` | 15 | variation=15 | 8 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
