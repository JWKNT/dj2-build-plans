# Crusher Walk

**Built** · House lead · Revision 4

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Power route](../press-canopy/power.json)

Two ceiling relays carry the press and mill supply across three overhead spans with two short insulated drops. Keep their path clear when building. Use `python3 lookup.py crusher-walk X Y Z --reserved` with the stair anchor to locate every occupied cell.

The [engineer entrance](../engineer-niche/) and [mill stair](../mill-stair/) now share a marked walking lane. Use the mill stair as the anchor here.
The [machine canopy](../east-machine-canopy/) supports the pickup and the return. Keep its opening clear. Maintain access to the tank and the chest beneath the [furnace beam](../furnace-beam/).

The CRUSHER sign is on the west face. Keep the approach beside the insulated MV drop open. The south pocket still gives manual access to the hopper and gold chest.

## Automatic coal

[Exact cable path and covers](coal-ports.json) · [Channel split](../hub-service-walk/excavator/magnetite.md#mill-channel-repair)

The Crusher processes **all vanilla coal ore visible to ME**. The export bus feeds the north-facing hopper. The import bus takes only ordinary coal from the gold chest two blocks below. Other products stay in the chest. Keep both filters set. Disconnect the import bus before clearing its filter, as a blank import bus can take everything.

Use the gold chest as the origin for this local plan. East, up and south are positive. The column sits one block east of the chest and hopper.

1. Verify the mill drawer is on the south tunnel and the mining branch is separate. Confirm the hopper and crusher are empty. Record the contents of the gold chest.
2. From below, run five glass cables under the oak floor from the drawer bus. Fit a graphite Tyrian panel beneath each. Keep clear of the redstone on the generator floor.
3. Lift the oak tile east of the chest. Fit both west-facing buses against their respective inventories. Leave the upright cable out until both filters are verified.
4. Set a single coal sample on the lower import bus and a single coal ore sample on the upper export bus. Leave redstone control at Ignore. Reopen each filter to check its registry name.
5. Fit the four vertical glass cores from the floor up. Check the lower bus is active before inserting the last core. Fit the seven remaining panels and reopen both inventories from the aisle.

During the test, 56 coal ore yielded **224 coal**. ME coal rose from 150 to 374. Both pre-existing dust stacks retained their exact items and counts. The hopper and Crusher emptied, and both buses and the mill drawer had active channels after cladding.

The [crusher bypass](../press-canopy/#crusher-bypass) carries power behind the two clear lanes. The oak tile at `(-4, -1, 10)` and the Factory grille at `(-4, 4, 10)` support the relays on their south faces. Keep both in place.

## Construction order

1. **inside** (13) Retain the straight stretches of Fancy oak north and south of the machines.
2. **outside** (14) Keep the outer oak border up to the light and the new stone bay.
3. **ends** (2) Use Nailed Panel at the two western ends.
4. **turns** (6) Place paired bronze Factory plates and a blue Tyrian tile at each turn. Replace one board at a time from an adjacent position.
5. **walk** (6) Center the Factory grille between two Ornate Steel glass panels. Align each window with an Aqua Lamp in the canopy below. For revision 2 installations, chisel both Steel-Framed panes in place to Ornate Steel. Fit graphite Tyrian at the ends and a stone turn beside the stair.
6. **bay** (3) Extend the stone toward the pickup and place the striped marker on the west side of the steel chest.
7. **return** (11) Continue the two metal bands south beside the fluid tank. Center a bronze grille on the machine side. Alternate four silver inserts across the blue and graphite.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 5 |
| E | `chisel:tyrian` | 13 | variation=13 | 5 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| G | `chisel:glass` | 6 | variation=6 | 2 |
| K | `chisel:planks-oak` | 2 | variation=2 | 27 |
| N | `chisel:planks-oak` | 3 | variation=3 | 2 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| R | `chisel:factory1` | 3 | variation=3 | 1 |
| S | `chisel:tyrian` | 15 | variation=15 | 4 |
| T | `chisel:cobblestone` | 7 | variation=7 | 3 |
| V | `chisel:factory` | 13 | variation=13 | 1 |
| Y | `chisel:factory` | 6 | variation=6 | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 6, -1, 1 | O | Replace with metal. |
| 5, -1, 1 | O | Replace with metal. |
| 6, -1, 2 | O | Replace with metal. |
| 6, -1, 9 | O | Replace with metal. |
| 5, -1, 9 | O | Replace with metal. |
| 6, -1, 8 | O | Replace with metal. |
| -2, -1, 3 | O | Carve in place. |
| -1, -1, 3 | O | Carve in place. |
| 0, -1, 3 | O | Carve in place. |
| 1, -1, 3 | O | Carve in place. |
| 2, -1, 3 | O | Carve in place. |
| 3, -1, 3 | O | Carve in place. |
| 4, -1, 3 | O | Carve in place. |
| -1, -1, 7 | O | Carve in place. |
| 0, -1, 7 | O | Carve in place. |
| 1, -1, 7 | O | Carve in place. |
| 2, -1, 7 | O | Carve in place. |
| 3, -1, 7 | O | Carve in place. |
| 4, -1, 7 | O | Carve in place. |
| 7, -1, 2 | O | Carve in place. |
| 7, -1, 3 | O | Carve in place. |
| 7, -1, 4 | O | Carve in place. |
| 7, -1, 5 | O | Carve in place. |
| 7, -1, 7 | O | Carve in place. |
| 7, -1, 8 | O | Carve in place. |
| 7, -1, 9 | O | Carve in place. |
| -2, -1, 1 | O | Carve in place. |
| -1, -1, 1 | O | Carve in place. |
| -2, -1, 9 | O | Carve in place. |
| -1, -1, 9 | O | Carve in place. |
| 0, -1, 9 | O | Carve in place. |
| 1, -1, 9 | O | Carve in place. |
| 2, -1, 9 | O | Carve in place. |
| 3, -1, 9 | O | Carve in place. |
| 4, -1, 9 | O | Carve in place. |
| 0, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 1, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 2, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 3, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 4, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 5, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 1, -1, 1 | K | Lift one board, check the support, recover the oak and fit the replacement. |
| 2, -1, 1 | K | Lift one board, check the support, recover the oak and fit the replacement. |
| 3, -1, 1 | K | Lift one board, check the support, recover the oak and fit the replacement. |
| 5, -1, 3 | K | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 5, -1, 4 | K | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 5, -1, 5 | K | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 5, -1, 6 | K | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 5, -1, 7 | K | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 5, -1, 8 | O | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 6, -1, 3 | N | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 6, -1, 4 | O | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 6, -1, 5 | O | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 6, -1, 6 | O | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |
| 6, -1, 7 | N | Replace the oak from the adjoining lane and recover each board. Check the canopy support first. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)
