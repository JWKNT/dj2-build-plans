# Hub Drawer Gallery

**In progress** · House lead · Revision 3

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [north crosswalk](north-crosswalk/) extends the service deck to the third pair of banks. Apply its center opening at north 23 over the original rail plan.

Start at the finished [north landing](../aster-north-landing/). Its 51 floor tiles and 16 rail blocks appear in the landing drawing. The first arch rises on its north row. The new floor starts one row farther north.
Atum limestone frames black granite piers. Black granite traces a pair of pale paths around each lamp. Continue the pattern through the future bays. Follow the overhead lamps along the ridge. Keep the central passage seven blocks wide at floor level and both rear paths open.
The [equipment overlay](storage.json) keeps all 128 drawer positions and the original eight controller and bus locations. Start with one pair of opposing panels. Each takes sixteen framed drawers in four rows. Match the sample with a black granite face and pale trim. Preserve filters, locks, upgrades and contents.
Face the west bank east and the east bank west. Use the shared link for the first three pairs. The controller and bus positions marked omit are only reference points. The eight limestone tiles below the bus positions stay in place until the network builder is ready. Test each bank separately before opening the next section.

The [Ridge Arcade](ridge-arcade/) ties the outer edges of the gallery to the ridge. See the [exterior elevations](ridge-arcade/profile.svg) for all six footings.

## Gallery banners

[Pattern layers and supports](banners.json) · [Java structure](banners.nbt)

Look north from the landing. Read the banners in pairs, leaving the compass visible between them. All six face south at height +6, two blocks either side of center.

| North | Mark | Bank |
| --- | --- | --- |
| 18 | Violet cross with a white center | Parts |
| 23 | Blue diamond with a white center | Metals |
| 28 | Green peak over brown ground | Building supplies |

Use 36 white wool and six sticks for six blanks. Make one of each design in the order listed in the pattern file, then copy each onto a spare blank. Mount them on the south faces of the arches one block farther north. The installation changed six of 3,300 surveyed blocks. Each hanging position has five clear blocks below and light level 12 underneath.

## Ridge windows

[Installed glass](ridge.json) · [Java structure](ridge.nbt)

The three bays have twelve narrow skylights. Look up between each banner pair and the next arch. At height +7, fit Steel Glass, Light Glass and Steel Glass on each side of the central ridge at north 20, 23, 25, 28, 30 and 33. Leave the lamps and center stripe in place.

The two surveys matched at 3,264 of 3,300 positions. The only changes were 24 Steel Glass and 12 Light Glass blocks in the openings. Light along the aisle ranges from 11 to 14.

## North service walk

The [north service walk](north-service/) is open under both banks. All 25 walking positions have two blocks of clearance and block light of at least 12. The [installed shared controller](north-service/link.json) replaces the separate rear hookups for west 1 and east 1. Skip their rear controllers, buses and cable drops. The two granite tiles at east offsets −4 and +4, height 0, north 22 are now oak trim. Apply this change over the architectural structure. Leave the drawer faces and rear service lanes clear. Both banks passed [individual transfer tests](north-service/link.json). All 32 drawer blocks in the first pair now have both locks set. Keep unused slots locked. Sort the mixed stock before assigning new bulk items and keep the shared storage bus at priority 1, above the hall drive at 0.

## Metals aisle

**Second pair of banks.** The [position list](metals.json) records 27 assigned drawers and 1 open position. Face each bank from the center aisle. North 25 is nearest the hall. At that end, osmium sits at floor level in the west bank and copper faces it across the aisle. Each limestone corner caps a three-drawer column.

![Two metal elevations viewed from the center aisle](metals.svg)

The metals aisle ends at north 29. Its 171 blocks include 85 floor tiles and 11 lamps. Black granite marks each lintel and the two ends of the ridge. All 60 walking positions measured at least 9 block light after the temporary lights came down.

All 28 cabinets face the center and have both locks set. Three oak links run behind row three on each side. The two rear paths retain two blocks of headroom. Both walls share the first controller and its single storage bus. Leave the second controller and bus positions unused.

The west link added exactly the iron, gold, coal and bone meal shown on the drawers. The east link matched the live glowstone count. Yellorium, Realmite, Ironwood and Relic passed a separate test. After one ingot of each moved from ME into its drawer, all four terminal counts returned to their starting values.

**Nether Quartz** is at west 4, north 26, level 3. Count crystals once. With 37 crystals, the terminal also listed nine blocks. Withdrawing four crystals changed the displays to 33 crystals and eight blocks. Returning them restored both counts. The linked Glowstone drawer also uses four dust per block.

