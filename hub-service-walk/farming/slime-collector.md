# Pink slime collector

[Layer coordinates](slime-collector.json) · [Cattle court](ranch.md)

Follow the blue floor south from the **west** drum. Stand at east 14, south 34 and face diagonally southwest. Aim low through the gap across the aisle. The hopper is at the base of the tower between the dark feet. With the item return installed, collect from ME.

Use the north Farming Station as the origin. At crop level the hopper sits 13 blocks east and 37 south. Read each layer from the north row down, west on the left.

```text
Floor    Rail    Hot     Glass   Lid
 B.B     MMM     LML     GGG     MFM
 MHM     MRM     MXM     G.G     FOF
 MMM     MMM     LML     GGG     MFM
```

| Key | Material | Count |
|---|---|---:|
| B | Chisel Basalt | 2 |
| M | Chisel Marble | 21 |
| L | Chisel Glowstone | 4 |
| G | Full Chisel glass blocks | 8 |
| F | Frozen Stone | 4 |
| H | Hopper facing down | 1 |
| R | One north–south rail with a stationary hopper minecart | 1 |
| X | Magma Block | 1 |
| O | Immersive Engineering Fluid Outlet | 1 |
| . | Empty space | 2 |

### Build and service

1. Leave the breeding, service and booth gates closed. Center the hopper minecart below the magma before closing the outer walls. The horizontal blocks around the rail hold the cart in place.
2. Test collection with one dirt dropped onto the magma. Switch off any item magnets. In the first trial the hopper held the test piece and two pieces from the scaffold. Empty construction debris before connecting the supply.
3. Keep the middle of the glass layer empty. Surround the outlet with Frozen Stone on all four horizontal faces. The only opening for discharged fluid is the one-block cell below. The top accepts fluid.
4. The east lever stops the outlet when powered. The chamber can still contain an active source or a slime after stopping. Check through the glass before opening any part of the shell.
5. A basic servo on the bottom face of the first Fluiduct draws from the pink drum. Leave the east meat drum on its own line. The feed climbs above the court, crosses the aisle and enters from the top.

Fit nine white Chisel Marble covers to the Fluiducts. One faces west on the riser at height 4. Each of the four pipes at east 14, height 5, south 32 through 35 has two covers, one facing west and one facing down.

The first 39 calves in a timed run yielded 3,120 mB of pink slime. Each source uses 1,000 mB. A single slime can drop zero, one or two balls without Looting. Check several cycles before diagnosing an empty hopper.

### Live test

One source produced a slime in the sealed cell. We watched its health fall to 1 HP on the magma, then saw a fresh source in the same cell. The previously empty hopper held **two pink slime balls**. A follow-up check found three in total. The feeder, separator and slaughter factory stayed on throughout. All eight breeders remained in the pen.

### Optional return to farm storage

Place a spruce 1×1 drawer facing east at east 40, height −5, south −6, beside chorus. Seed it with one Industrial Foregoing pink slime ball and lock it. Verify the pipe directly above has an arm pointing down. The drawer holds 2,048 balls without upgrades. Check storage before it fills. On the ranch side the item pipe follows the west aisle below the Frozen Stone. Keep the aisle level. At the tower the top pipe occupies the low opening directly north of the hopper.

| From | Through | Blocks |
|---|---|---:|
| East 11, height −2, south 27 | South 35 | 9 |
| East 12, height −2, south 35 | East 13 | 2 |
| East 13, height −2, south 36 | Height 0 | 3 |

1. Check the existing tee at east 11, height −2, south 26. Verify the feeder still requests wheat alone. Exclude unfiltered inventories from the item route.
2. Leave the pipe at height −1 out until the end. Place the top pipe and fit a basic servo on its south arm facing the hopper. This leaves the hopper out of the list of destinations for other farm products.
3. Use a pink slime ball to set the servo to whitelist mode. Check that it accepts the ball and rejects wheat and seeds. Verify that the hopper points down into solid stone. Connect the final pipe and set the servo to ignore redstone. Test with one ball and check the locked drawer count.

### Return test

The drawer kept its lock when the ME withdrawal brought it to zero. With extraction off we put one ball in the hopper. We reopened the servo panel and checked the whitelist against pink slime, aubergine seeds, wheat, coal and wheat seeds. Only pink slime passed. The hopper emptied after enabling extraction. The next increase at the drawer came 192–199 seconds after the empty hopper check. Allow at least four minutes for delivery before investigating a missing item.

The 2,048-ball drawer has no void upgrade. This trial covered one delivery to an empty drawer. Check free capacity periodically. If the drawer approaches capacity, stop new sources with the east lever before servicing the return. Leave space for the current slime and items already in transit.

To service the servo, stand at east 14, south 34. Aim down through the dark feet toward the hopper. For direct hopper access, stand at east 12, south 35 and remove only the northwest corner's marble and basalt at east 12, south 36, heights 1 and 0. Leave the four blocks against the rail intact. Restore the corner after service.

One fresh source produced a slime about a minute after the test ball left. After that slime cleared, the physical drawer rose from one to three balls. ME showed six in total, matching the three in the drawer and three already in storage elsewhere.
