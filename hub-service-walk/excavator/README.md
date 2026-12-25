# Excavator relocation

**Iron bay** · [All 68 parts and the south console](parts.json) · [Coal](north.json) · [Oilgravel](oilgravel.md) · [Magnetite deck](magnetite.md) · [Certus gallery](certus.md)

[Cinnabar](cinnabar.md) supplies redstone. The dedicated [Magnetite drive](magnetite.md) supplies iron and gold. Keep both manual stops engaged between runs. Both bays share the same MV supply. Run **one wheel at a time** and check the bank before each batch. Leave the separate Pulverizer feed connected so the shale buffer can drain into ME.

The [Copper quay](copper.md) sits between Magnetite and Cinnabar. The wheel is in service. Its filtered overhead line shares the Magnetite drawer. Run one wheel at a time.

## Two north-facing drives

![Seven horizontal layers of the north-facing drive, including temporary supports](drive-pair.svg)

The [combined block plan](drive-pair.json) uses the Magnetite wheel center as its origin. Add 37 east for Cinnabar. The [west operator plan](magnetite.svg) and [east operator plan](cinnabar.svg) show the separate cable paths. The two landings face the same direction.

For a new wheel, craft nine steel blocks from 81 steel ingots. The crafting table gives `thermalfoundation:storage_alloy@0`. The older drive used `immersiveengineering:storage@8`. Either version fills the nine uppercase S positions. The lowercase s positions use steel scaffolding.

## Original iron layout

Center the wheel on the iron deposit with the output facing east. Keep the wheel, the Heavy Engineering Block four blocks east, and the output all in the sampled chunk. Leave a clear walkway around the machine. The second site is the coal deposit with diamond and emerald.

## Build from the deck up

The wheel center is **0, 0, 0**. East is right. Every row starts three blocks west of center and ends four blocks east. The bottom block of the wheel rests on the deck. Periods mark open space. The central row includes the bucket wheel and the back of the engine.

| Height | North (−1) | Center (0) | South (+1) |
|---:|:---:|:---:|:---:|
| -3 | `........` | `...S....` | `........` |
| -2 | `........` | `.SsssS..` | `........` |
| -1 | `..sssTLT` | `.sssss.T` | `..sssTTA` |
| 0 | `..HHHTLT` | `SssSssSH` | `..LLLTTR` |
| 1 | `..TTTTLT` | `.sssss.T` | `..LLLAAH` |
| 2 | `........` | `.SsssS..` | `........` |
| 3 | `........` | `...S....` | `........` |

| Key | Material | Count |
|:---:|---|---:|
| `S` | Steel Block | 9 |
| `s` | Steel Scaffolding | 26 |
| `H` | Heavy Engineering Block | 5 |
| `T` | Steel Sheetmetal | 15 |
| `R` | Redstone Engineering Block | 1 |
| `A` | Radiator Block | 3 |
| `L` | Light Engineering Block | 9 |

## Iron controls

![Iron bay controls and assembly](iron.svg)

1. Remove all 12 temporary supports. With the MV lead disconnected, hit the east face of the Heavy Engineering Block at **4, 0, 0** with the Engineer’s Hammer. The 29 wheel blocks and 39 drive blocks must form together.
2. Keep the manual lever on. Restore the east-facing oak drawer at **5, 0, 0** above its post. Verify the storage upgrade and space for iron, nickel and tin. Keep the fourth slot spare and retain all ore.
3. Install the MV connector on the north face at **3, −1, −2**. Connect it to the last relay in the table below. Confirm the drive remains still.
4. Take the center stair and face north on the light at **4, −3, 5** to reach the south panel. Check that the generator has recharged the bank, the fuel supply is sound and nobody is near the wheel. The upper timer torch should be lit and the lower cutoff torch dark. Release the lever. The wheel should wait for the button.
5. Press the stone button once. A cycle lasts 840 ticks, normally 42 seconds, and draws up to 860,160 FE at the motor. Power the lever immediately if the cutoff torch lights, output stalls or items spill. A brief loss of the charge signal can clear before the timer resets.
6. Once the timer torch relights, confirm the wheel is stopped and engage the lever. Check all four compartments, the deck and the power trend. Leave the stairs and landing in place.

