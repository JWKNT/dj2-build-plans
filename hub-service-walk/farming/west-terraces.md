# West terraces

[Block layers and material keys](west-terraces.json) · North farm and timber return, revision 12

The origin is the aubergine Farming Station at crop height. North is up. Each row runs east from the first position in its layer. A dot leaves the cell unassigned. The walking surface sits one block below crop height.

| Area | West to east | North to south | Purpose |
| --- | --- | --- | --- |
| North bed | −7 to 7 | −7 to 7 | Caelic Soil, aubergine for diesel |
| Gallery | −8 to 22 | 9 to 12 | Walk west from the existing timber balcony |
| Plastic shop | −7 to 7 | 14 to 22 | Log placement, latex extraction, processing and smelting |
| South bed | −7 to 7 | 25 to 39 | Timber for the shop and general storage |
| Ranch | 10 to 22 | 25 to 39 | Breeding adults, baby separator and separate collection pen |

### Timber ceiling and acacia feed

Allow for the diagonal MV span beneath the north edge of the timber bed. The relay at **0, −2, 24** feeds the acacia relay at **−7, −2, 31**. The [clearance drawing](timber-wire.json) uses the same station origin as this plan. Check the actual cable sag from below before placing any ceiling trim.

A block at **−2, −2, 25** clipped the wire at its corner and disconnected acacia while both larger beds kept running. Leave that cell open. Check the acacia station itself after any trim work. Confirm both its energy buffer and a new harvest, then check the other two stations.

After the repair the station recharged to 50,000 FE. A newly grown tree was cut and replanted within five seconds. Place the revised trim one block lower and check the wires again after each column.

### Gallery access

Enter from the east end through the balcony. Both lanes now continue through the doorway. Leave east 23, south 10 and 11 clear at heights 0 and 1. The two lane entrances each measured block light 12. Use the southern lane when the northern lane is occupied. Before the branches opened, the gallery matched all 194 planned positions. The lowest measured block light on the two walking lanes was 12. The gallery floor takes 62 Black Granite, 50 Frozen Stone and 12 carved glowstone. One recovered stone block marks the axis opposite the lamp in front of the north bed. The sixteen other stone blocks form posts.

The railings use 36 glass panes between the posts, five more lamps and twelve solid guards. Two guards close the west end. Leave the other ten in place until the connecting floors are ready. Open the three blocks immediately west of the center post on the north side for the Caelic bed. Open the three east of center on the south side for the workshop, and the four further east for the ranch.

The [resin workshop](resin-shop.md) now flanks the main aisle. This three-block strip runs south from the gallery to the timber rim. The western strip carries a glass rail over the timber duct for eight rows and a diorite post in the ninth. Keep the other two lanes clear. The three lamps point toward the timber plot. The eleven rows use 24 Frozen Stone, six carved cobblestone and three lamps. All 33 aisle blocks matched the drawing.

The north rim matches all 64 positions, with a minimum measured block light of 12. Approach the station from the south. Access from the gallery is at the gap immediately west of the middle post. The solid guards in the initial construction layer are temporary. The JSON lists the guards that come out for the farm and workshop. The separate ranch entrance uses the next opening east.

Each 17 × 17 foundation includes 48 granite blocks and 16 lamps on the rim. Reserve one central granite block for the station base, four lamps for the sprinkler positions and another four lamps just north, south, east and west of the station. Keep the station base removable for service connections. The north bed uses 215 spaces for aubergines and keeps the northwest corner for Wildroot. The south bed started with 216 dirt blocks. Replace 12 with granite for the timber aisle described below.

The four inner lamps bring the predicted minimum block light at crop height from 8 to 10 in an unobstructed bed. We checked all 73 permanent foundation blocks in the north bed and measured 10 to 13 over the 216 planting positions at night. The timber foundation also measured a minimum of 10 before trees. Measure again after fitting the machines and irrigation. Each sprinkler needs a solid block underneath at crop height, one above the foundation lamp.

