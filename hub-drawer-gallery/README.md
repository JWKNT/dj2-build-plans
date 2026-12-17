# Hub Drawer Gallery

**In progress** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Start at the finished [north landing](../aster-north-landing/). Its 51 floor tiles and 16 rail blocks belong to the hall palette and have moved to that drawing. The first arch rises on its north row. The new floor starts one row farther north.
Atum limestone frames black granite piers. Cyan outlines the floor diamonds and magenta marks the center of each bay. Follow the overhead lamps along the ridge. Keep the central passage seven blocks wide at floor level and both rear paths open.
The [equipment overlay](storage.json) keeps all 128 drawer positions and the original eight controller and bus locations. Start with one pair of opposing panels. Each takes sixteen framed drawers in four rows. Match the sample with a black granite face and pale trim. Preserve filters, locks, upgrades and contents.
Face the west bank east and the east bank west. Reserve the block behind each second column for its controller. The eight limestone tiles below the bus positions stay in place until the network builder is ready. Test each bank separately before opening the next section.

## North service walk

The [north service walk](north-service/) is open under both banks. All 25 walking positions have two blocks of clearance and block light of at least 12. The [installed shared controller](north-service/link.json) replaces the separate rear hookups for west 1 and east 1. Skip their rear controllers, buses and cable drops. The two granite tiles at east offsets −4 and +4, height 0, north 22 are now oak trim. Apply this change over the architectural structure. Leave the drawer faces and rear service lanes clear. Both banks passed [individual transfer tests](north-service/link.json). All 32 drawer blocks in the first pair now have both locks set. Keep unused slots locked. Sort the mixed stock before assigning new bulk items and keep the shared storage bus at priority 1, above the hall drive at 0.

## Metals aisle

**Second pair of banks.** Use the [position list](metals.json) in place of the standard four-compartment drawers at north offsets 25 through 28. The image shows the order you see while standing between the banks. Copper and steel are nearest the hall. The outer columns stop one drawer lower than the center. Four solid cyan corners echo the ribs of the vault. The map shows assignments, including drawers waiting for their first sample.

![Two metal elevations viewed from the center aisle](metals.svg)

The shell is complete through north 29. Its 171 blocks include 85 floor tiles and 11 lamps. Cyan bands connect the new vault to the first arch, with magenta inlays along the ridge. All 60 walking positions measured at least 9 block light after the temporary lights came down.

All 28 cabinets face the center and have both locks set. Three oak links run behind row three on each side. The two rear paths retain two blocks of headroom. Both walls share the first controller and its single storage bus. Leave the second controller and bus positions unused.

The west link added exactly the iron, gold, coal and bone meal shown on the drawers. The east link matched the live glowstone count. Yellorium, Realmite, Ironwood and Relic passed a separate test. After one ingot of each moved from ME into its drawer, all four terminal counts returned to their starting values.

The installed Storage Drawers recipe helper found 19 metals with both block and nugget conversions. Ironwood, Yellorium, Relic and Energized Osmium convert between blocks and ingots only. Keep Red Alloy and HOP Graphite in ME storage. Neither returned a conversion. The remaining five drawers hold bone meal, lapis, redstone, coal and glowstone. Preserve those assignments and lock all 28 drawers.

Each listed conversion returned the original item in reverse. Test one ingot and confirm its return count in the actual drawer before moving shared stock. A block, nine ingots and 81 nuggets can describe the same material. Count it once.

## North Star

The [compass rose](north-star.json) hangs over the silver rail at north 29. Face north toward the end of the aisle. The magenta tips align with the center stripe and the two illuminated piers.

![North Star and its two lamp patterns](north-star.svg)

The nine granite blocks fill rows 3 through 5. The drawing shows the south face. Apply the pattern to the northmost sixteenth of the air at north 28. Each dark cut in the smaller drawing removes one bit from the inward face of a lamp at north 24. Both lamps still give block light 15. All 2,304 cells of the relief were checked.

When the gallery grows, keep the rail in place while moving the nine relief tiles, then the granite and magenta frame. Leave the carved lamps in the pier. Reassemble the rose at the new end with its four tips on the axes.

## Drawer assignments

For the first two banks, put the most frequently used materials closest to the hall. Number the rows from the bottom. A framed block holds four compartments.

| Row | West bank | East bank |
| --- | --- | --- |
| 4 | Wood | Overflow |
| 3 | Lighting and glass | Dyes and dusts |
| 2 | Tyrian finishes | Metals |
| 1 | Concrete | Stone, cobble, sand and gravel |

The table gives the sorting plan. Check the live label and contents before moving any supplies. Keep the existing network connected and lock every empty compartment.

## First pair of bays

![Cross section at the second arch and front view of the first west drawer bank](sections.svg)

The [checked positions](progress.json) cover ten new floor rows and both finished vaults. The [temporary end rail](end-rail.json) closes all three lanes at north 29. The 13 silver panels fit between four permanent black granite posts. The old rail at north 24 is gone. All 60 clear floor positions in the second bay measured at least 9 block light after removal. Enclose the next end before moving this rail.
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
| A | `atum:limestone` | 0 |  | 343 |
| C | `minecraft:concrete` | 9 | color=cyan | 68 |
| K | `undergroundbiomes:igneous_stone` | 1 | type=black_granite | 289 |
| L | `chisel:glowstone1` | 15 | variation=15 | 52 |
| M | `minecraft:concrete` | 2 | color=magenta | 17 |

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
