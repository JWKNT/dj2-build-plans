# East Machine Gallery

**Built** · House lead · Revision 5

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

**Lower floor** · [Ninefold service guide](#ninefold-service-guide) · [Drawer map](#drawer-assignments) · [Trash filters](#trash-filters) · [XP overflow](#xp-service-line)

![Road, machine counters, and future stair](gallery.svg)
Walk east from [Heavy Machinery](../heavy-machinery/). Face north at the blue dividers. From left to right the four stations handle enrichment, crushing, smelting and osmium compression. Each has its own input on the left and output on the right. Keep osmium in the compressor supply slot.
[Equipment and cable positions](equipment.json) · The four machines face south. Keep both access lanes around the east end clear.

## West arch

The arch marks the entrance from the [Arc Furnace road](../heavy-machinery/#arc-furnace-skylight). Look for a gold lamp above each shoulder of the arch and a third above the center lane. The two outer lanes have four blocks of headroom. All 35 walking positions measured 11–14 block light.

![West arch and stepped windows, viewed from the press road](west-arch.svg)

Fit the east strip of glass against the existing arch at east 64. Use the two lamp posts at east 62 for the feet of the new arch. Hang its upper courses from the glass, then work west one strip at a time. Alternate Light Glass and Steel Glass from the center out. Keep all seven lanes open.

The [block list](west-arch.json) follows placement order. The [Java structure](west-arch.nbt) starts at east 59, up 4, north 4 from the controller floor center.

### Gallery brackets

The beam at east 58 carries two stepped brackets. Each one meets all four steps of the glass on the west side of the arch. The center lamp stays visible from the press road.

![Pair of brackets on the existing beam and the three new glass strips](brackets.svg)

Hang each [bracket](brackets.json) from the beam, working from the outer ends toward the center. Fit the flat window between the beam and the [Arc Furnace skylight](../heavy-machinery/#arc-furnace-skylight). Align the [structure](brackets.nbt) at east 55, up 5, north 4. It contains both brackets and the 27 glass blocks. All 28 walking positions below measured 11–14 block light.

## Station upgrades

Face north. Feed the crate on the left of each machine and collect from the right. The Osmium Compressor takes a separate supply of Osmium Ingots in its lower slot. Keep the supply slot stocked. Before the latest upgrade, four Glowstone Dust in the top slot took 13.46 seconds to process. Collect the four Glowstone Ingots from the right crate.

| Counter | Machine | Speed upgrades | Energy upgrades | Ticks per operation |
| --- | --- | --- | --- | --- |
| MEK 01 | Enrichment Chamber | 8 | 8 | 20 |
| MEK 02 | Crusher | 8 | 8 | 20 |
| MEK 03 | Basic Smelting Factory | 8 | 8 | 20 |
| MEK 04 | Osmium Compressor | 8 | 8 | 20 |

**All four intakes now use Ender IO.** Install two item conduits behind each counter at north 7, height +1. Use east 65 and 66 for station 01, 69 and 70 for 02, 73 and 74 for 03, and 77 and 78 for 04. On each pair, set the western south connection to Extract, Always Active. Set the eastern south connection to Insert. Use green for both, with no filter. The four pairs stay separate. Power enters from below.

**Simultaneous test.** The first three machines each delivered all 32 items within 64 seconds. The compressor made two refined glowstone ingots. All four ran at full power. Replenish the compressor’s osmium slot by hand.

[Installed conduit positions](counter-conduits.json) include the four pairs here and a separate cross section through Ninefold. Leave all faces accessible. Use no covers or facades.

**Pure Certus for calculation processors.** Pulverize eight Certus Quartz Crystals. Craft each dust with one sand to make two seeds. We put all 16 seeds in the left crate at MEK 01 and collected 16 Pure Certus Quartz Crystals on the right. The chamber also lists one pure crystal per Nether Quartz or Fluix seed. Those two recipes were checked in the machine recipe list only.

### Earlier transport tests

These timings used the original Signalum servos. The recipes still apply.

| Counter | Put in the left crate | Take from the right crate | Time |
| --- | --- | --- | ---: |
| MEK 01 | 5 Redstone Dust | 5 Compressed Redstone | 8.44 s |
| MEK 02 | 48 Wheat | 48 Flour | 51.05 s |
| MEK 03 | 48 Flour | 48 Bread | 18.90 s |
| MEK 04 | 4 Glowstone Dust | 4 Glowstone Ingots | 7.55 s |

For Compressed Redstone use MEK 01. The same order took 12.08 seconds with the basic servo and 14.56 seconds before the final machine upgrades. We ran the five redstone while the wheat was milling. For bread, carry the flour from MEK 02 to MEK 03. For Glowstone Ingots, check the compressor's lower slot for Osmium Ingots first.

For Osmium Dust, use **MEK 02**. A batch of four ingots gave four dust in 20.50 seconds with four Speed Upgrades, down from 45.94 seconds. Both measurements include transport through the crates and time to observe the output. The machine timer dropped from 200 to 63 ticks per item in that test. The next pair of Speed Upgrades brought it to 35 ticks. After the final pair, three Bronze Ingots gave three Bronze Blend in 10.23 seconds compared with 10.25 seconds at 35 ticks. Use the blend for [RF Powder](../aster-foundry/#restock-the-powders). MEK 03 processes up to three items at once.

### Crusher intake

![Two eight-ingot runs through the Crusher. Signalum brought the first dust forward by 4.29 seconds.](crusher-transport.svg)

Eight Osmium Ingots gave eight Osmium Dust in each run. With a basic servo the first dust appeared at 8.288 seconds and the last at 15.575. With Signalum they appeared at 4.000 and 11.246 seconds. The interval from first to last barely changed. Expect the biggest benefit on short orders. These are two single runs, so server load and the phase of the pull cycle can affect a repeat.

## Counter canopy

[Placement order](counter-canopy.json) · [Java structure](counter-canopy.nbt) · [Machine settings](equipment.json)

Facing north from the road, line up each lamp with the machine and sign below it. The row starts at E64 and ends at E80. Attach thirteen blue Tyrian blocks and four Neon glowstone lamps to the front of the silver wall at height +4. Add one silver block to the front of each blue divider position. The five silver tips extend one block farther toward the road.

![Canopy alignment from above](counter-canopy.svg)

For bread, put wheat in the left input at MEK 02. Carry the flour by hand from the right output to the left input at MEK 03. Collect the bread on the right. Before the final two Crusher speed upgrades, 48 wheat yielded 48 flour and then 48 loaves. We measured 89.08 seconds for milling and 25.23 seconds for baking. Both times include crate transport.

Heading west from the counters, look up to the left for the [return sign](return-sign.json) over the south Fire Mill. Walk past the mills, turn left and look back toward the east to find the purple ME terminal. [Sign with lettering](return-sign.nbt).

All four signs matched the recorded station labels after installation. The 68 walking positions in front of the counters measured 11–14 block light. The 22 positions above the canopy measured 11–14.

## Gallery skylight

[Placement order](skylight.json) · [Java structure](skylight.nbt) · [Cross sections](skylight.svg)

Follow the center lamps east toward the lift tower. The three glass bays span the road from the machine counters to the south arcade. Four arches line up with the silver tips on the counter canopy.

![Looking east at one arch and one glazed section](skylight.svg)

Each arch takes four blocks of each Tyrian finish and three Neon lamps. Between arches, alternate steel-framed glass and Thickened Glass in strips running east. Keep the nine existing south trim blocks at S4, height +5. The structure omits those blocks so the south arcade can stay in place. Fit the center strip last and remove the staging.

The middle seven lanes have at least four clear blocks above the floor. After fitting each bay, the 117 positions above the roof measured 11–14 block light and the 91 floor positions measured 11–14.

## Rear service cabinets

[Placement order](service-cabinets.json) · [Java structure](service-cabinets.nbt) · [Service guide](service-cabinets.svg)

Take the east return behind the machine counters. Face south from the outer lane at north 10. Lower the right shutter of any cabinet to reach its intake conduit. Check the south connection and raise the shutter after servicing the machine.

![Rear elevation and folding shutter detail](service-cabinets.svg)

Install the dividers and sills along north 7, with one steel-framed glass block above each machine conduit. Place the twelve Twilight Oak shutters on the floor at north 8 while facing south. Swing each upright against its cabinet. In the structure file, an upright shutter has `open=true`. The power riser occupies east 65, north 9. Approach the first cabinet from east 66 and aim diagonally at its right shutter. Leave the other 29 walking positions at north 9 and 10 clear.

## Service hatch

Face south from the main road. For **A, the hillside**, walk straight to the near hatch and close it behind you. The spiral stair starts on your left just before A. For **B, the farm**, take the right aisle under three gold lamps. Pass the shallow recess. Turn left at the three floor lamps beside the glass lookout, then face back toward the road. Step onto the white pad. [Lift controls and stops](#tower-b-lift)

![The hatch and lift viewed from the road](hatch-arcade.svg)

[Beam and post positions](hatch-arcade.json) · [Java structure](hatch-arcade.nbt) · [Tower signs](hatch-labels.json) · [Signs with lettering](hatch-labels.nbt)

The entrance beam spans nine blocks. Install the 23 blocks in the listed order using eight blue Tyrian, eleven silver Tyrian and four gold lattice lamps. Start at the lookout. Finish the east post and step back over the rail before joining the beam above the glass. All 21 sampled walking positions had three clear blocks and light levels of 12–14. The stairs, glass, rail and both entrances remain in place.


### South arcade

[Block positions and placement order](south-arcade.json) · [Java structure](south-arcade.nbt)

Face south from the machine counters. The three open windows are on the right of the hatch tower. Build from the tower toward the west on the existing rail at S4. Start the four posts at E76, E72, E68 and E64. Each post has a silver block between two blue blocks. Extend the blue tops toward the middle of each opening, then set a lamp between two silver blocks one course higher.

![South arcade seen from the road](south-arcade.svg)

Leave the seven road lanes clear. All 91 walking positions had at least three blocks of headroom and measured 11–14 block light. The 13 positions above the stepped roof measured 11–14.

### North gable

[Placement order](north-gable.json) · [Java structure](north-gable.nbt) · [Elevation](north-gable.svg)

Face north with the entrances behind you. The right opening leads to the rear machine cabinets. The clear glass down the middle lines up with the matching glass over the entrances.

![North gable with existing supports dimmed](north-gable.svg)

Keep the graphite ends and the silver tip over the fourth machine. Fit the glass over that tip, then join it to the ends with blue Tyrian and glass. The seven spaces above the new roof measured 10–12 block light. The passage measured 11–14 at foot height across all 15 tiles, with four clear blocks overhead.

### Hatch tower gable

[Installed gable](hatch-gable.json) · [Java structure](hatch-gable.nbt) · [Farm signs](farm-directory.json) · [Signs with lettering](farm-directory.nbt)

Walk east toward the [sunrise window](#sunrise-window). The two signs on its right post explain the [Ninefold light switch](#ninefold-lighting-control). Turn south toward the blue peak over the two entrances. Follow the three lamps on the right to reach the farm lift.

![Gable seen from the road with the existing beam dimmed](hatch-gable.svg)

Align the gable at (76, 5, 5), on the nine-block beam. Set the two outside silver blocks first and work inward on each course. The five Light glass blocks frame the older tower lights. The three new lamps each measured 15. Block light above the nine roof steps ranged from 10 to 11.

Both signs face west over the rail. Mount the lower one against silver and the upper one against graphite. Keep the approach to the entrances clear.

### Rail markers and directions

[Blue rail markers](rail-caps.json) · [Java structure](rail-caps.nbt)

Two blue caps mark the turns on the upper approach. Stand on the centerline at east 78 as you pass the first rail. Both caps sit on graphite and leave the original floor intact. The installer measured 11 to 14 block light on the walk.

[Stair and viaduct signs](fork-signs.json) · [Java structure with lettering](fork-signs.nbt)

The first blue cap marks A as the near hatch to the hill and B as the far lift to the farm. The upper sign on the tower identifies A and the stair. The lower sign identifies B. Add the local heights after HILL and FARM on the second lines. At the lower fork, follow the viaduct west or turn north and descend to Ninefold. Step one block west to read all four lines clear of the glass seam. The first line uses the walking height relative to the controller floor. Substitute the local height when building.

[Exact overlay](hatch.json) · [Java structure](hatch.nbt) · [Spiral and lower rooms](depths.json)

The original hatch overlay records the frame and its former rope. When building from scratch, omit the hatch and rope at east 80, south 9. Install the [lift column](lift-b.json) last. Preserve the north rope at south 7 and the gold divider at south 8.

The initial hillside survey used four temporary torches. The hillside turn replaces the two eastern markers with permanent lights. The 49 readings one block above the surface features in the seven by seven stair footprint ranged from 9 to 13 block light. The ground falls away to the southeast. Check for mobs outside the lit area. The torch coordinates are in the overlay, separate from the permanent structure.

Apply this overlay after the gallery shell. It replaces one silver tile at east 80, up 0, south 9. Keep the center lamp at south 8 as the north rope anchor. The four lamps over the landing each measured 15. All 40 open walking positions around the tower measured 12–14.

### Four points

[Roof lights](four-points.json) · [Java structure](four-points.nbt)

Four gold lattice lights mark the stair from the road. Place one graphite block above each of the four original corner posts, then fit the lights. The two western tips are at east 79 and the two eastern tips are at east 81. Keep the central lamp and both entrances in place. All four tips measured 15 block light.

### North hatch

[North ladder and hatch](north-hatch.json) · [Java structure](north-hatch.nbt)

The north hatch at (80, 1, 7) serves the hillside. Close it between trips. Use the white pad at (80, 0, 9) for the lower gallery.

Approach from the north. The hatch sits above the opening left by the silver tile at (80, 0, 7). The 33 rungs run down to (80, −32, 7), just above the tall grass. The landing is one block higher than the south landing. Both the descent and the return climb have been tested. Jump from the grass to catch the lowest rung.

### Tower B lift

[Bottom sign](lift-return.json) · [Sign with lettering](lift-return.nbt)

**Open in both directions.** Stand on the white pad and tap sneak once to descend or jump once to climb. Release the key between stops. Seven hops connect Machine Road and Ninefold. At the bottom, step south toward the drawers. At the top, step south and turn right for the main aisle.

The [shaft plan](lift-b.json) covers the whole column between Ninefold and the deck, including the empty spaces. Apply it after the original stair and tower overlays. Keep two clear blocks above every pad. The numbers in the drawing give pad heights relative to the controller floor. The player stands one block higher. Each hop crosses 17 or 18 blocks with one lamp and up to three glass guards in between. The two lantern stops have no exit. The other six pads open to the south. The [Java structure](lift-b.nbt) includes all 93 air blocks in the shaft. Align its base at (80, −123, 9).

![Tower B stops and sightlines](lift-b.svg)

#### Landing interiors

[Tyrian positions](lift-interior.json) · [Java structure](lift-interior.nbt)

Apply the trim after the shaft. The structure starts at (79, −122, 8). Only the 22 listed tiles change. Keep the east lamp and the overhead light at each enclosed stop. Fit blue panels below the silver band and turn the band down to graphite on the north wall. At the hillside, one blue floor tile fills the recess east of the pad. Leave the ground beside the north rope clear.

### Spiral stair

[Ordered blocks, headroom and deck changes](spiral.json) · [Java structure](spiral.nbt)

**The stair now connects the deck to the gallery.** The lift runs beside the stair. At the double lamp below the stepped glass, turn east and follow the alternating wall lights. At the floor lamp, turn south. The Realmite floor marks the last turn west.

The descent starts on the blue tile at (80, 0, 6). Walk east and turn clockwise. The structure starts at (77, −123, 6). The lattice lamp at (80, −123, 10) replaces the granite in the original stair plan. Keep this flat exit between the last step and the lift. Both end tiles appear in the structure for alignment.

Use 123 black granite stairs, 27 blue Tyrian blocks and 27 lamps. Each stair faces uphill with the full side level with the approach. The intermediate landings at heights −29 and −64 sit on the south side of the tower. Keep the natural iron at height −74, lead at −94 and Realmite at −122. Measure each flight in the world and supplement the corners with wall lights wherever needed.

The five original deck tiles listed in the JSON were recovered. Their replacements are the top flight and its opening. Keep both routes available. Keep all seven lower shaft panels intact. The structure covers the walking surface alone.

### Redstone flight

[Installed overlay](redstone-flight.json) · [Java structure](redstone-flight.nbt)

The last six new stairs connect the north window to the original return. Align the overlay at (79, −121, 5). The solid Tyrian blocks alternate between blue and silver. Keep the adjacent redstone, lift and Realmite floor intact.

Walked in both directions. Foot light measured 13, 13, 14, 14, 13, 12, 14, 14, 13 from the first eastbound step to the return.

### Lower return

[Installed frame and foot lighting](lower-return.json) · [Java structure](lower-return.nbt)

At the bottom of the lift, turn east for the first stair. A vein of Realmite forms the floor and continues up the wall. Leave it in place. The stair sits directly on the original granite. The blue jambs flank the lift, each with a lattice light and a silver cap. There are three blocks of headroom above each of the last three walking positions.

### Hillside turn

[Installed blocks and light readings](hillside-turn.json) · [Java structure](hillside-turn.nbt)

Follow the granite steps east from the hillside. Turn south at the floor lamp, then walk between the two pairs of wall lights. The blue landing at (82, −39, 10) ends this flight. Both directions were tested. The seven new walking positions have three blocks of headroom and measured 12–14 block light.

Align the overlay at (80, −39, 5). It includes the five steps and two landings already shown in the long spiral plan. Count these only once. Place a silver support beneath each step. The silver center of the arch ties the two blue caps together. Retain both shafts, the north rope footing and the passage under the hillside arch.

### South shaft crossing

[Stair, lights and lining](south-crossing.json) · [Java structure](south-crossing.nbt)

Continue west from the blue landing. The glass guard is on your right, opposite the silver panel with the graphite stripe. Three steps lead to the west floor lamp at (78, −42, 10).

The four new walking positions measured 13–14 block light in both directions. The flight has three blocks of clear height. Keep the glass guard and the wall at south 8 intact.

The 28-block overlay begins at (78, −42, 9). It includes the four walking positions already in the full spiral. The three stair blocks face east. Position a silver support underneath each and follow the stepped ceiling shown below.

![Two elevations showing the open ladder, stair and south wall](south-crossing.svg)

### Granite stair

[Steps, supports and wall panels](granite-stair.json) · [Java structure](granite-stair.nbt)

From the floor lamp at the south crossing, turn north. The stair makes one full turn below the hillside. Three granite steps lead into each corner. The blue landings mark the northwest and southeast turns. Gold lamps mark the other two corners.

![Downhill route and repeating lamp panels](granite-stair.svg)
Upper Spiral opens onto the middle step of the westbound flight. Step north onto the white pad to descend to the machine gallery. Keep the wall at south 8 clear of the new lining. Leave the [shaft lamp](pilot.json) at (81, −50, 9) in place.

Align the 119-block structure at (77, −54, 5). The high sides face south, west, north and east in walking order. Silver Tyrian supports each of the twelve steps. The sixteen walking positions also appear in the long spiral plan. Count each once. Leave the next three blocks above each position open.

Foot-level readings ranged from 12 to 14 on both walks. All eight recessed lamps and both floor lamps measured 15 at the source. The shaft and its backing matched the survey before the crossing was cut.

### Ore bend

[Exact overlay](ore-bend.json) · [Java structure](ore-bend.nbt)

At the southwest floor lamp, continue north to the blue corner. Turn east toward the exposed vein. The last lamp on the left highlights the ore above it. Keep the vein in the wall and ceiling. The template leaves these blocks untouched.

Align the 53-block overlay at (77, −60, 5). The first three steps face south and the next three face west. The silver supports go directly beneath them. Count the eight walking positions only once when using the full spiral. The floor lamp at (82, −60, 6) marks the end of this section.

Both walks measured 12–14 block light at foot level. Leave three clear blocks above every walking position.

### Blue crossing

[Exact overlay](blue-crossing.json) · [Java structure](blue-crossing.nbt)

![Blue crossing and ladder opening](blue-crossing.svg)

From the ore bend, walk south down three steps and turn west. The blue tile between the two westbound steps faces the glass guard. Turn right for the southwest floor lamp or left to climb toward the hub.

Align the 63-block overlay at (77, −65, 7). Its five black granite steps rest on silver Tyrian. Four lattice lamps sit between graphite panels. The silver ceiling follows the stair profile. The blue bands on either side of the lift line up with the blue panel opposite it. Preserve the lift at east 80, south 9 and its backing at south 8. The eight walking positions overlap the full spiral plan. Both walks measured 12–14 block light with three clear blocks overhead.

### Coal seam

[Exact overlay](coal-seam.json) · [Java structure](coal-seam.nbt)

![Side views of both flights and their supports](coal-seam.svg)

From the southwest floor lamp, descend north to the blue landing. Turn right and follow the silver ceiling east to the next floor lamp. The four wall lamps light the six black granite steps. Both walks measured 12–14 block light at foot level.

Align the 64-block overlay at (77, −71, 5). Keep the coal ore at (78, −67, 8) and (78, −68, 7) underneath the second and third steps. The other four steps rest on silver Tyrian. The structure leaves both coal blocks untouched.

### Iron corner

[Exact overlay](iron-corner.json) · [Java structure](iron-corner.nbt)

From the northeast floor lamp, walk south down three steps. The floor at the turn is iron ore. A silver lintel frames the two ore blocks on the east wall. The blue stripe opposite the steps turns toward the next flight.

Align the 30-block overlay at (81, −73, 7). Keep the dirt under the three stairs. A cavity starts directly beneath two of those supports. Fit the graphite block at (83, −73, 9) before setting the last stair. The seven preserved blocks are listed separately. Both walks measured 11–13 block light at foot level.

### Tin bend

[Installed overlay](tin-bend.json) · [Java structure](tin-bend.nbt)

From the iron floor, go one block west onto blue. Turn south and descend to the lamp at (81, −75, 12). Turn west there and descend two more steps. Two blue tiles lead north to the lamp at (78, −77, 10), where the spiral resumes. The five tin blocks on the inside of the bend are listed in `tin_to_retain` in [the full route](spiral.json). Leave them exposed where they meet the passage.

Align the overlay at (77, −77, 10). It contains 50 blocks including the eight walking positions in the spiral. Leave the granite at (79, −72, 12) and (78, −73, 12) under the gravel. The six silver caps and two granite blocks give three clear blocks of headroom. The two ore blocks beside the south turn remain in place. Both directions passed the walking test, with block light of 12–14 at foot level.

![Tin bend floor plan and cutaway](tin-bend.svg)

### Cavern window

[Installed overlay](cavern-window.json) · [Java structure](cavern-window.nbt)

From the last lamp at the tin bend, go north down three steps to the blue landing. Align the overlay at (77, −80, 5). Its 32 blocks include a three-block window on the north side. Leave the aluminum under the middle step, the limestone on the right and the vein above the left lamp intact. The file lists all 13 preserved blocks separately.

Air lies immediately below the landing. Place the floor from the last step, extend the sill while crouched and fit the lower two glass blocks. Attach the top block to the ceiling. A return walk in both directions measured block light of 13 at all four positions.

![North descent and west wall](cavern-window.svg)

### Cavern span

[Installed overlay](cavern-span.json) · [Java structure](cavern-span.nbt)

At the first window, turn east and descend three granite steps to the floor lamp. Five blue sills carry the north windows and the glass around the east corner. Align this 43-block overlay at (79, −83, 5). The diagram shows the first window as a reference.

Leave the lift and its backing in place. Attach the silver braces to the front of the existing wall. Temporary footholds let you fit the supports from below before placing the stairs. Both walks measured 12–14 block light at foot level.

![North window elevation and stair supports](cavern-span.svg)

### Marble turn

[Installed overlay](marble-turn.json) · [Java structure](marble-turn.nbt)

Turn south at the floor lamp. Three black granite steps descend to the blue landing. Look east between the side windows to see two granite spires under the marble ceiling. The shorter spire sits one block closer to the stairs.

Align the 30 blocks at (81, −86, 7). Install the four glass blocks at E84 S9 before closing the sides. Keep both spires on their natural granite bases. The overlay leaves the surrounding marble in place. We walked the flight in both directions and measured block light 13 at every step and on the landing.

![Location of both spires and a section through the stairs](marble-turn.svg)

### Ladder arch

[Installed overlay](ladder-arch.json) · [Java structure](ladder-arch.nbt)

Turn west beneath the marble arch. The center of the three new steps passes the lift shaft. The light on the opposite wall marks the opening. Keep the shaft lining and lamp intact.

Start the overlay at (77, −89, 9). The blue stripe on the south wall steps down with the stairs. At the low end, the floor lamp marks the next turn. We walked both ways and measured foot light of 13, 13, 13, 14 from east to west.

![North wall and stair profile at the ladder](ladder-arch.svg)

### Quartz pass

[Installed overlay](quartz-pass.json) · [Java structure](quartz-pass.nbt)

Turn north at the floor lamp. Two black quartz faces on the left sit below a marble lintel. On the right, a lamp separates a low quartz seam from a band of coal. Look up at the two middle steps for the exposed seams in the ceiling.

Align this 23-block overlay at (77, −92, 5). The floor lamp and the east light at the top belong to the lift arch. Remove the temporary stop in the arch when opening this flight. The last blue tile marks the east turn. We walked both directions and measured 13, 13, 13, 13 block light from south to north.

![Wall elevations and retained ore at the north turn](quartz-pass.svg)

### Lead corner

[Installed overlay](lead-corner.json) · [Java structure](lead-corner.nbt)

Turn east from the blue tile at height −92. Two steps lead down to a lamp set flush with the lead vein. The vein continues beneath the east wall and up to the limestone lintel. Two wall lamps on the left share a level above the descending steps.

Align the overlay at (79, −94, 5). It includes the 20 placed blocks. Keep all four lead blocks intact. The full spiral marks the ore landing with P. We walked the flight both ways and measured 13, 13, 14, 13 block light from west to east.

![Stair profile and the north wall at the lead vein](lead-corner.svg)

### South turn

[Installed overlay](south-turn.json) · [Java structure](south-turn.nbt)

Follow the paired wall lamps south from the lead corner. Turn right at the floor lamp, pass the lift on your right and follow the silver ceiling to the iron seam. The blue tiles on either side of the next lamp mark the west landing.

Align the 46 new blocks at (77, −98, 7). Keep the lift, its backing and the ore beneath the west landing in place. We walked both ways. Block light measured 13, 13, 13, 14, 13, 13, 13, 14, 13 in descent order.

![Two stair sections and the ladder crossing](south-turn.svg)

### Opal pass

[Installed overlay](opal-pass.json) · [Java structure](opal-pass.nbt)

Blue and silver columns mark the turn from the west landing. Head north with the quartz and opal on your left and Realmite on your right. The light below the Realmite faces the opal. At the floor lamp, turn right.

Align the 28 new blocks at (76, −101, 5). Leave the inferium under the upper step at (77, −99, 9). Only the two lower stairs need silver supports. We walked both ways and measured 13, 12, 14, 14 block light from south to north.

![West wall and stair section through the opal pass](opal-pass.svg)

### Gold ledge

[Installed overlay](gold-ledge.json) · [Java structure](gold-ledge.nbt)

From the opal lamp, follow the blue bands east. The two lamps halfway down sit at different heights on opposite walls. The lamp below the gold vein marks the blue landing.

Align the 40 blocks at (78, −105, 5). Attach the third silver support at (80, −104, 6) from the side. Keep the granite at (81, −105, 6) intact. Fit the blue landing against a solid side before stepping out. Keep both gold blocks and the two Realmite blocks intact. We walked the stairs both ways and measured 13, 12, 14, 13, 13 block light in descent order.

![North wall and the ledge above the cave](gold-ledge.svg)

### North window

[Installed overlay](north-window.json) · [Java structure](north-window.nbt)

Descend four granite steps beside the lift. The glass steps down with the ceiling on the west side. The blue sill rests on natural granite. Leave the graphite casing and the iron below the window intact.

Align the 36 new blocks at (77, −116, 5). We walked both ways and measured 13, 13, 13, 13, 14 block light from the first stair to the lamp.

![West window, stair profile and ladder casing](north-window.svg)

### Cinnabar turn

[Installed overlay](cinnabar-turn.json) · [Java structure](cinnabar-turn.nbt)

The last stair beside the window leads to a gold floor lamp. Turn north onto the blue tile and look up to see the original cinnabar. Keep the landing supports independent of the bare ME cable.

Align the 26 new blocks at (77, −113, 10). We walked the landing in both directions and measured 13, 14, 13 block light from the stair to the blue tile.

![Cinnabar landing and supports above the cable](cinnabar-turn.svg)

### Lower cavern window

[Installed overlay](lower-window.json) · [Java structure](lower-window.nbt)

Turn west at the floor lamp below the silver room. On the left, two columns of cut glass follow the descending stairs. Each column is three blocks tall and fits flush between the tread and ceiling. Leave the cave open behind the edges. Keep the granite under each tread and the ore above the silver ceiling.

Align the 30 new blocks at (80, −110, 11). The four steps face east to climb. We walked both ways and measured 13, 13, 13, 13 block light from east to west.

![Glazed south wall and stair section at the cavern](lower-window.svg)

### Root flight

[Installed overlay](root-flight.json) · [Java structure](root-flight.nbt)

Turn south under the glass and descend two steps to the floor lamp. The silver seam continues along the right wall. Leave the flat granite tread at (84, −106, 10) and both stair supports intact. Three plants, including a white flowering root, hang from this crossing.

Align the 26 new blocks at (83, −107, 9). We walked both ways. Block light from north to south measured 14, 13, 13, 14.

![Section showing stair supports and hanging roots](root-flight.svg)

### Silver room

[Installed overlay](silver-room.json) · [Java structure](silver-room.nbt)

Step east from the gold ledge onto the floor lamp. The three glass panels overhead point south. Follow them to the next floor lamp. The silver vein fills the southwest corner between two silver Tyrian blocks.

Align the 41 blocks at (83, −105, 5). Install the three ceiling lights before the glass. We walked the route both ways and checked all eight floor tiles. Block light ranged from 13 to 14.

![Floor, ceiling and silver corner](silver-room.svg)

### Silver stair trim

[Support positions](upper-supports.json) · [Java structure](upper-supports.nbt)

All 29 silver Tyrian supports are installed, including the support under the west-facing entrance step. Each sits immediately under a black granite step. The blue corners and gold lamps interrupt the silver line at each turn. Align at (78, −31, 6).

The two granite steps at the hillside crossing already have supports. Leave these intact. The separate west support at (78, −31, 9) belongs to the step leading down from the hillside lamp. Start the climb toward the deck from the blue landing at (82, −28, 10). Leave the rope and lift accessible.

### East frame

[Placement order](east-frame.json) · [Java structure](east-frame.nbt)

The finished frame marks the end of the road. All 22 frame blocks and the nine rail blocks were verified in place. The [sunrise window](#sunrise-window) now fills the opening above the drop. Keep the rail and its two hazard panels intact. Center the keystone over the row of floor lamps, directly between the hazard panels. Align the northwest lower corner at (84, 2, −4).

![East frame above the original end rail](east-frame.svg)

Looking east from the road, north is left. The bottom row shows the existing rail for alignment. Only the six rows above it belong to the structure. Build both posts from the deck side, then work inward toward the blue keystone.

### Sunrise window

[Installed blocks](sunrise.json) · [Java structure](sunrise.nbt) · [Elevation](sunrise.svg)

Follow the center stripe east. The lamp at the foot of the window lines up with the lamps in the road. The rail marks the edge of the deck. Turn right before the window for the two entrances.

![Window and stepped crown from the road, with the original structure shown in outline](sunrise.svg)

Start with the [east frame](#east-frame). Move both [farm signs](farm-directory.json) to the west face of the south post before glazing. Fit the lower lamp, then work out to each side along the rail. Use amber glass beside the lamp and Thickened Glass in the clear openings. The eight dark blue blocks and eight light blue blocks each take one batch of stained glass. Keep the beam and its original three crown blocks. Finish the shoulders first, then add the two upper courses. The template includes only the 38 new blocks.

The nine positions above the crown measured 9–14 block light. The 20 clear positions on the approach measured 11–14. Keep the low direction sign on the center rail.

### Inner glass rails

[Guard positions](upper-guards.json) · [Java structure](upper-guards.nbt)

Installed along both upper turns and the approach to the deck. Align at (79, −30, 7). A clear central column of 30 Light glass blocks separates the rope and lift. Another 50 blocks follow the inside of the flights. The glass ends at the existing gold posts over the hillside arch. The four original openings are listed in the plan.

Use the west aisle to move between the rope and the lift. Keep the south exits clear at the white pads. The glass guards close the gaps at other heights.

### Deck screen

[Glass screen](deck-screen.json) · [Java structure](deck-screen.nbt)

The installed screen rises three blocks above the deck. Align at (81, 1, 5). Two Tyrian uprights flank the inner lamp and take the place of glass. From the road, turn south at east 78 and follow the west aisle to the lift. The blue tile at (80, 0, 6) keeps the north hatch and stair entrance side by side.

All 24 glass blocks are in place. We walked the west aisle between entrances in both directions. The blue landing opens east onto the finished flight.

### Stair crossing

[Installed blocks and light readings](crossing.json) · [Java structure](crossing.nbt)

The first five walking blocks sit on the hillside arch. Align this structure at (78, −30, 9). It includes two east-facing granite steps, three flat blocks, six supports and two illuminated posts. Count the walking blocks only once when combining this layer with the spiral.

The five positions measured 13–14 block light after both posts were fitted. The shaft passes between the posts. The south window protects the outside edge of all five blocks. The east and west returns are complete. Continue to use the lift for travel and keep the upper deck intact.

### Pavilion path and tower footing

[Path blocks](pavilion-path.json) · [Path structure](pavilion-path.nbt) · [Footing survey](tower-foot.json) · [Footing structure](tower-foot.nbt)

The path is open. Start one block south of the gold arch and turn west. The blue apron leads to a single descending step. Four Aqua Lamps mark the low stretch. Two granite steps rise to the terrace, where a fifth lamp marks the turn toward the chalk floor. The builder measured 11–14 block light along the walk.

The footing is installed. The path turns at (77, −35, 11). The three blocks below the blue lintel are clear. The turn measured 12 block light. The two structures align at (73, −36, 11) for the path and (76, −34, 10) for the footing. Keep all four cable cores bare. The nine face entries in the footing survey mark parts to remove.

### Summit approach

[Extra paving and stairs](summit-approach.json) · [Java structure](summit-approach.nbt) · [Summit deck](../summit-deck/)

The extension adds 48 full blocks and five steps to the 31-block pavilion path. All 84 positions were checked in place, including stair orientation and three blocks of headroom. Block light at foot level ranged from 10 to 14. Align its northwest lower corner at (72, −36, 12). The original path and the new structure occupy separate cells. Both use the hall reference tile. The summit deck file uses a separate origin at Pearl House.

![Combined plan and profile of the summit walk](summit-approach.svg)

Keep both lanes open beneath the tower. A third lane starts at the first Aqua Lamp. Fired clay frames all five lamps. Three blue bands cross the chalk between them. The broad south stairs meet a seven-by-three landing, with three open tiles facing the pavilion.

### Summit walk edges

[Wall, seats and footings](summit-edges.json) · [Java structure](summit-edges.nbt)

The western wall follows the cut in the slope. Its top sits level with the grass. On the downhill side, three pairs of low chalk seats flank the blue bands. Gaps between the seats and the clay posts keep the path open to the hillside.

![Plan and elevations of the summit walk edges](summit-edges.svg)

Align the northwest lower corner at (75, −36, 13) from the same hall tile. Finish the paving first. Stand on the paved edge and replace the west bank one block at a time. Set the 13 east footings before fitting the seats and posts. All 44 blocks are installed. Light above the exposed surfaces measured 8–14. The three walking lanes still have 10–14 block light and three blocks of headroom. The surrounding grass is darker in places.

### South lookout

[Block list](south-lookout.json) · [Java structure](south-lookout.nbt)

Stand at east 77, south 11 on the upper deck and look down through the rail toward the summit walk. The canopy has three blocks of headroom. The two end lamps and both tower approaches stay in place.

Apply this overlay after the gallery shell. Align the lower northwest corner at (76, 0, 10). At south 12, replace the two rows of graphite between the lamps with six full blocks of gold glass. Close one column at a time from the deck. The other six glass blocks form the roof between the silver and graphite edges.

![South lookout elevation and roof](south-lookout.svg)

### Summit lighting

[Hillside lights and corner](summit-lights.json) · [Java structure](summit-lights.nbt)

Align the lower northwest corner at (74, −37, 16). The three pairs of gold lamps sit flush with the grass, one block beyond the blue stripes. Match the existing grade on each side.

| South offset | West light at east 74 | East light at east 80 |
| --- | --- | --- |
| 16 | Up −35 | Up −37 |
| 22 | Up −35 | Up −37 |
| 28 | Up −35 | Up −36 |

At the landing, set the Aqua Lamp at (79, −33, 33) in line with the blue tiles. Two blue blocks turn the corner around a single black granite block. A mosaic block finishes each end.

After installation, the lowest block light across 84 hillside samples rose from 6 to 8. All 25 points that had been below 8 now read 8 to 14. The survey covers the two banks and stair approaches shown below.

![Measured light on both banks of the summit walk](summit-lights.svg)

### Tower enclosure

[All four walls](tower-windows.json) · [Combined Java structure](tower-windows.nbt) · [Northwest view](tower-windows.svg)

Align the lowest northwest block at (77, −30, 5). The combined file shows the finished exterior. Use either the combined file or the four individual walls. Both contain the same 720 blocks. The interior stair is a separate structure.

![The spiral stair visible through the north and west windows](tower-windows.svg)

### West and north windows

| Wall | Lowest corner | Width | Light glass | Blue Tyrian | Silver Tyrian | Lamps | Java structure |
|---|---|---:|---:|---:|---:|---:|---|
| [West](west-windows.json) | (77, −30, 5) | 6 | 108 | 39 | 27 | 6 | [West](west-windows.nbt) |
| [North](north-windows.json) | (78, −30, 5) | 5 | 108 | 20 | 19 | 3 | [North](north-windows.nbt) |

Both walls are complete. The final survey matched all 720 exterior blocks. All 24 lamps measured 15 block light. Use the lift or spiral stair between floors.

To repair the west corner from the north rope, start each row at south 10 before working from south 5 through 9. The block at south 9 would otherwise hide the underside of the corner. On the north face, the six acacia leaves listed in `inspect_acacia` were in the wall. A seventh leaf at (82, −29, 6) had to come out to reach the corner.

### South windows

[Window and materials](windows.json) · [Java structure](windows.nbt) · [Temporary exterior steps](perch.json) · [Steps structure](perch.nbt)

Align the installed seven by thirty wall at (77, −30, 11). It spans the full height between the underside of the deck and the hillside arch. Blue Tyrian piers frame three gold lamps on each side. Three more lamps mark the crossbars between the panes. Light glass joins into large sheets with a narrow gold outline.

| Material | Blocks |
| --- | ---: |
| Light glass | 108 |
| Blue Tyrian | 58 |
| Silver Tyrian | 35 |
| Gold lamps | 9 |

All nine lamps measured 15 block light. The glass and frame leave three blocks of headroom over each of the five crossing blocks. Reuse each corner pier when fitting the next wall.

The separate nine-block perch starts at (79, −36, 11). It gave access to the underside of the sill. Leave it for builders until it has a wider floor and railings. The three by three hillside opening remains clear.

### East windows

[Exact blocks](east-windows.json) · [Java structure](east-windows.nbt) · [Both elevations](window-elevations.svg)

All 180 blocks are installed. The six lamps each measured 15 block light.

Align the six new columns at (83, −30, 5). The south wall already supplies the seventh column. The gold bands continue around that corner. The outlined pier in the drawing belongs to the south structure. Leave the three blocks above each stair tread open.

Two temporary silver Tyrian blocks at (81, −32, 9) and (82, −32, 9) form a work platform under the east stair. Leave them in place for the next flight and remove them before opening the stairs. They are separate from the finished wall.

![South and east elevations with a shared corner pier](window-elevations.svg)

### Hillside arch

[15 blocks and clearance](hillside.json) · [Java structure](hillside.nbt)

At the hillside pad, step south onto the blue tile between two floor lamps. Leave the earth under the west post in place. The east post has a graphite foundation over the slope. The opening is three blocks wide and three high. Block light measured 13–14 across all nine open cells.

The top of the arch sits at −31. The next flight crosses at −30 through −28. The short side of the stair lands directly on the west post. Keep the opening clear as the landings expand.

#### West stair and signs

[Landing and west lamp](lift-b-slope.json) · [Structure with signs](lift-b-slope.nbt)

Face north from the pavilion steps. The white lift is to the right. Two jumps reach Machine Road and five taps of sneak reach Ninefold. To climb the slope, turn west from the pad. The black granite stair rises between the blue tiles.

Start at (74, −35, 8). Recess both Neon Glowstone blocks so the uphill path stays flat. Remove the old torches at (78, −33, 8) and (79, −34, 9) once the lights work. Keep the bare cable south of the path clear. On the north-facing sign, replace the height offset with the walking height in your world.

### Below the hillside

[Original lamp and ladder plan](pilot.json) · [Original structure](pilot.nbt) · [Current lift column](lift-b.nbt)

From the hillside, stand on the white pad. Two jumps take you to Machine Road. Five taps of sneak take you to Ninefold. The former wooden ladder and its granite footing have been recovered.

Keep the north wall solid at east 80, south 8. Tyrian supports bridge the gaps at −82, −83, −84, −107, −108. Fit these blocks before installing the pads. Seven Tyrian panels and an east lamp enclose the lower crossing at −111 through −113. Keep the upper south panel at (80, −111, 10) in place. The lower flight now passes one block farther south. The lamps sit flush with the east wall at heights −41, −50, −59, −68, −77, −86, −96, −104, −112, −120. Protect the open lane and the wall behind the lift when fitting the stairs.

### Lower passage

[Floor, clearance and lighting](passage.json) · [Java structure](passage.nbt)

At the bottom, turn south. The lattice lamp at south 10 is the level landing between the last stair and the lift. The dark Tyrian strip beyond it has four gold lamps at south 12, 16, 20 and 22. With both doors closed, the fourteen walking positions measured 12–14 block light.

The floor schematic starts at (80, −123, 11). It places only the strip. Leave three blocks clear above it except at the two doors. Follow the landing overlay for the wider entrance.

### Landing arch

[Placement, opening and light](landing.json) · [Java structure](landing.nbt)

Use the same origin as the passage. The overlay begins at (78, −123, 11). Include the two center floor tiles from the passage. At south 11, build the two posts from graphite, gold light, silver and blue, working from the floor up. The passage is three blocks wide. The ceiling steps down from four clear blocks under the twin lamps to three at the center lamp. All six walking positions measured 13–14 block light. Leave the lift and last stair at south 10 clear.

![Two elevations of the illuminated lower landing](landing.svg)

### Gallery floor

[Side strips and clearance](borders.json) · [Java structure](borders.nbt)

The finished path widens to 5 blocks between south 13 and 20. The center belongs to the passage schematic. Start this overlay at (78, −123, 13) and align the blue crossbands with the floor lamps. The 40 walking positions measured 12–14 block light. Keep the floor at south 21 intact.

### Ceramic vault

[Ceiling blocks and clearance](vault.json) · [Java structure](vault.nbt)

Start at (78, −119, 13). White ceramic rises in steps toward a central blue and silver strip. The corners hang two blocks lower than the ridge to cover the ore pockets. Fit the corner panels from the side walls. The six lamps sit flush with the ceiling.

The table shows the number of clear blocks above the floor. Each pair of rows mirrors across the middle of the gallery.

| South | East 78 | 79 | 80 | 81 | 82 |
| --- | --- | --- | --- | --- | --- |
| 13 and 20 | 3 | 4 | 5 | 4 | 3 |
| 14 and 19 | 3 | 4 | 5 | 4 | 3 |
| 15 and 18 | 4 | 5 | 5 | 5 | 4 |
| 16 and 17 | 5 | 5 | 5 | 5 | 5 |

### Facing cabinets

[Current wall layout](reliquary.json) · [Empty drawer structure](reliquary.nbt) · [Current cable route](vault-junction.json) · [Original fittings for removal](reliquary-feed.json)

Apply the Reliquary after the original cabinet frames and end panels. The two banks now have 16 full-depth drawers each. The eight oak center cabinets stay in place. The 24 new cabinets have black granite sides and bone trim. The five-wide aisle has 40 clear walking positions with light levels from 12 to 14.

Align the structure at (77, −121, 13). It records all 32 units empty. In an existing world, fit only the 24 positions listed under `replaced`. Leave the center units and any stored items alone. The south lintel holds the drawer controller and six connecting trim blocks. The controller has a black granite body and bone trim.

**Current feed.** The [junction drawing](vault-junction.json) separates the terminal from the steel and vault line. The Obsidian Interface takes the eighth channel on that line. The north ore line and the south Daybreak line also use eight each.

1. Branch the tunnel network at (7, −1, 1). Run glass cable south through 2 and 3 to the existing row at south 4. Leave (6, −1, 4) empty. This row supplies four tunnel ends. The shared feeder now carries eight channels. Keep the north and south outputs at east 14 on their original input. Pair the east output and the new downward output at (13, −1, 4) to the south-facing input at (−1, 3, 1). The east output serves the terminal. Keep both anchors on the terminal riser and leave (15, −2, 4) empty. From the downward output, descend two glass cables then turn east through (14, −3, 4) to join the existing run at east 15. Check the insulated MV wire from the relay at (7, −3, 12) to the west connector at (15, −2, 3) after placing the cable.
2. At east 28 and south 6, one block below floor level, remove the Fluix core and its covers. Fit a solid graphite Tyrian block in the gap.
3. One block south at the same level, open the underside of the cable. Reuse the recovered core one block below it. It connects straight down to the steel cable at height −3. Leave both faces accessible.
4. Verify that the south connection carries two channels. Check the Foundry ore devices, then retrieve a filled bottle from the main terminal. Keep the storage bus in Extract Only mode.

The first check after moving the cable still showed a single XP bottle. After pairing the second input, the main terminal listed 317 bottles, 2,048 gunpowder, 2,047 bones and 15 Enderman heads. Withdrawing two bottles and returning them restored the total to 317.

The diagram records the original installation. Use the junction above at east 28.

![Original Foundry branch and eastward extension](foundry-turn.svg)

The cable turns south under the apron at east 28 and runs east along south 10. It turns south at east 76, then down at south 11. The line follows the corner pier into the hillside. The first crossing spans four blocks from east 42 through 45 between two graphite edges. The second spans 16 blocks from east 60 through 75 to the tower.

Use the 209 positions in `fullPath` for the current route. The exposed cable follows the [Lantern Viaduct](../foundry-service-walk/lantern-viaduct/) to the southwest corner of the stair tower. Keep its two channels connected through the vertical run at east 76, south 11. Leave all cable faces bare. The old silver bands and graphite trim in the survey record where to remove fittings.

**Tower landing.** Six full blocks of framed glass guard the outside edge. At south 12, build two columns at east 76 and 77 from height −7 through −5. The eastern column joins the blue and silver pier. The western column stands just beyond the cable so the purple line stays visible from the stairs. Leave the Aqua Lamp at (76, −7, 10) and the step above it clear. See `wiring.landingGuard` in the [junction drawing](vault-junction.json).

**Steel cutoff.** The lever at (34, 2, 5) faces east on an upside-down Black Granite Stair at (33, 2, 5). The stair faces east and hangs below the sign. Keep the space under the stair and lever clear so both infusers open from the aisle. Leave the lever off after service. Check the export bus and level emitter behind it.

**Vault end, online.** A downward-facing storage bus sits on the controller at (80, −119, 21). Four connected Fluix cable cores rise from the bus to height −116. Keep the two north faces accessible from the vault. The cable turns west at the top and runs north above the drawer aisle. At south 10 it turns west for three blocks and rises at east 76. The line steps south at height −100 to clear the silver vein and continues to (76, −35, 11). Four cores at heights −34 through −31 link the two runs. Check for two channels on the tower after servicing the line.

**Farm storage bus.** Set Input/Output Mode to **Extract Only** (`READ`) before fitting the east lamp. Close and reopen the bus to verify the setting. ME can retrieve loot and filled bottles. This setting keeps terminal deposits out of all 32 drawers with void upgrades. The overhead item routes use Ender IO. See the [installed conduit positions](counter-conduits.json) before working above the controller.

To refill by hand, place **empty glass bottles** in the west airlock chest at (77, −122, 22). The [empty bottle return](#empty-bottle-return) also sends witch drops to the bottler. Depositing empties in ME leaves them in general storage.

**Retrieval test.** The storage bus showed one channel. A silver Tyrian block in the west bank and a gold lamp in the east bank each appeared once at the main terminal. Both drawers emptied when the samples were retrieved there. All 128 compartments were empty before and after the test.

![Riser elevation and cable layout above the drawer aisle](riser-guide.svg)

**Riser chamber.** [Exact blocks](riser-chamber.json) · [Java structure](riser-chamber.nbt)

Align the template at (74, −115, 8). The 33 blocks include a graphite ceiling, two illuminated windows and three recessed gold lamps. Each window faces a torch on a granite shelf. Fit the torches before the glass. The cable is a separate layer. Keep the granite at (75, −116, 10) in place to hold back the water. Keep the approach from the lift clear.

The upper run follows the southwest corner pier at east 76, south 11 beside the tower windows. The two lanes of the viaduct reuse the silver and blue sills at south 9 and 10. The opening spans three blocks above each sill. Below the tower it steps north at height −100 to avoid the silver vein. Leave the granite packing in place behind the cable.

| Cable allocation | Pieces |
| --- | ---: |
| Between the terminal and bus | 202 |
| Inside the bus block | 1 |
| Total needed | 203 |
| Installed | 203 |
| Still to fit | 0 |
| Spare from 34 batches of six | 1 |

![Both drawer walls and the clear aisle](reliquary.svg)

### Original cabinet frames

[Cabinet fronts and clearance](cabinets.json) · [Java structure](cabinets.nbt)

The overlay begins at (77, −122, 15). The west bank faces east and the east bank faces west. Each bank has four full-depth oak drawers with four compartments each. Leave the five-block aisle clear and route future connections behind the displays.

Both banks share this elevation. Read from south 15 to 18. Each dash marks existing wall outside the overlay.

| Height above floor | 15 | 16 | 17 | 18 |
| --- | --- | --- | --- | --- |
| 5 | — | White | White | — |
| 4 | Silver | Lamp | Lamp | Silver |
| 3 | White | Drawer | Drawer | White |
| 2 | Lamp | Drawer | Drawer | Lamp |
| 1 | Blue | Graphite | Graphite | Blue |

The schematic stores each unit's facing and oak finish. It contains no inventory or upgrades. Check for existing contents before fitting a replacement.

### End panels

[Side walls and arch](panels.json) · [Java structure](panels.nbt)

Start at (77, −122, 13). The blue and silver panels bookend each oak bank. The four side lamps line up with the white ceramic on the cabinet frames. Keep the two bottom corners of the south wall in place to protect the deposit behind the east corner.

Two silver lintels at south 21 and 23 leave two blocks of headroom for the doors. The white ceramic panel between them sits one block higher. Omit it when fitting the overhead sorting line.

### Dark oak vestibule

[Door positions and block states](doors.json) · [Java structure](doors.nbt)

Align the structure at (80, −122, 21). Fit the far door at south 23 first, then the near door at south 21. Face south with the hinge on the left for both. The Tyrian thresholds support the doors. The recessed lamp lights the single space between them. A door placed directly on that lamp breaks loose.

Both doors were opened, closed and checked in place. Cross one at a time. The doorway through the stone at south 24 is two blocks high and one wide.

### Ninefold service guide

[Service labels](ninefold-signs.json) · [Signs with lettering](ninefold-signs.nbt)

The upstairs [directory](farm-directory.json) marks the live masher beside lift B. Downstairs, face the oak door from the drawer aisle. The left sign points up to the light switch. The right sign warns that the masher stays live when the room is lit. Leave both lamps behind the signs in place. They still emit block light 15.

The **GLASS / IN** sign is on the west wall above the empty bottle slot. Use the lower drawer directly below that sign, bottom right quadrant. Keep the drawer controller above the airlock clear.

**Ninefold is running. Keep both doors closed.** The owner activated the cursed earth. The fans and masher are powered, and all nine work lights were off at the last inspection. Leave the bed intact.

**The masher can kill a player even with all nine work lights on.** The gallery switch controls the lamps only. Mobs already inside can survive a lighting change.

Service the drawers from the gallery. Keep the inner door shut to service the chests. The four levers listed below are inside the chamber. Do not enter for a routine check. Before anyone crosses the collection path, arrange a shutdown, turn on the work lights, confirm the chamber is clear and verify that both fans and the masher have stopped. The conveyors can still move you.

| Machine | Lever offset from the controller floor tile (east, up, south) |
|---|---|
| Masher, immediately west of the landing | (79, −120, 25) |
| North fan | (84, −120, 26) |
| Center fan | (84, −120, 29) |
| South fan | (84, −120, 32) |

[Production survey](ninefold-live.json) · [Machine structure](ninefold-live.nbt)

![Fan positions, northbound collection lane and entrance](ninefold-live.svg)

All three fans blow west from E85. Their levers sit one tile west and one higher. The eight conveyors run north at E79 from S33 through S26. The masher faces south at E79 S25. The empty landing at E80 S25 is only one tile from the blades. The machine panel showed **three Sharpness upgrades and two Looting upgrades** after service.

The two Black Granite Cobblestone blocks behind the masher mark the service recess. They are at E79 S23 and S24, one above the floor of the airlock. We verified both blocks after closing the recess. The machine and its lever stayed in place. Check the production survey for the installed upgrades. Leave the wiring exposed inside the service recess.

The machine structure starts at (79, −122, 25). It records the sixteen machine, conveyor and lever positions without the active soil. Use it for inspection only. Never paste it over the operating room.

At the main ME terminal, look for the [Ninefold sign](ninefold-turn.json) above the workbench. Follow the east road between the fires to the blue gable. Take lift B down seven stops. Walk south between the drawers. For chest access, enter the airlock and close the outer door. Keep the inner door shut.

[Hub sign with lettering](ninefold-turn.nbt) · [Tower signs with lettering](hatch-labels.nbt)

| Task | Where to go | What to check |
|---|---|---|
| [Work lights](#ninefold-lighting-control) | Face the closed airlock from the drawer aisle. Look up above the left gold lamp. | Both levers off for production. Turn on the gallery lever for work lighting. |
| Refill bottles | Face west, third drawer from the lift, lower row | Use the bottom right glass bottle slot. Keep both doors closed. |
| Collect loot and filled bottles | Main ME terminal | Keep the farm bus on Extract Only. Depositing glass bottles at the terminal will leave them upstairs. |
| Check for new drops | Turn left to the east chest | Take out rare and enchanted items. Keep personal gear out of this chest. |
| Assign a new stackable drop | [Drawer map](#drawer-assignments) | Check for an existing slot first. Use one sample in one free slot, then verify both locks and the void upgrade. |
| Check excess XP | [Tank circuit](#xp-service-line) | Watch the first full cycle. The drain should open at 16,000 mB and stop as the level falls. |

**Production confirmed.** The gallery received arrows, bones, rotten flesh and solid XP after the fan layout changed. Inspect from the drawer aisle. The old two-fan drawings describe the first installation.

The east chest removed a worn iron shovel and kept all three dirt blocks in a filter test. Check for rare drops regularly. The [XP overflow](#xp-service-line) opened and closed on three full tanks. Continue supplying empty bottles to save XP. The 32 drawers have 49 distinct assignments and 79 locked openings for future samples.

### East fan passage

**Built** · [Treads, cuts and lighting](ninefold-rear.json) · [Java structure](ninefold-rear.nbt)

The original single east fan carried three width upgrades. The later three-fan refit moved the center fan into the former access panel. Leave the machines and their supports intact. The original passage drawing shows the approach only.

The structure includes air for the path. Use it as a reference only. Do not paste it into the active farm. The fan, its cover, the drawers and the floor underneath the passage are outside the edit list.

![Route around the back of the east fan](ninefold-rear.svg)

### Ninefold chamber

[Ceiling, doorway and clearances](ninefold.json) · [Ceiling structure](ninefold.nbt)

The chamber is active. The ceiling starts at (76, −117, 25). Nine lamps sit over the original three-by-three grid. The new production bed uses 44 cursed earth tiles east of the collection lane, with foot light from 0 to 3. The original ceiling and wall drawings predate the equipment change.

![Ninefold ceiling and material quantities](ninefold.svg)

[Full chamber plan](ninefold-full.json) · [Combined wall and ceiling structure](ninefold-full.nbt)

The combined structure starts at (75, −122, 24). It includes the same 81 ceiling blocks and 92 flush wall inlays. Use 94 silver Tyrian, 66 blue Tyrian, 4 white ceramic and 9 lamps in total. Preserve the unmarked stone, the entire floor and the two nickel blocks marked in brass. The lower edge of each wall sits one block above the floor. Keep the southeast corner sealed.

![Wall elevations seen from the center of the room](ninefold-walls.svg)

### Ninefold equipment

[Current controls and equipment](#ninefold-service-guide) · [Storage settings and original machinery](ninefold-equipment.json) · [Original structure](ninefold-equipment.nbt)

Use the [live machine map](ninefold-live.svg) for the chamber. The original structure and its two-fan conveyor layout are retained for reference. Do not use them to locate controls. The sorter and bottle return remain in service.

#### Overhead sorting line

At height −119, run two oak trim blocks from the existing trim up at E78 S21 and across to E78 S22. At E79 S22, attach a controller slave and verify that it links to the drawer controller at (80, −120, 21). Keep the ME cable and both lamps intact.

The absorption hopper sends **items east into the iron chest**. Its west and lower faces are set to fluid. The west line carries XP to the tank. The other three faces are off.

Keep both doors closed during service. The [current item conduits](counter-conduits.json) at E80 and E81, height −119, south 22 run above the hopper and chest. Preserve the return to the locked drawers. Keep the hopper feeding the chest directly. Leave both conduits accessible and keep the chest lid clear.

**Historical trial with the old sorter.** During production, the chest went from 857 items to 307 across five readings. After one potato went into a new drawer slot, the return line delivered the two remaining potatoes there.

#### Drawer assignments

![West drawers viewed from the center aisle](ninefold-drawers.svg)

Face west with the lift on your right. The XP bottle drawer is closest to the airlock. The glass bottle drawer is three columns in from the lift. Refill the bottler through the bottom right slot of the glass bottle drawer.

The 32 drawers have 51 different assignments, 46 on the west wall and five on the east. Each drawer has both locks and a void upgrade. The remaining 77 slots stay locked until a new drop needs a home. Unmatched items go to the east chest for review.

Five west drawers have extra capacity. Keep the void upgrade and both locks on each one. The two upgrades in each of the S16 and S17 drawers add together. Count stacks separately for each quadrant.

| South | Row | Main drops | Storage upgrades | Stacks per slot | Items at 64 per stack |
| --- | --- | --- | --- | ---: | ---: |
| 13 and 14 | Lower | Bones, string, gunpowder, pearls | II | 32 | 2,048 |
| 16 and 17 | Lower | Solidified XP, iron, Inferium, shards | II and III | 96 | 6,144 |
| 18 | Upper | Arlemite, Realmite, Rupee, diamond | III | 64 | 4,096 |

The glass feed at S15 retains its original eight stacks per slot.

![East drawers from the center aisle](ninefold-east-drawers.svg)

Face east with the lift on your left. The top left slot of the lower drawer at S13 holds [Grains of Infinity](../hub-service-walk/thermal/infinity.md). At S20, height −121, the left column holds Bewitchment ectoplasm over potatoes. The right column holds sulfur over raw porkchops.

Face west to read this chart. The two hearts share the right column at S18. The Heart of Diamond is a Stoneling drop from Quark.

| South | Height | Top left | Bottom left | Top right | Bottom right |
| --- | --- | --- | --- | --- | --- |
| 20 | −121 | XP bottle | Locked spare | Zombie head | Enderman head |
| 19 | −120 | Raw beef | Raw mutton | Zombie brain | Creeper head |
| 19 | −121 | Feather | Leather | White wool | Corrupted shards |
| 18 | −120 | Arlemite ingot | Realmite ingot | Rupee ingot | Diamond |
| 18 | −121 | Tongue of Dog | Skeleton skull | Red Heart | Heart of Diamond |
| 17 | −120 | Basalz Rod | Pulverized Obsidian | Blitz Rod | Niter |
| 17 | −121 | Inferium Essence | Torch | Terran Shards | Ender Shards |
| 16 | −120 | Cobweb | Ender Crystal | Locked spare | Raw chicken |
| 16 | −121 | Carrot | Slimeball | Solidified XP | Iron ingot |
| 15 | −121 | Glowstone dust | Stick | Sugar | Glass bottle |
| 14 | −121 | Gunpowder | Ender pearl | Spider eye | Redstone |
| 13 | −121 | Rotten flesh | Arrow | Bone | String |

Use base Inferium Essence (variant 0) and the loose Red Heart from Baubley Heart Canisters. Check the ME terminal after assigning a new sample. The storage bus allows withdrawals, so players can use items from the farm while the filters keep their slot assignments.

#### Trash filters

The item conduit below the east chest is at E81, height −121, south 22. The former east arm at E82 is gone. The survey confirms the conduit positions only. Before changing any disposal settings, inspect the live filter and test with expendable samples. Keep named and enchanted equipment out of this chest.

[Retired sorter diagram](ninefold-sorting.svg) · The old servos and their filter settings in the equipment archive describe the previous installation.

#### XP service line

Use the five **Ender Fluid Conduits** above the bottler. The three positions above the chest and east of it share space with the item return. The two OpenBlocks tanks are stacked. The bottler draws directly with Auto Drink enabled. Keep the north overflow connected. After the latest change the tank reached 16,000 mB, drained to 12,200 mB in nine seconds, shut off and refilled.

A comparator reads the tank against a redstone block. Keep the 16,000 mB threshold, the two dust positions and the east-facing repeater at (74, −121, 21). The repeater powers the drain conduit. Keep extraction enabled only at high signal.

The original diagram and the three measurements below document the earlier drain and its signal path. The current fluid return uses Ender IO throughout.

**Original overflow test** · With no bottles in the feed, the bottler stayed full at 160 mB. The drain switched on at 16,000 mB and off again in three consecutive cycles. The final column shows the first reading after each shutoff, which can vary with sampling time and incoming XP.

| Cycle | Before, signal 0 | Full, signal 15 | Off again, signal 0 |
|---|---:|---:|---:|
| 1 | 15,969 mB | 16,000 mB | 15,380 mB |
| 2 | 15,948 mB | 16,000 mB | 15,391 mB |
| 3 | 15,969 mB | 16,000 mB | 15,188 mB |

![Overflow circuit viewed from above](ninefold-drain.svg)

#### Bottle pickup

Keep the west iron chest exclusively for bottles. The bottler draws empty glass from it and returns filled bottles. Collect **Bottle o’ Enchanting** from the ME terminal. For refills, stay in the drawer aisle facing west. Find the third column from the lift at S15. Use the lower drawer, bottom right quadrant (slot 3, counting from zero). Check the empty glass bottle icon first. The current Ender IO return was tested with twelve empties. Filled bottles reached the XP drawer at S20. Leave both doors closed.

The west chest and drawer controller share one item conduit route. Empty glass goes toward the chest through a Limited Item Filter set to three. The Basic Item Filter lets filled bottles travel back to storage. Keep the green channel at both ends. The output drawer is at (77, −121, 20).

#### Empty bottle return

The drawer at (77, −121, 15) receives empty bottles from witches. The controller sends them to the chest. A test of twelve empties from the drawer delivered twelve filled bottles in 35 seconds. Dust, sticks and sugar stayed in their own compartments. When the drawer is empty, the bottler waits for more glass. Additional empties can go directly in the bottle chest.

[Retired servo layout](bottle-return.json) · The original structure and diagram are historical. Leave the old path clear.

[Original two-fan layout before activation](ninefold-equipment.svg)

### Ninefold lighting control

[Switch, wire and lamp positions](ninefold-circuit.json)

Mount two lengths of Red Alloy Wire along the underside of the ceiling. Short branches reach the outer pairs of lamps. The nine redstone lamps fit directly beneath the original construction lights. Each lamp blocks the light behind it when the circuit is off.

[Gallery switch overlay](gallery-switch.json) · [Java structure](gallery-switch.nbt)

**Either switch can light the room.** Stand between the drawer banks facing the airlock. Look up above the left gold lamp. The lever on the white ceramic ceiling controls all nine work lights from outside both doors. The old lever just inside the chamber is an override. Either lever can hold the lights on. Leave the override off for normal operation.

![Plan of the two feeds above the gallery ceiling](gallery-switch.svg)

The overlay begins at (79, −119, 20). Keep the ceramic above the lever. Lead six redstone dust from the top of that tile toward the airlock, then turn west. Install both repeaters at south 24 with one tick of delay. Their inputs face north and the outputs power the silver blocks above the two Red Alloy lines. Keep the center at south 24 free of dust. Leave the ME cable at (80, −117, 21) in place.

**Tested with the chamber lit.** With the inside override on, switching the gallery lever off dropped all six dust readings to zero and both repeaters went dark. With the gallery lever back on and the override off, both Red Alloy lines measured 255 and all nine lamps stayed lit. Both doors were closed after the test.

**Chamber access.** The fans and masher have separate controls. With all nine lamps on, the 78 open floor positions measured 10–12 block light after the side belts were installed. With the lamps off, all 78 open positions measured 0–3 before the six new belts were fitted. The Dark Ineffable Glass behind the inner door lets upright players through. Stay on the gallery side during production.

![Ninefold ceiling circuit](ninefold-circuit.svg)

### Upper gallery

The new road measured 11–14 block light across all 147 walking positions. The 49 clear tiles on the south landing measured 12–14. The east return leads to the item conduits behind the counters.

All four machines, eight crates and four pairs of item conduits are installed. Refill osmium in the supply slot of the compressor. Reserve the left crate for the ingredient to process.

**Shell complete.** The 614 permanent blocks include a pair of lattice lamps along the outer return rail. The original deck measured 11–14 block light. After fitting the [service cabinets](#rear-service-cabinets), the 29 walking positions in the two rear lanes measured 12–14. The five roof ribs leave the top open for service. The four signs number the stations from west to east.

## Furnace service bridge

[Floor, rails and light readings](service-bridge.json) · [Java structure](service-bridge.nbt)

From the road, turn north through the two-block opening between the lamps. The bridge also connects to [Heavy Machinery](../heavy-machinery/) through the three-wide opening on the west. The silver floor continues past two gold lamps to the west side of the power riser. The connector is overhead. Keep the insulated wire clear.

Align at (60, 0, −14). Install the floor and outer rails before removing the three guards in the original furnace bay and the two road guards at east 60 and 61, south −4. The five exposed floor tiles stay in place.

![Deck, lights and roof](service-bridge.svg)

### Glass canopy

[Bridge roof](service-canopy.json) · [Java structure](service-canopy.nbt)

Align the lower northwest corner at (59, 2, −13). Start the pier at (64, 2, −13) above the east guard. Two graphite beams join the furnace piers to the counter roof. The thirty Light glass blocks fill the gap between them. Leave the insulated cable and connector clear underneath.

## Power riser

[Six-block casing](riser.json) · [Java structure](riser.nbt) · [Cable route and measured wire curve](equipment.json)

Approach from the furnace bridge. The Basic Universal Cable runs up through the old silver cap at (64, 4, −9). Keep the blue cap one block above. The connector is on the west face at (63, 4, −9). Leave the three blocks beneath it clear. The insulated MV wire runs under the glass to the relay at (49, 7, −13). Its lowest point is 3½ blocks above the deck.

When upgrading an older build, leave the lower span connected while adding the upper one. Check both ends of the new span before removing the lower connector and recovering its coil. The new connector charged from empty to 8,192 RF. After the swap, all four machine panels showed full charge at idle and kept their original port settings.

## Using the counters

Stand on the road facing the signs. Put one recipe at a time in the left crate. Collect the result on the right. Check that the green conduit extracts from the crate and inserts into the machine. If the item stays in the crate, check the recipe and the output space before adding more.

| Station | Live trial | Result |
|---|---|---|
| 01 · Enrichment | Redstone dust | Compressed redstone |
| 02 · Crusher | Wheat | Flour |
| 03 · Smelting factory | 12 sand in two batches | 12 glass recovered |
| 04 · Compressor | Supply and gas checked | Ready for an order |

Station 03 now uses a three-lane Basic Smelting Factory. The rear item face points north toward the item conduit. Set it to red Input. Keep the east face on blue Output with automatic ejection enabled. Power enters from the bottom. The factory read 300,000 of 300,000 energy at idle after the change. For service, take the east turn and follow the two blue tiles to the rear walk. Keep the four pairs separate. Set each south connection behind an intake crate to Extract and Always Active.Machines take items from the north, receive power from below and eject east.

## Construction order

1. **road** (198) Extend the silver road east by 22 blocks. Fit each center light before moving beyond it.
2. **rail** (28) Move the two stripes to the new stop. Keep temporary graphite guards at both future entrances until each bank is ready.
3. **deck** (101) Lay the outer access lanes around the cable channel. Feed the machines from below.
4. **edge** (26) Enclose the rear walk. Keep the two service lanes open.
5. **piers** (38) Separate the four counters with blue steel and gold uprights.
6. **hood** (60) Leave space for the machines at the bottom. Label each counter from the road.
7. **canopy** (30) Connect the five ribs above the rear lanes. Hang one light above each station.
8. **landing** (72) Cover the entire south platform before cutting into the stairwell. Keep the center removable.
9. **balustrade** (23) Close three sides of the landing with graphite and lamps. Open the five guard positions along the road once the floor is secure.
10. **return** (38) Keep both turns open. The outer rail includes lamps at north 6 and north 10.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 30 |
| E | `chisel:tyrian` | 13 | variation=13 | 250 |
| L | `chisel:glowstone1` | 15 | variation=15 | 74 |
| S | `chisel:tyrian` | 15 | variation=15 | 258 |
| Y | `chisel:factory` | 6 | variation=6 | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 62, 1, -3 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, -2 | Y | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, -1 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 0 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 1 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 2 | Y | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 3 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 81, 1, -4 | E | Open the passage after the outer rail is in place. |
| 82, 1, -4 | E | Open the passage after the outer rail is in place. |
| 83, 1, -4 | E | Open the passage after the outer rail is in place. |
| 80, 1, -8 | E | Open the passage after the outer rail is in place. |
| 80, 1, -9 | E | Open the passage after the outer rail is in place. |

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

## Road markers

Follow the three pairs of amber lights east from the workshop. Each graphite post rests on a light in the existing rail. Keep the space between the rails clear for carts and foot traffic.

At the tower, **A** is the near hatch to the hillside. Walk around the right side of the frame for **B**, the white lift to the farm. The spiral stair begins east of A.

The two signs on the south face of the post mark the stair exit and the gallery. The sign structure uses heights relative to the controller tile and distances south from it. On site, use local coordinates. Keep the inner airlock door shut during service.

[Post layout](road-markers.json) · [Post structure](road-markers.nbt) · [Directions](hatch-labels.json) · [Sign structure](hatch-labels.nbt)