The 108 million FE bank stopped charging automatically at about 100.30 million FE, when its comparator reached 14. The lowest reading during a live restart was 84,868,674 FE. Within two seconds the bank was back to 84,984,046 FE. The precise switching point lies between samples. Check the actual reserve and trend before and after each batch.

The lower torch sits west of the signal post. The white receiver shares the coal signal via a second mast. The orange output atop the mast relays the wire network without powering its base on the white channel. Both new wire spans clear the coal and iron wheel positions.

With the motor disconnected and the charge signal absent, the stop stayed at 15 over 111 observations. With a signal, the button released the stop for one cycle. It returned to 15 after 44.22 seconds including button handling. We restored the manual stop after both tests.

## Return from Oilgravel

We recovered all 68 blocks and formed the machine with one hammer strike. The first timed run delivered **7 iron ore, 4 nickel ore and 3 tin ore** to separate drawer slots. The fourth slot stayed empty. After 44.42 seconds including button handling, all 68 parts were idle. All 11 floor blocks matched the preflight survey and there were no loose items. The manual stop is back on.

### Interrupted runs

In a live test, the motor stopped about 15 seconds into the cycle while the timer was still counting. The drawer had received three iron, one nickel and two tin ore. We engaged the lever, waited for the latch to reset and verified that all 68 parts were idle. If this happens, leave the lever engaged through recharge. A normal 42-second run can cost about a million FE including other loads, so aim for 87 million FE or more before a full run.

### Console landing

At height **−3**, build three blocks wide from **3 to 5 east**. Lay Black Granite four and five blocks south of the wheel center. Replace the middle block of the second row with Neon Glowstone. Along the south edge, six blocks from center, place three lower Black Granite stairs facing north. Keep the approach clear. The center light marks the spot that puts both controls within reach.

## Iron drawer connection

The cable starts at the existing junction **5, −5, −16**. Run 16 Fluix glass cables south under the deck and four up to **5, −1, 0**. The storage bus on the top face of the last cable reads the underside of the drawer. Use **Extract Only**. Keep the east face clear for hand access.

Follow the vertical run beside the graphite pedestal in [the parts file](parts.json). Leave the west and south faces of the top cable clear for the excavator and the cutoff torch.

The locked drawer has a storage upgrade and no void upgrade. Leave the spare slot empty. On connection, ME stock increased by 25 nickel ore, 37 iron ore and 9 tin ore. Check available drawer capacity before each batch.

## Iron installation

Three insulated MV spans approach the connector from the north. Coordinates below are relative to the wheel center.

| Point | East | Up | South | Span to next |
|---|---:|---:|---:|---:|
| Existing supply | −17 | 1 | −36 | 13.42 m |
| First relay | −11 | 1 | −24 | 13.42 m |
| Second relay | −5 | 1 | −12 | 12.96 m |
| MV connector | 3 | −1 | −2 | — |

The first timed run of about 40 seconds sent **9 iron, 3 nickel and 1 tin** to the chest. All 11 deck blocks beneath the wheel stayed in place. The wheel stopped when the lever was powered. We found no loose drops. Check the floor again after any move, since other materials can behave differently.

A later run of about 205 seconds produced 55 iron ore, 21 nickel ore and 15 tin ore. All 91 went to ME. The energy cube read 105.8 million of 108 million FE after the run and was recharging. Keep the lever powered between batches.

## Three active bays

[Coordinates and MV wire paths](fleet.json) · [Assembly layers](drive-pair.svg) · [Charge cutoff](charge-relay.md)

![Three excavators and the routes from their shared MV supply](fleet.svg)

The coal, [Magnetite](magnetite.md) and [Cinnabar](cinnabar.md) bays each have a dedicated excavator. Leave the other two stopped during a batch. Use the coal wheel center as zero for this map. Each machine plan uses its own wheel center. The white square marks the operator's feet. The coal controls are one block lower than the other two.