Read the stored item in each drawer before inserting a new material. The displayed block, ingot and nugget counts refer to the same stock. A single ingot can show as nine nuggets. Keep unassigned positions locked until a new sample is ready. Keep Red Alloy and HOP Graphite in ME storage. Neither returned a conversion in the recipe test. Check both directions with one sample before moving shared stock.

## Third bay

The [checked shell](progress.json) reaches north 34. The five new rows contain 82 black granite blocks, 78 Atum limestone blocks and 11 Neon lamps. All 11 lamps measured block light 15. The [silver rail](end-rail.json) closes the north end. All three lanes are open at north 29. The shared storage link remains live. Leave the first two pairs of banks and their rear paths clear.

The third pair has 32 framed cabinets and 128 compartments. All cabinets face the aisle and have both locks set. The [equipment drawing](storage.json) gives the exact positions of the six oak trim blocks behind the third row. They connect the new banks to the metals aisle. Leave the two blocks below each trim clear.

Stand in the center aisle facing the bank. Use the bottom cabinet nearest the hall. These are the original eight assignments. The second west cabinet is listed below. Keep all slots locked.

| Bank | Top left | Top right | Bottom left | Bottom right |
| --- | --- | --- | --- | --- |
| West 3 | Sand | Sky Stone | Coarse dirt | Gravel |
| East 3 | Terracotta | Atum limestone | Cracked Atum limestone | Chalk |

Connecting each side added one of each sample to the network. A separate transfer through the terminal added a second Sky Stone block to the west drawer and a second limestone block to the east drawer. The network totals stayed the same after both transfers.

The far row at north 33 is eleven blocks north of the shared controller. Its configured reach is twelve blocks. Plan a separate connection for the fourth bay before putting items there.

### West wall bulk storage

Stand in the center aisle facing west. The first two cabinets in the bottom row share the existing storage bus. The left cabinet has a Storage Upgrade II and a Storage Upgrade III for 6,144 blocks per slot. The right cabinet has a Storage Upgrade II for 2,048 per slot. Keep both locks on and leave void upgrades out.

| Facing west | North 30, left cabinet | North 31, right cabinet |
| --- | --- | --- |
| Top left | Sand | Netherrack |
| Top right | Sky Stone | End Stone |
| Bottom left | Coarse Dirt | Soul Sand |
| Bottom right | Gravel | Nether Bricks |

Use the full Nether Bricks block. Glowstone belongs in the compacting bank. See the `bulk_storage` entries in [the equipment drawing](storage.json) for the registry names.

## North Star

The [compass rose](north-star.json) hangs over the silver rail at north 34. Face north toward the end of the aisle. The limestone tips align with the center stripe and the two illuminated piers.

![North Star and its two lamp patterns](north-star.svg)

The nine granite blocks fill rows 3 through 5. The drawing shows the south face. Apply the pattern to the northmost sixteenth of the air at north 33. Each dark cut in the smaller drawing removes one bit from the inward face of a lamp at north 24. Both lamps still give block light 15. All 2,304 cells matched before and after the five-block move.

### Winged lamps

The new sill sits on the silver rail at height 2. Leave the limestone tip in place between the two lamps. The [six panels](north-star.json) include exact cut and placement layers. Facing north, cut the stars from the south faces of the Neon lamps. Build the feathers in the last sixteenth of the space immediately in front of the granite. Each lamp supplies both of its wings. The lowest block light across the last four rows of the main aisle increased from 9 to 11.

![Lamp cuts and granite inlay](winged-lamps.svg)

Recover these six details before taking down the rail. When the gallery grows, keep the rail in place while moving the nine relief tiles, then the granite and limestone frame. Leave the carved lamps in the pier. Reassemble the rose at the new end with its four tips on the axes.

## Drawer assignments

For the first two banks, put the most frequently used materials closest to the hall. Number the rows from the bottom. A framed block holds four compartments.

| Row | West bank | East bank |
| --- | --- | --- |
| 4 | Wood | Overflow |
| 3 | Lighting and glass | Dyes and dusts |
| 2 | Tyrian finishes | Metals |
| 1 | Concrete | Stone, cobble, sand and gravel |

The table gives the sorting plan. Check the live label and contents before moving any supplies. Keep the existing network connected and lock every empty compartment.

![First bay elevations and individual slots for oak, timber, glass, stone, Big Tiles, rods, powders, processors, machine parts, conduits and spare presses](first-bay.svg)

### West wall by the hall

Face west. The first cabinet in row three holds glass. Plain glass sits above Steel Glass on the left. Hardened Glass sits above Light Glass on the right. Leave one gold Storage Upgrade III in place for 4,096 of each.

