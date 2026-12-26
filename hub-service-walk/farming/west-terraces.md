# West terraces

[Block layers and material keys](west-terraces.json) · North farm and timber return, revision 13

The origin is the aubergine Farming Station at crop height. North is up. Each row runs east from the first position in its layer. A dot leaves the cell unassigned. The walking surface sits one block below crop height.

| Area | West to east | North to south | Purpose |
| --- | --- | --- | --- |
| North bed | −7 to 7 | −7 to 7 | Caelic Soil, aubergine for diesel |
| Gallery | −8 to 22 | 9 to 12 | Walk west from the existing timber balcony |
| Plastic shop | −7 to 7 | 14 to 22 | Log placement, latex extraction, processing and smelting |
| South bed | −7 to 7 | 25 to 39 | Timber for the shop and general storage |
| Ranch | 10 to 22 | 25 to 39 | Breeding adults, baby separator and separate collection pen |

### Timber ceiling and acacia feed

[Measured cable and machine positions](timber-feed.json) · [Original MV span, retired](timber-wire.json)

The birch Farming Station sits at south 32. The acacia plot is 19 blocks west on the same line. Find the Neon Glowstone between the two planting spots. The sower sits directly under that lamp. Check the Plant Gatherer two blocks east of the lamp before opening the floor.

| Part | East | Up | South |
| --- | ---: | ---: | ---: |
| Birch Farming Station | 0 | 0 | 32 |
| Acacia Plant Gatherer | −17 | 0 | 32 |
| Acacia Plant Sower | −19 | −2 | 32 |
| Northwest planting soil | −20 | −1 | 31 |
| Southeast planting soil | −18 | −1 | 33 |

The Ender IO bundles run west from the birch return at east 1, down 4, south 31. At west 17 a branch rises four blocks to the gatherer. Halfway up, follow two more bundles west to the sower. The Basic Universal Cables on the next row connect the two machines. Preserve the MV connector at west 16 under the rim. Check its connections before changing it.

#### Acacia walk

From the main farm aisle, walk west past the aubergine field. Turn left just after the two silver posts. Follow the lights south for 19 blocks. Turn right on the timber bridge to reach the sapling drawer. Its handle faces the two open lanes.

[Deck and rails](acacia-walk.json) · [Java structure](acacia-walk.nbt)

![Two lanes with blue edges, six floor lights and a glass rail on both sides](acacia-walk.svg)

The west aisle meets the new turn at W8 S10–11. Connect to the timber bridge at W10–11 S30. The 21 rows of deck sit one block below crop height. Keep the original bridge closed until both rails reach it. The structure includes only the additions. The four glass blocks and panes to recover are listed separately in the drawing.

Bring 42 blue Tyrian, 36 Diorite, six Neon Glowstone and 40 Steel-Framed Glass. Recover the two steel glass blocks from the old west end to finish the rails. The two panes from the south exit are spare. The 42 walking positions measured block light 12–14 with the entrance open.

#### Acacia sapling overflow

![White channel from the gatherer to the sower and drawer](acacia-return.svg)

Fit one **birch 1×1 drawer** at W16 S31, level 0. Its front faces south. Leave the two walking lanes in front of it open. The MV connector sits one block south and two levels below the drawer.

1. Prime the drawer with acacia saplings and lock it before enabling insertion.
2. Keep the Plant Gatherer on always-active white extraction and the Plant Sower on white insertion at priority 0. Connect the drawer to the existing bundle directly west. Set the drawer to white insertion at priority −1.
3. Check that both planting spots replant automatically and the gatherer clears its surplus. Fit the Void Upgrade last. The first 2,048 saplings stay available in the drawer.

At commissioning, four saplings in the drawer rose to 70 when the line transferred the 66 left in the gatherer. Only logs remained in the gatherer. Both soils replanted and the count held at 70 after the upgrade.


The two old relay positions under the timber bed are now empty. The original diagonal line once clipped the ceiling at west 2, down 2, south 25. Keep the old drawing for repair history. Follow the measured route above for new work.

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

