# Thermal processing room

**Daybreak** · Automatic dust and Farming Station parts · Revision 21

From the ME hatch, follow [Twin Lights](../twin-lights/) south toward the XP room. The entrance sits between the two northern Aqua lamps on the left. Count east, up and south from the center floor tile in [Aster Hall](../../me-hub/).

![Plan view of the two machine rows, lit deck, side rails and west entrance](room.svg)

[Block positions, station assignments, service routes and pack recipes](layout.json)

## Direct stair from the hub

Stand beside the giant chest at E5 S13 or S14. Walk east down the white quartz steps between the lamps. Turn left on the lit landing and continue north to S10. The inside lane ends at E10 and the outside lane at E11. Both have been walked up and down without jumping. The west entrance and Hatch A remain available.

[Placement and removal plan](shortcut.json) · [Java 1.12.2 structure](shortcut.nbt)

Align the structure at E6, level −6, S11. The diagram uses hub coordinates. The structure includes 31 solid blocks and stairs. Handle removals, the MV relay and its two insulated leads separately. Mount the relay under the two graphite blocks at E7 S15. Its leads run north to S12 and east to E10 S15. Check that a machine recharges before closing the ceiling.

Keep the two blocks below the landing and last south-facing steps free for machine access. Walk around the stair foot at E10–11 S11–12 and the trapdoor at E17 S10. The shortcut supersedes the original ceiling and floor tiles at the twelve removal positions.

## Installed deck

The 11 × 13 deck sits one block below the service walk. Three black granite stairs rise west toward the two Aqua lamps. The lower floor keeps the center aisle clear of the overhead power wires.

[Java 1.12.2 structure](structure.nbt) · Align its northwest bottom corner at E7, level −7, S6. It contains the 143 floor tiles, 41 guard blocks, three stairs and one graphite support beneath the old rail at E7 S16. The structure omits machines and wiring.

The deck and guard use 83 graphite, 49 silver and 36 blue Tyrian blocks, 17 Neon lights and three black granite stairs. Apply this revision after Twin Lights. Remove the three old graphite blocks at E7, level −5, S11–13 only after the new guard and steps are in place. Keep the relay support and both lamps.

The middle landing at E7 S12 has two blocks of headroom beneath the MV relay. Walk through without jumping. The other 104 walking positions have at least three blocks of headroom. Before the frame was added, block light ranged from 10 to 14. Keep the three entrance lanes open when adding machinery.

## Daybreak

![East face and side elevations with block counts](frame.svg)

[Frame coordinates](frame.json) · [Java 1.12.2 frame](frame.nbt)

Apply the frame after the deck. The structure starts at E9, level −5, S6 relative to the hub floor. Its 69 blocks sit above the guard. Both side beams start under the hub and join the outer span. Ten Neon lights pick out the two side openings, the posts and the line above the sunrise view.

The center opening looks east across seven columns, S9–15. Keep three clear blocks above the rail through that opening. On the north side, the MV wire passes under the top beam. Leave its diagonal route clear and preserve the fuel connection at E12 S6.

Before the canopy went in, the 105 walking positions measured 10–14 block light. The 22 exposed upper faces measured 10–14.

### Access below Daybreak