**Before each batch**, check the drawer, keep people clear and wait for a steady charge reading of at least 12. Check the lower cutoff torch is dark and the timer torch is lit. Release the manual stop and verify the machine stays still. Press the stone button once. Watch the run and power the stop lever again after the timer resets. If charge falls or the drawer fills, engage the stop immediately.

### Coal rebuild

The new machine uses the [north layout](north.json) with nine Thermal Foundation steel blocks in the wheel. The original console, charge cutoff, relay and spruce drawer remain in place. Confirm 39 excavator and 29 wheel parts after assembly.

| Item | Installed | Fabrication |
| --- | ---: | --- |
| Steel blocks | 9 | 81 steel ingots |
| Steel scaffolding | 26 | Press 52 steel rods and combine with 52 steel ingots |
| Steel sheetmetal | 15 | Four batches give 16 sheets from 16 plates and 16 ingots |
| Light engineering blocks | 9 | 18 iron components, 36 iron ingots, 18 copper ingots and 9 copper plates |
| Heavy engineering blocks | 5 | 10 steel components, 20 steel ingots, 10 pistons and 5 electrum plates |
| Radiator blocks | 3 | Two new radiators used 4 steel plates, 4 HOP graphite and 1 copper block. One was in storage. |
| Redstone engineering block | 1 | Place immediately east of the hammer target |

At the Engineer’s Workbench, use the components blueprint. Combine 20 pressed steel plates with 10 osmium ingots for the steel components, then 36 iron plates with 18 osmium ingots for the iron components.

For the final assembly, lock the stop, disconnect the motor and remove all 12 temporary supports. When the empty drawer covers the hammer face, use Packing Tape and check the seal before lifting it with an axe. Strike the north face of the exposed heavy engineering block. Reinstall the drawer, rotate it north and check the upgrade, ore assignments and both locks. Test the timer with the manual stop on. Connect the insulated MV lead only after the test.

The manual stop held through a full timer cycle. The first powered batch produced **13 coal ore and 1 diamond ore**. We saw the control return to 15 and all 68 parts stop 41.22 seconds after the button interaction. All 117 floor blocks matched the initial survey. Light levels on the 101 walkable cells ranged from 8 to 13.

### Coal storage connection

[Six cable positions](fleet.json) · [Shared drawer line](drawer-link.json)

Measure from the coal wheel center. The existing cable passes two west, five down and five north of center. Run two Fluix glass cables east below the deck. Turn up and place four more cables to the underside of the drawer. Fit an upward ME Storage Bus and set it to **Extract Only**. Reopen the panel and confirm the setting.

Put a Neon light flush with the deck over the first new cable. Leave both lower cables and the north and west faces of the bus accessible. The cutoff torch and excavator occupy the other two sides. The north face of the drawer remains clear.

The locked drawer held 55 coal ore, 14 diamond ore and 1 emerald ore after four batches. The new bus was powered and active. The drawer stock counts toward the ME totals.

## Coal installation

[Nine-chunk core map and Oilgravel controls](oilgravel.md)

[Installed charge cutoff and operating steps](charge-relay.md) · [Signal wire spans](charge-relay.json)

[All 68 blocks rotated for the north output](north.json) · The first coal installation used the 68 parts from the iron site. The north-facing drive and wheel formed on the first hammer strike. Leave the iron drawer and its ME connection in place when moving the wheel.

The coal sample has an expected mix of 84% coal ore, 15% diamond ore and 1% emerald ore. The quantities vary. Rotating the iron assembly a quarter turn counterclockwise lets the final supply wire approach the west connector directly from the existing relay. The insulated MV span measures 15.65 blocks between centers. It uses the existing relay.

| Part | East | Up | South | Face |
|---|---:|---:|---:|---|
| Hammer target | 0 | 0 | −4 | North |
| Output buffer | 0 | 0 | −5 | North |
| Original lever, now Tyrian 0 | 1 | 0 | −5 | North |
| Live stop lever | 2 | 0 | −5 | East |
| Insulated MV feed | −2 | −1 | −3 | West |

