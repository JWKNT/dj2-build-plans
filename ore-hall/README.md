# Ore hall under the Works

**Nine ores · Ten metal drawers · Three batch lines** · [Deck and frame](deck.json) · [Java structure](deck.nbt) · [Equipment, clearance and ports](layout.json)

![Machine rows and service lanes beneath the Works](plan.svg)

Use the [hub](../me-hub/) controller floor center as zero. Coordinates run east, up, south. The structure begins at W1, level −7, S35. Its 392 blocks include the temporary southern edge. The bridge and machinery are separate.

## Garden lift

From the garden aisle, turn south at E7 toward the oak bench. **Crouch on the light-gray pad** to descend. Step south onto the silver lane. To return, jump on the same pad beside the blue post and step north at the bench.

Install the [two pads and signs](garden-lift.json) after the bare deck. Replace the Big Tile at E7 S44 on levels −7 and 0. The lower tile is over water, so stand on the silver lane while fitting that pad. Mount the signs three blocks above each pad, on the post below and the trunk above. Keep both landing spaces clear and test both directions.

## Walk from the Works

At the lower stair, turn east through the two-wide doorway at S43–44. Step one block south at the elbow and continue east along the silver lane at S45. The opening is three blocks high. The stair remains intact.

Build from the bridge out. Check the full footprint, including overhead lines and the S47 sill. Keep the bridge end guarded until the deck has a continuous floor, light and a closed perimeter. Reuse any matching tiles at the join. Remove the temporary barrier across W1 S44–46 last. Keep both lift exits and the sightline to the XP windows open.

### Paving over open water

Start each row from the lit silver lane. Place the next strip from the last complete row. Check every new tile against the floor plan before walking on it. Take straight runs and make turns at block centers. A diagonal shortcut can cross an unpaved corner even when both endpoints have a floor.

Bring one row of material at a time. Store network cards and spare tools at the terminal. Use a temporary rail at the end of an unfinished run and leave the entrance barrier up when stepping away. Check the center walk, both service aisles and the north and east returns on foot before handing the hall over.

| Material | Count | Use |
|---|---:|---|
| Big Tile | 140 | Main paving |
| Blue Tyrian | 85 | Sills, post caps and bay ends |
| Silver Tyrian | 47 | Center stripe, posts and bay supports |
| Graphite Tyrian | 54 | Edge stripes and lintels |
| Steel-Framed Glass | 45 | Open views along the edge |
| Neon Glowstone | 21 | Flush lamps and bay lights |

Check light at foot level after construction, then repeat with the machines in place. The drawing reserves two rows with three bays each. Each bay takes three machines across and two high. The west and east ends remain walkable.

## Lights beneath the garden

Two [ceiling lights](garden-lights.json) sit directly under the garden beds. Keep the soil above them. Each uses a DivineRPG Workshop Lamp with four graphite Tyrian blocks around it and blue Tyrian corners. The two rows between the fixtures leave space for the network cable. The lights are separate from the deck structure.

## Quarry return bay

Face north from the silver aisle, just east of the lift. The [return bay](quarry-bay.json) sits between the two silver posts at E7 and E11, S43. The middle lamp marks the raw ore crate. Keep that crate separate from the mill intake.

| Level | E8 | E9 | E10 |
|---|---|---|---|
| −5 | Lever on west post | Small Storage Crate, 117 slots | Spare |
| −6 | Basic Energy Cell | Home Entangloporter | Spare |

The cell draws from the existing bundle behind it and supplies only its east face. Both limits are 1,000 FE/t. The switch was tested off, on and off with the receiver disconnected. Leave it off. The item connection behind the cell has extraction set to Never.

The home Entangloporter is installed and **unpaired**. Power enters from the west. Items eject up into the crate. Every other port is disabled, including heat, gas and liquid. The rear bundle runs straight through with no item or power connection to the receiver. The sign on the right marks the crate and the charging limit. Leave the space beneath it open to inspect the bundle.

