# Crusher Walk

**Built** · House lead · Revision 5

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Power route](../press-canopy/power.json)

Two ceiling relays carry the press and mill supply across three overhead spans with two short insulated drops. Keep their path clear when building. Use `python3 lookup.py crusher-walk X Y Z --reserved` with the stair anchor to locate every occupied cell.

The [engineer entrance](../engineer-niche/) and [mill stair](../mill-stair/) now share a marked walking lane. Use the mill stair as the anchor here.
The [machine canopy](../east-machine-canopy/) supports the pickup and the return. Keep its opening clear. Maintain access to the tank and the chest beneath the [furnace beam](../furnace-beam/).

The CRUSHER sign is on the west face. Keep the approach beside the insulated MV drop open. The south pocket still gives manual access to the hopper and gold chest.

## Automatic coal

[Cable route](coal-ports.json) · [Channel split](../hub-service-walk/excavator/magnetite.md#mill-channel-repair)

The Crusher processes **all vanilla coal ore visible to ME**. The export bus feeds the north-facing hopper. The import bus takes only ordinary coal from the gold chest two blocks below. Other products stay in the chest. Keep both filters set. Disconnect the import bus before clearing its filter, as a blank import bus can take everything.

Use the gold chest as the origin for this local plan. East, up and south are positive. The column sits one block east of the chest and hopper.

1. Verify the mill drawer is on the south tunnel and the mining branch is separate. Confirm the hopper and crusher are empty. Record the contents of the gold chest.
2. From below, run five glass cables under the floor from the drawer bus. Leave each cable accessible from below. Keep clear of the redstone on the generator floor.
3. Keep the opening east of the chest clear. Fit both west-facing buses against their respective inventories. Leave the upright cable out until both filters are verified.
4. Set a single coal sample on the lower import bus and a single coal ore sample on the upper export bus. Leave redstone control at Ignore. Reopen each filter to check its registry name.
5. Fit the four vertical glass cores from the floor up. Check the lower bus is active before inserting the last core. Reopen both inventories from the aisle.

During the test, 56 coal ore yielded **224 coal**. ME coal rose from 150 to 374. Both pre-existing dust stacks retained their exact items and counts. The hopper and Crusher emptied, and both buses and the mill drawer had active channels.

The [crusher bypass](../press-canopy/#crusher-bypass) carries power behind the two clear lanes. The oak tile at `(-4, -1, 10)` and the Factory grille at `(-4, 4, 10)` support the relays on their south faces. Keep both in place.

The [press floor](../press-parquet/) continues the paving across the aisle. Leave the ME bus at (-1, -1, 7) exposed for service.

## Construction order

1. **walk** (7) Keep both inspection windows, the center grille and the stone treads clear.
2. **supports** (7) Retain the oak supports under the east stair and beside the tank. Leave the bronze grille accessible.
3. **return** (40) Follow the new graphite bands around the machines. Preserve the four silver joints and the blue markers.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 6 | variation=6 | 4 |
| B | `chisel:tyrian` | 11 | variation=11 | 7 |
| E | `chisel:tyrian` | 13 | variation=13 | 25 |
| G | `chisel:glass` | 6 | variation=6 | 2 |
| K | `chisel:planks-oak` | 2 | variation=2 | 6 |
| R | `chisel:factory1` | 3 | variation=3 | 1 |
| S | `chisel:tyrian` | 15 | variation=15 | 4 |
| T | `chisel:cobblestone` | 7 | variation=7 | 3 |
| V | `chisel:factory` | 13 | variation=13 | 1 |
| Y | `chisel:factory` | 6 | variation=6 | 1 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)
