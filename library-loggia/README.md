# Library Loggia

**Built** · House lead · Revision 1

Anchor at the floor block directly beneath the enchanting table by the upper bookshelves. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Elevation looking south, with the threshold below](elevation.svg)

The north border of the [upper crossing](../upper-crossing/) stays level with the shops. The enchanting table sits behind the central braid, between two existing lamp pillars.

Face south between the library and the fields stair. The window at left looks out past the library. The one at right frames the farm. The arch rests on the existing railing. The oak slab at the stair is part of the old trim.

All 46 blocks were observed in place. Light on the eighteen border tiles ranged from 10 to 12 at foot height.

See the [library vault](../library-vault/) for the two ceiling panels above the book.

## The open book

![North face of the limestone bracket](open-book.svg)

Use the [exact relief pattern](open-book.json) after fitting the rib. The Java structure contains the full blocks. Add the 84 bits by hand against the limestone. The first row is the top edge. Read each row from east to west while facing south. The installed pattern was checked against all 256 cells, including the spaces between strokes.

## Offering altar

![A glowstone star over two graphite braziers](offering.svg)

From the central stairs look south under the open book. The Erebus offering altar sits against the stone railing, eight blocks west and two south of the enchanting table. Use it from the north. Leave two clear blocks above it for offerings.

The [exact grids](offering.json) show the finished surfaces. Face south and use single-bit mode. Cut the 64 star cells in the graphite post and replace them with glowstone. Use the 64 graphite bits for the two bowls on the railing and 16 glowstone bits per flame. The star is flush. Both bowls stand one bit proud of the railing.

The four walking lanes in front of the altar have two blocks of clear headroom. The 36 floor positions measured 10 to 14 block light at foot level.

## Four lanterns

![Plan looking down through the upper hall ceiling](lanterns.svg)

Use the [ceiling plan](lanterns.json) at the plain glowstone between the tool racks and the library. Each change lists east, up, south, the new palette key and the previous block. The center light is the origin. Viewed from the floor, east and west appear reversed when facing north and looking up.

Keep the limestone petals and the northeast lamp. Recover 24 diorite blocks, fill 38 open positions in the band and suspend three lanterns from the new graphite mounts. The south band ends at the library arch. The floor of the room above stays intact.

Checked 411 positions in the finished hall. Light across the nine by nine walking area ranged from 10 to 14 at foot height.

## The stone compass

![Ceiling trim, stone floor and lower ceiling](compass.svg)

Use [the compass plan](compass.json) with the same origin as Four lanterns. Each row gives east, up, south, the new finish and the previous block. The center of the floor pattern follows the lamp one block west of the ceiling origin.

The ceiling wings are installed. The 24 foot positions below them measured 10 to 14 in block light. Keep the existing bookcases, glass, step supports and all four corner lamps.

The lower ceiling and paving are complete. Fit the 15 supports from below before changing the walking surface. The central lamp lights both levels. All 152 floor, support and clearance checks passed. Block light on the 30 inlaid tiles ranged from 10 to 13 at foot height.

## Construction order