Each Octadic bed fits within a single chunk. Build the granite perimeter first and light the work area. Reset each Aqueous Soil in a single crafting slot to get Elemental Soil. Throw the base soil onto a clear platform above Y90 with open sky to make Caelic. A test tile under the east station reached full growth, reset to age zero and grew again on the same Caelic Soil. The test confirmed both replanting and transfer into the fruit drawer. The old main field supplied the soil for the new north bed. Keep the west grain station live. The former east station now serves the north bed. Its earlier drawing records the original installation.

### Power

Four insulated MV spans feed the north station. The field relay still has both of its earlier links. From there the new line reaches the hanging balcony relay, then the first gallery lamp and the branch lamp at east 0, south 9. The longest span measures 15.56 blocks against a limit of 16. A nine-block wire reaches the connector above the north station. Both stations are charging.

The timber feed branches from the same post. It runs west of the workshop walk to the relay under the north edge of the timber plot. It then reaches the connector under the center. The removable granite under the machine gives way to Basic Universal Cable.

### Fruit return

The north station pushes east into a south-facing birch drawer. The service route starts under the drawer, descends to four below crop height, then heads east to meet the existing duct at east 40. Keep the next row south clear of ducts where a timber support crosses. Fit a Reinforced Servo at the top, allow only aubergines and their seeds, and set it to ignore redstone. The Basic Servo let the seed backlog reach 996. After the swap, the drawer cleared in under two minutes.

The shared access point kept fruit moving while 21 test seeds waited over five minutes. A second Controller Access Point at east 39, down 5, north 8 cleared the test queue. The seed drawer was full and voiding overflow, so this verifies extraction only. Check receiving capacity and fuel use before upsizing the feed.

### Caelic planting

The last survey counted 215 Caelic Soil blocks. All 215 held aubergines in the survey after connecting the tank. The lowest block light over Caelic Soil was 10.

The foundation below runs from north to south. Each row starts at the west rim. Use the [coordinate file](west-terraces.json) for the individual water ducts and sprinkler levels.

```text
LGGGLGGGLGGGLGGGL
GACCCCCCCCCCCCCCG
GCCCCCCCCCCCCCCCG
GCCCCCCCCCCCCCCCG
LCCCLCCCCCCCLCCCL
GCCCCCCCCCCCCCCCG
GCCCCCCCCCCCCCCCG
GCCCCCCCLCCCCCCCG
LCCCCCCLGDCCCCCCL
GCCCCCCCLCCCCCCCG
GCCCCCCCCCCCCCCCG
GCCCCCCCCCCCCCCCG
LCCCLCCCCCCCLCCCL
GCCCCCCCCCCCCCCCG
GCCCCCCCCCCCCCCCG
GCCCCCCCCCCCCCCCG
LGGGLGGGLGGGLGGGL
```

C is Caelic Soil, A is Aqueous Soil, G is Black Granite, L is Neon Glowstone. D is the drawer outlet. Dots are open spaces. Preserve the Wildroot planter above the northwest corner of the growing area.

Check all four seed slots. If the northwest section stays empty, inspect its padlock. Here it held one sugar cane. Unlocking that slot and supplying four aubergine seeds restored planting. The station replenished the slot to eleven seeds in under a minute.

### Irrigation and harvest

Run the clear fluiducts three blocks above crop level. Starting at the southeast sprinkler, follow the eastern row north eight blocks and turn west eight more. Put one short drop above each new sprinkler. Mount each head one above the crops on a Neon Glowstone support. All four held 49 of 50 mB during the test. From the midpoint of the northern pipe, bring three clear ducts south, then descend three blocks to the north face of the Farming Station. Leave the south face free for service. The branch brought the tank to 2,000 of 2,000 mB and cleared the warning. All 39 pipe positions within the rim are in the coordinate file.

