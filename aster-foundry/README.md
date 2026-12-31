# Aster Foundry

**Built** · House lead · Revision 17

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

## Foundry skylight

![The glazed vault above the steel and ore counters](skylight.svg)

[Glass positions](skylight.json) · [Java structure](skylight.nbt)

Stand between the steel and ore counters and look up. Twelve Light Glass blocks form a single window between the paired lamps. Two rows of five Steel Glass blocks follow the outer ribs. All three windows sit at height +8. Align the northwest corner of the template at east 31, height +8, north 2.

Use the existing roof as the frame. The template adds only the 22 glass blocks. The ten by nine section over the road has continuous overhead coverage. The aisle below has four clear blocks of headroom and measured block light of 11–14 at foot level.

## Road to the presses

Three blue Tyrian diamonds frame the lamps at east 31, 37 and 43. The graphite tile beside each lamp marks the east side, toward the presses. Follow the arrows on the map. The floor itself uses solid blocks.

![Foundry road with three diamonds and the original side lamps](road-inlay.svg)

[Floor and 26 replacements](road-inlay.json) · [Java inlay structure](road-inlay.nbt)

Apply the inlay after the Foundry and Heavy Machinery shells. Align the northwest corner of the 17 × 1 × 5 structure at east 29, height 0, north 2. Replace only silver Tyrian. Use 24 blue and two graphite blocks. Keep the existing graphite at east 44, the south bank sign and all 11 lamps. Two live cable sections run directly below the first diamond at east 30 and 32, south 1. Leave the service space below the road accessible.

## Connections

The [Demon Bath](demon-bath/) replaces one north rail tile at east 43, between the two machinery halls.

[Cloud Walk](cloud-walk/) opens the north rail at east 22–24. The gold lamp at east 23 moves to the post at 25, one block higher.

**Crossing update** · Apply the [Lantern Crossing](../hub-east-link/lantern-crossing/) over the original shell at east 17–22. Its outer rails replace the narrower approach shown below. Keep the old floor.