1. **runner** (13) Chisel the level strip north of the existing path. Align the braid with the lamps. Leave both piers in place.
2. **threshold** (5) Center one braid in front of the enchanting table. Mirror the brick and tile pairs on either side.
3. **arches** (21) Work down from the ceiling. Fit both lintels, then their stepped ends and the center pier. Leave the existing oak and stone above the western foot.
4. **rib** (7) Carry the center pier north along the ceiling. Add one block below each end of the rib. Keep three air blocks above the walking surface.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 5 |
| H | `chisel:cobblestone` | 5 | variation=5 | 4 |
| K | `chisel:cobblestone` | 6 | variation=6 | 9 |
| M | `chisel:cobblestone` | 8 | variation=8 | 5 |
| P | `chisel:limestone2` | 7 | variation=7 | 23 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -13, 0, -1 | T | Carve this tile in place. |
| -12, 0, -1 | T | Carve this tile in place. |
| -11, 0, -1 | T | Carve this tile in place. |
| -10, 0, -1 | T | Carve this tile in place. |
| -9, 0, -1 | T | Carve this tile in place. |
| -8, 0, -1 | T | Carve this tile in place. |
| -7, 0, -1 | T | Carve this tile in place. |
| -6, 0, -1 | T | Carve this tile in place. |
| -5, 0, -1 | T | Carve this tile in place. |
| -4, 0, -1 | T | Carve this tile in place. |
| -2, 0, -1 | T | Carve this tile in place. |
| -1, 0, -1 | T | Carve this tile in place. |
| 0, 0, -1 | T | Carve this tile in place. |
| 1, 0, -1 | T | Carve this tile in place. |
| 2, 0, -1 | T | Carve this tile in place. |
| 4, 0, -1 | T | Carve this tile in place. |
| 5, 0, -1 | T | Carve this tile in place. |
| 6, 0, -1 | T | Carve this tile in place. |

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

## The floating stair

![Stone brick stairs in two lanes with a shorter west rail](flight.svg)

The [workshop stair](flight.json) climbs south to the terrace. Its anchor is the carved glowstone at the center of the rosette between the tool racks and the library. For a template of the twelve stone brick steps, use the [Kiln Bench stair](../kiln-bench/#kiln-stairs) with its own forge anchor.

Keep the west rail short so the kiln passage stays open. Preserve the sign under the top step. The two lanes have three clear blocks overhead and measured 11 to 13 block light at foot height.

## Stair canopy

![Two skylights with a lit beam between them](canopy.svg)

[Exact layout](canopy.json) · [Java structure](canopy.nbt)

The canopy uses the same rosette anchor as the rails. Its northwest corner is eleven west, six up and four north. The three gaps on the west edge fit around the loft rim. Start at both sides, then glaze inward. Keep the sunflower beds open to the sky.

The frame holds 20 Light Glass and 10 Steel Glass blocks. Two lamps mark the landing and a third lights the southwest corner. Block light measured 11 to 13 across the landing and 11 to 14 on top of the canopy.

## Sunflower court

![Paired sunflower beds on the workshop terrace](sunflowers.svg)

The [original plan](sunflowers.json) starts at the eastern Aqua Lamp. Follow the two blue lights west between the beds to reach the furnace feed drawer. Keep that lane clear for deliveries.

The drawing shows the original marble trim. Silver Tyrian now surrounds most of the beds, and the drawer surround has changed. Leave the live trim, drawer and hoppers in place.

The terrace survey covered 495 positions. The 58 open floor tiles measured 10 to 14 block light. A separate check covered 60 positions around the drawer and its feed.

## Window garden

![Diamond paving and the planted window ledge beside the bedroom door](window-garden.svg)

[Exact layout](window-garden.json) · [Java structure](window-garden.nbt)

Start at the same eastern Aqua Lamp. The structure begins one block east and one north, level with the paving. Carve the thirteen marked tiles in place. The blank squares retain their existing blocks.

Set two marble blocks under the window between two lamps. Add the third lamp beyond the door. Place acacia leaves on the marble and the far lamp. The new lights replace two floor torches. All 67 walking tiles measured at least 9 block light after the torches came down.

## South overlook

![The glazed five and seven block openings above the terrace rail](overlook.svg)

[Measured layout](overlook.json) · [Java structure](overlook.nbt)

Face south from the diamond. The seven-block opening frames the view from the window garden. A band of Steel Glass spans the top of the smaller opening beside the sunflowers. Keep the stone rail and its Aqua Lamp in place.

Measure from the same eastern Aqua Lamp in the floor. The outer posts sit six west and eight east, both seven south. The center post is directly south of the lamp. The structure starts at the west end two blocks up from floor level. Place the three posts first, join their caps, then work down from the beam to fill the shoulders and glass.

All 29 open tiles along the rail and all 15 positions above the beam measured 10 to 14 block light.
