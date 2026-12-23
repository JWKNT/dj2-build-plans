# Foundry Service Walk

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

[Ember Way](ember-way/) widens the run between the lower hall and the machine junction. Use its three lanes and revised north rail in place of the single aisle below.

The [Lantern Balcony](lantern-balcony/) extends the steel walk south beneath the vault cable. Keep the gold step at east 34 clear.

The [Lantern Viaduct](lantern-viaduct/) connects the balcony to the first west landing of the tower stair. Apply it after the balcony.

The [Bindery](bindery/) opens off the east rail two blocks north of the junction. Its Enchanter shares the steel feed. Apply the [three-wide junction](bindery/#three-wide-junction) last to open the approach to the balcony.

Use the [hall](../me-hub/) origin. Enter from the lower gallery through the east rail at (6, −5, 4). The floor continues at level −6. The opening is clear. Leave the floor in place and close the ladder hatch after use.
The two ten-block walks line up with the [foundry equipment](../aster-foundry/equipment.json) overhead. Each machine has a service position below its rear connections. The two extra positions give access from either end of the line.
Keep the three-wide east cable route clear. Two graphite blocks hang beneath the east road at east 19, south 2. A silver arm turns out over the rail at east 20. The MV relay hangs at (20, −2, 3) beneath the outer silver block. Two insulated leads reach the ore and steel banks from the arm. The [original study](power-study.json) locates these branches. The revised feeder below replaces its first span.

![Separate input and output on the capacitor between the hall and the two machine banks](east-buffer.svg)

### Inspecting the lines

Follow the bare Fluix cable above the silver lane. The eastern turn runs north to the Bindery. Keep the junction visible from below. At the crossing, inspect the lower branch separately from the overhead line. They serve different connections. Never fill the isolation gap at east 28, south 6, one block below the hall floor. See the [current junction](../east-machine-gallery/vault-junction.json).

## East feeder

Use the [buffer layout](east-buffer.json) for the first span. The original power study shows the old direct connection for reference. Keep the two outgoing lines to ore and steel. Leave the storage and Daybreak feeds on the hall relay.

From the service walk, look up at E16 S3. The graphite hanger sits at level −1. The capacitor and both connectors sit one block lower, leaving three air blocks above the floor. Check the hammer settings before attaching the connectors. West takes input and east supplies output. Leave the other faces clear of powered equipment.

1. Run insulated MV from the hall relay at (7, −3, 12) to the west connector at (15, −2, 3).
2. Check that the ME terminal lists items and that the input wire holds.
3. Run a second insulated MV wire from the east connector at (17, −2, 3) to the silver arm at (20, −2, 3).
4. Check the press return and the ore machines under load. The two sides share a 100,000 RF reserve. Input and output are each limited to 4,096 RF/t in this pack.

Keep the direct hall-to-arm span disconnected. It bypasses the capacitor.

## Machine connections

![Legacy survey of the two machine inputs. Use the new feeder for the hall connection.](power.svg)

## East approach

All [306 blocks](progress.json) are in place. We walked the three branches and checked each of the 60 floor positions, both blocks of headroom above every tread and all 123 rail positions. Block light ranged from 11 to 14. Check clearance again after fitting the [machine connections](../aster-foundry/routing-study.json).

Follow the silver treads east to the junction. The illuminated stop opposite the junction marks the future extension. Turn right for the shorter steel route or left for the longer ore route. Each branch ends at the back of a machine row with a walk to both sides.

## Construction order

1. **east** (28) Start at the east rail of the lower gallery. Extend the first lamp from the graphite floor with the gallery closed behind you. Continue on the silver line to the junction.
2. **crossing** (12) Turn north and south beneath the road. Keep the center of the crossing clear.
3. **ore** (10) Run under all eight rear utility positions of the north bank.
4. **steel** (10) Mirror the walk under the south bank. Leave one working position beyond each end.
5. **border** (123) Add the graphite edges alongside each section before moving on.
6. **rail** (123) Close the edges as you go. Silver marks the four ends. The eastern lamp marks a future extension.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 239 |
| L | `chisel:glowstone1` | 15 | variation=15 | 17 |
| S | `chisel:tyrian` | 15 | variation=15 | 50 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 6, -5, 4 | E | The east rail is open. Preserve the graphite floor below it and the two side guards. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)