The oak cabinet sits immediately above the glass at north 20. Facing west, look for plain oak planks over logs on the left, with smooth oak planks over slabs on the right. Each compartment holds 512.

The timber reserve is in the top row, third cabinet from the left. Birch and jungle logs are on top, spruce and dark oak underneath. Both gold Storage Upgrades III stay installed. Each slot holds 8,192 logs. Use the existing storage bus and keep both locks on. Leave the [farm and resin buffers](../hub-service-walk/farming/west-terraces.md#count-the-birch-reserve) in place.

### East wall by the hall

Face east. The cabinet nearest the hall is on your right. These twelve cabinets are sorted and connected. Keep both locks set. Rows count up from the floor.

| North | Row | Top left | Top right | Bottom left | Bottom right | Per slot |
| --- | --- | --- | --- | --- | --- | --- |
| 20 | 1 | Black Granite Cobblestone | Quartzite Cobblestone | Black Granite | Quartzite | 4,096 |
| 21 | 1 | Granite | Andesite | Diorite | Stone | 6,144 |
| 23 | 1 | Granite Big Tile | Andesite Big Tile | Diorite Big Tile | Cobblestone Big Tile | 512 |
| 23 | 2 | Iron Rod | Aluminium Rod | Steel Rod | Treated Stick | 512 |
| 20 | 3 | Silicon | Blizz Powder | Gunpowder | Sulfur | 4,096 |
| 21 | 3 | Basic Capacitor | Double-Layer Capacitor | Octadic Capacitor | Infinity Bimetal Gear | 512 |
| 22 | 3 | Calculation Processor | Logic Processor | Pure Certus Quartz | Engineering Processor | 512 |
| 23 | 3 | Simple Machine Chassis | Soul Machine Chassis | Industrial Machine Chassis | Enhanced Machine Chassis | 512 |
| 20 | 4 | Item Conduit | Ender Fluid Conduit | Redstone Conduit | Ender Energy Conduit | 512 |
| 21 | 4 | Copper Gear | Tin Gear | Nickel Gear | Gold Gear | 512 |
| 22 | 4 | Calculation Press | Logic Press | Silicon Press | Engineering Press | 512 |
| 23 | 4 | Steel Casing | Machine Frame | Gold Casing | RF Powder | 512 |

Look directly above the processors for the spare presses. Calculation, Logic and Engineering match the slots below. The Silicon Press sits above the Pure Certus Quartz. Leave the four working presses in their machines.

The [Southwest Workshop](../me-hub/southwest-workshop/rear-feed.md) supplies the processors at north 22. They share their cabinet with Pure Certus Quartz Crystals.

The four Big Tiles at north 23 follow the stone layout at north 21. The bottom right holds the cobblestone version of Big Tile.

The powders face the glass cabinet across the aisle. Keep one Storage Upgrade III in this cabinet. Leave the four compartments locked and keep void upgrades out of the gallery.

The stone cabinet at north 21 holds one Storage Upgrade II and one Storage Upgrade III. Keep both installed. Press 04 returns rods to ME. The first row keeps the two Underground Biomes cobbles directly above their matching stone. See the [live assignments](storage.json) under east 1 for exact item names.

## First pair of bays

![Cross section at the second arch and front view of the first west drawer bank](sections.svg)

The [checked positions](progress.json) cover fifteen new floor rows and three finished vaults. The [temporary end rail](end-rail.json) closes all three lanes at north 34. The 13 silver panels fit between four permanent black granite posts. The earlier rails at north 24 and north 29 are gone. All 60 clear floor positions in the second bay measured at least 9 block light after removal. Enclose the next end before moving this rail.
The [equipment register](storage.json) covers 32 framed drawers in the first pair and 28 compacting drawers in the second. The framed drawers have four compartments each. Keep the rear service lanes clear.

Read the arch from the hall, looking north. Face west for the smaller drawing. Its first drawer column is nearest the hall. The east bank reverses that view, with the first column on the right. The dark four-part squares are drawer blocks. The graphite tile marked E belongs to the [landing](../aster-north-landing/).

## Construction order

1. **floor** (374) Build one pair of banks at a time from south to north. Set the flush lamps as each section advances.
2. **guard** (59) Carry both outer rails forward with the deck. Enclose the far end before opening the hall gate.
3. **bays** (82) Set the piers first. Leave the four by four recesses clear for drawers. Fit the short lintels after the piers.
4. **roof** (254) Build each stepped arch from both sides toward the center. Join the ridge and check the lamps above the capitals from the roof.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `atum:limestone` | 0 |  | 353 |
| K | `undergroundbiomes:igneous_stone` | 1 | type=black_granite | 364 |
| L | `chisel:glowstone1` | 15 | variation=15 | 52 |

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
