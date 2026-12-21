# Iron first · Excavator relocation

[Block positions and ports](parts.json) · Relocation plan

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
2. Fit a lever on the east face of the redstone control at **4, 0, 1**. Power the lever to inhibit the machine. Place an upgraded 2×2 drawer at **5, 0, 0**. Keep one compartment per ore and leave the fourth free for inspection. Keep void upgrades out of the ore line.
3. Fit the MV connector on the north face at **3, −1, −2**. Keep wire spans below 16 blocks. Check head clearance, both approaches and the power reserve before connecting the feed.
4. With the crew clear, release the lever for up to one minute. At 20 ticks per second the excavator alone can draw up to 1,228,800 RF. Stop early for falling supply, loose drops or a blocked output. Switch the inhibit lever back on and verify the wheel stops.
5. Compare the cube and drawer readings before and after the run. The iron mix is 55% iron, 25% nickel and 20% tin over many passes. A short run can differ substantially.

Keep the previous stock of osmium separate. Recover every wire, drawer and temporary support before leaving the deck.