### Before the first run

1. Leave the second Entangloporter in storage until the team surveys the site. Check the quarry bounds, offset, ore whitelist and loaded chunks at both ends. The current filter has 14 ores. Lapis is missing a sample.
2. Give the Builder its own stop switch. The home lever only controls charging. Stored energy can keep the Builder running after charging stops.
3. Fit the remote unit below the stopped Builder. Set power to output up and items to input up. Disable unused sides. Pair the two units on a new frequency accessible to both operators.
4. Test one item through the remote input. Verify arrival in the raw crate and no movement at the mill. Check power delivery separately before authorizing a small attended cut. No live transfer has been tested yet.

## East AE2 dust mill

Face north from the silver aisle and look for the lamp between two signs, just right of the quarry receiver. Put **crystals** in the left chest, walk around the east end to the rear lever and switch it on. Switch it back off once the intake clears. Collect the dust from the right chest by hand. Check that both chests and the four mill outputs are empty before leaving.

| Front at S43 | Fitting at S42 | Channel | Control |
|---|---|---|---|
| E12 intake chest | Extract through a Basic Item Filter | Red | Lever above conduit |
| E13 SAG Mill | Insert through a matching filter, extract every output | Red in, purple out | Always extract |
| E14 collection chest | Insert only | Purple | Never extract |

Use the [eastBay section of the layout](layout.json) for exact IDs, metadata and tested results. Each filter accepts ordinary Certus crystals, Fluix crystals and Nether quartz. Keep charged crystals for crafting.

**Take quartz ore to MEK 01 or 02.** Enrichment returns four crystals per Certus ore, four charged crystals per charged ore, or six quartz per Nether ore. Use the west line for metals. The two mills share the existing Ender IO bundle. Red and purple have no route into the green, brown or blue metal channels.

Hang the lever under graphite Tyrian at E12 S42, level −4. Both S40 and S41 stay clear for maintenance. Leave the fittings bare. The mill has an Octadic Capacitor and a Soularium Grinding Ball. Both chests should be empty between jobs.

![AE2 dust routing on the shared conduit](quartz.svg)

Both tests ended with the intake lever off, the mill and both chests empty, and 500,000 FE in the machine. The Fluix route still needs a live trial.

| Mill 02 input | Collected dust | Grinding ball remaining |
| --- | --- | --- |
| 8 Certus crystals | 8 Certus | 91.5% |
| 12 Nether Quartz | 16 Nether Quartz | 57.8% |

Bonus dust varies. For a Farming Station, start with 12 Nether Quartz and keep four aside. Count the dust in the output chest, then grind only the shortfall to 16. Use eight dust for four Industrial Dye and eight for four Soul Attuned Dye.

## North alloy station

From the Garden lift, turn east past the dust mill. Follow the drawer wall north and turn west at the glass railing. Face south. The **left iron chest** sits at E14. The right chest sits at E12. The amber lamp marks the smelter.

1. Check that the rear lever is off, both chests are empty and the machine is set to **Alloy only**. Use the west line for smelting dust to ingots.
2. Put the exact ingredients for one recipe in the left chest. Multiple copies of the same recipe can run together. Keep unrelated items out. There is no ingredient filter.
3. Walk around the east end to the service aisle. The lever hangs from graphite Tyrian above the cyan input. Turn it on to load the batch, then off once the left chest empties.
4. Collect the finished ingots from the right chest. Check the smelter slots before changing recipes. If a partial batch stalls, leave the lever off and recover the unused ingredients first.

| S43 dust mill | S38 alloy station |
|---|---|
| Face north | Face south |
| Red in, purple out | Cyan in, silver out |
| Two filters for crystals | One measured recipe per batch |

The [batchAlloy section](layout.json) lists the two 54-slot iron chests, machine, signs, rear switch and Ender IO settings. Keep the Octadic Capacitor fitted. The existing shared bundle supplies power. Both machines leave the two blocks of service aisle open.

