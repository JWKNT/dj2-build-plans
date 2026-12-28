# Resin workshop

[Floor and rail coordinates](resin-shop.json) · [Station origin and main aisle](west-terraces.md)

Follow the three lamps south from the farm gallery. The east bench is on the left. On the right, a strip of Steel Glass and two lamps looks into the service floor. Turn along the row of Big Tiles at the north end of the strip to see the extractor through the window. For the log drawer, use the cyan aisle one bay farther west.

## Original shell

The drawing below shows the original wire guards. Use the [finished floor](#finished-floor) for current paving and the [service instructions](#service-access) for the rail changes.

```text
   floor           guards
...............  ........V......
LGGLGGG....LGGL  ......V.V......
GDDDDDG....GDDG  ......V.V......
GDDDLDL....GLDG  ......V.V......
GDLDDDG....GDDG  ......V.V......
LDCDDDD....GDDL  ......V.V......
GDCDDDG....GDDG  ......V.V......
GDLDLDL....GLDG  ......V.V......
GDDDDDDG...GDDG  ......DVD......
LGGLGGGL...LGGL  ...............
......GG.......  ...............
```

North is up. Each layer begins seven west and thirteen south of the north Farming Station. Dots leave existing blocks and air untouched. Overlay both layers on the original aisle. The granite crossing reaches one row past the main rectangle to meet the timber rim.

| Key | Material | Floor | Guards |
| --- | --- | ---: | ---: |
| G | Black Granite | 39 | 0 |
| D | Chiseled diorite | 43 | 2 |
| L | Neon Glowstone | 19 | 0 |
| C | Cyan Concrete | 2 | 0 |
| V | Lattice glass pane | 0 | 16 |

## Resin aisle

The two cyan tiles between the lamps mark the west work aisle. To update an older floor, follow the log drawer shortcut south along west 5. Replace four cobblestone bricks on the refitted floor or the four corresponding diorite tiles on the original deck at height −1, south 17 through 20. Place Neon Glowstone at both ends and cyan concrete in the middle. The [four-block structure](resin-stripe.nbt) starts at the north lamp. The shell diagram includes the stripe. Use the surveyed floor below for the final finish.

## Finished floor

[Measured deck](resin-deck.json) · Each row runs from west 7 to east 7. The first row includes the shortcut and the last row meets the timber plot.

```text
South   Floor −1
   13   --TTTTTGIIIBP--
   14   LTTLTTTGTLTLPEL
   15   TTTTPBTGIIITPBT
   16   TATTPELGIIITPBT
   17   TALTPBTLIIITPBT
   18   LACTPBBGTLTTPBL
   19   TACTPBTGIIITPBT
   20   TALTPPELIIITPBT
   21   TTETPBBTIIITPBT
   22   LTTLTTTLTLTLPTL
   23   BBBBBBTTIIIBBBB
```

**T** marks Big Tiles and **B** marks bricks, both cut from cobblestone. **I** marks Frozen Stone. **G** marks Steel Glass in this diagram. **L** and **C** follow the key above. Preserve every **P** power cable, **E** Ender IO bundle and `-` opening. The conduit beneath the stripe passes two blocks below the paving with one block of air between them.

**A** marks five spare Graphite Tyrian machine pads along the west windows. They lie six west, south 16–20. Each has four blocks of headroom. Keep the two lanes at west 5 and west 4 open. The power cable at west 3 can feed a future branch under the aisle at height −2. The east bench already holds seven machines at east 5, south 16–22.

## West skylight

[48 placements](resin-roof.json) · [Java structure](resin-roof.nbt)

The lights line up with the cyan stripe. The middle pair shine directly over its ends. Look up from the log drawer shortcut to see the three square windows.

Start at west 7, south 14, height +3. Each row reads from west 7 to west 4. Leave west 3 open at south 15 for the riser and insulated connection. The new crossing begins two rows farther south.

```text
South   +4     +3
   14   DMLD   M..M
   15   MGGM   ....
   16   MGGM   ....
   17   DMLD   M..M
   18   MGGM   ....
   19   MGGM   ....
   20   DMLD   M..M
   21   MGGM   ....
   22   MGGM   ....
   23   DMLD   M..M
```

| Key | Material | Quantity |
| --- | --- | ---: |
| M | Marble Big Tile | 24 |
| D | Basalt Big Tile | 8 |
| G | Steel Glass | 12 |
| L | Neon Glowstone | 4 |

Stand on temporary scaffolding to set the two end frames on the window lintels. Remove the scaffolding, then work from below to connect the frames. Hang the four interior marble brackets last. Leave the dots empty. The 22 open aisle positions measured block light 11–14 and all 40 roof positions measured 11–14.

## Crossbeam windows

[50 placements](resin-crossing.json) · [Java structure](resin-crossing.nbt)

Two ribs continue east from the middle lamps of the west skylight. The three windows look down on the log, the Frozen Stone aisle and the east bench. Keep the riser clear at west 3. The east skylights below complete both ends of the roof.

Read from west 3 to east 7. Use the same material key as the west skylight. The extension takes 22 marble, 6 basalt, 16 Steel Glass and 6 Neon Glowstone.

```text
South   +4            +3
   17   MLMDMLMDMLD   ...M...M..M
   18   GGGMGGGMGGM   ...........
   19   GGGMGGGMGGM   ...........
   20   MLMDMLMDMLD   ...M...M..M
```

Start at the east wall. Place the marble feet on the lamps at east 7, then the four blocks above. Work west over the bench. From the south crossing, extend the lower edge of the drawing from the west skylight to the middle aisle. Fill toward the north and hang the four inner brackets last.

The 12 aisle positions measured block light 11–14. The 44 exposed roof positions measured 11–14.

## East skylights

![Skylights and east bench](resin-lights.svg)

[54 placements](resin-wings.json) · [Java structure](resin-wings.nbt)

Stand in the central aisle facing the seven machines. Two pairs of windows extend the crossbeams to the north and south walls. Keep the three columns west of the aisle open on either end for the insulated feed and access. The structure starts on the station axis at height +3, south 14. It skips the completed middle windows.

Read each row from the station axis to east 7. Use 24 Marble Big Tiles, 6 Basalt Big Tiles, 20 Steel Glass and 4 Neon Glowstone.

```text
South   +4          +3
   14   DMLMDMLD    M...M..M
   15   MGGGMGGM    ........
   16   MGGGMGGM    ........
   17 through 20 use the existing crossbeams
   21   MGGGMGGM    ........
   22   MGGGMGGM    ........
   23   DMLMDMLD    M...M..M
```

Start above the two corner lamps at east 7. Use a temporary three-block column in the aisle at east 4, first at south 15 and then at south 22. From each column, place the marble bracket and basalt corner. Remove the temporary column before installing the glass. Work back from the east wall and hang the inner brackets last. Leave both sides of the machine row clear.

The 40 floor readings ranged from 11 to 14. The 48 roof readings ranged from 11 to 14.

## Service access

[Twelve floor placements and ten removals](slot-infill.json) · [Floor structure](slot-infill.nbt)

The [replacement timber feed](timber-feed.json) joins the station from below. Confirm the obsolete wire and its two lower relays are gone before closing the opening. Keep the existing services and the rail beside the machines.

1. From below, fit six Steel Glass blocks and two Neon Glowstone blocks along the center line, south 13 through 20. The lamps sit at south 17 and 20, aligned with the canopy.
2. At south 13, continue west with four Big Tiles. The structure begins at west 4, height −1, south 13. It places only the floor.
3. Check all twelve tiles from above. Take down the eight panes at east 1, south 13 through 20. Recover the post at east 1 and the pane on the center line at south 21. Use Silk Touch on the glass.

The center line and the lane immediately east measured block light 11–14 over twenty positions. The walk test covered the new strip, the north turn and the crossing back to the main aisle.

## Log drawer shortcut

Apply the [access overlay](farm-access.json) to the original shell below. From the north Farming Station, go five west and twelve south. Walk south between the two glass guards to the log drawer. Both directions were walked after installation.

1. Connect the gallery to the window with one Black Granite tile at west 5, height −1, south 13.
2. Guard both sides with lattice glass panes at west 6 and west 4, height 0, south 13.
3. Open the gallery rail at west 5, height 0, south 12. Remove both window panes at west 5, south 14, heights 0 and 1. Keep the granite lintel.

## Window walls

These diagrams show the original shell. Leave the granite tile and both panes at east 6, south 14 out when building the [east bench](east-bench.json). The water riser uses all three spaces. Start one row south of the first deck row. Add the ten diorite blocks in the left column to the existing floor. The middle diagram repeats at crop height and one block higher. Cap both walls with the right diagram. The eight Black Granite blocks span the wider windows on the west side.

```text
    floor          both rows       upper band
...............  DVVVVD.....DVVD  LGGGGL.....LDDL
...............  V.............V  D.............D
...............  V.............V  D.............D
...............  D.............D  L.............L
...............  V.............V  D.............D
...............  V.............V  D.............D
...............  D.............D  L.............L
...............  V.............V  D.............D
...............  V.............V  D.............D
DDDDDD.....DDDD  DVVVVD.....DVVD  LGGGGL.....LDDL
```

The extension and walls use another 50 diorite blocks, 48 lattice panes, 12 Neon Glowstone and 8 Black Granite. For repairs, stand inside each bay. Set the two diorite blocks at each post first, then jump to place its lamp. Extend the upper band from the lamps and attach the panes to the floor and the underside of the band. Leave both inner faces open toward the crossing.

## Field check

All 103 new floor positions and 18 guards matched. The 118 clear standing positions across both wings and the original aisle measured at least 11 block light. The wire still followed its original curve after the crossing went in. The timber station held 2,500,000 FE and 2,000 mB of water. Its output drawer held 8,192 birch logs and 1,014 saplings, with another six stacks of logs inside the station.

After glazing, all 118 new pieces matched. The lowest block light remained 11 at the 90 clear standing positions from the first window row through the crossing. The northern approach was outside this second sample.

## East bench

Apply the [east bench overlay](east-bench.json) after the floor and walls. It uses the same north Farming Station origin. All seven bays are occupied. Stand in the aisle at east 4, facing east. Machines face west.

| South | East 5, crop height | East 6, crop height |
| ---: | --- | --- |
| 15 | Hydrogen tube | Hydrogen tube |
| 16 | Electrolytic Separator | Hydrogen tube |
| 17 | Pressurized Reaction Chamber | Hydrogen tube |
| 18 | Rotary Condensentrator | Rear access |
| 19 | Chemical Crystallizer | Rear access |
| 20 | Vat | Rear access |
| 21 | Fluid Transposer | Rear access |
| 22 | Magma Crucible | Rear access |

Keep the walkway at east 4 open. At east 5, south 14 through 22, the eleven Basic Universal Cables replace nine original floor blocks and continue one position north and one up. Place the MV connector above the raised end. One insulated span joins the gallery relay. The new diorite landing west of the connector provides access from the walk.

The Separator uses nine basic Ender IO Fluid Conduits. Start at the shared water and item junction at east 6, height −3, south 16. Rise one, turn north two, climb three, run south two and finish one block west above the machine. The outlet feeds water down. Keep extraction off and disable the south face to isolate the neighboring reaction chamber.

Keep the four hydrogen tubes separate. The service aisle is behind the last five bays. The three original deck rows measured block light 11–13 before machines went in.

During substrate production, ethene passes directly into the Rotary Condensentrator. Keep the dosing tank above the reaction chamber accessible from the front. Carry the HDPE pellets to the Enrichment Chamber on Press Road.

At the south end the Magma Crucible sends fluid north to the Fluid Transposer. Both face the aisle. Leave the Transposer in fill mode. For a [redstone batch](../excavator/cinnabar.md#destabilized-redstone-at-the-plastic-shop), pause its automatic output and leave the Crucible’s automatic output on. With 15 Destabilized Redstone Ore and 15 Cryotheum Dust, collect 60, 60 and 30 redstone. Check that both tanks are empty and turn automatic output back on before switching recipes.

## West bench

Apply the [west bench overlay](west-bench.json) to the same deck. Cross at south 22 and turn north six blocks west of the station axis. The output drawer extends one block west of the two machine rows.

| South | West 3 | West 2 |
| ---: | --- | --- |
| 15 | Cable up to insulated MV | Access |
| 16 | Access | Locked log drawer |
| 17 | Energy Acceptor | ME cable with bus and plane |
| 18 | Second Tree Fluid Extractor | Keep clear for the shared log |
| 19 | Latex pickup | Tree Fluid Extractor |
| 20 | Latex delivery | Latex Processing Unit |

Branch the timber line two levels below the floor surface. Pass beneath the wire, then rise through the deck into the locked drawer. Keep the two-channel network separate from main storage. The north import bus reads the drawer. The south formation plane replaces each log as it breaks. The south extractor faces south and the west extractor faces west. Both use the same log.

The west bench now uses three conduit spaces for latex and rubber. From the west aisle, reach the extractor ports at south 19. Set both the north and east faces of the Ender Fluid Conduit to extract with redstone ignored. Continue south one block to the processor. Its east plate has two tabs.

| Tab at west 3, south 20 | East face | South face |
| --- | --- | --- |
| Ender Fluid Conduit | Insert latex only | Disconnected |
| Item Conduit | Extract rubber, green, always active | Disabled at the furnace |

Water enters the opposite side of the processor. Follow the underfloor line three levels below crop height from east 1, south 16. Turn west two, south four, then rise three at west 1, south 20. The last two pieces take the place of the old lamp and pane. Keep the water and latex pipes separate.

Over 163 seconds, the two extractors supplied 8.4 mB of latex per second. The formation plane replaced the log as it broke, and the water tank stayed at 8,000 mB. At 75 mB per tiny dry rubber and nine per plastic, that rate projects to roughly 45 plastic per hour before downtime. The single extractor supplied about 21 per hour.

### Acacia trial

A separate locked slot holds acacia. Leave the birch feed connected so the formation plane can place birch when acacia runs out. The same two extractors gave estimated hourly rates of 43 plastic with birch and 122 with acacia. These are short trial results. Check the count at the plastic drawer before sizing a larger supply line. At about 16 acacia logs per hour, one stack lasts roughly four hours.

A longer check with acacia showed 88 additional plastic in 41 minutes, about 129 per hour. One observed cycle took 28 seconds. The water tank stayed full while latex varied from 3 to 72 mB. Before expanding, check stock and look for a sustained shortfall.

### Finishing the plastic

The workshop end faces the south crossing. The westmost drawer holds finished plastic. The upper drawer compacts nine tiny dry rubber into one dry rubber. The two readouts there are different views of one inventory.

| Level at south 21 | West 4 | West 3 | West 2 |
| --- | --- | --- | --- |
| One above crop height | Open | Compacting Drawer | Open |
| Crop height | Plastic drawer | Redstone Furnace | Open |
| Floor | Existing floor | Basic Universal Cable | Existing floor |

Rise one Item Conduit from the shared bundle behind the furnace. Set its south face to insert on green into the compacting drawer. The furnace pulls from above and pushes west. Disable the other four sides. Check the lower bundle from the west aisle at south 19. Leave both spaces in front of the processor clear for direct access.

After the change, stored Tiny Dry Rubber in the processor fell from 576 to zero. The furnace held 43 Dry Rubber during the run. Water and latex both refilled to 8,000 mB. Count the upper drawer in tiny pieces or full pieces, never both.

The trial started with 59 tiny dry rubber already in the processor. The furnace reached 20,000 FE, pulled dry rubber, and sent the first six plastic to the west drawer. Leave the crossing at south 22 open for collecting stock. The plastic return occupies the tile just west of the output drawer. Approach both from the south.

### Plastic return to ME

The [west bench plan](west-bench.json) follows the birch line back to the farm controller. Both drawers must be locked to plastic. Keep the local drawer beside the furnace as a buffer.

1. Follow the Item Conduit under the locked log drawer three blocks west at height −3. Power shares the first two spaces at west 2 and west 3.
2. At west 5, turn south five blocks. Rise three at south 21, just west of the plastic drawer. Keep the crossing at south 22 clear.
3. Extract from the east face on white with redstone ignored. At the controller end, follow the shared line down to east 39, level −5, north 6. Insert north on white into the locked plastic drawer. Its opposite side touches the Controller Access Point.
4. Check the drawer and terminal after a fresh batch arrives. They count the same inventory.

The first batch sat in the workshop until the direct inlet went in. The receiving drawer then rose from 1 to 9 to 13 sheets and the terminal showed 13. The two readings count the same stock. The furnace had 20,000 FE and the processor had 50,000 FE and 8,000 mB of water.

[The cattle court](ranch.md) lies southeast of the workshop. Its three machines share one centerline.