With 193 Caelic blocks and the sprinklers running, the station showed 357 crop age resets across 193 distinct planting spaces in 207.8 seconds. This count measures harvest cycles. Check the receiving drawers separately for fruit and seeds. A growing seed queue at the station means the outlet needs attention even when the fruit moves freely.

The north frame sits one block outside the rim and leaves the entire walkway open. The sill repeats three Frozen Stone blocks between Black Granite feet. Extend all five feet upward with two more granite blocks each, then add the Frozen Stone caps and shoulders. Set a Neon Glowstone block over the middle of each window. Fit six Lattice Glass Panes per opening, three across and two high. All 68 blocks matched on inspection.

From inside the bed, facing north, V represents a glass pane and the top row is the lintel.

```text
FFLFFFLFFFLFFFLFF
GVVVGVVVGVVVGVVVG
GVVVGVVVGVVVGVVVG
GFFFGFFFGFFFGFFFG
```

### Earlier trials

The first four plants ran through harvest with the station at 2,500,000 FE. Both southern seed slots refilled from 14 to 16. The longer strips measured at least light 10, and two of the newer plants also cycled. Verify both harvest and replant after each expansion.

The next 16 plants went in within nine seconds. During the following 155 seconds the station harvested and replanted 15 of those 16 at least once. Across the whole bed it completed 42 harvests. At that stage the old field edge had a two-wide chiseled oak walk and 177 aubergines.

When moving a strip, fill each hole with Black Granite or match the adjoining path. Check the absorption hopper below the old field before leaving. A 15-block batch yielded 15 Elemental Soil in one crafting slot, then 15 Caelic Soil after one throw onto the open gallery. An iron builder’s wand on the exposed west face extended the bed by five in one use.

### Timber access

The south foundation was checked against all 289 positions before adding the aisle. From the north rim of the timber plot run two lanes of granite at east 0 and 1 for south 25 through 30. The walkway leaves a clear path to the north-facing output drawer at south 31. The return line occupies one additional dirt position, leaving 203 growing spaces. The birch trial yielded 55 logs. The station should refill saplings internally before exporting excess. Separate logs and saplings in the drawer.

The station at **0, 0, 32** feeds the drawer one block north. Storage Upgrade III raises the log slot to 8,192. Leave the slot capped to stop cutting when the buffer fills. During the full-drawer test, taking three logs restarted harvesting without a redstone signal. After the upgrade, the crew counted 2,600 logs and 136 saplings and confirmed another harvest and replant.

### Timber return to ME

Keep the local drawer for saplings and overflow. Fit a servo on the **west face of the duct immediately east of the drawer**. Allow birch logs only. The 35 new ducts run under the walkway, beside the power connection. Use the reference point at the north Farming Station.

| East | Height | South | Path |
| --- | --- | --- | --- |
| 1 | 0 down to −2 | 31 | Descend through the soil beside the drawer |
| 1 | −2 | 30 to 7 | Run north along the east side of the insulated MV wire |
| 0 | −2 | 7 to 1 | Turn west and continue north |
| 1 | −2 | 1 | Turn east into the existing riser at south 0 |

Follow the existing ducts down to height −4, east to 40 and north to south −8. Install a locked birch log drawer immediately below the last duct, facing east. Its west face touches the Controller Access Point. Keep this direct input. With the drawer below the access point instead, the count stayed at 129. After the move, it reached 233 in 41 seconds and ME later showed 512 additional logs.

### Count the birch reserve

The station drawer and the ME drawer are separate. The station holds up to 8,192 logs outside ME. Its duct feeds the smaller 2,048-log drawer, which **is included** in the terminal count. Add only the station drawer to the terminal total. In one crew check, ME showed 3,567 logs including 2,048 in the smaller drawer and 1,519 in cells. With 8,192 at the station, that gave 11,759 logs across the two stores.

The [steel line](../../aster-foundry/#automatic-supply) reads the ME count. It can use logs in the cells while the smaller drawer stays full. To check the farm itself, take four logs from the station drawer. In the last check the station felled trees, replanted and refilled the drawer within seven seconds.
