# Standby diesel generator

[Generator layers and production rates](peak-diesel.json) · [Works lift display](lift-display.md) · [Farm feed](../farming/aubergine-cutoff.md)

**In service.** Leave the upper ENABLE lever on and the lower MANUAL RUN lever off. The primary generator covers normal demand. The second supplies extra power when the bank keeps falling under load. Both units share fuel. Keep the west approach open so a technician can reach both levers and inspect the connections.

## Shared fuel

These numbers use the installed IE 0.12-98 settings and the pack recipes. Full output assumes 20 ticks per second and continuous input.

| Machine | Input | Output limit |
| --- | --- | --- |
| Fermenter | Eight aubergines per 80 ticks | 8 mB ethanol per tick |
| Squeezer | Eight seeds per 80 ticks | 14 mB plant oil per tick |
| Refinery | 8 mB ethanol and 8 mB plant oil per tick | 16 mB biodiesel per tick |
| Generator | 1,000 mB per 125 ticks | 4,096 FE per tick |
| Two generators | 16 mB per tick combined | 8,192 FE per tick |

The fermenter and refinery would have to run at their maximum rates to sustain two generators. A second squeezer alone would add no capacity. For a full minute of dual output, allow 120 fruit and about 69 seeds. Compare those figures with net farm deliveries over a full harvest cycle before expanding the processing line.

The 180,000 mB tank alone holds 92.16 million FE of gross generation. With no new fuel entering, it lasts 18 min 45 s on one machine or 9 min 22.5 s on two. A 42-second run with both generators active draws 13,440 mB before refills.

## Accessible fuel branch

Use the [path coordinates](peak-diesel.json) from the bottom center of the standby output end. Face west. Coordinates count blocks to the right, up and toward the radiators. The feed turns above the walk, follows the center of the generator and drops to its north inlet. Keep the west approach, the two blocks of aisle width, and all three sensor positions clear. No panels cover the run.

Nine basic Fluid Conduits lift biodiesel from the 180,000 mB tank. The bottom face of the first conduit extracts with redstone ignored. Use the north face of the seventh conduit to fill the standby transfer tank and the north face of the ninth to fill the primary generator. Set both outlets to insert only. Follow `primaryFeed` in the layer file.

The 32,000 mB Ender IO Pressurized Fluid Tank separates the primary line from 15 Ender Fluid Conduits. The tank alone can supply 200 seconds of standby generation at 20 ticks per second. A one-bucket withdrawal refilled in under three seconds. The primary generator started automatically and showed 24,000 mB in all 16 readings during the run.

On the standby line, the first Ender Fluid Conduit extracts on its south face with redstone set to **Always active** (IGNORE). The generator end accepts fuel only. Both ends use the green channel. Set extraction to **Never** to isolate supply for service. The generator can still run on its own tank.

## Panel and power

| Mode | Upper ENABLE | Lower MANUAL RUN | Effect |
| --- | --- | --- | --- |
| Automatic | On | Off | The bank controls the standby unit. |
| Service | Off | Off | The control inhibits the engine. Confirm the lamp goes dark and the engine stops. |
| Attended recovery | Off | On | Forces a run. Switch the lower lever off before restoring automatic control. |

The lamp shows a run request. Check fuel and the bank trend to confirm generation. Keep the redstone port on the north side inverted. That makes the generator stop when its input drops to zero.

The ProjectRed latch sets at a comparator reading of 10 or lower and resets at 12. On the 108 million FE bank that corresponds to a start below about 77.14 million FE and a stop near 84.86 million. The AND gate requires the latch, ENABLE and a live sensor reading of at least 3. The plan lists all six signal connectors. Each wire links two zero-based indices in that list.

Three insulated MV spans run from the output connector through a floor feedthrough to the upper relay and then to the north input of the cube. The primary still feeds the bottom. Keep the feedthrough accessible from both floors.

## Commissioning record

- The dry manual test took both the lamp and the control port from 0 to 10 and back to 0. Automatic mode held the engine idle at high charge with fuel available.
- With extraction isolated and the primary idle, the manual run consumed 2,392 mB in 299 ticks. That represents 1,224,704 FE gross at the installed rate. The bank rose from 88,786,716 to 89,831,953 FE over 26 seconds including normal loads.
- After extraction resumed, the engine returned to 24,000 mB, the transfer tank to 32,000 mB and the main reserve to 179,992 mB. The next check is the first automatic start and stop under normal demand.

## Generator layers

Stand at the output end and look toward the radiators. Each line runs left to right. A dot leaves the position empty. The control sits on the right in this orientation.

```text
bottom   middle   top
 PGP      GGG     ...
 SPS      HHH     .H.
 SPS      HHR     HHH
 SPS      HHH     .H.
 TTT      TTT     TTT
```

| Mark | Part | Count |
| --- | --- | ---: |
| G | Generator block | 4 |
| H | Heavy engineering block | 13 |
| P | IE fluid pipe | 5 |
| R | Redstone engineering block | 1 |
| S | Steel scaffolding | 6 |
| T | Radiator | 9 |

Reserve 38 machine blocks plus the feed, control, wiring and access space. Keep the output connections accessible from above.

## Workshop order

This order assumes **one spare radiator and three plain LV coils**. It includes all 26 pistons, even if they have already been prepared. Before pulling stock, deduct material already in the form of plates, rods or finished parts. The ingot, block and nugget entries on a compacting drawer represent the same metal.

| Destination | Order | Materials for the whole row |
| --- | ---: | --- |
| H | 13 heavy engineering blocks | 52 steel ingots, 26 steel mechanical components, 26 pistons, 13 electrum plates |
| G | 4 generator blocks | 16 steel plates, 8 electrum plates, 8 forged cincinnasite blocks, 4 kinetic dynamos |
| T | 4 batches of 2 radiators | 16 steel plates, 16 HOP graphite ingots, 4 copper blocks |
| S | 3 batches of 2 scaffolds | 12 steel ingots and 12 steel rods |
| P | 2 batches of 3 fluid pipes | 12 iron plates and 6 paper. Save the sixth pipe for plumbing. |
| R | 1 redstone engineering block | 4 iron ingots, 4 conductive plates and 1 copper plate |

Use the **components blueprint** to turn 52 steel plates and 26 osmium into the 26 mechanical components. Leave any material already on the bench in its original slot after the order. The pistons take 26 iron rods, 26 iron plates, 52 stone, 52 redstone and 78 wood slabs. Saw the logs before cutting slabs.

For the four dynamos, press another 24 steel plates and bring 8 redstone and 4 copper coil blocks. Each coil block takes 8 LV coils around one iron ingot. For the missing 29 LV coils, stamp 58 copper plates on press 01 and run them through press 03 in two batches of 29. Each batch returns 58 wires. Use four wires around a stick per coil. Both presses return finished parts to the lower chest on the input side.

This brings the steel order to **64 ingots, 108 plates and 12 rods**, equivalent to 184 ingots before subtracting stock. With no spare radiator, add a fifth batch costing 4 steel plates, 4 graphite ingots and 1 copper block. With no spare LV coils, add 6 copper plates and 3 sticks.

## Measured wheel load

Four timed Magnetite runs took 43.90, 44.08, 43.82 and 44.02 seconds. The bank fell from 98,465,930 to 93,039,831 FE across the full 281-second observation, including the pauses between runs. That is 5,426,099 FE for the whole base. Subtracting the measured idle draw of about 5,200 FE/s gives an estimated **0.99 million FE per run** including processing. The motor alone uses at most 860,160 FE per 840 ticks. The difference varies with other work in the base.
