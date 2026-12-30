# Aster Hall · ME hub

![Aster Hall, floor plan and both controller frames](overview.png)

**In progress** · House lead · Revision 3

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

**Aster Hall** · 33 × 33 · 945 floor positions including the hatch · North up. The floor, gallery below and overhead frame use five architectural finishes. Equipment is a separate overlay.
[Machine positions](equipment.json) · [Machine structure](equipment.nbt) · [Reserved volume](services.json) · [Crew assignments](../CREW.md)
The [plan](plan.json) uses one shared origin for every team. For example, run `python3 lookup.py me-hub X Y Z --phase west` from the repository root with the floor center. Use `--reserved` to see the ducts, bays and access lanes. Coordinates in both JSON files are relative to that center. Structure imports start at their own minimum corners.
[Construction progress](progress.json) records verified blocks by phase and position. The `temporary` list gives east, up and south offsets followed by the current and intended finishes. The working hatch replaces the last temporary cover. All 1,870 structural positions have been checked during construction. Keep the permanent gallery doorway and three installed network ports as shown below. The [stepped roof](../hub-vault/) uses the same center and five materials. Check the floor in person before walking or replacing temporary blocks.

## Certus charger

[Exact positions and settings](certus.json) · [Java structure for alignment](certus.nbt)

Stand just south of the controller and look south. Put plain Certus Quartz Crystals in the **upper wooden chest**. Collect Charged Certus from the **lower wooden chest** on its right. The iron chest belongs to the adjacent counter.

| Height above floor | W3 S5 | W3 S6 | W4 S5 | W4 S6 |
| --- | --- | --- | --- | --- |
| 3 | Open | Lid clearance | Sign | Existing backing |
| 2 | Open | Input | Open | Lid clearance |
| 1 | Charger | Hopper facing north | Item Conduit | Output |

Keep the floor power connection under the charger. Move the old hopper out of the W2 aisle and crouch-place it against the back of the charger. Crouch-place the upper chest on the hopper from the north. Leave both lids clear. Keep the five columns from W2 through E2 free for walking.

The structure shows machine positions. Set the charger facing north and configure the Ender IO Item Conduit by hand. Extract on the east face with redstone ignored, then insert on the south face. Use green on both and disconnect the remaining faces. Leave fittings exposed without covers or facades.

For Fluix, feed equal amounts of charged crystals, Nether Quartz and redstone into the south mixer. A test with 12 of each yielded 24 Fluix Crystals. The eastern MEK 01 Enrichment Chamber converts Fluix Seeds into Pure Fluix Crystals one for one.

## Drawer cable access

Follow the [drawer branch](drawer-link.json) and leave all 21 cable positions accessible, including the smart junction, P2P tunnel and storage bus. The [removal survey](drawer-facades.json) lists the 56 previous attachment points. Inspect them from below after servicing the line.

## Roof

[Exterior and diagonal section](../hub-vault/section.png) · The outer vault, inner ceiling and structural frame share one floor origin.

The [petal vault](petal-vault/) has all 552 blocks in place between the ribs. See the [ceiling plan](petal-vault/ceiling.svg) for the colored bands and the [roof inspection](petal-vault/progress.svg) for light levels above the outer shell. Keep the central pole and the service space under the removable cap clear.

### Northwest arches

![The three open arches and the crown above Casting Stores](northwest-arches.svg)

From the west gate, follow the silver floor past the ingot counter toward [Casting Stores](northwest-casting/casting-stores/). Three openings frame the garden. The fourth arch sits one block forward over the cabinet. Leave both lid spaces clear. Both halves opened to the same inventory after installation.

The [36 blocks](northwest-arches.json) use 16 silver Tyrian, 14 graphite Tyrian and six lamps. Align the lowest corner of the [structure](northwest-arches.nbt) at west 16, up 2, north 15. The chest, posts and roof are already in place.