**Powered** · The steel bank has three bottom connections. Keep all three Basic Universal Cables at east offsets 32, 33 and 34, height 0, south 6. The return drawer at 31, the smelter at 32 and both infusers at 33 and 34 face north. Stand at south offset 4 for access. Preserve the [north bank](#north-bank) cable from east 32 through 38 at floor level. It runs under the return crate to the four Thermal stations.

Follow the [east link](../hub-east-link/) from the controller. The two banks face one another across a nine-wide road. Gold plates mark the machine doors.
The [equipment layout](equipment.json) includes two banks, the ducts behind them and a separate trim list. Load both steel inputs from the road. Keep the north ore line separate from the four Thermal stations.
The two rear lanes on each side return to the road at both ends. Route utilities below the road and rise behind the machines. Keep cable and item transport out of sight and individually accessible.
See the [temporary guards](../me-hub/gates.json) and [completed work](progress.json). The structure contains the architectural shell. Equipment and temporary edge protection are separate.

![Cutaway of the two machine banks, service aisle and lantern arch](cutaway.svg)

## Site status

Three silver plates hang below the first lantern at east 30. They leave five clear blocks over the road. The rear walks have one overhead lamp at each end, at east 31 and 38. The four spare lamps are for the studio.

The graphite rail continues along the landing. Keep both south lamps, the north lamp at east 27 and the silver markers at 26. Keep the center aisle clear for through traffic.

Both infusers are open to the crew. The first takes iron and the second takes enriched iron. Use the compacting drawer beside the smelter for finished steel only. When using the architectural shell, skip the five floor tiles at east 30–34, south 6. The first two carry the steel return. The last three carry power.

The two lantern arches now share a stepped frame. Leave the four by three opening over the road clear. The four central lamps above the rear walks moved into the upper rim. Both service lanes still measured at least 12 block light across the 32 tiles below the changed ribs.

**Live power** · Keep the [press feed](../heavy-machinery/press-power.json) at east 41, south 7. The column carries Universal Cable from height −1 through 2 and the MV connector at 3. Never fill it when restoring an older layer.

The silver surface continues from the landing to the [press and furnace hall](../heavy-machinery/). The original silver floor now carries the inlay shown above. Keep both lamps at east 44 and the road between them clear. The seven temporary rail blocks there moved when the new hall opened.

Both lantern arches span the road. The [equipment list](equipment.json) records 23 installed positions, seven signs and two removable panels across both banks. Preserve the machine supports, floor connections and bit details.

## North bank

![Ore intake, filtered conduit, hopper, chamber, smelter, return and four Thermal machines](north-bank.svg)

Face the crystal from the center road. The four blocks on the left are the **intake at 31, Basic Enriching Factory at 32, Basic Smelting Factory at 33 and return crate at 34**. A filtered Ender IO Item Conduit feeds a hopper behind the first pair. The four machines on the right operate independently. From west to east, these are the gear die compactor at 35, induction smelter at 36, sawmill with resin funnel at 37 and pulverizer at 38. All four share power with the ore line. Keep the graphite floor at 39 and 40 clear for the corner walk.

### Gear press

Use the [upper chest of press 02](../heavy-machinery/#press-storage) for tin gears. If that line is busy, use the **Hardened Compactor at E35**. Keep the gear die installed. Four Tin Ingots make one Tin Gear for 4,000 RF. Load 32 Tin Ingots for the eight gears in a four-frame order. The machine is ready for individual batches from the road.

| Tier | Rating | Eight ingots to two gears |
| --- | --- | --- |
| Basic | 20 RF/t | 20.69 s |
| Hardened | 30 RF/t | 13.93 s |

Both trials used the same die and input quantity. The machine returned to 30,000 RF after the second batch.

### Centrifugal Separator at E39

The last machine on the north row splits each Magma Cream into one Slimeball and one Blaze Powder. Load the left slot by hand and collect both products on the right. The first test used one Magma Cream. A follow-up batch of eleven brought both totals to twelve.

[Two-block installation](separator.json) · [Side settings and trials](equipment.json)

Extend the existing Basic Universal Cable one block east under the floor. Seat the machine above it facing south. Leave the silver cap in place and the E40 corner open. Disable the west face and both automatic transfers so the Pulverizer can keep its existing output settings. The ore branch uses all eight channels.

### Pulverizer at E38

Use the **Hardened Pulverizer with one Auxiliary Reception Coil** beside the Centrifugal Separator for small orders. Leave its input and both output slots empty between jobs. Black Quartz Ore yields two Black Quartz per ore. For Nether Quartz Dust, feed loose Nether Quartz. Each test below used two quartz and returned two dust. Timings include the transfer and the delay before reading the result.

| Tier | Rating | Stored at full charge | Game ticks | Elapsed |
| --- | --- | --- | --- | --- |
| Basic | 20 RF/t | 20,000 RF | 211 | 10.52 s |
| Hardened | 30 RF/t | 30,000 RF | 152 | 7.63 s |
| Hardened with coil | 60 RF/t | 60,000 RF | 85 | 4.22 s |

**Recovering quartz** · Check where the blocks came from. The [compacting drawer in the metals aisle](../hub-drawer-gallery/#metals-aisle) exposes the same stock as crystals and blocks. Withdraw crystals directly. We took four blocks out of the network, pulverized them to 16 crystals and returned all 16. The network had 37 crystals before and after.

For loose building blocks from outside the network, E38 turns six blocks into 24 Nether Quartz in 32 seconds. Clear the output before loading a second batch for dust. For fresh Nether Quartz Ore, the pack recipe for the Mekanism Enrichment Chamber gives six crystals per ore.

For a spare upgrade kit, press five Invar Ingots into plates. Use E35 to shape four Mithril Ingots into one gear for 4,000 RF. Place the gear in the center of the crafting grid and three Red Alloy Ingots along the bottom. Fill the other five positions with the plates.

### Iron and sand

The Foundry automatically smelts ordinary iron ore above **16 in ME**. The count includes the [excavator drawer](../hub-service-walk/excavator/) and the storage cells. Check a terminal for the total. The wheel still runs on a separate timer.

Face the machines from the road. The lever to the right of the spruce drawer pauses new ore when powered. Leave it off for automatic operation. Sand refills independently.

![Iron controls and stock limits](iron-feed.svg)

[Bus faces, settings and exact positions](iron-feed.json) · [ME branch connections](../hub-service-walk/thermal/#me-return)

| Control | Setting |
| --- | --- |
| Level emitter | Emit below 17 iron ore into the support behind the lever |
| Ore export | Down into the drawer, Redstone Card, active without signal, no acceleration |
| Upper slot | Keep 64 sand available |
| Lower slot | Ordinary iron ore, both drawer locks enabled |
| Signalum Servo | High, pull one at a time |
| Duct filter | Stock one per ingredient |
| Output | Import iron ingots and rich slag |

For a manual recipe, power the lever and wait for the ore slot, duct and both smelter inputs to clear. Collect any other outputs by hand. Check the machine before restoring automatic operation.

In the live trial, iron stock rose from 354 to 372 ingots. Multiple terminal checks showed 16 raw ore left. The smelter finished empty with 30,000 FE, the upper drawer held 64 sand and the lower slot was empty. No rich slag dropped in this batch. Before fitting a coil, the Hardened machine finished pairs about ten seconds apart, compared with eighteen on the Basic machine.

Three timed excavator runs confirmed that the ore feed resumed after a manual platinum order. Iron ingots rose from 153 to 165 while ore was arriving. The feed returned to 16 raw iron ore and stopped automatically.

The Hardened smelter first received one **Auxiliary Reception Coil** in the first augment slot. Its rating rose from 30 to 60 FE/t and its fully charged buffer rose from 30,000 to 60,000 FE. For a replacement, put a Redstone Reception Coil in the center, four Cinnabar on the edges and gold ingots at the corners. The similarly named Transmission Coil fits dynamos.

In a timed run with the coil installed, ME went from 168 to 191 iron ingots and returned to 16 raw ore. The last three ore above the reserve left the drawer in 14.82 seconds after our first observation. Two complete gaps between pulls measured 131 and 148 ticks. Those readings include the feed controls. They do not measure the smelter in isolation. Other players can also affect ME counts.

### Copper with rich slag

For a short batch of [excavated copper](../hub-service-walk/excavator/copper.md), use E36 when the iron line is clear. Each ore plus one rich slag gives **three copper ingots**. The mixed ore line gives two. The smelter can also return one ordinary slag per ore with a 75% chance.

1. Coordinate with the Magnetite operator before starting. Check the iron tray and let any previous order finish.
2. Power the feed lever. Verify the smelter has empty inputs and outputs. Leave sand in the upper drawer.
3. Load equal amounts of copper ore and rich slag directly into the smelter. Up to 21 ore fit in one 64-ingot output stack.
4. Remove the ordinary slag and copper by hand. Check both inputs and both outputs, then turn the feed lever off. Check the iron tray again before releasing the wheel.

In a 17-ore run, ME copper rose from 55 to 106 ingots. We recovered 16 ordinary slag. The store still held 16 copper ore and 35 rich slag. The tray was back at 64 sand and zero iron ore, with automatic feed restored.

#### Triple iron with rich slag

For a hand-mined batch, pause the automatic feed and wait until both input slots are empty. Load equal amounts of ordinary iron ore and rich slag into E36. Leave the import bus connected while it takes the iron. Collect **ordinary slag** from the second output. Check both inputs and outputs before switching the lever back off.

Ten ore and ten rich slag produced 30 iron ingots and nine ordinary slag in the trial. The steel line was running. By the final count, the network held one more iron ingot and 29 more steel ingots. The tray had returned to 64 sand and no ore. Use sand for the regular automatic supply when there is no rich slag.

### Reinforced induction smelter

E36 has **two Auxiliary Reception Coils** in the first two slots. The Reinforced machine reports **120 FE/t** and a full buffer of **120,000 FE**. Open the augment tab while the machine is idle. Leave the ore and sand controls in place.

![Iron transfer timing](iron-intervals.svg)

| Reinforced smelter | Servo | Rating | Intervals | Mean ticks per ore | Seconds at 20 TPS |
| --- | --- | ---: | ---: | ---: | ---: |
| One coil | Reinforced | 80 FE/t | 22 | 118.73 | 5.94 |
| Two coils | Reinforced | 120 FE/t | 17 | 119.53 | 5.98 |
| Two coils | Signalum | 120 FE/t | 12 | 77.67 | 3.88 |

We measured individual iron withdrawals from the Magnetite drawer after each timed run. Skip the first withdrawal and ignore gold transfers. An extra ore deposit during the fourth run with the old servo excluded that run from the comparison. With the Signalum Servo, we measured 12 intervals across 5 runs. ME returned to the 16 ore reserve.

Increasing the power rating alone did little for the transfer rate. To check the feed, we put six ore directly into the tray with each servo. The four intervals between the starts of smelts two through six averaged 121.25 ticks with the Reinforced Servo and 74.75 with Signalum. Each trial ended with 64 sand, zero ore and an empty smelter.

**Servo replacement.** Pause new ore with the lever and let both inputs clear. Use a Crescent Hammer on the east attachment above E36. Keep the filter on the underside. Replace the servo, leave it on High and reduce the pull size from 64 to one. Reopen the panel to check it before releasing the lever. The new servo checks every ten ticks and moves items at twice the previous speed.

For one Signalum Servo, press three Signalum Ingots into plates. Place RF Powder between two plates in the top row, then place the last plate between two Red Alloy Ingots in the next row.

#### Why the last Thermal duct stays

Keep the bare Signalum feed at E36. On a separate bench, a single Ender IO item conduit delivered one sand and one iron ore correctly in both single-ore runs. With two ore, it delivered the first pair. After we took that pair out, the last ore arrived alone. Three sand remained in the drawer and its minimum redstone signal had dropped to zero. The chest still held only ore when we checked again 184 ticks later in one run and 217 ticks later in the other.

The [bench record](feed-trial.json) uses an unlocked birch drawer and an iron chest. It measures pairing only. The live spruce drawer has locks and a capacity limit. For the next trial, give sand its own route that can finish a pair after the ore slot empties. Verify the final pair, sand reserve, idle state and smelter throughput before replacing any live parts.

#### Reinforced Upgrade Kit

For one kit, keep three ProjectRed Red Alloy Ingots aside. Pause iron and smelt five more Red Alloy with five AE2 Silicon in E36. Collect all five Ender IO Redstone Alloy Ingots and restore the lever. At E10, add five Electrum Ingots and five Pyrotheum Dust to those five Redstone Alloy Ingots. The Alloy Smelter uses 16,000 RF per ingot. Press all five Fluxed Electrum Ingots into five plates with the plate die.

| Left | Center | Right |
| --- | --- | --- |
| Fluxed Electrum Plate | Fluxed Electrum Plate | Fluxed Electrum Plate |
| Fluxed Electrum Plate | Z-Logic Controller | Fluxed Electrum Plate |
| Red Alloy Ingot | Red Alloy Ingot | Red Alloy Ingot |

Use the kit once on an idle Hardened machine. Verify the coil and the new rating in the panel before loading more ore.

### Platinum from Nickel Ore

For a batch without pausing iron, use the [Viaduct induction smelter at E62](../foundry-service-walk/lantern-viaduct/#batch-induction-smelter). It returned the same three nickel and one platinum per ore as E36. For the north Induction Smelter at E36, follow the manual changeover above, including the iron stop lever. Keep some Cinnabar in ME for other recipes. Use the [Daybreak SAG Mill](../hub-service-walk/thermal/#south-row) if Cinnabar is scarce. These are observed batches. The SAG Mill has random secondary outputs.

| Route | Inputs | Collected | Approximate time |
| --- | --- | --- | --- |
| Induction Smelter | 12 Nickel Ore and 12 Cinnabar | 12 Platinum Ingots and 36 Nickel Ingots | 90 s |
| SAG Mill with a Soularium Grinding Ball | 16 Nickel Ore | 5 Platinum Dust, 40 Nickel Dust and 9 Cobblestone | 20 s |

The mill leaves dust. Allow time for the separate smelting step.

### Automatic gold

[Positions and commissioning readings](gold-feed.json)

The north bank draws ordinary gold ore from ME when the total reaches **18**. Aim to keep about 16 raw ore. Two left ME in the controlled test. The separate Erebus ore stays in storage. Players can still load the mixed ore crate at E31.

Stand in the rear aisle facing south. Service E33 from above or from the north. Keep the existing east cable at E34 and its return bus. The branch uses seven of eight channels.

| East | Height | North | Fitting |
| --- | --- | --- | --- |
| 32 | 1 | 7 | Point the hopper south into the enriching factory. The west side receives mixed ore, and the east side accepts gold from the export bus. |
| 33 | 1 | 7 | Fluix glass cable with a west export bus and a downward level emitter. Keep the full Tyrian tile underneath. |
| 33 | 1 | 7 | Fit one Redstone Card in the bus. Select ordinary gold ore on both parts. Emit at 18 or more and export only with a signal. |

We tested the hopper with the trigger at 15 for ten seconds. Gold ore fell from 16 to 14 and ingots rose from 825 to 829. The signal left the hopper free to feed the factory. We reopened the emitter to verify the normal trigger of 18. To suspend only gold processing, clear the filter slot on the export bus.

### Other ores

**Put mixed ores in ORE IN.** The Big Item Filter admits only the entries below. Check the crate for leftovers after a delivery. The [recipe list](ore-recipes.json) gives exact item IDs and metadata. These 15 ores each give two dust and then two ingots in this pack.

| Source | Accepted ores |
| --- | --- |
| Overworld and Thermal | Iron, gold, copper, tin, silver, lead, aluminum, nickel |
| Other metals | Osmium, yellorite, nether draconium |
| DivineRPG | Realmite, rupee, arlemite, netherite |

Keep nether quartz out unless you want quartz glass. Redstone, lapis, emerald, bloodgem and cincinnasite lack a second step. Cobalt, ardite and cinnabar lack the first step. Check any new ore against both recipes before including it.

Behind ORE IN at E31 N7, set the south face to extract only. Fit a Big Item Filter on extraction. Use all 15 entries from the [installed filter](equipment.json), keep metadata matching on and leave ore dictionary matching off. Nether Draconium and Ender Draconium share an item ID. Accept metadata 1 and exclude metadata 2. Drag the JEI entry into an empty filter slot if no sample is on hand.

Reach the south port from E30 N7. Set the east face to insert only and use green on both faces. Point the hopper at E32 south into the enriching factory. Verify the filter after reopening, then set extraction to Always Active. Keep the aisle at N8 clear.

## Ore return

E32 enriches the accepted ores and E33 smelts the dust. The return crate at E34 feeds ME automatically. Leave space in that crate for ingots. In the conduit test, two tin ore left the crate within two seconds. ME tin ingots rose from 992 to 996 and a torch stayed in the crate. The original live test put cobblestone in the first slot of ORE IN and copper ore in the second. The copper ore left first, ME gained two copper ingots and the cobblestone stayed available for pickup.

[Return cable route](ore-return.json) · [Service walk](../foundry-service-walk/)

1. Keep the existing line south to the vault intact. Branch east at `(28, -1, 4)` and continue to east 34 under the road.
2. Turn north to `(34, -1, -7)`. Cross **below** the live power line at north 6. Leave all seven Basic Universal Cables in place.
3. Replace the single graphite floor tile behind OUT with a Fluix core. Mount an import bus against the crate’s north face. Its port faces south. Fit the final core in the same space as the bus.
4. Trace the bare cable under the road and check the return bus behind the crate. Keep both accessible from the service walk.

The return uses 19 bare cable cores. The 54 facades in the removal record are no longer installed. Leave every face accessible. The import bus used one channel during the transfer test. The crate emptied and the terminal count rose by one iron ingot. Both rear lanes stayed open. The service walk measured 12–14 block light across 18 positions.

## Lantern stair

[Stair blocks and clearance](lantern-stair.json) · [Java structure](lantern-stair.nbt) · [Lantern Viaduct](../foundry-service-walk/lantern-viaduct/)

Turn south at east 43 or 44 to descend from the road. The two rows of black granite steps meet the viaduct at south 9. The top pair replaces two road tiles so both lanes work in either direction without a jump. Leave the sign on the west side. The lamp post now stands at east 45.

Apply the stair changes after the viaduct and the foundry shell. Keep the old railing until the treads and side guards are in place. The structure contains just the 28 fitted blocks. Use the JSON for removals, retained edges and headroom.

### Road inlay

[Frame and exact face patterns](lantern-inlay.json) · [Eight-block frame](lantern-inlay.nbt)

![Amber double chevron between two graphite diamonds, seen from the road](lantern-inlay.svg)

Build the stair first. The frame adds four silver Tyrian blocks, three graphite Tyrian blocks and one Neon lamp. The other lamp belongs to the east post. Keep the west sign and all three blocks of headroom above each tread.

Stand on the road facing south. East is on your left. The structure file gives the solid blocks before carving. Use Chisels & Bits in single-bit mode for the faces. The chart shows each face from the top down, one bit deep.

1. Pair the graphite at east 43 with the lamp at 42. Remove 48 graphite bits in the two diagonal stripes and 48 Neon bits in the diamond and its center.
2. Swap those bits between the two faces. Each finished block holds 4,096 bits.
3. Repeat at east 44 and 45. The stripes meet at the low points above the stair.

## Machine upgrades

| Machine | East | South | Speed | Energy |
| --- | ---: | ---: | ---: | ---: |
| Basic Enriching Factory | 32 | −6 | 8 | 8 |
| Basic Smelting Factory | 33 | −6 | 8 | 8 |
| Iron infuser | 34 | 6 | 8 | 8 |
| Enriched iron infuser | 33 | 6 | 8 | 8 |
| Steel smelter | 32 | 6 | 8 | 8 |
| Carbon chamber | 35 | 7 | 4 | 4 |
| Charcoal smelter | 35 | 7 | 4 | 4 |

Face both factories south toward the road. At E32, accept ore from the rear duct on the north face and eject east into E33. Power the machine from below and enable auto-sort. A test with both factories running sent 48 tin ingots to ME from 24 tin ore in about 34 seconds.

At E33, use the smelting recipe. Feed it from the west, power it from below and enable automatic ejection east into the return crate. Turn on auto-sort to spread dust across the three lanes. Leave E32 connected to the factory.

Two batches of eight iron ore returned 32 ingots to ME. The timed batch took 15–18 seconds. The previous single smelter took about 22 seconds with the same upgrades and 57 seconds before the upgrades.

The two infusers and the smelter each take **20 ticks**. The eight-ingot test took 19.03 seconds with six upgrades of each kind and 33.03 seconds with four. These timings exclude transport back to ME.

The charcoal smelter and enrichment chamber each take **63 ticks**. One birch log yields one charcoal and then one compressed carbon. Eight steel use two compressed carbon, one per infusion stage. With both carbon machines working in parallel, each needs 126 ticks to supply 160 ticks of steel production. The previous three-upgrade setting took 84 ticks per item, or 168 ticks for two. Adding the fourth upgrade gives each machine 34 ticks to spare per eight steel. Let both infusers build up a buffer on a cold start.

Before balancing the line, eight iron and two compressed carbon returned eight steel ingots to ME in about 55 seconds, including startup. The energy cube rose from 97.2 to 99.0 million FE during the combined check. Check the current charge before adding a heavy load.

## Stock four Thermal Machine Frames

For **four frames**, set aside 32 steel ingots, 4 Energized Osmium Ingots, 48 stone, 6 GP Powder, 32 tin ingots, 8 clay balls, 8 sand, 8 gravel, 8 Atomic Alloys and 8 RF Powder. Check each machine and its output before loading.

**Energized Osmium** · Check the terminal for finished ingots first. For a batch of eight, surround one bucket of biodiesel with eight Osmium Ingots. Use the full buffer at the diesel bank and return the empty bucket to ME. The recipe returns eight Energized Osmium Ingots, enough for two four-frame orders.

**Stone selection** · Underground Biomes Black Granite, Shale and Quartzite all pass the Polished Stone recipe. Vanilla Granite fails. In the Shale run, six crafts yielded 24 Polished Stone and the Resonator turned all 24 into Stoneburnt. Start the Resonator before visiting the east gallery.

| Station | Batch | Collect |
| --- | --- | --- |
| Press 01 and press 04 | Send 16 steel ingots to each press | 16 plates from 01 and 16 rods from 04 |
| Resonator at E22 S3 | Surround one GP Powder with eight stone per craft. Run all six crafts together through the Resonator. | 24 Stoneburnt from 24 Polished Stone |
| Press 02 | Load 32 tin ingots into the upper chest while the Resonator runs | 8 tin gears |
| MEK03 at E74 S−6 | Mix one clay ball, one sand and one gravel eight times. Load the 16 Grout into the west crate. | 16 individual Seared Bricks from the east crate |

Craft each row four times, working from the top down. Keep the wire press and the main ore return free.

| Result | Four corners | Top and bottom center | Left and right center | Center |
| --- | --- | --- | --- | --- |
| Steel Casing | Steel plates | Steel rods | Steel rods | Energized Osmium Ingot |
| Extra Utilities 2 Machine Block | Stoneburnt | Stoneburnt | Atomic Alloys | Steel Casing |
| Thermal Machine Frame | Seared Bricks | Tin gears | RF Powder | Machine Block |

Return the four frames to ME. Check the count before committing to a machine order. A second full Alloy Smelter used three frames from the first batch.

### Restock the powders

**Keep one GP Powder in ME.** The duplication recipe needs a second piece at the bench. Combine that piece with one each of Diamond Dust, Crushed Black Quartz, Glowstone Dust and Redstone Dust. You get two GP Powder back, a net gain of one. Check the press hall Crusher chest before grinding more diamonds.

| Round | GP Powder at bench | Units of each dust | GP Powder out |
| --- | ---: | ---: | ---: |
| 1 | 2 | 2 | 4 |
| 2 | 4 | 4 | 8 |
| 3 | 8 | 8 | 16 |

To make RF Powder, take one Thermal Conductor Rod, one GP Powder, one Bronze Blend and one Bottle o' Enchanting per craft. Each craft yields two RF Powder and uses one point of rod durability. Collect the rod after crafting.

For a shortfall of five RF Powder, put three Bronze Ingots through [MEK 02](../east-machine-gallery/#station-upgrades) while the Resonator runs. Use the three Bronze Blend for six RF Powder. With three RF Powder on hand, that leaves one spare after four frames.

## Obsidian pair

**ME capacity** · Build the [split feed](../east-machine-gallery/vault-junction.json) before connecting the Interface. Keep the terminal on its own output. Check that the vault XP tunnel and the south storage buses remain online after the network settles.

**In service** · [Blocks, signs and service clearances](obsidian.json)

Request **Obsidian** from ME. One Cobblestone melts into one bucket of lava. Netherrack gives the same amount for a fifth of the power, but ME keeps far more Cobblestone. The Extruder adds one bucket of water and returns one block. The pattern is in the first slot of the Interface directly behind **LAVA / FEED**. Keep both machines set to ignore redstone. Leave the Pyroconvective Loop fitted.

**Rear aisle** · Face north from South 8. The Smart Cable branches east twice from the carbon feed at E35, height +5. Drop three blocks at E37 into the Interface. The carbon feed takes its power through the floor at E36. Put that cable in place and check both machines above it before removing the original elbow at E37.

The Item Conduit at E38 shares the water line. Stand at E39 S8 to reach its north plate. Extract from the Extruder on green with redstone ignored. Send green west into the Interface with extraction off on that face. The bowl stays above the bundle. Keep water on its own tab. Set the rear of the Extruder to combined input and output. Its west face takes lava only.

The first ME order used 10 bytes, drew one Netherrack and returned one Obsidian. The Smart Cable showed one channel. Keep the adjacent carbon conduit isolated. Its east item port has insertion off and extraction set to Never.

**Direct feed tests before connecting ME**

| Netherrack loaded | Obsidian collected | Time to see the full output |
| --- | --- | --- |
| 1 | 1 | 10.03 s |
| 16 | 16 | 85.51 s |

With Cobblestone, one Obsidian takes about 25 s and 300,000 FE. The table above dates from the time when the pattern used Netherrack. These times include walking to the Extruder and checking its output. A repeat test with the Pressurized Fluid Conduit produced one Obsidian in 9.83 s. The water tank refilled to 4,000 mB.

The machines at E37 and E38 replace two blue panels. Both draw power from the existing line below the floor. The Hardened Crucible charged to 60,000 RF. Its Pyroconvective Loop specializes it for lava, with automatic output only to the east. The Extruder charged to 20,000 RF and retained **Obsidian** after reopening. The west inlet and the south combination port are enabled. Keep the rear aisle at south 8 open and preserve the carbon conduit at east 36.

| Position | Machine | Connection |
| --- | --- | --- |
| E37 S6 | Magma Crucible | Power from below. Receive Cobblestone from the south. Send lava east into the Extruder. |
| E38 S6 | Igneous Extruder | Power from below. Take lava from the west and water from the south. Send Obsidian south. |
| E38 S7 | Pressurized Fluid Conduit | Extract from above with redstone ignored. Insert north only. |

Face both machines north. Replace each floor tile behind the gold plates with one Basic Universal Cable. Leave both existing cables at level −1 in place. Finish the wiring beneath each machine before setting it down.

When rebuilding, select **Obsidian** before admitting either fluid. Fit the Pressurized Fluid Conduit behind the Extruder, directly below the Unending Bowl. Reach the north port from E39 S7 and the upper port from E40 S8. Check for 1,000 mB of water in the conduit and 4,000 mB in the machine before loading Cobblestone.

## Steel bank

![Steel line and underfloor power viewed from the center road](steel-bank.svg)

Face the ingot emblem from the main road. The **carbon crate at 36** sits immediately left of the **iron hopper at 35**. The **steel drawer at 31** is on the far right. Read the matching signs above those three positions. Apply the [obsidian pair](#obsidian-pair) over the original blue panels at 37 and 38. Keep the carbon conduit accessible from the back.

### Automatic supply

![Rear elevation of the birch feed](birch.svg)

The [carbon feed](carbon-feed.json) sits behind the iron hopper. Face north from South 8. At E35, stack the smelter at +4 over the enrichment chamber at +3. Both accept items from above and eject down. Run Basic Universal Cable south from E37 S6 at floor level and turn west before rising into the energy conduit at E36 S7. The old above-floor elbow now holds the Obsidian Interface. Run that conduit up to +4. The two lowest segments share their blocks with the item line. The front crate remains available for manual compressed carbon.

Keep the existing E34 control cable. Rise one block to +5 and turn east into E35. Place the level emitter facing north into the Tyrian panel and the export bus facing down. Use a Redstone Card and set both controls to High. Configure the filter with an actual birch log. Keep South 8 open. Face both machines south for service.

During commissioning, the feed held at a test threshold of 4,100 logs. It ran at 1,025. A stock of 1,024 logs is reserved for other work. The machines can finish logs that have already left ME.

| ME stock | Response |
| --- | --- |
| Birch logs at least 1,025 | Feed the smelter from ME. Keep 1,024 logs in reserve. |
| Steel at least 96 | Stop admitting iron. |
| Iron below 193 | Stop admitting iron even if steel is low. |

Both iron limits apply to new work. Ingots already in the machines can finish. The chamber can keep filling its own buffer while iron is stopped.

### Rear filters

At South 7, run item conduits west at +2 from E36 through E35 to E34. Drop to +1 at E34 and turn west to E33. Keep the cell behind the iron hopper at E35, +1, empty. The chamber extracts down through the top connection of the conduit at E35. Set extraction to ignore redstone.

Use the left **Insert** slot on the north connections at E33 and E34, height +1. Each takes a Limited Item Filter with four compressed carbon on its allow list. Disable extraction on these two connections. Both infusers take carbon from the south and send products west.

### Manual service

Turn down at E36 and extract from the crate on the north face at +1. Enable extraction regardless of redstone and put a Basic Item Filter in the right **Extract** slot. Allow only compressed carbon. Keep the adjacent hopper for iron.

### Transfer check

Empty both input slots with the chamber connection paused. After restarting extraction the slots should refill to **four each**. We checked this twice, including an eight-item withdrawal with the new power line alone. The old branch at E37, +2 and +3, is clear.

### Iron intake

Use the hopper from the front aisle. Its outlet faces west into the east input of the first infuser. The hopper emptied all eight ingots in the test run. Load iron only and leave the graphite lintel above it intact.

### First infusion batch

The first infuser at (34, 1, 6) passed a manual batch test. An enrichment chamber made one compressed carbon from one coal. That supplied 80 units for eight iron ingots. Each cycle used 10 units and produced one enriched iron. After the eighth cycle the tank was empty and power had returned to full. All four slots were empty after collection.

### Second infusion batch

At (33, 1, 6), the second infuser turned all eight enriched iron into eight steel dust using one more compressed carbon. Its tank emptied exactly as the eighth dust appeared. Power returned to full after collection.

Both infusers accept material from the east and send output west. The smelter now takes input from the east as well as from above. Keep all three power connections below the floor.

### Steel return

The smelter at (32, 1, 6) turned eight dust into eight ingots. All eight went directly west into the compacting drawer at (31, 1, 6). The drawer is locked to steel. Its block, ingot and nugget counts are three views of the same stock. Take steel from ME. The drawer buffers output if the network is offline.

The [steel branch](ore-return.json) starts on the ore return at (30, −1, 4). Run Fluix glass cable two blocks south, then up beneath the pillar. Turn east into the block under the drawer. Fit an upward-facing ME Import Bus and filter it to **Steel Ingot** before connecting the branch. An empty filter can pull steel blocks first.

During testing, the drawer emptied from 119 ingots to zero in about 40 seconds. A separate item placed in the ore return crate reached ME in under eight seconds.

Keep west output enabled on all three machines. No item conduit is needed between them or at the drawer.

## Foundry emblems

![Anvil over the entrance, ingot over steel and crystal over ore](relief-study.svg)

Look east from the hub for the anvil. The ingot marks the steel bank on the right and the crystal marks the ore bank on the left. The [bit patterns](relief-study.json) record all 19 tiles in viewing order.

The anvil spans the three silver plates at east 30, up 6. Place the bits at east 29 against the silver, starting on the north tile and working south. The passage below stays five blocks high.

| Panel | Graphite Tyrian | Cyan concrete | Lattice glowstone |
| --- | ---: | ---: | ---: |
| West entrance · anvil | 157 | 93 | 0 |
| South · steel | 283 | 196 | 76 |
| North · ore | 334 | 212 | 68 |

To build a copy, keep the silver panels intact. Add each design one bit deep on the road side of the silver. Work from left to right while facing each wall. The structure file supplies the plain walls and lamps. Apply the detail layer by hand after placing the shell.

Each of the four lamps framing the panels has a small star cut one bit deep into its front face. Use the mask in the pattern file. The 36 bits from each lamp supply exactly 144 gold bits for the two machine banks. All four lamps still read 15 block light.

## Lower service walk

The two illuminated overhangs and their silver front edges are installed. Keep the spaces behind the machine faces clear. The [service walk plan](../foundry-service-walk/) reaches the back of each bank from below. Follow its drawing for the access route. Preserve the three insulated spans below the road and both charged cable runs. See the [power and access map](../foundry-service-walk/power.svg).

## Underfloor power

Follow the [service walk](../foundry-service-walk/) to the north branch. The MV connector at east 31, north 7 sits two blocks below floor level. The eleven Basic Universal Cables form one continuous line.

| Height from floor | North offset | East offsets | Function |
| --- | --- | --- | --- |
| −1 | 7 | 31 | Inlet above the connector |
| −1 | 6 | 31, 32 | Turn south and run east |
| 0 | 6 | 32–39 | Feed the chamber and smelter, bridge the return and power the five manual machines |

Keep the floor cable continuous underneath the return crate. When using older plans, skip the six graphite tiles at 34–39. Preserve the Item Conduit and hopper behind the intake and enriching factory.

Keep the eleven original steel cables. Apply the two obsidian floor connections first, then add two Basic Universal Cables and four Ender IO Energy Conduits for the [carbon feed](carbon-feed.json). The rear riser shares the lava machine’s floor connection.

## Room to expand

![Four paired platforms and a continuous east road](expansion.svg)

The first pair has 16 front positions. The second pair now extends beyond the [original study](expansion.json). Use the [machinery plan](../heavy-machinery/plan.json) for its exact footprint. Reserve two more pairs farther east.

Keep five layers beneath the road available for utilities and access. Separate the cable runs from material transport and rise behind each machine row. Keep the four blocks between platform pairs clear for future branch connections. Before extending the road, survey the live site, fit a landing and new edge protection, then move the end stop.

## Construction order

1. **landing** (66) Fan out from five tiles to nine. Set the two pairs of hazard plates flush with the shoulders.
2. **cheeks** (16) Cap both flared edges with short runs of silver, lamps and graphite.
3. **road** (144) Lay the center and two adjacent lanes first. Widen in pairs. Keep a temporary rail at each exposed end.
4. **bays** (157) Extend two six-deep platforms. Light the two rear aisles and leave the end returns clear.
5. **rail** (53) Keep the end lamps at east 44. Leave the seven lanes between them open to Heavy Machinery.
6. **portal** (56) Build the four side frames. Pass behind either end post to reach the service aisle.
7. **fascia** (32) Frame the eight machine faces on each side, leaving the bottom opening free for equipment.
8. **hood** (112) Fold the silver bands up into the overhead cowls. Keep the rear conduit slots accessible.
9. **truss** (31) Meet over the road with two stepped silver and graphite spans. Hang a short lantern at each crown. Fit three silver plates below the west crown.
10. **edges** (16) Bridge the arches with two eight-block beams. Inset silver where each beam meets the rims of the opening.
11. **step** (4) Place one silver block under each of the four corners.
12. **rim** (18) Fit the raised rim on the silver steps. Center the paired lamps on its long sides. Keep the opening at east 33 to 36 and south −1 to +1 empty.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 289 |
| L | `chisel:glowstone1` | 15 | variation=15 | 77 |
| S | `chisel:tyrian` | 15 | variation=15 | 327 |
| Y | `chisel:factory` | 6 | variation=6 | 12 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 34, 6, -8 | L | Move this lamp to the upper rim and fit graphite in its place. |
| 34, 6, 8 | L | Move this lamp to the upper rim and fit graphite in its place. |
| 35, 6, -8 | L | Move this lamp to the upper rim and fit graphite in its place. |
| 35, 6, 8 | L | Move this lamp to the upper rim and fit graphite in its place. |
| 24, 1, -4 | S | Change the rail to graphite while preserving the lamps. |
| 24, 1, 4 | S | Change the rail to graphite while preserving the lamps. |
| 25, 1, -4 | S | Change the rail to graphite while preserving the lamps. |
| 25, 1, 4 | S | Change the rail to graphite while preserving the lamps. |
| 28, 1, -4 | S | Change the rail to graphite while preserving the lamps. |
| 28, 1, 4 | S | Change the rail to graphite while preserving the lamps. |
| 30, 6, -8 | L | Relocate the outer light to the studio. Leave the lamp beside it in place. |
| 30, 6, 8 | L | Relocate the outer light to the studio. Leave the lamp beside it in place. |
| 39, 6, -8 | L | Relocate the outer light to the studio. Leave the lamp beside it in place. |
| 39, 6, 8 | L | Relocate the outer light to the studio. Leave the lamp beside it in place. |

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