### Commissioning batches

| Ingredients | Right chest |
|---|---|
| 4 redstone, 4 gold ingots and 4 glowstone dust | 4 Energetic Alloy |
| 2 of those Energetic Alloy and 2 ender pearls | 2 Vibrant Alloy |

Both batches cleared the intake. The lever returned to off and the smelter reached 500,000 FE after each batch. Collecting the results left two Energetic Alloy and two Vibrant Alloy to store.

## Iron trials

Both machines used Octadic Capacitors. The mill had no grinding ball. Each batch started with the lever off and the raw ore in the intake chest.

| Ore fed | Iron ingots added | Byproduct chest |
|---:|---:|---|
| 1 | 2 | Empty |
| 6 | 12 | 2 Pulverized Tin and 2 Pulverized Nickel |

Both machines returned to 500,000 FE after each run. All 14 ingots reached the smelter output. The intake and mill emptied, and the secondary drops stayed in the right chest. Bonus yields vary.

A separate two-ore test checked the line with smelter extraction disabled. Two ingots filled the output, one tin dust waited in the smelter and the other two iron dust went to the right chest. We added a fourth Big Item Filter to the right chest and enabled the blue output. The line recovered both iron dust automatically. The drawers went from 15 iron and 2 tin to 19 iron and 3 tin. Nickel stayed at 2.

With all four filters enabled, four more iron ore raised the iron drawer from 19 to 27 ingots. Both chests and both machine inventories were clear of materials. Each machine recharged to 500,000 FE. The intake lever was off at the end of the run.

## West ME ore orders

Request **Tin Ingot**, **Gold Ingot** or **Nickel Ingot** at an ME terminal. Each processing pattern takes one ore for two ingots. Each of the three single-ore trials returned two ingots through ME. Leave the west intake lever **on** at E3, level −6, S42. Switch it off for maintenance. Both separate batch stations still rest off. Keep the quarry crate disconnected.

The [meOrders section of the layout](layout.json) gives the exact cable positions, return settings and patterns in slot order. Fit a 117-slot Small Storage Crate at E4, level −6, S43. Fit a full ME Interface immediately above it. The crate opens from the south beneath the interface.

1. Run six Dense Smart segments from the south tunnel face at E4, level −1, S19. Start one block south, then go west to W1. Verify nine channels along that run. One goes up to the hub drawer and eight go down to the Works. Feed future machines from a separate branch or extend the dense cable.
2. Add seven Fluix Glass Cables from E3, level −1, S40. Go south twice, down four times and east once. Verify the ore drawer bus, both crusher buses and the farm terminal after the change.
3. Route the finished ingots back into the interface through its east side. Set the west face of the adjacent item conduit to **insert only**, blue, priority +1. Disable the connection below it toward the mill. Keep the drawer controller as the fallback and keep its storage bus on Extract Only.
4. Confirm each test order consumes one ore, delivers two ingots and releases the CPU. If an order stalls, check that blue reaches the interface before issuing another order. A drawer increase alone cannot confirm delivery to the crafting CPU.

The original branch has 35 item and 30 energy links before the interface return. An insulated MV line enters the east riser at E16, level −3, S39 from a west-facing connector. It feeds both machines. The final five conduit segments to storage carry items only. Leave these runs bare.

The wall has 13 compacting drawers and two single drawers for mill byproducts. The framed Drawer Controller faces west. Its top connects to the item branch. The [storage cable plan](storage-spur.json) uses 42 Fluix Glass Cables and one channel. Start at the existing cable at W9, level −3, S42. Count each bend once. Leave the first new cable out until the bus is set to **Extract Only**. Run the cable between the two ceiling lights and down behind the drawers. Mount the bus on the west face of the final cable core and check its settings before placing the controller.

| Lane | Connection |
|---|---|
| S38 | North-facing smelter at E5 |
| S39 | Back of smelter, shared Ender IO item and energy lines |
| S40–41 | Two clear blocks across and three high, walkable from either end |
| S42 | Back of mill, shared item and energy lines |
| S43 | South-facing intake at E4, mill at E5 and byproduct chest at E6 |