The 22 aisle positions had three clear blocks overhead and measured 11 to 14 block light at foot height. All 82 [casting equipment positions](northwest-casting/equipment.json) retained their block states. The lever was powered and the clock disabled during inspection.

### Northeast arches

![The four openings unfolded from north to east](northeast-arches.svg)

The [four arches](northeast-arches.json) behind the drives follow the stepped corner from the north aisle to the foundry gate. The straight bays have paired lamps. Each diagonal bay has one lamp set between graphite blocks. Leave levels 3 and 4 open during framing. The glass layer below adds four corner pieces at level 4. A storage emblem now stands one block in front of the north opening.

The [structure](northeast-arches.nbt) adds 36 blocks. Align its lowest corner at east 4, up 2, north 16. The elevation shows every step of the diagonal separately. Use the plan view to locate the turns. The existing piers, sill and roof stay in place.

After installation the crew checked 64 open spaces and both levels of the walking route. Light at foot level ranged from 11 to 14 across the 19 steps.

#### Glass above the drive aisle

![The stepped bays and the east arch with the glass marked in blue](northeast-glass.svg)

Start by the foundry gate. Fit the [24 Light Glass blocks](northeast-glass.json) into the completed arches. The [glass structure](northeast-glass.nbt) starts at east 9, up 2, north 15. It contains only the new glass. Leave the north arch behind the storage emblem alone.

Fill the recesses on each diagonal first. The ten lower panes bring the exposed sills level with the silver blocks. The upper panes follow the lamps and step down at the ends of each diagonal. All 20 positions at level 3 stay open. After glazing, the 19 aisle tiles had three clear blocks overhead and measured 11–14 block light at foot level.

### Storage emblem

![Storage emblem and the two lamp faces](storage-emblem.svg)

The stacked gold layers mark the storage gallery. The frame mirrors the west casting cabinet. From the hub it screens the backs of the drawers and the oak links. The three rows of floor in front and the service lane behind remain clear.

Face north and align the [plain structure](storage-emblem.nbt) at east 4, up 1, north 15. The [inlay grids](storage-emblem.json) show the finished surface. Cut the four-point stars into the two existing lamps at north 19. Move the 128 recovered Neon bits into the matching recesses in the four graphite panels. Put 64 graphite bits back into each lamp. All six decorated blocks should be full, with no raised layer.

### Southeast arches

![The frames at the south gate, the stepped corner and the east counter](southeast-arches.svg)

From the south gate, follow the silver sills toward the east counter. A single lamp marks each bend. Two adjacent lamps mark the east counter. The [frame](southeast-arches.json) leaves 49 spaces for the windows and sightlines and preserves the four backing blocks shared with the counter.

Align the [27-block structure](southeast-arches.nbt) at east 9, up 2, south 4. The drawing marks the counter backing in pink. Leave those four blocks in place. The terminal, chest and crafting table remain accessible from the adjacent silver strip at east 14.

