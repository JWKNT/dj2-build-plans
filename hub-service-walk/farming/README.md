# Farm gallery and stations

[Crop and timber returns](west-terraces.md#crop-and-timber-returns) · [Storage counter](#farm-storage-counter) · [Irrigation](#live-sprinkler-line)

## Farm market

[Arcade and sign positions](market-arcade.json) · [Java structure with lettering](market-arcade.nbt)

From the Works, take the steps beside the silver posts. Turn right under the striped awning for the crop chest and workbench. Turn left for the white elevator. Sneak on the pad to descend.

Measure from the **upper** white pad. The template begins ten blocks west, two up and three north. Fit the silver posts on the two existing lamps and the blue caps on the outer supports. Leave the chest lid, workbench, elevator and ladder clear. Hang the five signs last.

Run both rows of the awning west to east in this order.

| Blue clay | White clay | Graphite Tyrian | Plain clay | White clay | Graphite Tyrian | Pink clay | White clay |
|---|---|---|---|---|---|---|---|
| U | W | G | T | W | G | P | W |

Light at foot level measured 11–14 across the 16 spaces below the awning.

## Ender Lilly bed

[Measured layout](ender-lilly.json) · [Java structure](ender-lilly.nbt)

Take the white lift down to the hempcrete floor. Follow the east railing south to the paired blue lamps. The raised bed sits between the two hanging lights. The four tiles west of the bed form the through aisle.

All eight End Stone pads are planted. The pearl drawer held four pearls at the previous check. Leave mature plants for the station. Before the station was installed, the first pair produced two pearls that went into storage automatically. The hopper kept both plants until the crew retrieved them for replanting. The west-facing Farming Station sits on the graphite center. Keep the two lamp tops clear for maintenance and leave the nearby chorus controls alone. Light at planting height measured 11–13 and the aisle measured 10–14.

**Harvesting by hand** — Stand on the east side to collect the three eastern pads. The lower absorption hopper covers the other five pad centers. Drops can move across that boundary. Check the hopper for missing plants before returning to the bed. Replant each occupied pad and use free pads for extras. Take loose pearls to the lower slot at the south end of the [farm counter](#farm-storage-counter).

**Collection settings** — The hopper has six radius upgrades. Its center is shifted six blocks south with no vertical or sideways offset. The east port sends items into the drawer network. Keep the other ports disabled. Clear construction leftovers from the hopper after work above it. The locked spruce drawer now accepts spare plants. A loose plant reached the drawer through the hopper, and the crew retrieved it through ME.

From above, north at the top and east to the right, **L** marks a Workshop Lamp, **T** marks graphite Tyrian and **E** marks End Stone.

```text
L T T
E E E
E T E
E E E
L T T
```

### East approach

[77 paving blocks](east-paving.json) · [Java structure](east-paving.nbt)

From the white lift on the middle floor, follow the two-wide lane south. At the first window, turn west along the brick band. The walk wraps around the west edge of the glass and rejoins the east wall beyond the second window.

Use 55 Big Tiles and 22 bricks, both cut from cobblestone. The bands cross the walk at 3, 7, 11 and 15 blocks south of the lift. Preserve the lamps, lift pad and the [viewing floor](#viewing-floor). Each new tile has two clear blocks above it and light levels of 8–14. The west return passes over ME cable and the item line. Work from the side and replace one tile at a time.

### Herb walk

[43 paving blocks](herb-walk.json) · [Java structure](herb-walk.nbt)

Follow the east wall south from the viewing floor. Two flush lamps mark the ladder to the lower service aisle. The oak tile between the lamps supports the west-facing ladder. Keep that tile, both rungs, the wall sign and the two stone guards in place. The ladder and the stair below it were tested in both directions.

The walk uses 32 Big Tiles, nine bricks and two Neon Glowstone blocks. The four brick bands line up with the east approach. Foot light on the new paving measured 11–14. At the south wall, turn west beside the glass floor.

#### Lower gallery beam

[Tyrian trim](herb-beam.json) · [Java structure](herb-beam.nbt)

![Beam, steps and ladder support relative to the white lift](herb-beam.svg)

Look up from the service aisle below the south herb walk. Five silver blocks under the lamps divide the beam into four bays. The blue ends turn toward the stair. A second blue pair marks the sides of the ladder opening.

Align the northwest corner of the template 19 west and 22 south of the middle white elevator at pad height. Replace one oak block at a time from below. Use 20 blue, 14 graphite and nine silver Tyrian. Keep the original oak ladder support between the two lamps. Leave the blocks behind the stone posts and the stair treads intact. The template contains only the new trim.

### Viewing floor

[Block coordinates](lilly-walk.json) · [Java structure](lilly-walk.nbt)

From the white elevator on the middle level, walk eight blocks south. The two windows look down on the Ender Lilly bed. The blue strip runs above the shared conduits. The existing lamp is directly above the station.

Stand on the center strip to service the windows. Leave the lamp and every conduit in place. Count 14 blue Tyrian blocks **B**, 14 silver Tyrian blocks **S** and 20 steel glass blocks **G**. **L** is the original Neon Glowstone. All 49 walking positions have two blocks of clearance and light levels of 9–14.

```text
B S S B S S B
S G G G G G S
B G G G G G B
S B B B B L S
B G G G G G B
S G G G G G S
B S S B S S B
```

### Station wiring

[Exact paths and wire curve](lilly-station.json) · Start at the station and count east, up and south. The installed Basic Capacitor gives a three-block radius. The station charged to 1,000,000 FE with the Unbreakable Paper-Flint Mattock in the first tool slot.

**First automatic harvest verified.** At the first test, five plants occupied the four corners and the west pad. Over a 13-second observation window, the southwest plant went from stage six to a new stage-one plant and the pearl drawer rose from zero to one. The other four plants held their stages. The station was fully charged and its output slots were empty when checked.

The station still displayed **No Seeds** with its supply slots empty. It harvested and replanted successfully in that state. The crew has since planted the remaining north, east and south pads. Leave all eight plants for the station.

- Run Ender Energy and Item Conduits up two blocks, west five, down one and west one more. Those nine blocks carry both services.
- Continue power two blocks south. Mount an MV connector on the south face and run one insulated MV wire to the existing relay. The wire passes more than two blocks above the walking surface.
- Extend the item line one block west to meet the underside of the farm return. Select white extraction on the down face above the station and set redstone to Ignore. The existing white output feeds the controller slave from above.
- Reach the extraction panel from the southwest lamp. The two locked drawers are three blocks north of the station, six blocks west for pearls and seven for plants. Keep the four-block aisle clear.

## Live sprinkler line

![Water route from the pump to three sprinkler heads](sprinkler-line.svg)

[All 56 conduit positions and port settings](sprinkler-line.json) · Use the base of the Immersive Engineering water pump as zero. Coordinates run east, up, south. Join the existing water line one block north and two above the pump. Add basic Ender IO Fluid Conduits to the existing item bundles at 51 positions. The north branch needs five new positions.

Set all three outlets to insert only, extraction disabled, redstone Never. Leave the filters and upgrades empty. The old northeast sprinkler at (13, 5, −22) served a dry patch and has been retired. With the old pipe disconnected, each working head kept spraying for 87–100 seconds, longer than its 50-second tank reserve.

## Farm services

| Build | Where to check it |
| --- | --- |
| [Cattle court](ranch.md) | Count the eight breeders above the lower deck. The east drum holds liquid meat. |
| [Pink slime collector](slime-collector.md) | Follow the blue floor south of the west drum to the glass tower. |
| [Fertilizer return](compost.md) | Inspect the two sewage tanks and the spruce drawer on the lower catwalk. |
| [Diesel feeds](../../harvest-flumes/) | Follow the brown seed line west and the purple fruit line east from the lower counter. |
| [Aubergine cutoff](aubergine-cutoff.md) | Check both diesel feedstocks and the two input colors on the AND filter. |
| [Farm cutoffs](cutoffs.md) | Check the birch and chorus stock thresholds from above the cables. |
| [Resin workshop](resin-shop.md) | Check the logs, latex and plastic return on the west side. |

The coordinates for the cattle court, slime collector and composter all start at the **north Farming Station**. For the main field use the origin in its own plan.

## Diesel observation window

[Block positions](diesel-window.json) · [Java structure](diesel-window.nbt)

Descend the west stair and turn north along the generator aisle. At the squeezer the outer lane runs between the two lamps. The cyan glass gives a view west, with a Tyrian post at each end. The inner lane stays open to the switches. Leave both signs, the machine port and the overhead conduit where they are.

Use the **white elevator pad at the middle farm landing** as zero. The two rows start 21 blocks west, five down and 14 north. The template includes the existing stone edge and both lamps. When extending the old walk, move the four stones between the lamps one block west and one block down, one at a time. Put glass on each new footing before moving to the next section. At each end, place the Tyrian foot and cap before closing the adjacent glass section.

## Hall crafting terminal

Face north at the crop sign. The **ME Crafting Terminal** sits above the lamp. Search, withdrawal, deposit, crafting and clearing the grid all passed. The sand and board buses stayed online. Six of eight channels on the south mill branch are in use.

[Eight glass cable positions and terminal face](hall-terminal.json) · Count from the [Works split](../excavator/magnetite.md#mill-channel-repair). From the tap at west 27, level −1, south 27, move south three, down two, south one, down one and south one. Mount the terminal facing south. Keep the local cutoff networks separate.

## West stair garden

[Plan and materials](west-garden.json) · [Java structure](west-garden.nbt) · [Stair and guards](../../harvest-west-stair/)

![Two garden plots with an open stair aisle](west-garden.svg)

Use the same white elevator pad as the seed nursery. The northwest tile is 18 blocks west and three south of the pad at the same height. Keep both lanes along the stair open. The 18 walking positions measured 9 to 11 block light with three blocks of headroom.

The two beds share the original sprinkler. Plant 12 aubergines on the west and 12 sugar canes on the east, each on Aqueous Soil. The template shows new plants. A pair of Workshop Lamps sits flush with the stone path between them. The sprinkler, its water line and the nursery edging stay in place.

The deck uses 32 Big Tiles and 14 brick tiles cut from cobblestone. Preserve the powered rail under the north landing and the relay below it. The collection hopper downstairs can pick up loose parts from both beds. Check there before replacing missing materials.

## Seed nursery

[Plan and materials](nursery.json) · [Java structure](nursery.nbt)

![Plan of the two raised beds and open central aisle](nursery.svg)

Start at the **white elevator pad on the crop deck**. Use the pad itself as the origin. Both beds sit on the old Black Granite, with the nearest edge one block south of the pad row. The northwest corner of the template is 14 blocks west, one above and one south of the pad.

The plots hold two of each Actually Additions crop for hand picking and seed propagation. **Coffee grows in the middle of each row.** Flax borders the central aisle and canola grows at the outer ends. Replant any empty spot after harvesting.

For each bed, lay three bottom slabs of treated wood along the south edge. Between two blue Tyrian ends, place three Caelic Soil blocks. Finish the north edge with three more bottom slabs. Leave all four corners empty. Plant directly on the soil. Six treated planks yield all twelve slabs for both beds.

Keep both lanes through the middle clear. Leave the granite, lower conduits, irrigation head and the older reed bed intact. No power or ME channels are needed. After planting, the crop light measured 10–11 and all 46 checked walking positions had at least 10.

## Farm shortcuts

Use the [access overlay](farm-access.json) after the original walk and workshop plans. Start at the north Farming Station at crop height. The overlay takes precedence wherever it crosses an older floor or guard.

**Farm ladder lift.** Stand on the white tile one block west and one block south of the ladder. Sneak once to descend one level or jump once to go up. Repeat on the middle pad to go all the way between the upper walk and the service hall.

| Floor | East | Height of pad | South | Light at feet | Approach |
| --- | ---: | ---: | ---: | ---: | --- |
| Upper walk | 46 | 5 | −12 | 13 | North |
| Crop deck | 46 | −2 | −12 | 13 | North |
| Service hall | 46 | −7 | −12 | 12 | East |

Align the bottom of the [three-pad template](ladder-lift.nbt) with the service hall pad. It contains just the three white elevators. Replace one hempcrete tile below and one oak tile on each higher floor. Keep the marble beam at height −4, the item conduit one block west of it, the ladder and the sign. Both directions worked through the beam with two clear blocks above each pad.

For all three pads, budget 12 Open Ingots, 12 white wool and three Blocks of Enderpearl (12 pearls).

**Pump lift.** Find the white pad beside the pair of potted daisies. Sneak on the pad to reach the lower gallery. Walk east through the opening beside the pump. To return, jump on the lower pad. Both rides and the west approach on each floor have been tested.

| Pad | East | Height | South | Light at feet |
| --- | ---: | ---: | ---: | ---: |
| Gallery | 25 | −7 | 12 | 12 |
| Flower boxes | 25 | −1 | 12 | 13 |

Replace one Big Tile on each deck with a white OpenBlocks Elevator. Leave the five blocks between the pads clear. The two pads together take eight Open Ingots, eight white wool and two Blocks of Enderpearl. Each pearl block takes four pearls.

**Resin workshop.** The [log drawer shortcut](resin-shop.md#log-drawer-shortcut) goes directly south from the gallery. It cuts the walk from 24 steps to six.

**Ritual grove.** The [four-lamp template](grove-lights.nbt) starts at east 54, height 8, south −15 relative to the north Farming Station. Use Chisel Neon Glowstone for all four lights. Each position was open before installation.

| Location | East | Height | South | Attachment |
| --- | --- | --- | --- | --- |
| Walkway arch | 54, 55 | 10 | −15 | Below the limestone lintel |
| Pen walls | 54, 60 | 8 | −3 | On the top course of stone brick |

Fit the arch pair from the paved lane. Stand on the spruce aisle and jump to place each wall lamp from above. Keep the wind chimes and the pen paintings clear. The wall facing the arch went from 7 to 10 block light. Both cedar tops went from 6 to 11. Around the pens, all 164 sampled surfaces reached 8–14.

**Cornice.** The six lamps in the oak band two blocks below the station now use Neon Glowstone. Use the overlay for their positions. Keep the floor and rail lamps in place.

## Western farm walks

![Western farm walks, including the sea, pump, timber and ranch routes](farm-walks.svg)

From the farm hall, follow the black granite west. Turn south at the end of the sea walk. The crossing lamp at east 1, south 18 marks the turn toward the ranch. Head east there and then south for the composter. Continue straight from the crossing and turn west for timber.

Use the [block plan](farm-walks.json) to place the three sections. Count east, up and south from the north Farming Station at crop height. Each structure starts at its northwest floor tile. The structures contain the deck, rails and corner posts only.

| Section | First tile | Size in blocks | Pieces |
| --- | --- | --- | ---: |
| [Sea](walk-sea.nbt) | −1, −7, −2 | 27 × 2 × 13 | 224 |
| [West](walk-west.nbt) | −19, −7, 11 | 23 × 2 × 23 | 364 |
| [Ranch](walk-ranch.nbt) | 4, −7, 11 | 10 × 2 × 28 | 217 |

All 323 walking tiles connect. Foot-level light measured 10–14. The 32 floor lights include the junctions shared by adjoining walks. Leave the 27 overhead conduit positions alone. Both rail openings are two blocks wide. Just outside the sea section, keep the extra Neon lamp at east 26, height −7, south −1 flush with the farm hall floor. Both lanes pass over the threshold. At the ranch end, leave the two tiles at east 12, south 29–30 open to the composter deck.

## Lower gallery timber and stone

[Fourteen fitted blocks](gallery-trim.json) · [Structure template](gallery-trim.nbt)

Use the north Farming Station at crop height as zero. On the west and south walks, each spruce post rests on **Ornate Sandstone**. All eight bases are five blocks below zero. Find the wheat stair at east 27. A blue band follows the five stone brick steps. Graphite Tyrian fills the lower triangle. See the [stair plan](../../harvest-west-stair/) for the treads, three lamps and open guards.

To repeat the sandstone finish on the posts, use an iron chisel to cut one sample, leave it in the input slot and close the chisel. Left-click each matching full block once. Recover the sample before changing finishes. Keep the signs, upper stonework and pump rim in place.

## Lower gallery beams

[Structure template](gallery-beams.nbt) · [Block list and openings](gallery-beams.json)

Stand below the north Farming Station and count east, up and south. The template begins at **29, −4, −4**. It contains 64 solid Tyrian blocks and leaves the existing cables, lamps and glass in place. The floor is at height −7.

| South | Beam at height −3 | Leave open |
| ---: | --- | --- |
| −4 and 2 | East 29 through 45 | East 39–40 for Ender IO and ME |
| 8 | East 29 through 45 | East 31–32 and 41–42 for lights, 36–37 for glass, 39–40 for cables |
| 20 | East 29 through 45 | The cables turn before this beam |

Craft two batches of Tyrian from 16 stone and two iron ingots. Chisel 37 graphite blocks (13), 19 blue (11) and eight silver (15). Hang a silver bracket below the blue block at each end of every beam. On the north beam, extend west from east 32 so the last three pieces attach to the beam beside the soil. Keep the pump wire clear of the west brackets. Check both cable runs from the floor after placing the beams.

## Gallery inlays

[Structure template](gallery-inlays.nbt) · [Block coordinates](gallery-inlays.json)

Start at east 29, height −3, north 9 from the north Farming Station. The 77 terracotta tiles sit against the underside of the beds. From the gallery floor, work along the central strip first. Use Chisel hardened clay variation 0 for the 64 plain tiles and variation 7 for the 13 knots.

| Section | Tiles | Detail |
| --- | ---: | --- |
| Center | 27 | Follow the two rows at south 5 and 6. Preserve the lamp at east 34, south 6 and the two cable lanes at east 39 and 40. |
| West | 23 | Start at the stair end. Work from the south side of the low power wire. |
| South | 27 | Follow the two planting beds around the blue glass. Leave the pump branch, ladder and glass clear. |

The template contains full blocks only. Keep the exposed cable connections reachable from below. The 972-position comparison across both layers showed exactly the 77 additions. The inlays leave three blocks of headroom above the walking surface.

The south balcony has two rows of seven blocks at height −7, east 34–40 and south 24–25. Use oak plank variation 0 around the flush Neon tile at east 37, south 24. Keep the rail in place.

## Lower gallery lighting

[Recessed lamp coordinates](service-lamps.json) · Use the north Farming Station as the origin. The lamp tops sit flush with the hempcrete floor, seven blocks below the station. Leave the two blocks above each lamp empty for walking. The farm return pipes run overhead.

| East | South | Work |
| --- | --- | --- |
| 31 and 43 | −5, 1, 7, 13, 19 | Remove the ten cobblestone posts and their glowstone. |
| 37 | −5, 1, 7, 13, 19 | Remove the five marble posts and their glowstone. |
| 46 | 15 | Light the narrow aisle east of the partition first. |

**Current layout.** The 16 floor lamps and 22 raised rail lamps use Neon Glowstone, variation 15. Reach the two west entrances from the center aisle. Keep the sea threshold flush and the lamp beside the pump in the rail. Use a chisel in place when servicing that lamp to keep the water contained.

The [layout and lighting survey](service-lamps.json) includes the rail positions. The four-block column at east 45, north 3 is gone. Leave the oak ceiling above it intact. The two wall torches east of the partition are gone too. We checked 621 clear floor tiles between east 27–47 and south −8 through 22. Block light ranged from 8 to 14. Recheck the two aisles beside the ladder after changing the rail.

**North corner by the farm lift.** The [six-lamp template](gallery-north-rail.nbt) starts at east 42, height −6, south −27. The four lamps on the east rail continue the existing pattern at four-block intervals. Two turn the corner behind the machines.

| East | Height | South |
| ---: | ---: | --- |
| 48 | −6 | −11, −15, −19, −23 |
| 47 and 42 | −6 | −27 |

Work from inside the rail. Take down one torch at a time, then replace the Big Tile block directly beneath it with Neon Glowstone. Leave the lower course, ladder and overhead lines intact. The template places just the six lamps. We checked 141 clear walking tiles around the corner and the lift. Their block light ranged from 9 to 14.

### East ladder

Approach from the south at east 45, south 15. Climb north two steps to the landing at south 13. Use the ladder there to reach the herb bed. Keep south 8 through 12 clear at floor level. The six blocks of the former minecart loading platform have been removed. The five new walking spaces measured 11–12 block light.

## Farm storage counter

[Drawer and inlet coordinates](farm-counter.json) · Stand on the lower level and face west. From the north Farming Station, the drawers are 40 blocks east and five down. Seven cabinets face east. Three spruce drawers face south. From the pearl cabinet, move one block west for Ender Lillies, two for eggs and three for [cactus](../../cactus-court/#cactus-return).

| Blocks north | Drawer | Face |
| ---: | --- | --- |
| 2 | Charcoal above, pulverized charcoal below | East |
| 3 | Rice above, rice seeds below | East |
| 4 | Fertilizer overflow above, Ender Pearls below | East |
| 5 | Fertilizer | East |
| 6 | Pink slime balls | East |
| 7 | Chorus fruit | East |
| 8 | Birch logs | East |

Keep every slot locked, including when empty. Keep void upgrades out of the nine original cabinets. The [cactus extension](../../cactus-court/return.json) adds its own graphite foot and one locked drawer with a void upgrade. The farm storage bus already serves the counter. Keep the east aisle clear for hand access.

The south-facing spruce drawer at east 39, north 4 holds Ender Lillies. Keep the eleven graphite Tyrian feet. Leave the space beneath the access point at east 39, north 8 open. Keep the space above the eight cabinets without a relay free for service. Above the birch log drawer, the east-facing Ender IO output belongs to the [wireless cutoff](aubergine-cutoff.md).

**Charcoal kiln.** The Energized Smelter faces the aisle one block south of the charcoal drawer. Its top takes power and items from the existing [Lilly station bundle](lilly-station.json). Set the downward port to insert on white at priority −1 with extraction off. Whitelist only birch logs with metadata matching on and ore dictionary matching off. This gives the log drawer first choice. Enable automatic ejection to the north and disable the other four item faces. The lower drawer slot holds manually deposited powder. The kiln only makes charcoal.

On the first run the log drawer stayed at 8,192 while fresh charcoal reached the upper slot. No extra storage bus is needed.

Follow the [white Ender IO line](ranch-lines.json) behind the drawers. All three outlets insert on white with extraction disabled. Leave the bundles bare and the aisle open.

| East, height, south | Face | Destination |
| --- | --- | --- |
| 39, −5, −6 | North | Rear drawer |
| 39, −5, −6 | East | Pink slime drawer |
| 39, −4, −5 | Down | Controller Access Point |

The branch at 39, −4, −6 connects both outlet blocks. If a delivery stalls, check the drawer locks, remaining capacity and the three faces above. When moving a drawer, check the field absorption hopper for the packed item. Stand east of the opening to replace it, then verify the lock, contents and next delivery.

## East herb bed

The former east station now grows seven Pereskia, eight Spirit Herb and one Cloud Berry. The sprinkler uses the water line. There is no hopper or fertilizer crate here to refill. Follow the [three active heads](#live-sprinkler-line) for irrigation and the [north terrace](west-terraces.md#crop-and-timber-returns) for aubergines.

Count from the north Farming Station. The northwest plant is east 40, down one and south 12. Read the four columns west to east and the six rows north to south.

```text
PPCP
P.HP
.~.P
S..P
H.HH
HHHH
```

P marks Pereskia, H marks Spirit Herb and C marks Cloud Berry. Preserve the air elemental soil under C. The water source is at ~ and S marks the tile below the sprinkler. Leave the remaining tiles and the ladder on the east side clear.

## West farm today

![Wheat and hemp at the west Farming Station](mixed-bed.svg)

[Planting grid and settings](mixed-bed.json) · [Cattle feed route](ranch.md#checking-the-feed-reserve)

From the glass path, face east toward the station. The west half holds 12 hemp plants. Six wheat plants grow beside the station and its drawers. All 18 plots measured hydration 7 and block light 11 to 14. The sprinkler sits one block above S, with the water source immediately west.

Keep the Basic Capacitor and the Flint-Paper Mattock installed. Use a three-block radius and push north and east. The north drawer holds 2,048 hemp fiber and 2,048 hemp seeds. Its underside connects to ME. The east drawer holds 4,096 wheat and 4,096 seeds. Its yellow conduit feeds the cattle buffer. Both drawers void overflow, so check the two crops directly when estimating reserves. The seed slots can stay full even when the cattle are short of feed.

**Automatic stop** · The [four-channel circuit](mixed-bed.json) reads the local drawers independently of main ME. Use two extract-only storage buses and two south-facing level emitters. Set white to 1,900 hemp fiber and orange to 3,500 wheat. Exclude seeds. Route both colors through the same seven Ender IO redstone conduits and send a strong AND output west through the blue Tyrian block under the station.

Set the station to Active without signal. With both drawers above their limits the station paused. Disconnecting either input by itself restarted it. Restoring both paused it again. The cattle feed and seed slots stayed in service.

Use the east drawer count to check the reserve. Look for ripe wheat returning to young crops, then check the drawer again. Cattle can withdraw wheat during a harvest. The timber and herb plots are separate.

## Paired stations

**Original installation.** The wheat station remains west of the herb bed. The following [pilot drawing](pilot.json), [east station plan](east.json), trial results and refill instructions document the former layout. Keep the east bed for herbs. The [ranch supply line](ranch.md) uses the west wheat drawer.

Start with the west bed. The station is the origin at crop height. North is up and the central aisle is to the right.

```text
....w..
.wwww..
.wwww..
.wwFD..
.wL~S..
.ww#w..
.wwww..
```

| Mark | Block |
|---|---|
| F | Farming Station with Basic Capacitor |
| D | Birch 1×2 drawer facing the aisle |
| w | Wheat on hydrated farmland |
| ~ | One water source |
| L | Existing glowstone |
| S | Sprinkler feed with sprinkler above |
| # | Existing clay wall |
| . | Outside the work or unchanged |

## Original east station

[East station plan](east.json) · The second Farming Station is nine blocks east of the first. The birch drawer faces west across the same aisle. Both stations have unbreakable flint and paper mattocks, Basic Capacitors and four seeds per quadrant. The east station pushes west into its drawer. One insulated MV span from the wheat relay powers the second station. Both ends are reachable from the aisle.

With the cart parked, the east drawer went from empty to 6 and then 18 aubergines. All 18 plants were replanted. The station reached 1,000,000 RF with no warnings. The wheat drawer advanced from 490 to 491 wheat and from 323 to 324 seeds during the trial.

## Original harvest checks

The Basic Capacitor gives a three-block radius. The first harvest put 18 wheat into the drawer. After further harvests the drawer held 40, with regrowth visible and no loose drops. The relocated crop brings the bed back to 19 plants.

The final span needs a relay at **3, 3, −1** under the glass rail. From the preceding relay, a straight wire to the station clips the clay frame. The pump supplies the sprinkler independently of the station tank.

## Original installation procedure

1. During conversion, keep the cart operating until independent pickup is verified. Verify the pump, both sprinkler levels and the water source. Bucket the source before taking out the clay immediately north of it. Keep the Tyrian floor beneath the clay.
2. Fit the station and replace the water once all four sides are closed. Connect one Basic Universal Cable on top, then an MV connector. Leave the final span open while configuring the station.
3. Harvest the wheat directly east of the station. Use its space for the birch drawer with one slot for wheat and one for seeds. Move the crop to the northeast edge of the bed at **1, 0, −3**. Keep the rail below intact. This keeps all 19 plants in range.
4. Fit the unbreakable Flint-Paper Mattock. Start each quadrant with four wheat seeds. Set the east face to Push. Check the displayed range, east output and spare capacity. Use the insulated MV route in the coordinate file. Check actual clearance before completing the last span.
5. Confirm harvesting, planting and collection over two cycles with no tool wear or drops. Test aubergine separately before retiring its cart. Preserve the rest of the farms until their replacements have run under load.

[Main field collection and cart retirement](collector.md) covers the separate 16 × 15 aubergine bed on Roots water soil.

## East station return history

**Retired route.** For maintenance follow the [present conduit plan](west-terraces.md#crop-and-timber-returns) and [cutoff settings](aubergine-cutoff.md).

After cart recovery, two reads of the east drawer showed **328 fruit and 207 seeds**, then **384 fruit and 232 seeds**. The [original ceiling route](east-return.json) uses the main field origin from [the collector](collector.md). The return starts under the east station’s birch drawer and ends **above** the Controller Access Point. The old route used an upward-facing servo and 27 clear Itemducts to carry fruit and seeds. It followed the former cart line.

We checked every exposed duct face. The only destinations are the east drawer and the access point. The bank went from zero fruit to 42 with extraction still running. At the east drawer the fruit count dropped from 123 to 76 and later to zero. The second check found all 18 plants growing and 1,000,000 RF available. The seed count initially held at 312. In a later visit both slots were empty across eight readings, the station had no backed-up outputs and all 18 plants were growing. Both local sprinkler tanks held 49 of 50 mB.

The wheat drawer has a void upgrade. It held 860 wheat and 1,024 seeds at the follow-up inspection. Each compartment holds 1,024 items. The station was pushing east with its full 1,000,000 RF and no warnings.

## Retired east sprinkler supply

The original station used a Small Storage Crate above a west-facing hopper. The crate held the extra meal for this trial. Both fittings have since been removed.

### Refill check

Check available bones before loading the west Crusher. Keep 900 in reserve for shared crafting. For this refill, 320 bones gave 1,920 bone meal. We delivered ten stacks on each of three trips. The table includes the meal already in the system.

| Reading | Crate | Hopper | Sprinkler | Total |
|---|---:|---:|---:|---:|
| Before delivery | 124 | 320 | 576 | 1020 |
| After 640 | 763 | 320 | 576 | 1659 |
| After 1280 | 1395 | 320 | 576 | 2291 |
| After 1920 | 2026 | 320 | 576 | 2922 |

The line consumed 18 bone meal during 555 seconds of deliveries. With the farm loaded at 20 ticks per second, one piece every 600 ticks gives roughly **24 hours 21 minutes** from the last reading. Check the crate, hopper and sprinkler together. Refilling the crate still requires a delivery.
