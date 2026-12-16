# Aster Hall · ME hub

![Aster Hall, floor plan and both controller frames](overview.png)

**In progress** · House lead · Revision 3

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

**Aster Hall** · 33 × 33 · 945 floor positions including the hatch · North up. The floor, gallery below and overhead frame use five architectural finishes. Equipment is a separate overlay.
[Machine positions](equipment.json) · [Machine structure](equipment.nbt) · [Reserved volume](services.json) · [Crew assignments](../CREW.md)
The [plan](plan.json) uses one shared origin for every team. For example, run `python3 lookup.py me-hub X Y Z --phase west` from the repository root with the floor center. Use `--reserved` to see the ducts, bays and access lanes. Coordinates in both JSON files are relative to that center. Structure imports start at their own minimum corners.
[Construction progress](progress.json) records verified blocks by phase and position. The `temporary` list gives east, up and south offsets followed by the current and intended finishes. The working hatch replaces the last temporary cover. All 1,870 structural positions have been checked during construction. Keep the permanent gallery doorway and three installed network ports as shown below. The [stepped roof](../hub-vault/) uses the same center and five materials. Check the floor in person before walking or replacing temporary blocks.

## Roof

The [petal vault](petal-vault/) adds 552 blocks between the existing ribs. Use its [ceiling plan](petal-vault/ceiling.svg) to line up the colored bands. The aperture above the controller stays open.

## Circulation and fit-out

The [casting walk](../hub-approach/) now has two lanes. Enter the four-wide arch between the south pillars at east 3 and 8. Leave the graphite bases of both pillars intact. Use the central south gate for the controller and the new arch for the storage bay.

Both five-wide main aisles passed the [opening survey](aisles.json). All 305 distinct floor positions had two blocks of clear headroom. The lowest block light was 9. Recheck lighting after equipment and controller installation. The north gate is open to the [drawer gallery](../hub-drawer-gallery/). The east road reaches the foundry. Keep the [remaining guards](gates.json) at the west gate and the west corner of the south opening. Leave three walking lanes at the south gate.

Approach from existing storage in the south. Crafting and tool racks go southwest. Storage and terminals go southeast. Leave the northwest bay for casting and the smeltery with access through the west gate. Drives, interfaces and later expansion go northeast. Keep the inner corners open for users of the terminals. Each bay has 49 floor positions and six blocks of clear height. Preserve four five-wide aisles.
Commission in stages. Start with the south entrance, spine and core, then open both southern bays. Keep the drawers and crafting stations working through the transition. Run the first controller on the front edge at (0, 3, 2). Test the first terminal and a sample item in both directions before moving bulk storage. Keep a physical fallback chest accessible. Move the smeltery only once casting, drainage and tank access are ready.
### Southwest workshop

The [five-machine workshop](southwest-workshop/) faces the cross aisle. Its curing bath has moved onto the floor lamp at west 6, south 10. Use the two ends and leave the source in the middle. A compact crafting and repair bench fits east of the frame. Leave south 8 open between the workshop and bath.

### Starter network

The [starter layout](starter.json) fits in the southeast storage row while the east wing is open. Face south toward the three finished walking lanes. Leave the center, overhead space and lower ring free. Use the [controller structures](equipment.nbt) for the final equipment envelope.

Two iron chests are ready for use. From the central aisle, face south toward the lit divider. The sign marks the left chest “Spare supplies” for use during outages. Use the right chest marked “Drop items” for manual deposits. Both opened with 54 slots. Keep both lids clear. The [starter plan](starter.json) records the installed equipment separately from the future ME positions.

| Position | Use |
| --- | --- |
| (5, 2, 5) | First terminal, reached from (5, 1, 4) |
| (6, 1, 5) | Starter drive |
| (7, 0, 5) | Power input |
| (6–7, 2, 5) | Connection space above drive and power |
| (8, 1, 5) and (10, 1, 5) | Manual drop-off and physical fallback chest |

The [six-wide fascia](console.json) is installed. All 14 trim blocks passed inspection. The three rear lanes are clear at both walking heights. The listed cable covers are still pending. Leave the lids at east 8 and 10 clear. Remove the marked panels one at a time as terminals arrive.

Reserve a three-wide, two-high console facing north at east 5–7, heights 2–3, south 5. The six faces share a cable backing over the drive. Keep the central approach at south 4 clear and leave both chest lids free. Start with one terminal at east 5, height 2.

Keep existing storage available. The first powered deposit and retrieval passed. Once the north side has a continuous approach, turn the terminal toward the central aisle and transfer the drive to the northeast bank. Keep the same terminal position.

### First three controllers

After the shell, follow the [first storage link](first-link.json). All coordinates use the hall floor center. The three positions fall within the final equipment frames.

| Role | Relative position | Connection |
| --- | --- | --- |
| Main | (0, 3, 2) | Two clear levels above the front floor port |
| Main extension | (1, 3, 2) | Touches the first controller on its east face |
| Transport subnet | (1, −3, −4) | Top east corner of the lower ring, facing the overhead cable |

The first 18 positions run from the lower controller to the drive. At (0, −1, 2), branch upward through the two final cable positions at levels 0 and 1. Mount the input at (0, 2, 2) facing up into the controller. The output at (6, 0, 5) faces up into the drive. Count 20 cable blocks along the route and two cable cores sharing the tunnel blocks, for 22 cables total. The mounted input needed its own core to bridge the visible gap. Keep the direct fallback disconnected during the tunnel test.