The offering altar moved to the [library loggia](../library-loggia/#offering-altar). Both lanes behind the crafting tables now run through to east 13. All 18 positions along south 7 and 8 from east 5 to east 13 had two blocks of headroom and light levels of 11 to 14.

#### Gallery windows and through lane

![Window courses and floor plan of the east counter](southeast-glass.svg)

From the foundry road, turn south at the gold floor light. Follow the cyan strip for five steps to reach the window corner. For shared storage, step east onto silver at east 14, south 4. The two chests open toward the aisle. The path and counter had two clear blocks overhead at all 26 checked positions. Foot lighting ranged from 11 to 14.

**Windows.** Fit the [three existing guards](#southeast-guard) first. The [19 new Light Glass blocks](southeast-glass.json) fill the remaining sills and follow the lamps above. Install the outer panes before reaching into the corner. Leave 27 spaces open, including every gap at eye level. Align the [glass structure](southeast-glass.nbt) at east 9, up 2, south 6.

**Floor.** Start on the gold light. Replace the [five silver tiles](east-through-lane.json) with cyan concrete one at a time. Place each block against the side of the next floor tile. Keep the cable directly beneath the first tile connected. The [floor structure](east-through-lane.nbt) starts at east 13, up 0, south 4.

## Circulation and fit-out

The [casting walk](../hub-approach/) now has two lanes. Enter the four-wide arch between the south pillars at east 3 and 8. Leave the graphite bases of both pillars intact. Use the central south gate for the controller and the new arch for the storage bay.

Both five-wide main aisles passed the [opening survey](aisles.json). All 305 distinct floor positions had two blocks of clear headroom. The lowest block light was 9. Recheck lighting after equipment and controller installation. The north gate is open to the [drawer gallery](../hub-drawer-gallery/). The east road reaches the foundry. The west gate opens onto [Aster Iris](../aster-iris/). Turn south at the three lights for the presses. Keep the [remaining guards](gates.json) at the west corner of the south opening. Leave three walking lanes at the south gate.

Approach from existing storage in the south. Crafting and tool racks go southwest. Storage and terminals go southeast. Leave the northwest bay for casting and the smeltery with access through the west gate. Drives, interfaces and later expansion go northeast. Keep the inner corners open for users of the terminals. Each bay has 49 floor positions and six blocks of clear height. Preserve four five-wide aisles.
Commission in stages. Start with the south entrance, spine and core, then open both southern bays. Keep the drawers and crafting stations working through the transition. Run the first controller on the front edge at (0, 3, 2). Test the first terminal and a sample item in both directions before moving bulk storage. Keep a physical fallback chest accessible. Move the smeltery only once casting, drainage and tank access are ready.
### East counter

![Front view, section and transport branch of the east counter](east-counter.svg)

The [east counter](east-counter.json) is live beside the foundry gate. Stand at east 13, south 4 and face east. From that tile you can open the crafting table on the left, search shared storage in the center and open the project chest on the right. All three worked after the last graphite cover went on.

Ten glass cables run under the floor to an upward P2P output. It uses one channel and feeds a three-block riser behind the screen. Reach the exposed cable and its power connection from the lower service walk. The final inspection checked 12 blocks and 50 clear spaces, including the approach to the gate. Light at foot level ranged from 11 to 14.

Use the [structure](east-counter.nbt) for the shell only. Its lowest corner is east 15, up 1, south 3. Use the JSON for the cable route and the single floor change. Leave the space above the chest clear and keep the five-wide east gate open.

### Southwest arches

![Four bays from the Press Library around to the pantry](southwest-arches.svg)

Follow the workshop aisle from the Press Library to the [Harvest Pantry](../harvest-pantry/). Paired lamps mark the west entrance. A single lamp above the loaf centers the five-block pantry arch. The hatch marks show the existing piers and pantry wall.

The [34 new blocks](southwest-arches.json) use 16 graphite Tyrian, 13 silver Tyrian and five lamps. Align the lowest corner of the [structure](southwest-arches.nbt) at west 16, up 2, south 4. Approach the south diagonal from the pantry side of the counter.

The Press Library opened after installation and all five panels matched the [bread and wheat design](../harvest-pantry/relief.json). The 46 aisle samples had two blocks of clearance and measured 10 to 14 block light at foot height.

### Southwest workshop

The [five-machine workshop](southwest-workshop/) faces the cross aisle. Its [Fluix mixer](../fluix-mixer/) is over the lamp at west 6, south 11. Use the two ends and leave the source in the middle. A compact crafting and repair bench fits east of the frame. Keep both lanes at south 8 and 9 open between the workshop and bath.

### Repair Walk

From the anvil, follow the blue stripes west, then turn south under the skylight. Both lanes lead through the [North Stair window](../north-stair/#side-window) to the workshop. Turn right at the end for the stairs.

![Repair Walk floor plan and doorway viewed from the stair](repair-walk.svg)

The [deck plan](repair-walk.json) lists 73 placements and 11 removals. Align the [deck structure](repair-walk.nbt) 19 west and 8 south of the hub center, at floor level. Complete the rails before opening the stair end. The removal list takes precedence over the earlier curb and window plans.

The [skylight](repair-skylight.json) reuses all 11 recovered blocks. The blue sill now spans the lamps, and the four lower panes catch the light above the turn. Add two cyan blocks and one Neon lamp. Align the [skylight structure](repair-skylight.nbt) two blocks above the deck origin. The east post belongs to the original arch.

### Starter network

The [starter layout](starter.json) fits in the southeast storage row while the east wing is open. Face south toward the three finished walking lanes. Leave the center, overhead space and lower ring free. Use the [controller structures](equipment.nbt) for the final equipment envelope.

Two iron chests are ready for use. From the central aisle, face south toward the lit divider. The sign marks the left chest “Spare supplies” for use during outages. Use the right chest marked “Drop items” for manual deposits. Both opened with 54 slots. Leave the loan picks in Drop. Return other tools to the [gear crate behind the crafting tables](gear-counter.json). Keep both lids clear. The [starter plan](starter.json) records the installed equipment separately from the future ME positions.

![A crate for supplies and an arrow into a tray for deposits](intake.svg)

Each symbol stands one bit proud of the wall. The [four exact grids](intake.json) include the vents above the signs. Cut the two recesses in each vent first. Fit those graphite bits to the north face of the silver or cyan panel below it. The original wall blocks stay in place. Both 54-slot chests opened after installation.

| Position | Use |
| --- | --- |
| (5, 2, 5) and (6, 2, 5) | North-facing ME terminals |
| (6, 1, 5) | Glass riser from the output tunnel |
| (7, 0, 5) | Power input |
| (8, 1, 5) and (10, 1, 5) | Manual drop-off and physical fallback chest |
| (12, 1, 5) | Gallery build stock |
| (5, 1, −6) and (5, 2, −6) | [Two west-facing drives](../aster-drive-bank/), ten cells per drive, 26K total |

The [six-wide fascia](console.json) has fourteen trim blocks with bare cables behind them. Face south from south 3 for access to the terminals. The eye-level `ME >` sign points right to the two panels. Keep the clipboard below the west terminal, the access hatch to its west and both chest lids clear. Use the rear aisle at south 7 or 8.

The [rear workbench](workbench.json) puts two crafting tables at east 6 and 7, south 6. Approach from the south. The two openings on the right when facing north give access to the iron chests. Both lids open under the cyan and magenta lintel.

### Gallery supplies

![View from the main aisle with Gallery left, Spare in the center and Drop right](gallery-bin.svg)

Face south from the center aisle. The mountain picture marks the oak chest for Gallery building stock. Open it from (12, 1, 3) or from behind at (12, 1, 6). The old chest and standing sign behind Spare have moved. Leave the two lanes at east 13 and 14 clear to reach the rear workbench.

Use the [placement order and two carving grids](gallery-bin.json) for a built hall. The [empty structure](gallery-bin.nbt) includes the chest, sign and ten frame blocks. Keep it away from existing inventories. After fitting the frame, cut the two slots in the top graphite block and use all 68 bits to make the landscape on the magenta panel.

### Live controllers

The [first storage link](first-link.json) now feeds both terminals. The [controller plinth](../aster-plinth/) has a lit well below the planned cube. The drives use a separate branch from the second main controller.

| Role | Relative position | Connection |
| --- | --- | --- |
| Main | (−2 through 2, 3, 2) | Five connected controllers, with the input at the center and a drive branch at east 1 |
| Transport subnet | (1, −3, −4) | Top east corner of the lower ring |

The input at (0, 2, 2) faces up into the main controller. The output at (6, 0, 5) faces up into the glass riser. The paired tunnel route uses 22 smart cable cores including both tunnel positions. A separate smart core supports the fiber under the east controller. The four glass cores in the console link both terminals to the output and the power tap. Keep each quartz fiber between its own core and its neighboring device.

### Tunnel capacity

The [transport split](transport-split.json) uses two faces of the lower controller. The upper smart cable carries **8 of 8 channels** for the two inputs and six outputs. The north face carries one tunnel serving the northern drawer controller. Give future tunnel endpoints their own route to a controller face.

Run glass cable north at (1, −3, −5) and (1, −3, −6). Turn up at the second block to meet the existing north line. Leave (1, −2, −5) empty. Bridging that gap sent both routes through the upper cable and disconnected Daybreak. Check both the northern storage bus and the upward Daybreak bus after any change. Allow time for the device status to refresh.

### Controller cabinet

The [cabinet drawing](controller-cabinet.json) hides every cable around the main controller with ordinary blocks, no covers and no facades. A front panel closes the bay below the energy cells. A rim one block high runs around the open back and carries a shelf for trophies. A lit pilaster stands around the cable that feeds the crafting processors on the west side. The cable that used to show in the east wall runs down the free shaft inside.

Keep the three positions in `keep_free` empty. The floor hatch opens there and people step out of it to the east.

### Power

The [roof feed](roof-feed.json) supplies the Foundry, the Viaduct and Daybreak. It starts at the high voltage connector above the main controller, which also feeds ME. Two linked Advanced Powercells carry the power through the dome, so no line hangs in the hall. The upper cell at (−2, 15, 2) takes in from above. The lower cell at (0, 3, 1) stands behind the controller, feeds it directly and passes the rest to eleven Ender Energy Conduits below. Two MV connectors at (0, −2, 6) and (−1, −2, 7) each have their own insulated wire to the relay at (7, −3, 12).

A cell passes 20,000 FE per tick on each side and stores 4,000,000 FE. The pair keeps the hall running for minutes if the roof line stops. Link the cells and set their sides on a bench first, since a cell keeps its card and its sides when you pick it up. Leave the conduit at (−2, 16, 2) in place. The connector above it drops together with its wire as soon as the block below it is air.

**Never add a third connector to that relay.** Each MV connector passes up to 8,192 FE per tick and the electrum wire burns above 16,384. Two connectors cannot overload it.

Connectors resting on a capacitor, cable or conduit can also push energy back into the wire. Before joining two wire networks, count every connector that reads full. Allow at most two on any shared electrum span.

To join a network that has its own cables, use a one-way valve. Replace one relay with a single Ender Energy Conduit and put an MV connector on each side. Set the supply side to extract and the far side to insert. The valve passes 8,192 FE per tick and nothing can flow back.

The generator gauge shows stored energy. It stays full while a wire is overloaded. If machines go dark with a full gauge, look for a missing span between relays. The connectors stay in place after a wire burns.

After an outage every machine is empty and draws at once. Hang one connector wire, watch it for a minute, then hang the second. Reconnect the branches after both hold.

The older [workshop feed](power.json) burnt out during a load test and is retired. Its file stays as a record of the wire curves. Do not restring it.

The [foundry branch](../foundry-service-walk/power-study.json) leaves the relay at (7, −3, 12).

### Workstation clearances

The [equipment allowances](fit-out.json) use the shell floor anchor. The [northwest casting bay](northwest-casting/) occupies 7 × 6 × 6 blocks, plus two pendant blocks under the diagonal rib. All four courses are in place and the five liquid layers have been restored. Open the south controller at `(-7, 2, -5)` from the aisle by aiming above the conduit. Feed from the hopper on the left. The east ingot route passed a live pour. Leave the casting clock disabled when idle.

Place the first terminal at the northwest corner of the storage bay opposite the crafting island. Face the drive bank west. Three clear blocks separate the two storage rows and the tool benches. The fitted equipment sits above the finished deck. The allowances indicate reserved space and port positions only.

### Storage capacity

The [drawer branch](drawer-link.json) runs south above the service walkway and turns west under storage. All 21 glass cables, the second tunnel output and the storage bus are fitted. Removing one item at the drawer reduced the terminal total by one. Keep the connected drawers in place through migration. Confirm the new banks at the terminal before retiring this branch.

The [north gallery](../hub-drawer-gallery/) reserves 128 additional framed drawer positions beyond the gate for bulk storage. Keep the wall by the terminals for frequently used items.

The [equipment plan](fit-out.json) reserves two banks of eight drives. They face the west aisle at east offset 5. Use four rows at heights 1 through 4. Split the columns across south offsets −9 and −8 in the north bank and −6 and −5 in the south bank. Leave −7 for a graphite divider and reserve separate cable space behind each bank at east offset 6. Keep east offset 7 clear for maintenance. Start from the south bank nearest the terminal. Plan one eight-channel branch per bank and check actual network use as drives come online.

### Behind the crafting tables

![Storage signs on the landing and behind the crafting tables](crate-signs.svg)

Face south from the crafting tables. The brick on your left marks **Build Stock**. Use it for blocks and trim. The gear on your right marks **Tools + Parts**. Each crate has nine rows of 13 slots. Sort picks, hand tools, weapons and armor into the first four rows of the gear crate, one category per row. Keep the bottom five rows free for parts. Bulk drawers belong in the [north gallery](../hub-drawer-gallery/).

Mount the [two signs](gear-counter.json) on the north faces of the cyan lintel, above the emblems. The signs occupy south 10 at level 3. Both crates open from the aisle.

The [frame](project-counter.json) spans east 5–8 at south 11. The [structure](project-counter.nbt) includes the two graphite blanks. Install the crates separately. Use the [four grids](crate-signs.json) for the inlays here and on the [south landing](../aster-south-landing/). Each symbol replaces 64 bits on the outer face. When moving an existing symbol, retain the full carved panel and skip its blank.

Leave south 7–10 open between the counter and the tables. All 32 aisle tiles have two clear blocks above them and measured light 11–14 after the signs went up. The 12 positions behind the counter at south 12–14 measured 11–14. Keep the floor lamp at east 6, south 10 exposed. Leave the rear power support intact.

## Network layout
Reserve a 5 × 5 × 5 envelope at levels 3 through 7 above the center. The 44 edge positions form a hollow cubic frame. The separate 1 × 3 × 3 P2P ring uses eight controllers in a vertical plane below and north of the center. All five controllers on the lower south edge and the first subnet block are installed. Keep the other positions clear. Keep transport and main networks separate. Use isolated power transfer and label both ends of each tunnel before adding loads.
The [lower access bridge](../hub-service-walk/) connects the existing gallery to the south edge. The [gallery survey](gallery.json) covers all 95 walking positions around the shaft. Each had two clear blocks above the floor and at least 10 block light at foot level. The remaining deck position carries the ladder support. Five concealed cells were checked before the posts went up.

**Leave the bridge doorway open.** After completing the 240-block construction stage, we removed the temporary graphite rail at (4, −5, 6) and walked through. The structure file includes that rail for construction. Keep the tread below it. The five west-facing ladder blocks and flush hatch are installed and tested in both directions. Enter from the west, climb out to the east and close the hatch afterward. Keep the two landing tiles clear. The ladder occupies one of the original walking positions.

The service gallery at level −6 has a hatch at (4, 0, 3). Run parallel three-wide, two-high trunks at levels −2 and −1. West serves machines and casting, east serves crops and processing, north serves magic and future wings, south returns to the original base. Keep the lower shaft for mob farms and lower floors and the upper shaft for roof services. These paths reserve space for several independent lines. Keep the middle of the intersection clear for crossings. Feed the controller through removable plinth tiles directly below its lower edges. Use the center void for the upper backbone.
Silver Tyrian provides the light field, graphite frames it, cyan traces the aisles, magenta marks the crown and bay thresholds, and lattice glowstone supplies light. Verify block light after equipment is installed.

### Cable routes by layer

![Underfloor routes and risers](cable-paths.svg)

Use the [ordered cable positions](cable-paths.json) as a placement guide. Each triple is east, up and south relative to the center floor tile. The drawing shows two vertically separated layers from above. Diagram colors identify networks. Keep the five existing finishes on exposed faces.

1. **First controller.** Place it at (0, 3, 2). The starter link takes 14 cable positions including the two floor ports. Run down through (0, 0, 2), south at level −1 to (0, −1, 5), east to (6, −1, 5), then up through (6, 0, 5) to the drive. Keep the drive connected to the terminal above. Leave the adjacent power column at east 7 clear. Route the ports beside the walking lane. Support the floor with full blocks.
2. **Expansion.** Keep the starter run when the drive moves. Extend its riser through the vacated drive position to retain the terminal feed. The northeast branch can serve the new drive bank. The western branches end below the floor. Add a suitable interface before connecting a workstation. The four paths together reserve 53 positions, including the first 14.
3. **P2P transport.** The second layer has 68 cable positions, with each arm ending at the edge of the hall. Its only planned controller contact is the top east corner of the lower ring at (1, −3, −4). The central column remains open. The two sets of routes share no faces. Test each tunnel pair separately and keep the transport network electrically isolated from the direct branches.

These are proposed cable paths. The count excludes terminals, controllers, tunnel parts, covers and power equipment. Inspect every occupied face before installation. Validate power and channel use as each load comes online.

The [foundry service walk](../foundry-service-walk/) opens through the lower gallery at (6, −5, 4). Keep this rail position clear. The graphite floor tile remains in place.

## Construction order

1. **south** (148) Enter at the southwest pair of tiles. Lay the south apron from the existing hall toward the axis.
2. **spine** (60) Carry the five-wide center aisle north to the first square.
3. **core** (80) Install the controller plinth and its surrounding apron. Cover the service hatch temporarily until a ladder and hatch are fitted.
4. **west** (224) Build the west wing out to the workshop gate.
5. **east** (224) Build the storage and drive side out to the farm gate.
6. **north** (208) Complete the future expansion side.
7. **service** (240) Fit the lower service deck, edge protection and four corner ties. Cover the central drop until access is functional.
8. **sill** (97) Fit the perimeter rail. Keep unused exits temporarily railed until their bridges are complete.
9. **posts** (95) Raise the illuminated gateposts.
10. **cornice** (244) Connect the post heads with a stepped double rim.
11. **ribs** (164) Build inward from the rim along the eight axial half arches and four diagonals. At height +8, set a lattice lamp at all four (±10, ±10) diagonal shoulders. These four lamps replace graphite in revision 2.
12. **halo** (76) Close the illuminated octagonal crown. Keep the vertical trunk open.
13. **arch** (10) Bridge the posts facing the workshop with silver Tyrian. Add the cyan center and stepped graphite brackets. Keep east 4 through 7 clear at south 16 for the first three blocks above the floor.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 328 |
| E | `chisel:tyrian` | 13 | variation=13 | 665 |
| L | `chisel:glowstone1` | 15 | variation=15 | 131 |
| M | `minecraft:concrete` | 2 | color=magenta | 156 |
| S | `chisel:tyrian` | 15 | variation=15 | 590 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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

### Y +9

![Layer 9](layer-9.svg)

### Y +10

![Layer 10](layer-10.svg)

### Y +11

![Layer 11](layer-11.svg)

## Southeast guard

[Guard blocks](southeast-guard.json) · [Java structure](southeast-guard.nbt)

Three Light glass blocks turn the corner above the black Tyrian sill. Keep the view through the glass clear. The dim positions outside this corner are over open air.
