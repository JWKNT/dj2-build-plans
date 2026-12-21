# Iron first · Excavator relocation

[Block positions and ports](parts.json) · Assembled and tested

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

## Controls and test

1. Check all 68 positions. Remove temporary supports. With the power disconnected, use an Engineer’s Hammer on the east face of the central Heavy Engineering Block at **4, 0, 0**. Verify both the engine and the wheel have formed.
2. Fit a lever on the east face of the redstone control at **4, 0, 1**. Power the lever to inhibit the machine. Place an empty chest at **5, 0, 0** for the test. This catches any deck material along with the first ores.
3. Fit the MV connector on the north face at **3, −1, −2**. Keep wire spans below 16 blocks. Check head clearance, both approaches and the power reserve before connecting the feed.
4. With the crew clear, release the lever for up to one minute. At 20 ticks per second the excavator alone can draw up to 1,228,800 RF. Stop early for falling supply, loose drops or a blocked output. Switch the inhibit lever back on and verify the wheel stops.
5. Compare the cube and chest readings before and after the run. The iron mix is 55% iron, 25% nickel and 20% tin over many passes. A short run can differ substantially.
6. With the wheel stopped, replace the buffer with an east-facing upgraded 2×2 drawer. Seed one compartment per ore and leave the fourth empty. Keep void upgrades out of the ore line. Keep the previous osmium stock separate.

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

## Coal installation

[All 68 blocks rotated for the north output](north.json) · All 68 parts moved from the iron site. The north-facing drive and wheel formed on the first hammer strike. The iron drawer stands on a matching three-block stone post.

The coal sample has an expected mix of 84% coal ore, 15% diamond ore and 1% emerald ore. The quantities vary. Rotating the iron assembly a quarter turn counterclockwise lets the final supply wire approach the west connector directly from the existing relay. The insulated MV span measures 15.65 blocks between centers. It uses the existing relay.

| Part | East | Up | South | Face |
|---|---:|---:|---:|---|
| Hammer target | 0 | 0 | −4 | North |
| Output buffer | 0 | 0 | −5 | North |
| Inhibit lever | 1 | 0 | −5 | North |
| Insulated MV feed | −2 | −1 | −3 | West |

Start with an empty chest and the lever powered. Check the floor, reserve and output after a short trial. Use the press hall Crusher for its four-coal recipe. Feed it from the north-facing hopper on the south side. Collect from the chest two blocks below that hopper. One iron ore yielded two iron dust in this feed test. Verify the first coal ore before loading a stack. Only ordinary coal goes into the dust line.

The survey covered a 9 × 13 area, nine blocks high. The stone floor is intact. Floor lighting ranged from level 8 upward before construction. Check the lighting again after assembly. The two high supports went in from the wheel scaffold. All twelve temporary dirt blocks came back out before forming the machine. The final check found no dark walking spots inside the survey.


The first 40-second run delivered **11 coal ore, 1 diamond ore and 1 emerald ore** to the chest. The lever stopped the wheel. There were no loose drops. None of the eleven floor blocks under the wheel changed.

Another 71 seconds added **28 coal ore and 2 diamond ore**. The combined haul was 39 coal ore, 3 diamond ore and 1 emerald ore. Leave the lever powered while transferring ore.

## Power checks

The last iron batch produced 49 iron, 17 nickel and 14 tin ore in about 182 seconds. The cube fell from 103.29 to 99.38 million FE, then fell another 0.09 million over the next minute. The machine was off during that last minute. Watch the reserve after each run as well as during it.

The diesel line needs equal volumes of plant oil and ethanol. Four aubergine seeds in the Squeezer yield 560 mB of plant oil. Seven aubergines in the Fermenter yield 560 mB of ethanol. That makes 1,120 mB of biodiesel. If plant oil is already full, check the fruit feed first.

With the rig parked, automatic extraction lowered the fruit count from 195 to 128 during a one-minute observation. The fermenter processed batches of eight. The generator reached 3,792 mB of biodiesel during the two-minute check and the cube reached 107,995,294 FE out of 108,000,000. An empty ethanol tank alone can mean the refinery is using ethanol immediately. Check fruit movement and generator fuel together before changing the sorter.