The timber station takes power through a Basic Universal Cable immediately under its center. Three Ender IO bundles descend from the cable and turn north into the shared run. The [timber feed](timber-feed.json) records each position, including the branch to acacia.

### Crop and timber returns

![Top view of the two shared item routes](terrace-returns.svg)

[Live conduit positions and settings](terrace-returns.json) · [Wireless farm cutoff](aubergine-cutoff.md)

From the north station drawer, extract upward from the conduit below it. At the timber drawer, extract west from the conduit on its east side. Both lines use white with extraction always active. Keep the drawer templates locked.

The lines join one east, three down and sixteen south of the north station. Keep the west branch to the resin shop connected. Follow the 63 shared positions to storage. At the first outlet insert down into the Controller Access Point. At the last, insert north and east into the two drawers. Leave extraction off at those outlets.

Of 101 item conduit positions, 78 also carry fluid. Preserve the fluid connections when servicing either line. The original servo layouts in the terrace file are historical.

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

The original irrigation survey predates the change to Ender IO. Keep the current water conduits. The original line ran three blocks above crop level. Starting at the southeast sprinkler, follow the eastern row north eight blocks and turn west eight more. Put one short drop above each new sprinkler. Mount each head one above the crops on a Neon Glowstone support. All four held 49 of 50 mB during the test. From the midpoint of the northern pipe, the old line ran three blocks south, then descended three blocks to the north face of the Farming Station. Leave the south face free for service. The branch brought the tank to 2,000 of 2,000 mB and cleared the warning. All 39 pipe positions within the rim are in the coordinate file.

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

The south foundation was checked against all 289 positions before adding the aisle. From the north rim of the timber plot run two lanes of granite at east 0 and 1 for south 25 through 30. The walkway leaves a clear path to the north-facing output drawer at south 31. The return line occupies one additional dirt position, leaving 203 growing spaces. The birch trial yielded 55 logs. Keep birch logs in the upper drawer and birch saplings in the lower drawer. Lock both assignments.

The station at **0, 0, 32** feeds the drawer one block north. Storage Upgrade III raises the log slot to 8,192. Leave the slot capped to stop cutting when the buffer fills. During the full-drawer test, taking three logs restarted harvesting without a redstone signal. After the upgrade, the crew counted 2,600 logs and 136 saplings and confirmed another harvest and replant.

#### Automatic sapling refill

Set the **north** face of the birch Farming Station to **Push/Pull**. The drawer touches that face. Logs move out through it and saplings come back through it. Keep the east conduit on the drawer for the log return to storage.

Load a birch sapling into each of the four planting slots before locking them. If a locked slot is empty, unlock it, add a sapling and lock it again. Check that all four stacks refill. Leave the other five faces unchanged.

The four slots held 22, 7, 5 and 17 saplings with output only. Switching to Push/Pull filled every slot to 64 and reduced the drawer from 1,547 to 1,342. During a second check, the log drawer fell from 8,192 to 8,191 twice and refilled both times.

### Timber return to ME

Keep the local drawer for saplings and overflow. Follow the [live return](#crop-and-timber-returns) to storage.

### Count the birch reserve

Two drawers now hold 8,192 birch logs each at the farm. Only the receiver is included in the main ME terminal. The [timber cabinet by the hall](../../hub-drawer-gallery/#west-wall-by-the-hall) shares the existing gallery bus.

| Location | Upgrade | Log capacity | Included in main ME |
| --- | --- | ---: | --- |
| Station output beside the trees | One gold III | 8,192 | No |
| Receiver beside the controller access point | One iron II | 8,192 | Yes |
| First gallery, west wall, north 22 | Two gold III | 8,192 | Yes |

Add the log count in the station output to the main terminal count. The terminal already includes the receiver, gallery and cells. For example, before the gallery transfer the terminal showed 14,751 logs, with 8,192 at the receiver and 6,559 in cells. With another 8,192 at the station, these stores held 22,943 logs.

The [steel line](../../aster-foundry/#automatic-supply) reads the main ME count. The [independent cutoff](cutoffs.md) reads the local station drawer. Keep the sapling slot, the resin feed and both drawer locks in service. Neither farm drawer has a void upgrade.
