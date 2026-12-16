# Aster Foundry

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow the [east link](../hub-east-link/) from the controller. The two banks face one another across a nine-wide road. Cyan chevrons point out from the hall. Gold plates mark the machine doors.
The [equipment layout](equipment.json) reserves the north bank for ore and the south bank for steel. Feed the south line from the east. Split compressed carbon between both infusion inputs. Keep existing processing online until both replacement lines pass a test batch.
The two rear lanes on each side return to the road at both ends. Route utilities below the road and rise behind the machines. Keep cable and item transport out of sight and individually accessible.
See the [temporary guards](../me-hub/gates.json) and [completed work](progress.json). The structure contains the architectural shell. Equipment and temporary edge protection are separate.

![Cutaway of the two machine banks, service aisle and lantern arch](cutaway.svg)

## Site status

The entrance, 144 road tiles, 168 platform tiles and all 61 rail blocks are in place. Both platforms open onto the road. Keep the hazard panels and end rail at east 44 intact.

We checked 240 positions per bank before fitting the machine frames. Across the 72 walking positions on each bank, block light reached a minimum of 11 on the ore side and 11 on the steel side. Check the rear aisles again once the hoods and equipment are in place.

Both machine rows now have graphite and silver frames with cyan corners. After fitting the frames we checked all 64 equipment and utility positions. All were clear. The front and rear aisles and end returns measured at least 12 block light across 40 walking positions per side.

## Lower service walk

The two illuminated overhangs and their silver front edges are installed. Keep the spaces behind the machine faces clear. The [service walk plan](../foundry-service-walk/) reaches the back of each bank from below. Follow its drawing for the access route. Verify the proposed power connections on site.

## Room to expand

![Four paired platforms and a continuous east road](expansion.svg)

The first pair has 16 front positions. Reserve the next three pairs for 48 more machines, buffers or ports. Each pair has two rear service lanes per bank. The [relative offsets](expansion.json) describe space to keep available. Only the first pair is part of this build.

Keep five layers beneath the road available for utilities and access. Separate the cable runs from material transport and rise behind each machine row. Keep the four blocks between platform pairs clear for future branch connections. Before extending the road, survey the live site, fit a landing and new edge protection, then move the end stop.

## Construction order

1. **landing** (66) Fan out from five tiles to nine. Set the two pairs of hazard plates flush with the shoulders.
2. **cheeks** (16) Cap both flared edges with short runs of cyan, lamps and silver.
3. **road** (144) Lay the center and two adjacent lanes first. Widen in pairs. Keep a temporary rail at each exposed end.
4. **bays** (168) Extend two six-deep platforms. Light the two rear aisles and leave the end returns clear.
5. **rail** (61) Close the full perimeter before opening the side routes. Retain the end stop until the next extension is ready.
6. **portal** (56) Build the four side frames. Pass behind either end post to reach the service aisle.
7. **fascia** (32) Frame the eight machine faces on each side, leaving the bottom opening free for equipment.
8. **hood** (112) Fold the cyan bands up into the overhead cowls. Keep the rear conduit slots accessible.
9. **truss** (28) Meet over the road with two stepped silver and graphite spans. Hang a short lantern at each crown.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 124 |
| E | `chisel:tyrian` | 13 | variation=13 | 294 |
| L | `chisel:glowstone1` | 15 | variation=15 | 81 |
| S | `chisel:tyrian` | 15 | variation=15 | 170 |
| Y | `chisel:factory` | 6 | variation=6 | 14 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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

### Y +6

![Layer 6](layer-6.svg)

### Y +7

![Layer 7](layer-7.svg)

### Y +8

![Layer 8](layer-8.svg)
