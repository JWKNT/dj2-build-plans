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
5. Fit twelve basic Fluid Conduits. Extract through the bottom of the first conduit from the west drum with redstone ignored. Set the bottom face of the last conduit to insert only. Leave the east meat drum on its own line. The feed climbs above the court, crosses the aisle and enters from the top.

Leave the west face of the riser at height 4 open. Reach the four pipes at east 14, height 5, south 32 through 35 from the west or below.

The first 39 calves in a timed run yielded 3,120 mB of pink slime. Each source uses 1,000 mB. A single slime can drop zero, one or two balls without Looting. Check several cycles before diagnosing an empty hopper.

### Live test

One source produced a slime in the sealed cell. We watched its health fall to 1 HP on the magma, then saw a fresh source in the same cell. The previously empty hopper held **two pink slime balls**. A follow-up check found three in total. The feeder, separator and slaughter factory stayed on throughout. All eight breeders remained in the pen.

### Farm storage

Use the [white Ender IO route](ranch-lines.json) for pink slime balls. Extract from the hopper on the south face at east 13, height 0, south 36 with redstone ignored. Keep the wheat feed separate. In a four-calf test, the factory cleared within a second, sending 320 mB of pink slime toward the tower and 200 mB of meat to the east drum. All eight adults remained.

### Original storage trial · retired itemducts

Place a spruce 1×1 drawer facing east at east 40, height −5, south −6, beside chorus. Seed it with one Industrial Foregoing pink slime ball and lock it. Verify the pipe directly above has an arm pointing down. The drawer holds 2,048 balls without upgrades. Check storage before it fills. On the ranch side the item pipe follows the west aisle below the Frozen Stone. Keep the aisle level. At the tower the top pipe occupies the low opening directly north of the hopper.

### Return test

The drawer kept its lock when the ME withdrawal brought it to zero. With extraction off we put one ball in the hopper. We reopened the servo panel and checked the whitelist against pink slime, aubergine seeds, wheat, coal and wheat seeds. Only pink slime passed. The hopper emptied after enabling extraction. The next increase at the drawer came 192–199 seconds after the empty hopper check. Allow at least four minutes for delivery before investigating a missing item.

The 2,048-ball drawer has no void upgrade. This trial covered one delivery to an empty drawer. Check free capacity periodically. If the drawer approaches capacity, stop new sources with the east lever before servicing the return. Leave space for the current slime and items already in transit.

To inspect the hopper connection, stand at east 14, south 34. Aim down through the dark feet toward the hopper. For direct hopper access, stand at east 12, south 35 and remove only the northwest corner's marble and basalt at east 12, south 36, heights 1 and 0. Leave the four blocks against the rail intact. Restore the corner after service.

One fresh source produced a slime about a minute after the test ball left. After that slime cleared, the physical drawer rose from one to three balls. ME showed six in total, matching the three in the drawer and three already in storage elsewhere.
