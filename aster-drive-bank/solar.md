# Solar Flux orders

[Exact 3 × 3 grids](solar-grids.json) · [North interface slots](patterns.md#north-interface) · [Order calculator](solar_order.py)

**Panels I through VIII passed live ME orders.** The north interface has patterns for Mirrors, Photovoltaic Cells I through IV and Panels I through VI. Each installed grid has a one-based `northSlot` in the JSON. The west interface delivered three Cells V and two Panels VII. Slots 10 through 12 now hold Cell VI, Panel VIII and Green Glass. Tier VIII can request Enhanced Ender Alloy through ME. The active cores still need to be stocked. All five higher panel patterns, their cells and their glass are also installed. The five higher tiers still need late-game parts before a live trial.

## Large orders on the 64k CPU

The independent [64k CPU](../me-hub/southwest-workshop/west-feed.json) delivered four Tier VI panels in one 15,803-byte request. The old 8k pair stayed online. No panel was in storage. The order made 128 Tier I, 64 II, 32 III, 16 IV, eight V and four VI. The 59 recipes scheduled 2,655 items, including 42 Energized Dark Ingots. Keep refined fuel in the transposer when repeating the job.

To reproduce the material estimate, use the [withdrawals from this order](example-64k.json).

```sh
python3 solar_order.py 6 4 --installed --spare-first --stock example-64k.json
python3 solar_stage.py 6 4 --max-starters 128 --max-units 2655 --spare-first --stock example-64k.json
```

`--spare-first` replays an order from before Basalz Powder came from obsidian. Leave it out for a new order. The planner then uses cobblestone and falls back to stored Basalz Rods.

The exact totals are in `largeCpuTrial` in [solar-grids.json](solar-grids.json). Use the ME confirmation window for the current byte count. A shortage in an external tank or infuser can stop an accepted order.

## Repeat the first run

1. Request eight Solar Panels I. The first order made 12 Mirrors, four Electrical Steel and 12 Birch Planks. It drew four Mana Dust from storage.
2. Request four Solar Panels II. One Piston and all eight Tier I panels went into that batch.
3. Request four Solar Panels III. ME used the four stored Tier II panels, made another four from eight new Tier I panels and built six Photovoltaic Cells I. The first order drew four stored Invar Gears. Press 02 now supplies those from slot 7.
4. Request two Solar Panels IV. The 471-byte job used all four Tier III panels and eight Dark Steel Ingots. It made three cells of each of the first two tiers, eight Stone Gears, two Infinity Bimetal Gears and two Dark Bimetal Gears.
5. Request two Solar Panels V. The 1,091-byte order on the 4k CPU consumed two stored Panels IV and made two more. It made 16 Panels I, eight II, four III, 36 Mirrors and three Mana Dust. The glass colors were already in storage.
6. Request two Solar Panels VI. With the two Tier V panels from step 5 and no Mana Dust in storage, the first quote needed 4,518 bytes. The largest CPU had 4,096 bytes. Request 24 Mana Dust first, then submit the panel order again after the dust arrives.

| Completed order | Bytes | What ME made |
| --- | ---: | --- |
| 24 Mana Dust | 1,207 | Five GP Powder, ten RF Powder, and 24 of each component dust |
| Two Panels VI | 3,335 | 72 Mirrors, 32 Panels I, 16 II, eight III, four IV, two V and two VI |

The second order also made 24 Cells I, 12 II, six III and three IV. It used the two stored Tier V panels alongside the two new ones. All three glass colors, three Empowered Palis and two Empowered Diamatine were in storage. Job size depends on what is already in ME. Refresh the quote if stock changes.

**Single order on the expanded CPU.** With two Tier V panels and no Mana Dust in storage, ME delivered two Tier VI panels in one 5,070-byte request. The two adjacent 4k storage blocks accepted the job. It included 24 Mana Dust, 72 mirrors and 32 Tier I panels. Use the two-step method above if the larger CPU is busy.

**Parallel production.** A 3,868-byte request delivered two fresh Tier VI panels on the expanded CPU. ME used twelve stored Tier I panels and two Tier V panels. It made twenty more I, sixteen II, eight III, four IV and two V along the way. That order also completed three Empowered Palis through the Empowerer. A 747-byte job on a second CPU supplied twelve new Tier I panels for the next run. Verify both item counts before starting the next order. The byte cost changes with the contents of storage.

Keep freshly crafted panels in ME until they reach their intended tier. Check the stored item tags before using a previously installed panel in a pattern.

## Choose the next ME request

[Batch planner](solar_stage.py) · [Example stock for Tier VI](example-vi.json)

Run this command from the `aster-drive-bank` folder to replay the parallel production example.

```sh
python3 solar_stage.py 6 2 --spare-first --stock example-vi.json
```

The example contains only the exact withdrawals and the two existing Tier VI panels. The planner asks for **two additional Tier VI panels** and expects four after delivery. It counts 736 outputs including intermediates. This matched the live request, which used 3,868 bytes.

For your build, replace the example with a JSON map of stored item IDs and counts. Give the tier and the number of new panels wanted. Keep installed panels out of the stock file. Read `nextOrder` for the highest useful batch you can request now. Check the quote in the terminal. Update stock after delivery and subtract any finished panels of the target tier from your remaining order. The `supply` list covers the full goal, so it can still contain shortages while a lower tier is ready.

The planner uses whole batches. Tier II yields four. The other panel patterns yield two. The default limits allow up to 32 new Tier I panels and 1,060 total recipe outputs per request. These counts help divide work. ME determines the byte cost. If the CPU is busy, try `--max-starters 12 --max-units 150` and review the smaller quote. Specify `--osmium-stock` to check the load in the compressor. A null `nextOrder` means no panel batch fits the stock and limits. Check the supply list, machine buffers and the limits before retrying.

### One request through all eight tiers

Run the [second roof order](example-viii.json) from this directory with the compressor loaded.

```sh
python3 solar_stage.py 8 2 --spare-first --stock example-viii.json --osmium-stock 23
```

ME delivered two more Tier VIII panels in a single 5,433-byte order. It started with eight Tier I panels, two each of V, VI and VII, three Cells VI and **two activated Enhanced Ender Cores**. The example includes the other exact withdrawals. The compressor supplied 16 Refined Obsidian Ingots using its own osmium reserve.

| Panel tier | I | II | III | IV | V | VI | VII | VIII |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| From storage | 8 | 0 | 0 | 0 | 2 | 2 | 2 | 0 |
| Made in this order | 24 | 16 | 8 | 4 | 2 | 2 | 2 | 2 |

The 68 recipes scheduled 1,025 outputs including 63 Mirrors. The planner matched every job and count on the ME confirmation screen. The 8k CPU took this order while the first two panels stayed online. Keep [core activation](#tier-viii-supply-plan) separate until an automatic interaction has been tested.

## Budget the upgrade

Run `python3 solar_order.py 6 2` in this folder for two new Tier VI panels. To credit stored parts, add `--stock stock.json` and supply item counts such as `{"solarflux:solar_panel_4@0": 2}`. The calculator counts whole batches and carries surplus forward. It stops at the inputs to the 25 solar recipes. Add `--upstream` to count ingredients using [ME recipes](recursive-orders.json) and planned glass and Ender Core recipes. The estimate stops at supplies without a recipe. It does not check the machines, CPU space or availability of future technology. Count each compacting drawer in one form only.

Use `python3 solar_order.py 7 2 --installed --stock stock.json` to restrict the calculation to the patterns confirmed in ME at this revision. Read `make` for machine jobs and `supply` for everything you still need to provide. If the panel itself has no installed pattern, it appears in `supply` and the job list is empty. Use `--upstream` to see the full planned route instead. Neither mode reads live inventory.

### Prepare crystals at Daybreak

Use `python3 solar_order.py 7 2 --installed --daybreak --diamond-charge 0` to count the extra work at the [Empowerer](../empowerer/). With no stock, the pair needs nine Empowered Palis, four Empowered Diamatine and two Empowered Emeradic. For these crystals the installed recipes can now press nine Lead Gears and smelt four Vivid Alloy from four Energetic Silver and four Ender Pearls. The Reconstructor also needs to make a fifth plain Diamatine for the Pulsating Crystals used in the slime alloy chain.

The [crystal line](../empowerer/#solar-crystal-line) handles these three crystals and Empowered Restonia. The [Reconstructor](../empowerer/#reconstructor) supplies Palis from lapis, Diamatine from diamonds, Emeradic from emeralds and Restonia from redstone. Slot five also supplies Prismarine Shards from Nether Quartz for the east stand of the Empowered Palis recipe. Both stations appear in `make` with `--installed`. The optional `daybreak` list is empty for these recipes. With enough plain crystals and side ingredients, the panel order sends each set of five items to the correct positions and receives the result back into ME. A single request returned two Empowered Palis. Individual tests returned one Empowered Diamatine and one Empowered Emeradic. Check the [routing file](../empowerer/routing.json) for the order sizes and stock changes.

### Obsidian supply

The [foundry](../aster-foundry/README.md#obsidian-pair) processes one Cobblestone per missing Obsidian. In the calculator, `obsidianFoundry` counts only the blocks the machines have to make. The lava comes from melting Cobblestone. The Unending Bowl refills the water. Check `supply` for the net Cobblestone shortage after using stored blocks.

### Diamond supply

The SAG Mill at east 14 has a processing pattern in slot 4. One Diamond Ore returns two Diamonds. A third Diamond and Pulverized Coal are chance outputs. Leave both off the pattern. The first 44-byte order took 4 ore and returned 10 Diamonds. Use a Soularium Grinding Ball to improve the chance of additional drops.

For panel ingredients, `diamondMill.oreToProcess` counts whole ore blocks and `supply` shows how many are missing. The separate infuser estimate uses any leftover Diamonds first. Its `extraOreToProcess` counts additional ore, and `extraOreToGather` subtracts remaining stock. Add only that last figure to the shortfall in `supply`.

### Charge the diamond infuser

The ME quote omits infusion charge. With no parts in storage, a pair of Tier VI panels needs 32 Refined Obsidian Dust. That consumes 320 units of diamond infusion, or four Compressed Diamonds from an empty infuser. The installed recipes now use 27 raw diamonds for two Tier VI panels from scratch, including three for Diamatine. With an empty infuser and no discs, budget 31 diamonds in total. A separate order for four discs used 40 bytes and four diamonds. The pending Machine Frame finished after the refill. No discs remained visible in ME. Look for progress in the CPU and check the local charge before repeating an order.

Run `python3 solar_order.py 6 2 --installed --diamond-charge 0` for an empty infuser. Substitute the measured charge in units and pass the same stock file used for the panel order. Each loose disc in ME offsets 80 units. The `diamondInfuser` estimate counts Refined Obsidian Dust and Reinforced Alloy. It keeps the refill separate from the main quote so the diamond cost for GP Powder is counted only once. Order the indicated discs first. Allow for any other jobs running on the same machines.

### Budget the compressor supply

An 80-byte ME request took eight Refined Obsidian Dust and returned eight Refined Obsidian Ingots. The order window only showed the dust. Check the lower slot on [MEK 04](../east-machine-gallery/#station-upgrades) before sending a large job.

Run `python3 solar_order.py 8 2 --installed --stock stock.json --diamond-charge 0 --osmium-stock 47` with the actual infusion charge and the number of Osmium Ingots in the machine. Keep that slot out of the ME stock file. The `osmiumCompressor` budget allows one ingot per Refined Obsidian at eight Speed and eight Energy upgrades. It ignores gas in the tank and assumes no competing jobs. Check the supply between batches.

Use `ingotsToLoad` to plan refills. The slot holds at most 64 ingots at once. The calculator first reserves ingots needed for ordinary ME recipes. Its `oreToTriple` assumes one Rich Slag per Osmium Ore for three ingots at the induction smelter. `extraOreToGather` deducts ore on hand. Check Rich Slag separately. A pair of Tier VIII panels from scratch needs 128 Refined Obsidian Ingots, so even a full input slot needs a refill.

## West solar workbench

The `plannedBranch` array in [the grids](solar-grids.json) gives one-based slot numbers and exact inputs checked against the pack. Slots 1–36 are installed and marked with `westSlot`. Thirty-six slots are enabled. Each expansion card adds nine more.

Use the [west feed](../me-hub/southwest-workshop/west-feed.json). Starting at the 4k CPU, step north to the cable, north again to the interface and north once more to the assembler. All four blocks are one level below the hub floor. Open the interface from the lamp in the lower aisle. The second 4k storage block extends the CPU one block south. Keep the service aisle underneath clear.

| Slots | Purpose |
| --- | --- |
| 1–5 | Light Blue Dye, Cyan Dye, Light Blue Glass, Cyan Glass and Blue Glass |
| 6–7 | Cell V and Panel VII |
| 8–9 | Lime Dye and Lime Glass |
| 10–11 | Cell VI and Panel VIII |
| 12 | Green Glass |
| 13 | One Crystallized Menril Block into nine chunks for Cells III |
| 14 | Four clay balls into one block for Empowered Diamatine |
| 15 | Four vanilla slimeballs into one Congealed Slime Block for Empowered Emeradic |
| 16 | Ender Rope for Enhanced Ender Alloy |
| 17 | Obsidian Stick |
| 18 | Inactive Ender Core (Basic) |
| 19 | Inactive Ender Core (Enhanced) |
| 20 | Bricks from four fired bricks |
| 21 | Binder Composite for the generator cables |
| 22–26 | Magenta, Red, Black, Gray and White Glass |
| 27–36 | Alternating cells and panels from Wyvern through Infinity |

The [South Works](south-works.json) interface above the E8 furnace takes one plain Menril Log for one block. Use a Certus Quartz Wrench to point the interface up. The default setting can send a log straight back through the hopper. The north-facing Fluid Transposer above it extracts 1,000 mB of resin. Set its bottom to item input and its east face to fluid output with automatic output enabled. The basin to the east uses no cast. The hopper below the basin faces west into the interface. Four Energy Conduits run behind the machines from the E9 feed.

The older eight-channel cable was full. From the dense junction at E4 S20, one below the hub floor, go down two, east four and north three with Fluix glass cable. Fit a Cable Anchor on the west face of the last cable. Keep clear of the P2P transport line north of the dense junction. Check that GP Powder, RF Powder and Block of Crystalized Menril are all visible in the terminal after a change.

A 10-byte test returned one block from one log. The first combined order stalled after unpacking a stored block. It needed one log fed by hand. After pointing the interface upward, a fresh 54-byte order started with no blocks in storage. ME consumed two logs, cast two blocks and unpacked them into 18 chunks. Stock went from 24 to 42.

### Slime from the rice farm

If ME lacks ordinary slimeballs, the calculator lists a `riceAlternative` alongside the original supply list. Use this route once per four slimeballs. Each batch takes six rice and a bucket of water. Keep four blaze powder available for the first batch.

1. Order Magma Cream at any ME terminal. ME makes the Rice Dough, the Rice Slimeballs and the cream, refills the buckets and keeps the empties.
2. Load the cream into the manual E39 Centrifugal Separator. Each cream returns one ordinary Slimeball and one Blaze Powder in about five seconds.
3. Put both products into ME. The powder serves the next batch.

By hand, craft three rice into two Rice Dough twice and arrange the four dough above, below, left and right of a water bucket. The bench accepts Rice Slimeballs for Magma Cream even though the recipe viewer omits them.

### Menril supply

West slot 13 unpacks Menril blocks. When starting with no supplies, a pair of Tier VII panels consumes 21 chunks across its Cell III batches. Three blocks make 27 chunks and leave six. Credit stored chunks before casting more blocks. The pack lists the item as `Crystalized Menril Chunk`.

The current recipes consume dyes or colored glass in whole batches. With no stock, a pair of Tier VI panels needs 48 Light Blue Glass, 24 Cyan Glass and 16 Blue Glass after rounding. The same order would make 48 RF Powder, leaving one spare.

| Two Tier VI panels | From scratch | With two Tier IV in storage |
| --- | ---: | ---: |
| Tier I panels to make | 64 | 48 |
| Tier II panels to make | 32 | 24 |
| Tier III panels to make | 16 | 12 |
| Tier IV panels to make | 8 | 6 |
| Tier V panels to make | 4 | 4 |
| Mirrors | 141 | 108 |
| Mana Dust | 47 | 36 |

## Reusing earlier tiers

Four untagged Tier VI panels can supply both lower rows of a Tier VII pair. Keep enough panels online to carry the base, then prepare the three Cells V and two core crystals before collecting the four panels. Check the available technology first. This is a planning example.

| Stored VI available | Additional I to make | Mirrors | Mana Dust |
| --- | ---: | ---: | ---: |
| 0 | 128 | 285 | 95 |
| 2 | 64 | 144 | 48 |
| 4 | 0 | 3 | 1 |

For the last row, save `{"solarflux:solar_panel_6@0": 4}` in `stock.json` and run `python3 solar_order.py 7 2 --upstream --stock stock.json`. This assumes no other stock. You still need the mirrors and glass for the new cells.

In Solar Flux Reborn 12.4.11, crouching during pickup retains energy and inventory data. The exact ME patterns expect plain items. To recover a crafting ingredient, empty the upgrade and charging slots, drain its energy into the network, then mine it while standing. Check one item against the pattern before lifting the others. Ordinary pickup discards remaining charge.

**Recovery test.** One of eight fresh Tier I panels was placed indoors, with no sky exposure and no upgrades. After normal pickup with an amethyst pickaxe, it stacked with the other seven in ME. A 21-byte order consumed all eight and one piston, delivering four Tier II panels. The roof upgrade also passed this test on charged panels. Remove all upgrades and charging items first. Standing pickup returned two plain Panels VI and two plain Panels VII. The charge was lost.

**Reuse four installed panels.** Have two spare Panels VI ready in ME. Set aside three Cells V, two Empowered Emeradic, three Cells VI and two activated Enhanced Ender Cores. Check backup power, bring in both installed pairs and request two Panels VIII directly. The 36-byte order combined the recovered pair of VI with the spares to craft two VII. Those joined the two recovered VII to make both VIII. See [the exact inputs and jobs](solar-grids.json) under `upgradeVIII`.

## Mana Dust

North slots 28 through 31 make Pyrotheum, Cryotheum, Aerotheum and Petrotheum. Slot 32 combines one of each with RF Powder for one Mana Dust. Order in pairs. Each component recipe produces two.

A 152-byte request delivered four Mana Dust. ME scheduled four of each component dust, using eight Redstone, four each of Blaze, Blizz, Blitz and Basalz Powder and two each of Sulfur, Snowballs, Niter and Pulverized Obsidian. This trial drew four RF Powder from storage.

ME makes Basalz Powder for Petrotheum [from obsidian](../hub-service-walk/thermal/README.md#basalz-on-request). The [crusher](crusher.json) replenishes Blitz Powder for Aerotheum in batches of four, and Basalz Powder too if obsidian runs out. When planning Mana Dust, count stored powder first, then reserve one Blitz Rod per four missing Blitz Powder, rounding up. Check Blaze and Blizz separately.

## Brown slime for Tier V

E9 now has 27 slots. Slots 17 through 19 supply Crystalline Brown Slime Ingots, the Tier V core material.

| Machine | Slot | Inputs | Output |
| --- | ---: | --- | --- |
| E9 Alloy Smelter | 17 | Pink Slime and Mithril Ingot | Pink Slime Ingot |
| E14 SAG Mill | 3 | Pulsating Crystal | Grains of Piezallity |
| E9 Alloy Smelter | 18 | Pink Slime Ingot and Grains of Piezallity | Crystalline Pink Slime Ingot |
| E9 Alloy Smelter | 19 | Crystalline Pink Slime Ingot and Fertilizer | Two Crystalline Brown Slime Ingots |

A test order delivered four brown ingots from two Mithril Ingots with grains available. With neither grains nor crystals stocked, ME uses eight iron and eight ender pearls for Pulsating Iron, then adds one Diamatine Crystal to make four Pulsating Crystals. A Tier VI pair consumes two of them for the four brown ingots and leaves the other two for the next pair.

## Glass orders

ME ran all five west patterns in three orders. The cyan order started with no green or cyan dye. The light blue order started with no light blue dye and two lapis.

| Requested | ME processing and crafting | CPU bytes |
| --- | --- | ---: |
| 24 Cyan Stained Glass | Smelt two cactus, make four Cyan Dye, use three | 113 |
| 48 Light Blue Stained Glass | Process one lapis ore for 12 lapis, make six Light Blue Dye | 189 |
| 16 Blue Stained Glass | Combine two lapis with 16 glass | 50 |
| 16 Lime Stained Glass | Smelt one cactus and add one bone meal for two Lime Dye | 69 |

The first three rows cover the colored glass for a new Tier VI pair. The lime test began with no Lime Dye or Cactus Green in ME. Reserve three lime blocks for Cells V. ME also needs regular glass for the mirrors.

The first Tier VIII glass test returned eight Green Stained Glass in 34 bytes. ME started with eight Glass and one cactus. The furnace supplied the dye. With four Tier VII panels, three Cells V and no other stock, the installed recipes for a pair of Tier VIII panels still require three Enhanced Ender Alloy and two active Enhanced Ender Cores alongside the glass ingredients.

## Ingredients for Empowered Restonia

The E8 furnace takes one Clay Ball in slot 6. West slot 20 combines four fired bricks in a square. ME delivered seven brick blocks from 28 Clay Balls in 343 bytes. E9 slot 25 combines one ProjectRed Red Alloy Ingot with one AE2 Silicon for one Ender IO Redstone Alloy Ingot. A separate order returned seven ingots in 77 bytes.

Press 02 slot 10 supplies one Signalum Gear per crystal. Put four Signalum Ingots through the gear mold. The first seven-gear order also tested making a missing batch of Signalum in the E9 Alloy Smelter.

The fourth Empowerer pattern uses these ingredients, a Restonia Crystal from the Reconstructor and an Infernal Bulb. See the [stand filters](../empowerer/README.md#solar-crystal-line) for the exact positions. ME returned 7 Empowered Restonia in a single 98-byte order. The subsequent steam step still needs a charged reaction chamber.

## From Cell I to Cell VI

**All six cell tiers in one request.** With no lower cells in storage, a 288-byte order delivered three Cells VI. ME made three cells at each tier, eight Blue Glass, eight Green Glass, three Mirrors and three Empowered Palis Crystals. Two Palis were already in stock. The Reconstructor made the third from lapis. Reserve three Enhanced Ender Alloy, three Lithium Ingots and the other withdrawals in the [sixTierCells record](solar-grids.json) to repeat this run.

Two earlier order records cover the six photovoltaic cell tiers. A 547-byte order made six of each tier through V. A second order used three of those Cells V and three Green Glass for three Cells VI. ME produced three Enhanced Ender Alloys from scratch in that 254-byte order, including three Ender Ropes, nine Basic Ender Alloys, ten Osmiridium and the joint Iridium and Platinum operation. Stock six Industrial Leather and three Steaming Restonia for this step. Three Cells V remained for the Tier VII panel pair.

The steam trial was manual. Seven Empowered Restonia and 7,000 mB steam became seven Steaming Restonia. Starting with 624 units of D-T, returning 180 after each cycle left 204. Turn off gas eject while recycling in a shared chamber. Use a Gauge Dropper on the output gauge, then empty it into the input. Recover residual gas and restore the original settings before switching recipes.

## Upgrade beyond Tier VIII

Use the west assembler. For each row, start with four panels of the preceding tier and three cells of the preceding grade. The cell pattern uses three pieces of glass and three ingredients from the middle column below. The panel pattern uses the three new cells, four old panels and two of the listed final ingredients. Order panels in pairs. If you order cells separately, order in threes.

| Slots | Panel | Cell and glass | Three for the cells | Two for the panels | Pair at full sun |
| --- | --- | --- | --- | --- | ---: |
| 27–28 | Wyvern | VII · Magenta | Wyvern Energy Core | Wyvern Core | 131,072 FE/t |
| 29–30 | Draconic | VIII · Red | Draconic Energy Core | Awakened Core | 524,288 FE/t |
| 31–32 | Chaotic | IX · Black | Chaotic Energy Core | Chaotic Core | 1,048,576 FE/t |
| 33–34 | Neutronium | X · Gray | Neutronium Ingot | Neutronium Singularity | 16,777,216 FE/t |
| 35–36 | Infinity | XI · White | Infinity Ingot | Infinite Singularity | 33,554,432 FE/t |

Four Tier VIII panels and two Wyvern panels have the same combined peak. The Wyvern pair frees two roof positions. Check the transfer limits before committing four live panels. Keep a separate source online during any swap. To see the remaining bill without submitting work, run `python3 solar_order.py 9 2 --installed --stock stock.json` for Wyvern. Use tier numbers 10 through 13 for the remaining rows.

### From an empty network

Use these counts for long-term production planning. Each row covers one pair, including the intermediate panels it consumes. Do not add the rows. Credit every spare panel, cell and activated core before sending work to ME.

| Pair | Tier I panels | Cells VI | Activated Enhanced Ender Cores |
| --- | ---: | ---: | ---: |
| VIII | 256 | 3 | 2 |
| Wyvern | 512 | 9 | 4 |
| Draconic | 1,024 | 21 | 8 |
| Chaotic | 2,048 | 45 | 16 |
| Neutronium | 4,096 | 93 | 32 |
| Infinity | 8,192 | 189 | 64 |

Large requests can exceed the CPU. Stage the lower tiers and check the live quote after each delivery. For the crystal interaction, see [the activation steps](#tier-viii-supply-plan).

### Prepare for Wyvern

The [three recipes](wyvern-supply.json) are from this pack's Runic Altar, Laser Focus and crafting grid. Look for `wyvernPreparation` in the output of `python3 solar_order.py 9 2 --installed --stock stock.json`. This separate estimate breaks down the missing cores listed in `supply`. Count the finished cores or the ingredients once. These stations still need their own production lines.

With four Tier VIII panels, allow for three new Cells VII and two Wyvern Cores. Each Cell VII batch also takes three Cells VI. Keep those in your estimate even if all four panels are on hand.

| Station | Runs | Total for two panels from four VIII, before stock |
| --- | ---: | --- |
| Runic Altar | 2 | 500,000 mana, 2 Livingrock, 2 Nether Stars, 8 Draconic Cores and 8 Draconium Ingots |
| Laser Focus | 3 | 48 crystal clusters (metadata 11) and 3 Draconic Cores. Supply 32,000 FE/t for 60 ticks total and 3,840,000 laser energy separately |
| Crafting grid | 11 | 44 Draconium Ingots and 11 each of the five other Draconic Core ingredients |

Count 52 Draconium Ingots for these three stages together. Later tiers also consume earlier cells. Starting a Draconic pair with four Wyvern panels still calls for three Laser Focus runs if you have no Cells VII, Cells VIII or Wyvern Energy Cores.

## Generator hall roof

**Current layout.** The [roof plan](solar-roof.json) shows four Tier VIII panels in a 2 × 2 square. Each panel has clear sky and a separate Ender Energy Conduit underneath. All four upward connections were checked in place. Keep the west aisle open. The two new displays showed 20,759 FE/t at 63% and 18,282 FE/t at 56% near sunset. The panels share charge.

**Diesel backup check.** Over 24,624 ticks the bank gauge read 14 of 15 in 268 samples, including 108 at night. Both diesel generators were idle and disabled by their redstone cutoffs at every reading. There were 0 readings in rain. The longest gap between samples was 321 ticks during normal base work. Brief starts between samples remain possible. The gauge measures a range of charge levels. Keep the automatic cutoffs available for heavier loads and poor weather.

**Power limits.** In full sun the four panels can produce 131,072 FE/t. Their combined storage is 512 million FE. Each external conduit connection accepts up to 20,480 FE/t, giving a total input limit of 81,920 FE/t. The generator hall cube's south connection and the branch toward the hub draw from this network. Actual delivery depends on the receiving connections and demand. The difference can recharge the panels. Leave the diesel cutoff available for low charge and use the Fluid Transposer at E10 for Energized Certus and Energized Osmium.

### Earlier two-panel measurements

The `pair` section records the original two Tier VIII panels, with 256 million FE of storage. Both displays read 32,768 FE/t at full sun. The bank signal rose from 13 to 14 after installation.

**First full cycle with the Tier VIII pair.** The bank gauge held at 14 across 142 readings over 24,656 ticks. Of 109 sky observations, 35 fell between 13,000 and 22,999 on the world clock. It was raining at the end. The test included one short Magnetite run. Both laser drills resumed partway through the cycle. This measures the gauge under mixed loads. It cannot tell us how much each source supplied or guarantee uptime through a long storm.

**Second cycle.** The gauge stayed at 14 on all 142 readings over 24,511 ticks during ME orders and the start of a small quarry trial. This measures the bank level. It does not establish maximum throughput.

A third check sampled both diesel generators directly. The bank read 14/15 on all 273 readings over 22,833 ticks, including 106 night and 200 rain readings. Both engines showed inactive and redstone disabled at each sample. This check ended before a full day. Short starts between samples are possible.

<a id="four-tap-roof-proposal"></a>

### Four roof taps

[Installed square](four-taps.json) · [Placement overlay](four-taps.nbt)

The two center taps replaced two cobblestone tiles. Each connects east to the original tap and across to the other center tap. The northeast tap still feeds down and the southeast tap still feeds east. The overlay shows empty bundles. Fit Ender Energy Conduits by hand. Work from the west aisle to avoid the vertical cable on the east side. Check that each tap shows an upward connection after placing the panel.

### Previous array and baseline

[Relative positions and the conduit route](solar-roof.json) use the energy cube as the origin. The two original Tier VI panels showed clear sky, 100% efficiency and 2,048 FE/t apiece in daylight. The bank reading includes the other generators and all consumers.

| Row | West | Center | East |
| --- | --- | --- | --- |
| North | Planned | VI | VI with feed underneath |
| South | Planned | VII | VII with feed underneath |

Keep the glass strip south of the second row clear. The 22 Ender Energy Conduits on the original route start at the south input of the cube, turn west around the two MV lines, then climb the inside wall. Keep the adjacent diesel output disconnected from this conduit. Leave the generator cutoff in service.

The west Tier VII panel showed 7,427 FE/t at 91% and the east one showed 7,836 FE/t at 96%. These were separate readings late in the day. Each panel reported a 64 million FE capacity and clear sky.

The 23rd conduit branches one block south under the second row. The four panels together can store 192 million FE. Their combined daylight rating of 20,480 FE/t matches the Ender Energy Conduit limit at the cube connection. A single Tier VI face would limit output to roughly 16,384 FE/t. Use a second cube connection before adding generating capacity to the two reserved positions. Test at full load before relying on the theoretical peak.

## Tier VIII feed proposal

The [replacement route](tier-viii-feed.json) reuses all 23 positions inside the existing riser. The Tier VIII pair is on the original Ender Energy Conduits. Only the cable replacement is proposed.

| Check | Result |
| --- | ---: |
| Two Tier VIII panels at full sun | 65,536 FE/t |
| Current south connection | 20,480 FE/t |
| Additional transfer needed for the full peak | 45,056 FE/t |
| Proposed cable network buffer | 102,400 FE |

Keep the panels above the two existing taps. The first three cable positions from the cube would use Elite Universal Cable. The other twenty use Basic Universal Cable. Their combined buffer holds 256,000 J at 0.4 FE per joule. A full buffer can hold more than one tick of peak generation. Measure actual throughput under load before relying on this route.

1. Make four batches of six Basic Universal Cables with 24 Steel Rods, four Energized Osmium and eight Redstone. Upgrade three cables with two Red Alloy and four Redstone. For Elite, put two Red Alloy and one Reinforced Alloy in each of the top and bottom rows. The three Advanced cables fill the middle row. All three steps together take six Red Alloy and two Reinforced Alloy. Check ME by cable tier first. The three tiers share an item ID. One Basic cable remains spare.
2. The bottom face receives diesel power. The top MV connector is the output and the north MV connector is an input. The comparator is on the east. The first cable touches the generator below it, and the fourth is beside the MV output. Test for unintended connections and keep the diesel outlet isolated. Preserve the comparator and test the automatic cutoff after any change.
3. Test an isolated cable section first. Check both panels during discharge with room in the cube. Compare the cube gain with panel discharge and simultaneous loads. Check power at the far end of each outgoing branch before retiring any backup.

## First overnight test

Both drills ran with the excavators stopped. The panels supplied 557 and 561 FE/t from their buffers at night. By dawn each held about 15 million FE, the 108 million FE bank was full and the diesel generators were idle. Later that morning, both panels had reached 22.4 million FE each. Their combined charge was rising by about 3,216 FE/t.

At the measured night load, the 30 million FE left in the panels at dawn would cover another 22 minutes at 20 ticks per second. That estimate excludes the main bank and assumes a steady load. Retain the diesel cutoff for heavy loads and poor weather. Run a fresh test after adding machines.

## Full cycle with intermittent mining

The bank gauge held at signal 14 in 146 samples over 24,597 ticks. The longest gap was 217 ticks. Four separate excavator runs took place with the second drill paused. The bank read 108 million FE and the biodiesel tank read 180 buckets when the second drill resumed. The generator was off at that check. A steady gauge can hide smaller changes in charge. Weather was clear in all 124 samples with a weather reading.

## Four-panel cycle

The gauge read 14 at all 142 observations across 24,661 ticks with two Tier VI and two Tier VII panels. The longest gap was 817 ticks during a ladder crossing. A coal cut and a Magnetite cut each had a separate watch with 58 readings at 14. The second drill was paused during both cuts.

The two panel rows and the main bank held their full 300 million FE at sunset. Both drills were back on. The generator was off and the fuel tank held 180 buckets. Rain appeared in the last eight weather readings.

**Second night with both drills.** The panel buffers went from 192 million FE to 186 million FE while the main bank stayed at 108 million FE. Fuel remained at 180 buckets. Combined charge rose by about 3,636 FE/t at first light and returned to 300 million FE shortly afterward. Rain cleared before dawn. Daytime output in sustained rain is still unmeasured.

## Tier VII supply plan

A pair of VII panels uses four plain VI panels, three Cells V and two Empowered Emeradic Crystals. The four VI panels peak at 8,192 FE/t together. The VII pair peaks at 16,384 FE/t. The installed Ender Energy Conduit is configured for 20,480 FE/t per connection. Both pairs together reach that rating at full sun. Test each pair's discharge into the cube separately before adding another row.

- A 149-byte order made three Cells IV, including three each of Cells I, II and III. A 20-byte order then delivered all three Cells V.
- For three Cells V, combine three Lime Glass, three Lithium Ingots and three Cells IV. The three Cells IV need three Empowered Palis in addition to the glass and lower cells. Use the lithium line and check the brine and lithium tanks first.
- A 611-byte ME order made two Vibrant Bimetal Gears, including 16 Energetic Alloy Ingots and eight Vibrant Alloy Ingots.
- For the two crystals, use the Atomic Reconstructor on two emeralds. At the Empowerer each Emeradic Crystal takes one Vibrant Bimetal Gear, one Green Congealed Slime Block, one Spirit Herb and one cactus.
- The first two Tier VI panels stayed on the roof during this order. The ME network supplied two other VI panels, two V panels, three Cells V and both Empowered Emeradic Crystals from storage.

**One order through seven tiers.** The 4,524-byte request delivered two Tier VII panels. It scheduled 72 Mirrors, 32 Panels I, 16 II, eight III, four IV, two V, two VI and two VII. Inspect the [order record](recursive-orders.json) for the remaining stocked materials and processing jobs.

## Tier VIII supply plan

For two Tier VIII panels, set aside four plain Tier VII panels, three Cells VI and two active Enhanced Ender Cores. Three Cells VI use three Green Glass, three Enhanced Ender Alloy and three Cells V.

The E9 Alloy Smelter uses slots 23 and 24 for Basic and Enhanced Ender Alloy. Leave blocking mode enabled. The west assembler makes Ender Rope in slot 16. A single 79-byte order returned one Enhanced Ender Alloy with all three stocks empty. ME made two Osmiridium, three Basic Ender Alloy and one Ender Rope in the same order. The `enderAlloyTrial` record in [the grids](solar-grids.json) lists the withdrawals and jobs.

One 128-byte order delivered an Inactive Ender Core (Basic). It used eight Obsidian for four sticks and four Enderium for the alloys. ME also made all four Osmiridium and all four Basic Ender Alloy in that order. Each Enhanced Core needs four more sticks, so budget 32 Obsidian for a pair starting with no sticks or cores.

A 282-byte request for one Inactive Ender Core (Enhanced) used one stored inactive Basic Core and one stored Enhanced Ender Alloy. ME made the four sticks, eight Osmiridium, nine Basic Ender Alloys, three Ender Ropes and three more Enhanced Ender Alloys. It also processed one Iridium Ore with Cinnabar. The [order record](solar-grids.json) lists every ingredient under `enhancedCoreTrial`. The resulting core still needs activation before the panel can use it.

**Starting without either core or any Ender Alloy.** The second order took 721 bytes. ME made the inactive Basic Core along the way, including 16 Basic Ender Alloys, four Enhanced Ender Alloys and eight Obsidian Sticks. It used eight Industrial Leather and four Steaming Restonia from stock. Two Iridium Ore and two Cinnabar produced six Iridium and two Platinum. ME reserved one stored Platinum for the Enderium blend before the other two arrived, so the final stock rose by one. Check the exact withdrawals under [`fullEnhancedCoreTrial`](solar-grids.json).

**With the chamber connected.** A [1,427-byte order](../solar-court/reaction.json) made one inactive Enhanced Core. Starting with one Steaming Restonia and three Industrial Leather, ME made the other three crystals and five leather along with both inactive core stages. It reserved four Platinum before the three Platinum byproducts from Iridium processing arrived. Allow four in storage even though the net cost is one. Activate the finished stack before ordering panels.

The alloy bill includes the cores themselves. With no Ender Utilities parts on hand, the pair needs 11 Enhanced Ender Alloy and 41 Basic Ender Alloy. The enhanced alloy line alone takes 22 Industrial Leather and 11 Steaming Restonia Crystals. Count four enhanced ingots per core plus the three for the cells. Each enhanced ingot uses three basic ingots across two recipes. Each core also uses four basic ingots in its first stage.

Run `python3 solar_order.py 8 2 --upstream` for the complete forecast. Look for `worldActivation` when an active core is missing. The pack converts the held stack of inactive cores on interaction with either an End Crystal entity or a Stabilized End Crystal block. The target is reusable. Prefer the stabilized block for an indoor station. Do not put an explosive crystal in the workshop. The stabilized block is a later option. Its Thaumcraft infusion already needs an activated higher-tier core (metadata 17). A single manual interaction through a shielded port activated both cores in one stack. The station is reusable. Keep active cores stocked in ME until this step has an automatic supply.

**The Mechanical User is a later upgrade.** It takes two Rainbow Stone, five Stoneburnt, a Machine Block and a Block Placer. The Resonator will accept Stoneburnt now, but conversion to Rainbow Stone requires a running Rainbow Generator. Quest 1435 describes this condition. We tested the recipe without the generator, retrieved the unchanged input and left the Resonator clear. The Integrated Tunnels Player Simulator also uses a Mechanical User.

Once available, set the empty User to Entity mode and verify Right Click with a harmless target first. Keep the crystal shielded and never use attack mode at this station. Filter the input for inactive cores and return only activated cores. Prove the return path before installing an ME processing pattern. Until then, activate a stack by hand and store the results.

### Supply the alloy line

One pair of VIII panels needs 22 Industrial Leather when all 11 enhanced ingots must be made. Each leather takes a Treated Leather, a Buffalo Hide Scrap, an Imp Leather Scrap, Stalicripe and sugar. Two hides or two Imp Leather yield eight matching scraps. For 22 of each scrap, start with six of each whole material. The Arc Furnace can combine these directly. The Chemical Injection Chamber route uses the same inputs combined as Raw Industrial Leather and another 200 units of sodium per leather.

**Request Industrial Leather from ME.** The Arc Furnace interface sends all five inputs to a crate. The west conduits send Treated Leather to the main port and the four additives to the filtered port. The mouth returns the finished leather to the interface. Check that all three electrodes are fitted. The first live order used 28 bytes and returned 2 Industrial Leather. The earlier manual load of 18 finished in 183 seconds.

**Service access.** Use the Interface as the origin. East, up and south are positive. The crate is one block west. The return conduit is immediately above the Interface, beneath the mouth. The ME cable leaves downward. To inspect slot 1, stand two blocks south and two above the origin. Lift the silver floor tile at (0, 1, 1), open the south face of the Interface and replace the tile. Keep (0, 0, 1) clear for access.

The calculator now puts Industrial Leather in `make`. Look in `supply` for shortages of the individual ingredients. The hide estimate accounts for scraps already in storage. Sodium is only needed for the alternate injection route.

The eleven Steaming Restonia Crystals require eleven Empowered Restonia and eleven buckets of steam. The Pressurized Reaction Chamber takes 240 units of D-T Fuel per cycle and returns 180. With full recycling, have 840 units available for eleven consecutive cycles. Without recycling, budget 2,640 and provide room for 1,980 in the output. The [dedicated chamber](../solar-court/reaction.json) uses the Empowerer as an upstream station. Check `make` for both Steaming Restonia and Empowered Restonia. Stored crystals at either stage offset the upstream work. Check `steamingRestonia` for the fluid and gas budget before submitting the order. ME cannot see these two reserves.

## Power checks

Each Tier VI panel peaks at 2,048 RF/t and holds 32 million RF. One diesel generator supplies 4,096 RF/t while running. The two panels only match it at full intensity. Keep the sky clear above the panels. Check source output, cable throughput and battery charge separately. Record the minimum charge overnight and compare consecutive dawn readings under normal load before changing the diesel cutoff.

Use the Fluid Transposer for Energized Osmium and Energized Certus. One bucket of biodiesel covers ten items at 100 mB each. The crafting grid makes eight per bucket.