The [service deck](meter.md#service-deck) is installed below the north row. Use the hatch next to the east return. Power the stop lever below the west intake before feeding manual batches.

## Elemental powders

![Four drawer columns facing the aisle and their hidden pipes, viewed looking south](powder.svg)

[Installed blocks, recipes, machine sides and ME connections](powder.json) · [South deck](south-service.json)

All four powders are available at the ME terminal. The storage bus on the framed controller is set to **Extract Only** with no cards or filters. The drawers remember their assignments when empty. All eight are locked and none voids excess items.

### Refill from the aisle

Descend through the lower service hatch and face south. Right-click the appropriate top drawer with the supply. The machine may pull the entire deposit immediately. The E16 output holds 256 Blaze Powder. The other bottom drawers each hold 64 powder, with additional space inside the machines.

| From the left | Upper drawer | Refill method | First batch added to ME |
| --- | --- | --- | --- |
| E16 · Blaze | Sulfur | Orange conduit from E9 | 8 sulfur gave 4 powder |
| E14 · Blitz | Niter | Hand load | 16 niter gave 8 powder |
| E12 · Basalz | Pulverized obsidian | [ME on request](#basalz-on-request) | 16 dust gave 8 powder |
| E10 · Blizz | Snowballs | Glacial Precipitator and Unending Bowl | 22 powder observed and still rising |

### Basalz on request

Order Basalz Powder at any ME terminal. ME grinds obsidian, which it makes from cobblestone, and sends two Pulverized Obsidian per powder to the E12 transposer. One Tier VIII panel needs about 190 powder. Each powder also takes 200 mB of XP.

1. Place an ME Interface at E11, level −11, S16. It touches the west side of the Basalz transposer. The Blizz transposer on its other side must be closed on that face.
2. Add ME Conduits to the bundles at E11, E10 and E9 on S17, level −11. Join them to the Reconstructor's ME Interface at E8. That branch had five free channels. The cable above the drawers looks closer, but its supply line is full.
3. Set the transposer's west side to input and output. Close its bottom side so finished powder leaves through the interface. The upper drawer still works for hand loading.
4. Load the pattern **2 Pulverized Obsidian → 1 Basalz Powder** and set the interface priority to **10**. At equal priority ME chose the finite Basalz Rods in the crusher.

The first order for eight took four obsidian and returned eight powder. A Basic transposer needs 40 seconds per powder. One Auxiliary Reception Coil fills its only slot and brings that to 22 seconds.

### Experience bottles on request

Order Bottle o’ Enchanting at any ME terminal. The Basalz transposer fills them too: one Glass Bottle and 250 mB of XP make one bottle. Add the pattern **1 Glass Bottle → 1 Bottle o’ Enchanting** to the same ME Interface, in the second slot. A test order for four arrived within twelve seconds. Bottles and Basalz take turns, because the transposer holds one kind of item at a time. One Solidified Experience melts into 160 mB, so 100 bottles take about 157 pieces.

**All powders now run on melted XP.** The mob farm fills its tank too slowly for a panel order, and it stops when nobody is near. The Magma Crucible that feeds Blaze Powder now supplies Blizz, Blitz and Basalz as well. One Solidified Experience melts into 160 mB, so a panel's 190 powder takes 238 pieces. Keep about 2,048 in the drawer above the crucible.

1. Turn off the XP pipe's connection to the farm at E16, level −11, S17, on the east face.
2. Order enough Basalz Powder to empty the old XP out of the pipe and that transposer. The two kinds of XP do not mix. The Blizz and Blitz machines switch by themselves once their old XP runs out.
3. Click the pipe's Fluid Conduit three times quickly with an empty bucket. A conduit does not join a line that still remembers another fluid.
4. Place three Fluid Conduits at level −12: E16 S17, E17 S17 and E17 S16. Place the one under the crucible last. The crucible's bottom side is its output.

The first test after the switch returned eight Basalz Powder at the usual 22 seconds each. Do not connect the farm again without emptying the pipe first.

**E16 sulfur feed.** Yellow still delivers sulfur from the fuel line to the E9 drawer. Orange extracts from the east side of that drawer and runs east in the same bundles along S7 at level −6. At E16, descend to −8 and turn south to S15. Go east to E17, descend to −10 at S15, then move south to S16. Insert west into the top drawer at E16. It holds 64 sulfur and has no void upgrade. This extension uses no extra ME channel.

**Blaze now has its own XP supply.** At E18, level −10, S16, lock the drawer to Solidified Experience and leave void off. The adjacent Item Conduit at E17 shares the orange sulfur route. Extract east on white with redstone ignored and insert down on white into the Magma Crucible. Keep the west sulfur route orange. Power the crucible from E18 at level −11, S17 and S16. It feeds XP west into the E16 Fluid Transposer. The running line had 933 Solidified Experience in reserve and a full output drawer of 256 Blaze Powder.

The original rear supply is shown below. If any powder stalls, check the crucible and its drawer first. Each transposer needs two items from the top and 200 mB of XP. The mob farm now fills only the XP bottler. The west water line and the XP line have an air gap at E10, level −10, S17.

### Service connections

1. Follow the 15 Fluix cables from E12, level −9, S9. The route goes south one block, east one, then south to the controller. Keep E13 S9 clear so the cable stays separate from the dust controls.
2. The downward bus shares the cable at E13, level −9, S16. The controller is one block below it. Verify all eight locks and item types before reconnecting after service.
3. Follow the remaining seven cables east and behind the row. The fluid tunnel faces west into the XP pipe at E16, level −11, S17. Preserve the overflow drain at the source.
4. Share seven Ender IO bundles along S17 at level −11 from E10 through E16. Each contains both a Fluid Conduit and an Energy Conduit. Extract liquid XP on the east face of E16 with redstone ignored. Set the four north faces at E10, E12, E14 and E16 to insert only.
5. Feed power from above at E11 and E15. Keep the level below free for access. When replacing a drawer, copy the dark igneous stone and bone trim and keep the one-stack limits on E10, E12 and E14. At E16 the one-stack limit belongs on the upper drawer.
6. At E10, level −9, S17, place one Fluid Conduit under the Unending Bowl. Set the top to extract with redstone ignored and the north face to insert only. Leave the block below empty to separate water from XP. The line held 500 mB of water with the snow machine full at 8,000 mB.

## Canopy

![Daybreak ceiling plan viewed from above, with lamp positions and block counts](canopy.svg)

[Canopy coordinates](canopy.json) · [Java 1.12.2 canopy](canopy.nbt)

Start at E9, level −1, S7. The inset fills the space between the Daybreak beams. Its 99 blocks leave five clear levels over the deck. The silver field reflects the floor pattern, with four lamps on the E11 and E15 axes and a fifth directly over the center aisle. Stand under the center lamp and look east to check the open view.

Block light ranged from 10 to 14 across all 105 walking positions and 68 exposed upper faces. Keep the wire beneath the north beam clear.

## Processing

ME automatically requests more below 512 dust. For a manual batch, power the stop lever on the service deck and put **6 coal and 2 bitumen** in the west chest. Collect **Energized Dark Dust** at any ME terminal. The locked east drawer buffers finished dust during network interruptions. The two ingredients can go in together. Process oil sand or shale separately. The line needs ordinary coal, and the Crucible must receive only pulverized coal.

Six coal give 600 mB liquid coal. Three runs of the first still yield 300 mB refined oil. Two runs of the second give 200 mB refined fuel, enough for two fills. Each first-stage run has a 75% chance of yielding tar, so the number of finished pieces varies. Leftover fuel, ingots or tar can carry over between runs.

A full automatic run with 48 coal and 16 bitumen raised ME stock from 29 to 45 dust. All 16 pieces arrived within seven minutes. A second order of the same size raised stock from 45 to 61. There were 311 coal and 96 bitumen left after that run. Batch times can vary.

[Automatic restock controls and tests](meter.md) · Keep at least 28 coal and 9 bitumen available for the intake to start.

### Taking ingots

For a chassis or a small batch of Dark Steel, take up to **eight Energized Dark Ingots** from the locked oak drawer behind the Fluid Transposer. It faces north at E14 S7, level −5. Approach from the west end of the north walk. Keep the drawer locked when empty.

A Limited Item Filter on the upper connection of the item conduit below limits the drawer to eight. The drawer refills the next time the line runs. Taking ingots alone does not trigger a batch. The ME level emitter watches dust. If the drawer holds six, the next two ingots refill it. The rest go to the finishing mill.

To reproduce the test, start with one ingot in the drawer, pause automatic feed and stop the finishing mill. With 24 coal and eight bitumen, seven ingots went to the drawer and one reached the mill. We took the last ingot and restored both controls.

### Larger ingot orders

The upper Pulverizer at E16 normally ignores redstone. To collect ingots, power the stop lever and wait for the line to clear. Set **only the upper Pulverizer** to High with no signal. Load the west chest as usual. Take the energized dark ingots from the upper machine’s input slot. Set its redstone tab back to **Ignored** and reopen it to confirm. Leave the lower Pulverizer at E10 running. Release the lever when finished.

The test batch of 24 coal and 8 bitumen supplied eight ingots. That test preceded the ME connection. A second test with 48 coal and 16 bitumen delivered 16 ingots. We restored automatic dust production after each run. Tar yields vary across batches.

### Checking the intermediate ingots

If the questbook needs to see plain Dark Ingots, pause the **E14 Fluid Transposer** on High as well as the upper E16 Pulverizer before loading the batch. Leave both unpowered by redstone. Wait until at least four ingots reach the Transposer input. Take the stack, check the questbook, then return the stack to the same input. Switch E14 back to **Ignored**. Take the energized ingots from E16 when ready and restore **Ignored** there too.

In a second test, four Dark Ingots registered in the questbook and went back into the Transposer. The full batch yielded eight Energized Dark Ingots. Both machines resumed normal operation. Check both redstone tabs before leaving.

### North row

Stand in the center aisle facing north. The machines face south at S8, level −6. The final Pulverizer sits one level higher. Use the [layout file](layout.json) for all six port indices and both power spans.

| East | Station | West | North | East port |
| --- | --- | --- | --- | --- |
| 9 | Intake chest | — | Bitumen extraction | Coal pickup |
| 10 | Pulverizer | Input | Secondary output | Primary output |
| 11 | Magma Crucible | Input | Off | All outputs |
| 12 | Fractionating Still I | Input | Secondary output | Primary output |
| 13 | Fractionating Still II | Input | Secondary output | Primary output |
| 14 | Fluid Transposer | Input | Primary output | Input |
| 15 | Induction Smelter | Primary output | Input | Primary output |
| 16 | Locked birch drawer | Reject plain ingots | Accept surplus tar | — |
| 16 upper | Finishing Pulverizer | Off | Input | Off |

Only the coal Pulverizer has automatic input enabled. Enable automatic output on all machines. The finishing mill sends its primary output **down**. Leave other vertical faces and all fronts off.

### Wiring and routing

The entrance relay feeds the ceiling relay at E10 S9, level −2. Drop one insulated MV span to a connector at **E12 S7, level −5**, on top of the conduit behind the first Still. Leave the tops of all six machines clear.

Add Energy Conduits to the item bundles behind the six machines at E10 through E15, level −6. Continue east under the finishing mill’s input, then rise one block at E16. All seven machines receive power from the north. The lower E16 bend and the chest at E9 have no external power connections. At rest, expect 40,000 RF in the Crucible and 20,000 RF in each of the other six machines.

Run eight Ender IO item conduits across S7 at level −6, E9 through E16. Rise one block at E16 for the ninth segment. All faces in the table are on the conduits. Use **Always Active** for every extract, with no speed upgrades. Disable only the item connection on the south face at E11 so the Crucible receives only pulverized coal from its neighbor.

| Channel | Extract south | Insert first · priority 1 | Insert at priority 0 |
| --- | --- | --- | --- |
| Green | E9 chest with bitumen allowlist, E12 tar | E15 south into the smelter | E16 south into locked tar storage |
| Yellow | E10 and E13 sulfur | — | E9 up into the locked sulfur drawer |
| Blue | E14 energized ingots | E14 up into the oak drawer | E16 at level −5 south into the finishing mill |

The birch drawer at **E9 S7, level −5** holds 1,024 sulfur above an empty locked slot. Keep both slots locked and the Void Upgrade installed. It discards new overflow so sulfur from E10 and Still II can always leave the machines. If refined fuel stops, check the sulfur slot in Still II and the yellow conduit under the drawer before adding coal.

Fit a Basic Item Filter to the chest extract. Use Limited Item Filters on both priority 1 inserts. Set the smelter to **16 bitumen and 16 tar** with flux lock off. Limit the oak drawer to **8 energized ingots**. Keep both east drawer slots locked with dust above tar. The Transposer takes 100 mB of refined fuel per ingot and the finishing mill takes 2,000 RF per dust.

A batch of **30 coal and 10 bitumen** filled the reserve from five to eight, produced seven dust and brought ME to 72 dust. The smelter stopped at 16 tar and the rest reached storage. Automatic feed is on.

### ME return

Three outputs at **E14 S4, level −1** share the main controller input frequency. The north cable passes over the capacitor and turns south at E17. The east output rises directly into the terminal. The south output feeds Daybreak.

| Output | Equipment | Active channels | Spare |
| --- | --- | ---: | ---: |
| North | Two machine imports, vault storage, XP tunnel, iron ingot import and sand export | 6 | 2 reserved for iron |
| East | Foundry terminal | 1 | 7 |
| South | Dust import, feed controls, powder storage, XP tunnel and crafting terminal | 8 | 0 |

Keep **both anchors** on E15 S4 at level −1, facing north and south. Leave E16 S4 and E17 S5 open at this level. A solid graphite Tyrian block at E16 S4 on floor level replaces the old cable. Joining across these gaps would connect separate outputs. Use the terminal branch for future local tools.

Follow the [twelve Fluix cable positions](layout.json) to E17 S8, level −6. The last cable shares its block with the west-facing import bus on the drawer’s east side. Set the bus to ignore redstone. The export bus, three level emitters, powder storage bus and XP tunnel use six more channels.

Fit the ME Crafting Terminal to the **south face at E17 S8, level −5**, one block above the import bus. Access it from the central aisle at S10. The vertical cable carries eight channels above the terminal and seven below. The south branch is full. Use the east branch for future connections.

After maintenance, verify both terminals open, the vault contributes arrows and gunpowder, and the dust feeder starts below 512. Keep the riser accessible without covers or facades.

### Signs and access

Hang five Tyrian blocks under the canopy at level −2 on S8. Use blue at E11, E13 and E15, with silver between them. Mount three signs on the south faces at S9. Keep the space beneath them clear for the wire.

| West · E11 | Center · E13 | East · E15 |
| --- | --- | --- |
| AUTO FEED | DAYBREAK | ME PICKUP |
| - - - + - - - | - - - + - - - | - - - + - - - |
| Coal + Bitumen | Restocks below | Energized |
| Keep clear | 512 dust | Dark Dust |

Use the ME terminal for dust. The west chest receives metered ingredients automatically. The [manual batch instructions](meter.md) explain how to pause the feeder before loading the chest.

### South row

Facing south from the aisle, the station numbers decrease from left to right. The signs face north on S15 at level −2. Extend the existing display support at S16 with two blue Tyrian blocks at E11 and E15. Leave the E10 power lead and the stair clear. All 23 nearby wire paths matched after installation.

| Left · E15 | Center · E13 | Right · E11 |
| --- | --- | --- |
| MILLING | ASSEMBLY | ALLOYS |
| - - - + - - - | - - - + - - - | - - - + - - - |
| 14 SAG Mill | 12 Splicer | 9-10 Smelters |
| 15 Pulverizer | 13 Infuser | 11 Soul Binder |

The **Alloy Smelter** at E10, level −6, S16 faces north into the aisle. The Octadic Capacitor holds 500,000 RF. A test with gold, redstone and glowstone produced Energetic Alloy in **3.54–3.69 seconds** from the last input click. Wait for the machine to charge after changing capacitors.

Earlier tests used a different recipe. One Steel Ingot and one Silicon produced one Electrical Steel Ingot in 6.2 seconds with a Double-Layer Capacitor and 17.1 seconds with a Basic Capacitor.

For the upgrade, let the original Simple Alloy Smelter finish and empty all four slots. Recover it with a pickaxe. Leave the conduit behind the smelter in place. Craft the new machine using the pattern below. The recovered smelter may retain its charge and stay separate from the new one in your inventory.

| Left | Center | Right |
| --- | --- | --- |
| Steel Plate | Steel Plate | Steel Plate |
| Simple Alloy Smelter | Industrial Machine Chassis | Simple Alloy Smelter |
| Dark Bimetal Gear | Electrical Steel Ingot | Dark Bimetal Gear |

Use the metal press for the plates. For the SAG Mill, replace both smelters in the middle row with Simple SAG Mills.

#### Power from the rear

Leave the machine tops clear. The entrance relay feeds a second relay at E7 S15, level −3. Continue to the ceiling relay at E10 S15, level −2, then down to the connector at E11 S17, level −4. Use insulated MV wire for all three spans. See [southPower](layout.json) for the measured paths.

Use the existing Basic Universal Cable behind the **Soul Binder** as the junction. This cable also feeds the workshop below. At level −6 run Ender IO Energy Conduits west to E9 and east to E14 along S17. The Binder holds 100,000 RF with a Basic Capacitor.

At E13 rise two blocks to the Works display controller. From the middle of this rise go east at level −5 to E17, then drop one block behind the charger. Leave both chests accessible. The Pulverizer takes power from underneath.

Hang the display controller at E13 S16, level −4. For its ceiling mount, fit three Tyrian blocks across E12 through E14 at level −2. Use a blue center and graphite ends. Place one matching gold glowstone tile between the blue block and controller. Keep the controller’s south port accessible.

The first run on the new feed turned six iron ingots and six Ender Pearls into six Pulsating Iron ingots at E9 in 19.47 seconds. The smelter held 500,000 FE at the final check.

#### Soul Sand and Soularium

Use the lower Atomic Reconstructor with its standard lens and a clear pad. Test one ordinary sand first. Restore the lever, collect the Soul Sand and check that the buffer recharges. A second batch of 15 gave 16 Soul Sand in total, with the buffer returning to 8 million FE after each batch.

For Soularium, feed matching counts of gold ingots and Soul Sand into an idle Alloy Smelter. E10 produced eight ingots in 26.6 seconds with the Octadic Capacitor. Check both input slots and collect the output before leaving the bench.

#### Machine settings

The next three machines face north into the aisle.

| Bay | Machine | Setup | Verified output |
| --- | --- | --- | --- |
| E12 | Slice'N'Splice | Basic Capacitor, Dark Axe and Dark Shears. Full charge of 100,000 RF | Two Z-Logic Controllers in two cycles |
| E13 | Metallurgic Infuser | Leave empty between charges. Eight Speed Upgrades and eight Energy Upgrades | Eight Refined Obsidian Dust |
| E14 | SAG Mill | Octadic Capacitor, 500,000 FE capacity | Coal to Pulverized Coal in 1.10–1.25 seconds from the last input click |

At E12, place **one item in each slot**. The top row takes Soularium, a Zombie Head and Soularium. The bottom row takes Silicon, Redstone and Silicon. Leave both tools in the machine.

At E13, one Compressed Diamond supplies enough infusion for eight Pulverized Obsidian. Take the dust to MEK04, the Osmium Compressor. Eight dust and eight Osmium Ingots produced eight Refined Obsidian Ingots. Keeping diamond separate lets the steel line keep its carbon.

The [Grains of Infinity station](infinity.md) beside lift B supplies the machine chassis and bimetal gears. Its timer runs independently of the power grid.

The E14 cable connects west to the one over the Infuser. The [upgrade pattern](#south-row) matches E10.

E13 runs at **20 ticks per item**. For eight Enriched Alloy, load one Compressed Redstone and eight Iron Ingots. Collect all eight alloys and verify the redstone charge is empty before switching to diamond.

| Speed Upgrades | Ticks per item | Eight alloys including loading and collection |
| ---: | ---: | ---: |
| 2 | 112 | 51.51–52.56 s |
| 4 | 63 | 31.92 s |
| 6 | 35 | 20.77 s |
| 8 | 20 | 16.21 s |

**Reinforced and Atomic Alloy at E13**

Prepare compressed ingredients in the MEK 01 Enrichment Chamber. Each supplies 80 infusion units. The recipes use 10 units per alloy. For a smaller order, use one compressed ingredient for eight pieces.

| Charge | Material | Collect | Time including loading and collection |
| --- | --- | --- | ---: |
| 2 Compressed Diamond | 16 Enriched Alloy | 16 Reinforced Alloy | 20.16 s |
| 2 Compressed Obsidian | 16 Reinforced Alloy | 16 Atomic Alloy | 19.56 s |

For the second row, compress two **Refined Obsidian Dust** in MEK 01. Collect the first batch and wait for the infusion gauge to reach zero before changing materials. Both runs finished with all four slots clear and 200,000 J stored.

**SAG Mill at E14**

For diamond ore, load a **Soularium Grinding Ball** in the right slot and the ore in the top slot. Check the wear gauge first. The ball leaves its slot when it starts working. Our earlier Basic Capacitor test yielded 32 diamonds and one pulverized coal from 12 ore in 91 seconds. With a Double-Layer Capacitor, four more ore yielded 11 diamonds in 11.4 seconds. That batch used the same grinding ball, taking it from 32% to 9.3% remaining. Bonus drops vary. The previous Simple mill took about 13 seconds for a single ore and gave two diamonds.

For coal ore, use the west Crusher for four ordinary coal per block. The SAG recipe gives only three ordinary coal, plus possible byproducts.

The **Alloy Smelters at E9 and E10** each hold 500,000 RF with an Octadic Capacitor. Use them in parallel. For example, run Electrical Steel at E9 and Vibrant Alloy at E10. Both face north and draw power from the rear conduits.

**Collect E9 orders from the chest above the machine.** Reach below the sign from the north aisle. Keep the top on Push and all other faces on None. The adjacent Thermal furnace has its east output disabled so it cannot mix products into this chest. Leave E10 manual and collect from its output slot.

The first test sent one Conductive Iron to the first chest slot from one iron ingot and one redstone. Empty the chest before each new order.

| Job | Inputs | Output | Time from final input |
| --- | --- | --- | --- |
| E9 | 1 Steel Ingot and 1 Silicon | 1 Electrical Steel Ingot | 4.33 s |
| E10 | 4 Energetic Alloy Ingots and 4 Ender Pearls | 4 Vibrant Alloy Ingots | 14.68 s |

The same Electrical Steel recipe at E9 took 6.25 seconds with a Double-Layer Capacitor and 17.51 seconds with a Basic Capacitor. The two jobs above were timed separately.

The **Pulverizer at E15** has a chest behind it at S17. At level −8 branch one Basic Universal Cable north from the powder workshop supply to E15 S16. Replace the silver floor tile directly under the machine with an Energy Conduit at level −7. Keep the adjacent aisle tile solid. The north-facing chest at E16 sits on a west-facing hopper that feeds the Pulverizer. Keep the service lanes below clear. The deck, frame and canopy structures contain architecture only.

### Organic dyes for a Soul Machine Chassis

For a wood-based batch, smelt 26 birch logs in MEK 03. Reserve two charcoal for black dye and grind the other 24. The E14 SAG Mill takes both blocks and loose charcoal. For a larger order, compact nine charcoal per block first.

| E14 test without a grinding ball | Recovered | Elapsed |
| --- | --- | ---: |
| 6 blocks of charcoal | 54 pulverized charcoal | 6.27 s |
| 1 lapis block | 9 crushed lapis | 3.03 s |
| 30 loose Nether Quartz | 35 Nether Quartz Dust | 25.47 s |

These times include input transfer and the final idle check. The extra quartz dust varies. Keep 16 dust and 4 crushed lapis per chassis.

Run each color separately in the south Alloy Smelter at E10. Empty the output between colors. These batches made enough for one chassis.

| Organic dye | Pulverized charcoal | Slimeballs | Third ingredient | Output |
| --- | ---: | ---: | --- | ---: |
| Black | 12 | 2 | 2 charcoal | 4 |
| Green | 4 | 2 | 4 cactus green | 4 |
| Brown | 8 | 4 | 8 cocoa beans | 8 |

For a batch with fewer slimeballs, use four [ranch eggs](../farming/ranch.md#egg-house) in place of the two slimeballs in the green recipe. At E10, four cactus green, four eggs and four pulverized charcoal produced four Organic Green Dye. Keep slimeballs for black dye to get two dyes per piece of whole charcoal.

Craft each pattern twice for four portions of each blend. Put Nether Quartz Dust in all four edge slots and Organic Black Dye in the center every time.

* **Industrial Dye Blend** uses Crushed Lapis in the top left and bottom right corners. Fill the other two corners with Organic Green Dye.
* **Soul Attuned Dye Blend** uses Organic Brown Dye in all four corners.


### Eight Grains of Piezallity

Use **two Diamatine Crystals** as the centers. This batch costs 16 pearls, 16 iron ingots and two diamonds. The plain diamond recipe would consume 64 pearls, 64 iron ingots and eight diamonds for the same output.

1. At the lower Reconstructor, check that the floor under the lens is clear. Release the stop lever, drop both diamonds onto the lit tile, step back and watch them convert. Restore the lever and collect both crystals.
2. In either south Alloy Smelter, combine 16 iron ingots and 16 Ender Pearls. The E10 test returned 16 Pulsating Iron in 53 seconds.
3. Surround one Diamatine Crystal with eight Pulsating Iron. Make this grid twice to obtain eight Pulsating Crystals.
4. At E14, mill the eight crystals together. The SAG Mill returned eight Grains of Piezallity. Leave the ball slot free for this recipe.

For an Enhanced Machine Chassis, use the [press batch](../../heavy-machinery/#press-storage) for the starting frame. Apply both dye upgrades in the table below. The next grid takes four End Steel ingots in the corners, four End Steel Bars along the edges and the Soul Machine Chassis in the center.

Make two grids with four grains in the corners, four Nether Quartz Dust on the edges and one Organic Black Dye in the center. Each gives two portions. Use all four portions along the edges of the final grid, with four Melodic Alloy in the corners and the upgraded chassis in the center.

### Farming Station parts

Use the south smelter for Dark Steel. The pack lists 20,000 RF per ingot here and 204,800 RF per ingot in the Arc Furnace. Both take one Energized Dark Ingot, one Steel Ingot and one Refined Obsidian Ingot. The Osmium Compressor makes the Refined Obsidian.

For two Simple Machine Chassis, use two Machine Frames, eight Grains of Infinity and eight Energized Dark Ingots. Place the frame in the center with ingots in the corners and grains on the edges. Craft twice. Upgrade each chassis separately.

| Output | Center | Four corners | Four edges |
| --- | --- | --- | --- |
| Industrial Machine Chassis | Simple Machine Chassis | Dark Steel | Industrial Dye Blend |
| Soul Machine Chassis | Industrial Machine Chassis | Soularium | Soul Attuned Dye Blend |

Keep one Soul Machine Chassis for the Slice'N'Splice and one for the Farming Station. The Soul Binder accepts a Z-Logic Controller and a Soul Vial containing a zombie for the Frank'N'Zombie recipe. It needs four levels of experience and a full basic charge.
