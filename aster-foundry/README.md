# Aster Foundry

**Built** · House lead · Revision 11

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Demon Bath](demon-bath/) replaces one north rail tile at east 43, between the two machinery halls.

[Cloud Walk](cloud-walk/) opens the north rail at east 22–24. The gold lamp at east 23 moves to the post at 25, one block higher.

**Crossing update** · Apply the [Lantern Crossing](../hub-east-link/lantern-crossing/) over the original shell at east 17–22. Its outer rails replace the narrower approach shown below. Keep the old floor.

**Powered** · The steel bank has three bottom connections. Keep all three Basic Universal Cables at east offsets 32, 33 and 34, height 0, south 6. The return drawer at 31, the smelter at 32 and both infusers at 33 and 34 face north. Stand at south offset 4 for access. Keep the [ore line](#north-bank) powered through the floor at east 32 and 33, north 6. The return at east 34 sits on graphite.

Follow the [east link](../hub-east-link/) from the controller. The two banks face one another across a nine-wide road. Gold plates mark the machine doors.
The [equipment layout](equipment.json) reserves the north bank for ore and the south bank for steel. Feed the south line from the east. Split compressed carbon between both infusion inputs. Keep existing processing online until both replacement lines pass a test batch.
The two rear lanes on each side return to the road at both ends. Route utilities below the road and rise behind the machines. Keep cable and item transport out of sight and individually accessible.
See the [temporary guards](../me-hub/gates.json) and [completed work](progress.json). The structure contains the architectural shell. Equipment and temporary edge protection are separate.

![Cutaway of the two machine banks, service aisle and lantern arch](cutaway.svg)

## Site status

Three silver plates hang below the first lantern at east 30. They leave five clear blocks over the road. The rear walks have one overhead lamp at each end, at east 31 and 38. The four spare lamps are for the studio.

The graphite rail continues along the landing. Keep both south lamps, the north lamp at east 27 and the silver markers at 26. The silver center of the road stays clear.

Both infusers are open to the crew. The first takes iron and the second takes enriched iron. Use the compacting drawer beside the smelter for finished steel only. When using an older plan, skip all three graphite tiles under the steel row at east offsets 32 through 34.

The two lantern arches now share a stepped frame. Leave the four by three opening over the road clear. The four central lamps above the rear walks moved into the upper rim. Both service lanes still measured at least 12 block light across the 32 tiles below the changed ribs.

**Live power** · Keep the [press feed](../heavy-machinery/press-power.json) at east 41, south 7. The column carries Universal Cable from height −1 through 2 and the MV connector at 3. Never fill it when restoring an older layer.

The silver surface continues from the landing to the [press and furnace hall](../heavy-machinery/). All 128 former cyan shell positions use silver Tyrian. Keep both lamps at east 44 and the road between them clear. The seven temporary rail blocks there moved when the new hall opened.

Both lantern arches span the road. The [equipment list](equipment.json) records 16 installed positions across both banks. Preserve the machine supports, floor connections and bit details.

## North bank

![Ore intake, two itemducts, chamber, smelter, return and spare](north-bank.svg)

Face the crystal from the center road. The four blocks on the left are the **intake at 31, enrichment chamber at 32, smelter at 33 and return crate at 34**. Two itemducts run behind the first pair. Leave the spare smelter at 38 separate. Keep the three spaces between it and the return clear for service.

**Sort by hand at the intake.** The [recipe list](ore-recipes.json) gives exact item IDs and metadata. These 15 ores each give two dust and then two ingots in this pack.

| Source | Accepted ores |
| --- | --- |
| Overworld and Thermal | Iron, gold, copper, tin, silver, lead, aluminum, nickel |
| Other metals | Osmium, yellorite, nether draconium |
| DivineRPG | Realmite, rupee, arlemite, netherite |

Keep nether quartz out unless you want quartz glass. Redstone, lapis, emerald, bloodgem and cincinnasite lack a second step. Cobalt, ardite and cinnabar lack the first step. Check any new ore against both recipes before including it.

A basic servo holds three filter entries. The five tiers hold 3, 6, 9, 12 and 15 respectively. Match metadata on Thermal ores. For six entries, make a Hardened Servo with three pressed Invar plates, one red alloy ingot and two glass. Arrange the top row as plate, alloy, plate and the bottom row as glass, plate, glass.

The survey confirms the positions above the floor. Verify the filter, transfer settings and final destination with one approved ore before feeding a mixed batch. The [power map](routing-study.json) and shell include the new cable route. Leave the supports beneath the north bank untouched.

## Steel bank

![Steel line and underfloor power viewed from the center road](steel-bank.svg)

Stand on the main road facing south. The iron hopper is on your left and the steel return is on your right. The coal intake shown farther left is planned. The drawing uses the same offsets as the [machine list](equipment.json). Each batch of eight uses two compressed carbon, one for each infusion stage. Make them from two coal at the west enrichment chamber until the local one is running.

### Run a batch

1. Check both infusers are empty. Walk around either end of the steel bank. Put **two compressed carbon in a single stack** in the double chest at the back. Wait for the pair to drain.
2. Put eight iron ingots in the west-facing hopper at east 35, immediately left of the first infuser. Keep the west outputs on.
3. Collect eight steel ingots from the drawer at east 31. The line takes about two minutes. A full test batch traveled from the hopper through all three machines and into the drawer. Both carbon tanks ended empty.

### Carbon feed

The chest straddles two north-facing hoppers at east 33 and 34, south 7. Each hopper feeds the rear **Infuse** port of one machine. Leave the two blocks above the lid clear. The chest faces south toward the maintenance walk.

In the test, both hoppers drew from the same stack. Each infuser received 80 units, enough for eight iron. If the machines already contain carbon, check both gauges before refilling. A single item can go to either machine.

### Iron intake

Use the hopper from the front aisle. Its outlet faces west into the east input of the first infuser. The hopper emptied all eight ingots in the test run. Load iron only and leave the graphite lintel above it intact.

### First infusion batch

The first infuser at (34, 1, 6) passed a manual batch test. The west enrichment chamber made one compressed carbon from one coal. That supplied 80 units for eight iron ingots. Each cycle used 10 units and produced one enriched iron. After the eighth cycle the tank was empty and power had returned to full. All four slots were empty after collection.

### Second infusion batch

At (33, 1, 6), the second infuser turned all eight enriched iron into eight steel dust using one more compressed carbon. Its tank emptied exactly as the eighth dust appeared. Power returned to full after collection.

Both infusers accept material from the east and send output west. The smelter now takes input from the east as well as from above. Keep all three power connections below the floor.

### Steel return

The smelter at (32, 1, 6) turned eight dust into eight ingots. All eight went directly west into the compacting drawer at (31, 1, 6). The drawer is locked to steel. Its block, ingot and nugget counts are three views of the same stock. Anyone can take steel from the front.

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

Follow the [service walk](../foundry-service-walk/) to the north branch. The MV connector at east 31, north 7 sits two blocks below floor level. The five Basic Universal Cables form one continuous line.

| Height from floor | North offset | East offsets | Function |
| --- | --- | --- | --- |
| −1 | 7 | 31 | Inlet above the connector |
| −1 | 6 | 31, 32 | Turn south and run east |
| 0 | 6 | 32, 33 | Feed the chamber and smelter from below |

Keep the cable at 33 connected sideways to 32. There is air below 33. Leave the graphite tile under the return crate at 34 and under the spare at 38. Preserve the two itemducts one block behind the intake and chamber.

The steel bank retains eleven cables including its inlet and three floor connections. Leave the rear carbon chest and hoppers accessible. Keep the future carbon feed separate from the iron hopper.

## Room to expand

![Four paired platforms and a continuous east road](expansion.svg)

The first pair has 16 front positions. The second pair now extends beyond the [original study](expansion.json). Use the [machinery plan](../heavy-machinery/plan.json) for its exact footprint. Reserve two more pairs farther east.

Keep five layers beneath the road available for utilities and access. Separate the cable runs from material transport and rise behind each machine row. Keep the four blocks between platform pairs clear for future branch connections. Before extending the road, survey the live site, fit a landing and new edge protection, then move the end stop.

## Construction order

1. **landing** (66) Fan out from five tiles to nine. Set the two pairs of hazard plates flush with the shoulders.
2. **cheeks** (16) Cap both flared edges with short runs of silver, lamps and graphite.
3. **road** (144) Lay the center and two adjacent lanes first. Widen in pairs. Keep a temporary rail at each exposed end.
4. **bays** (162) Extend two six-deep platforms. Light the two rear aisles and leave the end returns clear.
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
| E | `chisel:tyrian` | 13 | variation=13 | 294 |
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