### Arches above the service aisle

[Block positions](aisle-arches.json) · [Java structure](aisle-arches.nbt)

![Overhead pattern and eastward view](aisle-arches.svg)

Face east between the mill and furnace. Three silver crossbeams line up with the paired lamps over the machine fronts. Two rails join the beams above the conduits. Both switches are accessible from the aisle.

Start the template at E5, level −4, S39. Put a blue Tyrian bracket on the inner face of each of the six lamps. Set a second blue block above each bracket. Bridge the center of each arch with two silver blocks. Join neighboring arches along each side with steel-framed glass, silver, then steel-framed glass.

Use 12 blue Tyrian, 10 silver Tyrian and 8 steel-framed glass. Leave the gap above each beam clear for the AE cable. Stop at E13 before the east conduit riser. Both lanes measured 11–14 at foot level after installation.

## East wall

![Two byproduct drawers above the controller, ten assigned metal drawers and three spare drawers](east-wall.svg)

Use the Hand Framing Tool on all 15 drawers. Set blue Tyrian sides, graphite trim and silver fronts. Reverse blue and silver on the controller so it stands out above iron. These materials belong to the drawer blocks themselves. Leave the overhead conduit exposed and the aisle clear. Use no covers or facades.

The [wall plan](east-wall.json) lists the trim, drawer assignments and both smelter filters. Use the opening in the center to fit the bus before placing the controller. Keep all 15 drawers locked and voiding disabled. Count ingots once, since the block and nugget views show the same stock.

Read the bottom row from left to right while facing east. Copper and gold mark the ends. Iron sits below the blue controller, flanked by tin and nickel. Osmium, aluminum and platinum sit in the three upper drawers to the right. Keep the upper left three locked and empty.

### Byproduct drawers

The two silver drawers between the lamps share the conduit over the controller. Both open west. Keep the blue connection pointing down into the controller for ingots.

| Position at E18, level −4 | Drawer contents | Conduit face | Insert |
|---|---|---|---|
| S39 | Thermal cinnabar | North | Brown +1 |
| S41 | Cobblestone | South | Brown +1 |

Replace the two graphite blocks at S39 and S41 with full-depth **1×1 Framed Drawers**. Turn the empty drawers from above with a Crescent Hammer until they face west. Apply the finish before inserting a sample. An unfinished drawer ignores the click and a placeable sample can land in the aisle.

With all intakes off, insert a single sample in each drawer, lock it, then check its icon and 2,048-item capacity. Leave extraction and voiding disabled. Set both ports to insert only and reopen each connection to verify the settings. The existing ME Storage Bus serves both drawers.

The first recorded recovery batch sent **8 nickel ingots** and **1 cobblestone** to their respective drawers from three nickel ore. The right chest stayed empty. The cinnabar drawer retained its sample. Bonus drops vary.

## Ore routing

| Ore | Possible extra drops | Main drawer |
|---|---|---|
| Copper | Gold | Lower S37 |
| Silver | Lead | Lower S38 |
| Tin | Iron | Lower S39 |
| Iron | Tin and nickel | Lower S40 |
| Nickel | Platinum and cobblestone | Lower S41 |
| Lead | Silver | Lower S42 |
| Gold | Cinnabar | Lower S43 |
| Osmium | More osmium and cobblestone | Upper S41 |
| Aluminum | Iron | Upper S42 |

Keep the Alloy Smelter in **Furnace only** mode. Use the same ten exact dust IDs on both brown filters. The blue filter passes the corresponding ten ingots. Platinum from nickel goes to upper S43.

Check the right chest for overflow when a drawer is full. Use the collected cinnabar at the induction smelter. The recovery filter only retries listed dusts. Check that the brown route clears before adding more ore. The quarry receiver has its own crate and the two intakes are separate.