The original trial started with an empty chest and the lever powered. Keep the upgraded drawer for current runs. Check the floor, reserve and output after a short trial. The [automated press hall Crusher](../../crusher-walk/#automatic-coal) now takes coal ore from ME and returns four coal per ore. Diamond and emerald ore stay in storage. One iron ore yielded two iron dust in this feed test. Verify the first coal ore before loading a stack. Only ordinary coal goes into the dust line.

The survey covered a 9 × 13 area, nine blocks high. The stone floor is intact. Floor lighting ranged from level 8 upward before construction. Check the lighting again after assembly. The two high supports went in from the wheel scaffold. All twelve temporary dirt blocks came back out before forming the machine. The final check found no dark walking spots inside the survey.


The first 40-second run delivered **11 coal ore, 1 diamond ore and 1 emerald ore** to the chest. The lever stopped the wheel. There were no loose drops. None of the eleven floor blocks under the wheel changed.

Another 71 seconds added **28 coal ore and 2 diamond ore**. The chest haul was 39 coal ore, 3 diamond ore and 1 emerald ore. Leave the lever powered while transferring ore.

## Locked output

The test chest gave way to a north-facing 2×2 Basic Drawer. Stand on the north side, facing south. Each slot holds 2,048 items with the Tier II upgrade. Both populated and empty slots are locked. There is no void upgrade.

| Left | Right |
| --- | --- |
| Coal ore | Diamond ore |
| Emerald ore | Empty |

Seed each ore slot with one block before locking. Two short trials totaling about 91 seconds added 30 coal ore, 6 diamond ore and 2 emerald ore. Including the samples, the drawer read **31 coal, 7 diamond and 3 emerald ore**. The fourth slot stayed empty. The full haul across the chest and drawer trials was **69 coal, 9 diamond and 3 emerald ore**. The three samples came from the chest.

## Power checks

During the drawer trials, the cube went from 107.96 to 106.72 million FE. About a minute after shutdown it was at 106.85 million. Check the reserve before starting the next batch.


The last iron batch produced 49 iron, 17 nickel and 14 tin ore in about 182 seconds. The cube fell from 103.29 to 99.38 million FE, then fell another 0.09 million over the next minute. The machine was off during that last minute. Watch the reserve after each run as well as during it.

The diesel line needs equal volumes of plant oil and ethanol. Four aubergine seeds in the Squeezer yield 560 mB of plant oil. Seven aubergines in the Fermenter yield 560 mB of ethanol. That makes 1,120 mB of biodiesel. If plant oil is already full, check the fruit feed first.

With the rig parked, automatic extraction lowered the fruit count from 195 to 128 during a one-minute observation. The fermenter processed batches of eight. The generator reached 3,792 mB of biodiesel during the two-minute check and the cube reached 107,995,294 FE out of 108,000,000. An empty ethanol tank alone can mean the refinery is using ethanol immediately. Check fruit movement and generator fuel together before changing the sorter.

## One batch per press

The [console](north.json) sits east of the north drive. Keep the inhibit lever **powered** during assembly and between batches. The timer torch should be lit and the lower cutoff torch should be dark. Check the drawer has room, the deck is clear and the cube is recharging. Release the lever, verify the wheel remains still, then tap the stone button once. Expect about 42 seconds of motion at normal tick speed. When the torch lights again, verify the wheel has stopped and power the lever again. Power the lever immediately to interrupt a run. Wait for the torch to light before releasing it again.

| Height from wheel center | East 2, north to south | East 3, north to south |
|---|---|---|
| 0 | · upright redstone torch · | · · · |
| −1 | · Tyrian 13 · | Timer, SR Latch, stone button |
| −2 | Glowstone, Tyrian 13, Glowstone | Tyrian 13 × 3 |
| −3 | Tyrian 15, Tyrian 13, Tyrian 15 | Tyrian 13 × 3 |

Each column runs from south −5 to −3. Mount both gates on the floor, facing west, rotation 3 and shape 0. The button sits directly on the southern plinth. A wall button on an extra solid block here can hold the latch high after release. The latch drives the torch support to its west. At rest it inhibits the timer to the north. While the wheel runs the timer counts to 840 ticks, then resets the latch.

Two dry runs and a live trial used 240 ticks. A second live trial confirmed automatic shutoff at the normal setting of 840 ticks. The two live trials together produced **22 coal ore and 2 diamond ore**. Both ended with all 68 parts idle. The normal batch can use up to 860,160 RF at the machine, before wire losses or other loads. The timer alone has no cube sensor. The [separate charge relay](charge-relay.md) provides the power cutoff.

## Relay access

[Installed ladder and landing](relay-ladder.json) · Use the stone column carrying the vertical MV cables as the origin. The bottom rung is one block north of the column at deck level. Climb the north face, then step east onto the illuminated landing **20 blocks above the deck**. The north and east sides of that step have Tyrian guards. The south side opens onto the post for servicing. Stay on the glowstone when working.

The 24 rungs run above the exit so you can step sideways. The existing MV relays sit on the west side. The opposite face 22 blocks above the deck carries the low-power signal. Keep the inhibit lever on during wiring and check the actual signal at the receiving end before using the wheel.

## Low-power cutoff bench test

[Six positions and eight readings](cutoff-bench.json) · The [live installation](charge-relay.md) combines this circuit with the timed console. Leave its lever powered between runs.

We placed a redstone torch on the south side of a solid support and a Tyrian block directly above the torch. A lever on the east face of the Tyrian block served as the manual stop. We measured the signal one block south of the Tyrian block, where the machine would receive it.

| Input at the support | Manual stop | Signal toward machine |
|---|---|---|
| Absent | Off or on | 15 · stop |
| Strong | On | 15 · stop |
| Strong | Off | 0 · timer controls the wheel |

A redstone block next to the support gave a misleading reading of 15. The support received zero **strong** power and the torch stayed lit. A lever mounted on the north face delivered strong power and switched the torch off. Before connecting the live receiver, confirm that the support follows both power states, including a falling signal from the energy bank. The bench readings do not establish how the wire behaves when chunks unload.

Two timed runs before the retrofit yielded 22 coal ore and two diamond ore. We used the west Crusher for all 22 coal ore and collected 88 coal from the gold chest. The diamond ore went to ME intact.

### Access from the harbor

Use [the installed route](mining-access.json) from the bottom stair. Its origin is the center floor block of the square platform. Walk coordinates mark feet. Block coordinates mark the lamps and supports. Follow the south aisle to the western bay, then step up twice onto the white border. Nine Neon lamps mark the south and west edges. Two more light the old iron bay. Its three drawers now stand on a Tyrian base with a central Neon light.

### East rail and ruby crossing

**S4 connection installed.** The [Harbour stair](../../harbour-of-doors/s4-landing.json) replaces the first seven entries in the original east rail file. Leave E23 N23 through N18 open at rail height. Retain the post at N17 and the rest of the rail. Use the [route drawing](../../harbour-of-doors/s4-landing.svg) to reach the portal court from the Works lift.

[Block positions and aisle light levels](east-rail.json) · Use the center floor block of the mining deck as zero. Look east from the deck. The silver cap marks the centerline. The last two blue caps mark the approach to the ruby wheel.

![East rail with two low lights beneath the wire span and a two-block entrance at the south end](east-rail.svg)

Build on the white edge from −23 through +20. Set nine Neon Glowstone blocks at foot level and fill the gaps with 35 gold-edged glass panes. Fit six blue Tyrian caps and one silver cap. Keep the lamps at +5 and +10 low for the overhead lines. The two previous rim torches have been recovered.

Keep the two lanes at +21 and +22 open. Both were walked after installation. Leave the corner light at +23 in the south row. All 44 positions just inside the rail measured 11 to 14 block light. Both surveys confirmed the existing wire paths.

### South aisle and wire posts

[Inlays, posts and protected cable positions](south-aisle.json) · Count from the same center block as the east rail. The landing drawing below uses the elevator as its origin.

![Plan of the four rows of lights and the two wire posts, with the ME cable in green](south-aisle.svg)

Set three columns of floor lights 6, 11 and 17 blocks east of center. Use south offsets 1, 7, 13 and 19, with one exception. Shift the northern light in the middle column two blocks north to **east 11, north 1**. The western column sits one block east of the ME cable. At south 20 the cable branches toward the rail. Leave that row intact.

**Keep the eleven coral outlines solid.** The coal wheel can excavate a lamp beneath it. Four blocks below the hub, check the central 3 × 3 square and one extra tile at each end of the north–south centerline. Use Lignite for the northern four blocks and Blue Schist for the other seven. Check all eleven before unlocking and again after stopping the wheel.

Each post has a blue Tyrian foot, a silver Tyrian band and a Neon Glowstone lamp. Preserve the top support and connector when working from below. Post A has four signal connections. Post B has three power connections. Both retained their original wire paths.

Eleven new inlays replaced nine floor torches. The aisle measured 8 to 14 block light at 511 open positions before the crafting station went in. A separate check around the former torch positions included the outer approaches. All 457 open positions in that check measured at least 8.

#### Tool chest and crafting station

Approach from the north. At south 15, the tool chest sits at east 9 and the Tinkers’ Crafting Station at east 10. Open the station to use the chest inventory on the left of the crafting grid. Keep the chest lid clear, the west face accessible and the space above the station free for the wire span. All 510 remaining walking positions measured 8 to 14 block light.

## Works lift

### Landing lights

[Floor coordinates and survey](landing-lights.json) · Each square is one block. Count east and south from the lift pad. The four western lights and the row in front of the coal wheel follow a six-block spacing.

![Mining lift floor with inlaid lights and the east glass railing](landing-lights.svg)

Twelve full blocks of Neon Glowstone replaced thirteen standing torches. One inlay serves the former pair near the wheel. Keep the torch behind the mast. The relocated coal light sits 19 blocks due south of the lift pad. The 25 × 25 survey after moving the light found 576 clear walking positions with block light from 8 to 14.

For repairs, work from a neighboring tile and replace one floor block at a time. The deck is one block thick. Check underneath for the ME line and above for the wheel before opening a tile. Keep the walkway clear of other players until the floor is solid again.

### Mining entrance

[Positions and clearances](lift-gate.json) · Use the elevator floor block as zero. Walk three blocks south to the arch. The opening is five blocks wide and three blocks high. The full trip through both glass stops has been tested in both directions. Keep the first cable east and south of the elevator accessible from either side.

Face the lift from the coal deck. Each letter denotes a full block. Read the top row at height five. Use Tyrian in blue (B), graphite (G) and silver (S), with Neon Glowstone (L). Place both columns first, then the shoulders and crown.

```text
.GBLBG.
BS...SB
L.....L
S.....S
B.....B
```

Move the center torch to the north face of the mast, one west, two up and two north of the elevator. The light at the northeast exit went from 7 to 10. All 136 open floor positions in the survey measured at least 8. Keep the center clear.

### Lift and panel

[Live charge and diesel display](lift-display.md) · [Screen position and module settings](lift-display.json)

[Standby generator study and fuel budget](peak-diesel.md)

[ME route beside the lift](oilgravel.md#bitumen-supply-to-daybreak) · [Cable positions](drawer-link.json)

The deck and Works are connected. Both glass stops measured light level 13 inside. The drawer cable occupies the southeast diagonal one block east and one south of the pad.

[All permanent blocks and the temporary column](lift.json) · [Deck access by stair](mining-access.json)

![Lift stops and three horizontal sections of each glass enclosure](lift.svg)

The white pad sits **11 east and 20 north** of the mining deck center, flush with the floor. The matching pad in the Works is 60 blocks directly above it. Stand still in the center of the pad. Jump to go up and tap sneak to go down. Release between stops and check your landing before moving again. Three presses cover the full trip. Each glass stop has room for one player. Leave both exits clear.

For repairs, take the deck pad as zero. The Tyrian mast runs from +1 through +43 on the northwest diagonal. The two glass stops share the same plan. The top floor has a silver backing block at +59. Keep the center column clear except for the four pads, two Neon roof lights and that backing. Preserve the stairs as an alternate route.