Tunnels paired and main controller online. All four insulated spans are connected. A cable anchor went into the powered terminal and back into inventory. The drive holds ten 1K cells. The extra smart core under the east controller takes the total to 23. Three glass cores serve the drive and terminal. At each quartz fiber tap, retain the fiber between the cable core and the neighboring device. Six graphite facades cover the exposed console cables. Check spare channels before adding devices. Keep both chests accessible.

### Power from the workshop

The [workshop feed](power.json) runs below the deck. Four insulated MV spans reach the storage side. The measured curves use the same anchor as the shell. The third cable dips to 1.82 blocks above the edge of the west walking lane. Keep the low edge clear and check for a higher mounting point before expanding the walk. Leave the workshop junction in service.

The acceptor replaces graphite at (7, 0, 5). The last measured MV wire now ends at (7, −1, 6), one block south of the original connector position. Verify its attachment before changing the feedthrough. The [foundry branch](../foundry-service-walk/power-study.json) leaves the last relay. The glass cable above shares its block with quartz fiber. The terminal has power. Recheck the workshop under load.

### Workstation clearances

The [equipment allowances](fit-out.json) use the shell floor anchor. The [northwest casting bay](northwest-casting/) occupies 7 × 6 × 6 blocks, plus two pendant blocks under the diagonal rib. The vessel floor, first course masonry, west collection line, west tables, basins, faucets, drains, cast chest, lights and recessed supply cabinet are in place. Keep the south controller at `(-7, 2, -5)` accessible from the aisle. The feed hopper shifts west. Test the short conduit, both outputs and the dry vessel lighting before transferring stock.

Place the first terminal at the northwest corner of the storage bay opposite the crafting island. Face the drive bank west. Three clear blocks separate the two storage rows and the tool benches. The fitted equipment sits above the finished deck. The allowances indicate reserved space and port positions only.

### Storage capacity

The [drawer branch](drawer-link.json) runs south above the service walkway and turns west under storage. All 21 glass cables, the second tunnel output and the storage bus are fitted. Removing one item at the drawer reduced the terminal total by one. Keep the connected drawers in place through migration. Confirm the new banks at the terminal before retiring this branch.

The [north gallery](../hub-drawer-gallery/) reserves 128 additional framed drawer positions beyond the gate for bulk storage. Keep the wall by the terminals for frequently used items.

The [equipment plan](fit-out.json) reserves two banks of eight drives. They face the west aisle at east offset 5. Use four rows at heights 1 through 4. Split the columns across south offsets −9 and −8 in the north bank and −6 and −5 in the south bank. Leave −7 for a graphite divider and reserve separate cable space behind each bank at east offset 6. Keep east offset 7 clear for maintenance. Start from the south bank nearest the terminal. Plan one eight-channel branch per bank and check actual network use as drives come online.

Facing south from the storage aisle, the rear wall at south offset 9 holds two 2 × 4 drawer banks at east offsets 5–6 and 9–10. Each includes a drawer controller in its bottom row. Two early bulk crates fill the gap at 7–8, height 1. Reserve four storage buses facing north at south offset 10, height 1. Offsets 5 and 9 serve the drawer controllers and 7 and 8 serve the crates. Keep the floor light at offset 6 clear. Check that one test stack in each bank appears exactly once at the terminal before importing bulk stock. Remove the crate buses when those crates retire.

## Network layout
Reserve a 5 × 5 × 5 envelope at levels 3 through 7 above the center. The 44 edge positions form a hollow cubic frame. The separate 1 × 3 × 3 P2P ring uses eight controllers in a vertical plane below and north of the center. The first two main blocks and the first subnet block are installed. Keep the other positions clear. Keep transport and main networks separate. Use isolated power transfer and label both ends of each tunnel before adding loads.
The [lower access bridge](../hub-service-walk/) connects the existing gallery to the south edge. The [gallery survey](gallery.json) covers all 95 walking positions around the shaft. Each had two clear blocks above the floor and at least 10 block light at foot level. The remaining deck position carries the ladder support. Five concealed cells were checked before the posts went up.

**Leave the bridge doorway open.** After completing the 240-block construction stage, we removed the temporary graphite rail at (4, −5, 6) and walked through. The structure file includes that rail for construction. Keep the tread below it. The five west-facing ladder blocks and flush hatch are installed and tested in both directions. Enter from the west, climb out to the east and close the hatch afterward. Keep the two landing tiles clear. The ladder occupies one of the original walking positions.

The service gallery at level −6 has a hatch at (4, 0, 3). Run parallel three-wide, two-high trunks at levels −2 and −1. West serves machines and casting, east serves crops and processing, north serves magic and future wings, south returns to the original base. Keep the lower shaft for mob farms and lower floors and the upper shaft for roof services. These paths reserve space for several independent lines. Keep the middle of the intersection clear for crossings. Feed the controller through removable plinth tiles directly below its lower edges. Use the center void for the upper backbone.
Silver Tyrian provides the light field, graphite frames it, cyan traces the aisles, magenta marks the crown and bay thresholds, and lattice glowstone supplies light. Verify block light after equipment is installed.

### Cable routes by layer

![Underfloor routes and risers](cable-paths.svg)

Use the [ordered cable positions](cable-paths.json) as a placement guide. Each triple is east, up and south relative to the center floor tile. The drawing shows two vertically separated layers from above. Diagram colors identify networks. Keep the five existing finishes on exposed faces.

1. **First controller.** Place it at (0, 3, 2). The starter link takes 14 cable positions including the two floor ports. Run down through (0, 0, 2), south at level −1 to (0, −1, 5), east to (6, −1, 5), then up through (6, 0, 5) to the drive. Keep the drive connected to the terminal above. Leave the adjacent power column at east 7 clear. Fit matching graphite covers over the exposed ports when available. Keep the floor intact until each replacement is in hand.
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
