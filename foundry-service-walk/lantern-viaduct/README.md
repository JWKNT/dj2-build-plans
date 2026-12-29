# Lantern Viaduct

**Built** · House lead · Revision 4

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [Lantern Balcony](../lantern-balcony/), follow the center lights under the machines. The far end descends two blocks to the gold landing on the [tower stair](../../east-machine-gallery/spiral.json).
The two new lanes line up with the west window at south 9 and 10. Keep the original spiral, both sills and the southwest pier. The eight changes below include the two panels already removed at the balcony.
Install the [vault feed](../../east-machine-gallery/reliquary-feed.json) separately. Give the south edge of the landing its own solid guard. Keep a temporary barrier across the descent during the work and leave the cable accessible from the service side.

The [Lantern stair](../../aster-foundry/#lantern-stair) now opens the north rail at east 43–44. Build the stair before the upper rails. The original structure below still contains the two rail blocks at the foot of the stair.

## Machine terrace

[Terrace blocks and access lanes](machine-terrace.json) · [Java structure](machine-terrace.nbt)

![Two five by five machine bays with a central cross aisle and an exposed service route below](machine-terrace.svg)

Both bays span S5–9. Bay A occupies E60–64 and Bay B occupies E66–70. Each has six blocks of clear height above the floor. Keep E65 open between them. From the road, enter at E65 or E71. The eastern aisle widens to include E72 just past the post. Leave the glazed lane at S11 clear between the press hall and tower.

The 401 blocks include the existing road edge, the original beam lights and the glazed roof. Use the structure as a repair reference for the complete shell. Keep the Fluix line at S10 accessible from below. The 117 light readings record the empty terrace before machine installation.

### Power below the bays

[Conduit positions and connections](bay-power.json) · [Mekanism row](../../east-machine-gallery/)

![Route under the floor from the original cable to the two bays](bay-power.svg)

Start on the underside of the Basic Universal Cable directly below the first Enrichment Chamber at E66 N6. Run 13 Ender Energy Conduits south along the underside of the ceiling to S6. Extend four west and two east to span E62–68. The complete T uses 19 conduits and no ME channels.

Keep the cable connected east and west, with the chamber above and the conduit below. Set the north conduit’s upper connection to **Extract only** (INPUT). Leave the upper connection under each bank on **Insert and Extract** (IN_OUT).

Keep the E65 cross aisle intact. The Basic Capacitor Banks at E62 and E68 both sit at S6, height zero. Each replaces a silver tile from the shell drawing. Both reached 1,000,000 FE through their underside connections. Keep both banks in place during floor repairs.

### Batch induction smelter

[Block positions, settings and test batch](induction.json) · [Java structure](induction.nbt)

![Front view of the induction bench with input on the left and both products on the right](induction.svg)

Approach Bay A from the south. Put both ingredients in the **left chest** and collect both products from the **right chest**. Use matched amounts for a single recipe. Let both inputs clear before changing recipes. The [automatic iron line](../../aster-foundry/#reinforced-induction-smelter) can keep running.

**Leave the flux lock off.** With the lock on, the smelter took Red Alloy and left the Silicon in the input chest. Turn it off with the Mode button while the smelter and both chests are empty. With the lock off, 14 ProjectRed Red Alloy Ingots and 14 AE2 Silicon produced 14 Ender IO Redstone Alloy Ingots in the right chest in 131.34 seconds.

One Nickel Ore and one Cinnabar yielded three Nickel Ingots and one Platinum Ingot in the right chest after about seven seconds. The input chest and all four process slots cleared. Both chests open under the sign beam.

For repairs, leave the floor bank intact. The structure starts at E60, height +1, S6. It records blocks and labels only. Fit a Hardened Upgrade Kit and one Auxiliary Reception Coil in the south-facing machine. Enable automatic input and output. Assign both input slots to the west side and both output slots to the east. Leave the other item faces off. The power connection below works with item transfer off. The panel should show 60 FE/t and a full 60,000 FE buffer at rest.

### Chargepad

[Block positions and test](chargepad.json) · [Java structure](chargepad.nbt)

![Green charging pad under the raised arch and its power connection](chargepad.svg)

Face north from the south aisle. The green pad is to the right of the induction smelter. Stand on the pad with rechargeable gear in your inventory and check its charge before leaving. An Item Magnet went from 74,463 to 100,000 FE and stayed full after stepping off.

For repairs, install the eastern floor bank first. Crouch and place the Chargepad on top from the south. The structure starts at E66, height +1, S6. It records the pad position, frame and sign. Check the orientation and supply in game. Keep the two blocks between pad and arch open. The 39 light readings in the block file cover the approaches and the cross aisle. They ranged from 11 to 14 after both lamps were installed.

## North service walk

[Block list and openings](north-walk.json) · [Java structure](north-walk.nbt)

Turn north at E61–62 or E71–72 on the way to Tower B. The blue border marks the edge of the lower walk. Seven flush lamps light 42 standing positions under the machine bays. Light ranges from 11 to 14, with three blocks of headroom.

![The two entrances below the machine bays](north-walk.svg)

For repairs, the new walk takes 28 blue Tyrian, 29 silver Tyrian, seven Neon and 22 gold-edged glass blocks. The structure includes only these additions. Keep the graphite sills and the exposed Fluix line at S10.

**These openings supersede the original rails below.** At S8, leave out the four panes and four glass blocks at the entrance pairs. Keep the rest of the rail intact. When rebuilding, finish the deck and guard before opening the entrances.

<a id="proposed-laser-chamber"></a>

### Laser chamber

[Relative block list and machine centers](laser-chamber.json) · [Shell structure](laser-chamber.nbt)

![Octagonal chamber floor with a central laser base, four drills and four switches](laser-chamber.svg)

The chamber opens off the north side of the service walk at E65–67, S4. The shell starts at E61, height −5, N6. All 169 additions match the plan. Five sill tiles, two glass pier bases and eleven overhead conduit sections stayed in place. One central glass block from S4 was reused in the outer rail. The last two were recovered after the rail closed. Before machine installation, all 72 clear floor positions measured light 10–14.

Four graphite ribs at E64 and E68, N5 and S3, connect the ceiling lights to the piers. Install the north ribs first so the trim can attach without touching the Mekanism line above. Keep the three-wide entrance clear.

**South and west drills** · [Positions and timings](laser-pair.json) · [Placement overlay](laser-pair.nbt)

Four drills share one Laser Base. Stand on the entry side of the room and take either aisle beside the south drill. To open the base, turn in one tile past the drill. Leave a one-block beam gap between each drill and the base.

| Drill | Machine | Floor lever | Facing |
| --- | --- | --- | --- |
| North | E66, N3 | E66, N4 | North |
| East | E68, N1 | E69, N1 | East |
| West | E64, N1 | E63, N1 | West |
| South | E66, S1 | E66, S2 | South |

Set each drill to require a high signal. The overlay shows the levers off. Connect the west branch to the central ceiling tap. The first two south segments already carry power inside the item conduit bundles. Add two vertical Ender Energy Conduits to each side and keep all four beam paths open.

**After replacing the Laser Base**, open the green lens settings and disable the top face. Leave the orange ore output enabled there. The default settings let the return pull a lens into ME. Confirm a test lens stays in its socket after closing and reopening the menu, then load the others and reset the depth.

All four drills charged to 50,000 FE before startup. At depth 1 with two gray lenses, two full cycles took 36.56 and 37.86 seconds. That averages about 97 ores per hour if sustained, compared with 48 for two drills. The bank read 14/15 in all 113 samples. Lenses influence the ore mix. The timing covers all ores combined.

**North drill and return.** Its floor lever is one tile north of the drill at E66, N4. Turn it off for maintenance or if power is low. Leave the drill in high signal mode. The Laser Base faces south at E66, N1. The initial iridium setup used three white lenses at depth 150. The [green item conduit return](laser-return.json) sends ores to ME. Keep lens access disabled on the top face of the Laser Base. Before enabling extraction, verify the top face exposes only ores and all fitted lenses remain in the machine.

Start above the base at E66, up −3, N1. Rise to up −1 and turn south to S6. Turn west to E61 and insert upward. E62’s existing output joins this run at E63, S6 from above. Use extract only, always active, on the downward connection to the Laser Base. Use insert only at the west end. During the first transfer five iridium ores and two Nether Quartz ores left the base. The laser retained all three lenses and ME received the ores.

[Machine positions, settings and first output](laser-machines.json) · [Machine placement overlay](laser-machines.nbt)

The overlay shares the shell origin. It shows the lever off for assembly and indicates the two conduit positions. Fit Ender Energy Conduits by hand, set the drill to require a high signal and insert the lenses before switching on. The north drill faces north at E66, N3. Leave the air gap at N2 open. Drop two conduits from the existing E66 ceiling line at N3. The initial installation brought the Viaduct to 21 energy conduits. The drill uses no ME channels.

During the first run with one white lens, the drill charged to 50,000 FE with the lever off. The first output appeared between 146.8 and 149.5 seconds after startup and yielded 1 × `minecraft:quartz_ore@0`. The generator monitor read 12 across 50 samples. The second output was one iridium ore. Two more white lenses were then fitted to favor iridium. Other ores can still appear.

For Methodology processors, use the E62 induction smelter twice. One iridium ore and one Thermal Foundation cinnabar yielded three iridium ingots and one platinum ingot. The three iridium ingots plus three osmium ingots yielded six Osmiridium. Request Methodology Processors through ME. The dedicated press under the Logic station in the southwest workshop makes the prints. Assembly also needs one redstone and one printed silicon per processor.

**East drill extension** · [Six placements and test readings](laser-east.json) · [Extension structure](laser-east.nbt)

The installer mounted the east drill facing east at E68, N1, level −4. Leave E67 clear at beam height. Fit a floor lever at E69 on the same row, oriented east–west. Require a high signal. The extension shares the north installation’s origin and base. Fit Ender Energy Conduits by hand from the ceiling tap at E66, N1 on level −1, across to E68 and down to level −3. The overlay shows the lever off. All six placements were checked in the chamber. Both beam paths were clear. The 64 open, two-block-high spaces surveyed over the tiled floor measured light 11–14. The later extension uses the south and west pads.

The operator timed one ore every 149 seconds with one drill and 75.1 seconds with two. That works out to about 48 ores per hour combined if the measured rate holds. Both energy buffers stayed full at 50,000 FE. The generator refilled the bank from 92.5 to 100.2 million FE. Biodiesel measured 180,000 mB at both ends of the trial. Check the return and fuel trend after a full cycle under any new machine load.

### Osmium setting

For solar components, set the depth to 1. The current setup uses four gray lenses (`industrialforegoing:laser_lens@7`) in sockets 1–4. The six sockets appear twice in some inventory views. Count each socket once. Keep the top connection restricted to ore.

With all four levers off, take out one white lens and use the iron Chisel to select gray. Fit the converted lens back into the empty socket before moving on. The three conversions used no Mithril. The first run with both beams on showed work advancing from 65 to 87 out of 100 and all three lenses still fitted. This setting favors Osmium Ore and Silver Ore. It cannot guarantee a particular drop.

Quest 1398 requires a white lens and four Iridium Ingots together. The quest leaves them in your inventory. The iron Chisel can turn the original lens back to gray and recolor the Light Blue reward lens to match. Both stayed in place after closing and reopening the Laser Base, bringing the total to four.

To return to iridium, stop all four beams, chisel each lens back to white, set depth 150 and restart when the bank has capacity. Check all four levers and confirm the work counter is moving in the open Laser Base menu.

## Upper rails and eaves

[148 additions and clearance](upper-rails.json) · [Java structure](upper-rails.nbt) · [Stair and chevrons](../../aster-foundry/#road-inlay)

From the east exit of Aster Hall, follow the signs for the Lantern Viaduct. Turn south under the two gold chevrons. At the foot of the stairs, turn left for the tower or right for the balcony and steel walk.

![Elevations of the two rail lines and the short return around the west end](upper-rails.svg)

Use the hub floor as height zero. On both elevations east runs to the right. Read the inset at S9 from E26 through E42. The two squares at E26 show S10 and S11. Keep the three-wide opening at E33–35 for the steel walk.

1. Leave the lower rail in place. Match the post caps to the graphite or blue below. The northwest corner at E26 S9 takes one full gold-edged glass block so the two panes can meet it at right angles.
2. Above the balcony, start at the existing frame at E46 and work west. Repeat Neon, silver, Neon, graphite to E26. Hang graphite and a lamp below each graphite joint. Fit a silver bracket one block inward. Leave the Fluix cable accessible from the south lane.
3. Alternate whole bays of gold-edged panes and Modern Fence. Fit each pane on top of the lower glass. At the tower, keep the sign and bring the short north post up to the last pane with two full glass blocks.
4. Fit the east eaves between the existing frames. The first bay is four blocks wide, followed by two five-block bays. Fit Neon at the ends and silver in the middle. Keep both lanes open below.

## Open route

All **300 blocks** match the plan. Both lanes were walked from east 72 to the first tower landing at east 78 and back. The two temporary guards are gone. All eight changes in the table below have been made.

The [field survey](progress.json) records 104 walking positions, including the two existing sills and the two tower treads. Measured block light ranges from 9 to 14. The [west span](west-span.svg) and [east span](east-span.svg) show readings by lane. See the [lighting plan](lighting.svg) for the eight Aqua Lamps.

The Fluix line follows the ceiling beam and turns down along the tower pier. The landing uses a separate glass guard at east 76 and 77, south 12, from height −7 through −5. Keep the riser at south 11 accessible. Check both walking lanes and verify the vault connection after any change to the riser.

## Construction order

1. **deck** (155) Extend the two entry tiles into three lanes. Space the four flush Aqua Lamps eight blocks apart along the center line. Close the sides as you advance.
2. **rails** (62) Run gold-edged glass on the graphite borders. Keep both side lanes open for access to the cable.
3. **beam** (20) Connect the overhead deck edges across the four-block and sixteen-block gaps. The Fluix cable runs one block below this beam.
4. **frames** (38) Hang the first three frames from the machine deck. Close the two free-standing frames above the cable with silver shoulders.
5. **stairs** (25) Keep the east end guarded until the cable riser at east 76, south 11 is enclosed. Fit two rows of west-facing granite stairs, two blocks wide. Match the blue and silver sills at the tower. Open both lanes only after the guards are secure.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 8 |
| E | `chisel:tyrian` | 13 | variation=13 | 132 |
| G | `chisel:glass` | 4 | variation=4 | 62 |
| S | `chisel:tyrian` | 15 | variation=15 | 94 |
| W | `undergroundbiomes:igneous_stone_stairs_west` | 1 | facing=west, half=bottom, shape=straight, type=black_granite | 4 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 42, -4, 10 | G | Recover with Silk Touch from the enclosed balcony. Extend the floor and close each edge before opening the route. |
| 42, -4, 11 | G | Recover with Silk Touch from the enclosed balcony. Extend the floor and close each edge before opening the route. |
| 77, -6, 10 | S | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -5, 10 | G | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -4, 10 | G | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -6, 9 | G | Recover from inside the tower behind a temporary guard. Keep the silver sill and the north edge of the window. |
| 77, -5, 9 | G | Recover from inside the tower behind a temporary guard. Keep the silver sill and the north edge of the window. |
| 77, -4, 9 | G | Recover from inside the tower behind a temporary guard. Keep the silver sill and the north edge of the window. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -7

![Layer -7](layer--7.svg)

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)

### Y -4

![Layer -4](layer--4.svg)

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