![Four filters and the return path for blocked dust](flow.svg)

For the first tin run, we fitted a Soularium Grinding Ball in the right slot of the empty SAG Mill. Eight tin ore produced 16 tin ingots and one iron ingot. The ball had 54.4% life left. Both chests emptied and both machines returned to 500,000 FE. The lever was off at the end. Bonus yields vary.

Use exact item IDs and metadata on all four filters. The extraction filter on the right chest matches the smelter input. This allows the chest to retry a blocked dust without sending it through the mill again. The first ME check covered the three original drawers. Temporarily removing the controller dropped the tin count by three ingots and nickel by two. Replacing it restored both counts.

### Four-ore trials

Each row is a separate batch of four. The counts are changes at the drawers. The initial ingot in each new drawer is excluded. Both chests emptied, both machines recharged to 500,000 FE, and the lever returned to off after each batch.

| Ore | Main ingots | Bonus ingots |
|---|---:|---:|
| Copper | 8 copper | 2 gold |
| Silver | 8 silver | 3 lead |
| Lead | 8 lead | 1 silver |

For copper, take rich slag and copper ore to the induction smelter when available. The ten-ore test there used ten rich slag and produced 30 copper ingots and nine ordinary slag. Restore the regular iron feed after clearing both outputs.

## Upper drawer trials before byproduct routing

The intake was switched off after each batch. The mill and smelter each returned to 500,000 FE. Results include random extras and exclude the ingots used to assign the drawers.

| Batch | Drawer increases | Right chest |
|---|---|---|
| 4 aluminum ore | 2 iron, 8 aluminum | Empty |
| 4 osmium ore | 12 osmium | 1 cobblestone |
| 3 gold ore | 6 gold | 1 cinnabar |
| 3 nickel ore | 8 nickel | 2 cobblestone |

The iron drawer fell by 2 during the osmium test. This separate stock change is excluded from the table.

Nickel produced no bonus platinum in this batch. With the intake off, we put two pulverized platinum in the right chest. The chest emptied, the furnace recharged, and upper S43 went from one to three ingots.

When cinnabar is available, check the [induction smelter](../aster-foundry/) before milling copper or nickel. A separate batch of 14 copper ore and 14 cinnabar produced 42 copper and 14 gold. Restore the iron feed after that batch.

## Rebuilding the line

Fit 35 Item Conduits. Add Energy Conduits to the 30 positions marked for both. Rise at E15 to level −3 to cross the service aisle. Carry the item branch east over the walk and descend onto the top of the Drawer Controller. Leave all faces bare. The 13 compacting drawer positions surround the controller on the east wall. Install and lock one drawer per tested product. Put a single extract-only ME Storage Bus behind the controller.

1. Use green from the intake to the mill. Enable extraction by lever. Fit a large item filter and allow one tested ore at a time.
2. Use brown from the mill to the smelter. Prioritize the smelter for approved dusts. Set the smelter to +1 and leave the byproduct chest at 0 so every other drop has a destination. Set the right chest to insert and extract on brown. Fit its extraction filter with the same ten dust IDs as the smelter input. The locked pair takes cinnabar and cobblestone first. Full drawers and unassigned drops fall back to the chest. Keep green separate.
3. Use blue for finished ingots. Prioritize the ME Interface and retain the drawer controller for overflow. Keep the raw quarry feed off while testing. Verify a full drawer stalls cleanly and the chest cannot feed back.
4. Check one complete batch against [Daybreak records](../hub-service-walk/thermal/). Keep coal ore on the existing Crusher route. Test gems separately and divert them around the furnace before admitting them. Leave unfamiliar ores in the buffer.
5. Check the energy bank before and after a loaded run with the other workshops active. Add the next pair only if reserves recover between runs.

## Expansion

Reserve S47 through S61. The S47 rail is the movable boundary. Build and light the southern floor and outer guard before opening it. Retain the junction stripe and mirror the service walk when adding more bays.
