# Works lift • charge and diesel

**Installed.** The display lets a miner check the bank and fuel before taking the three rides down. [Coordinates and settings](lift-display.json) use the same origin as the [lift](lift.json). The controller filled to 60,000 FE and found one screen. Both modules are linked. Two clients saw the bank at 81% and the diesel buffer at 180,000 mB. The bank reading subsequently fell to 80% while the wheels remained parked.

## Placement

Stand on the Works elevator and face east. Leave the next two floor squares clear. Mount a single screen at eye height, three blocks east and two blocks above the elevator block. Use the west face of the existing lamp pillar. Keep the light, the return cable and the exit intact. Check the light level below the screen after mounting.

Connect the screen controller to the Energy Conduit on its south face. Bring power up the rear of the machine row and leave the space below the controller clear. From the display, count 15 east, six down and 26 north. The straight line spans 30.61 blocks, inside the 32-block controller radius. Keep the machine fronts and chest clear. Scan for the screen after powering the controller. The modules draw an estimated 8 FE per tick at normal size.

| Row | Text | Setting |
| --- | --- | --- |
| 1 | WORKS | Large, centered in pale blue |
| 2 | BANK | Teal label with percentage on the built-in red bar |
| 3 | FUEL | Amber label with mB on the built-in blue bar |
| 4 | WAIT FOR 86% | Center in pale blue |

Use two ordinary sensor modules. The cube and the buffer both lie inside the 64-block range. Link the energy module to the **top** of the cube. Its north and east faces rejected the link. Keep the existing side settings. Link the fluid module from the west side of the tank. Avoid the floor opening on the south side. Leave the fuel line and all redstone controls in service.

## Tank guard • installed

Five nether brick fence sections enclose the exposed vertical MV span. The tank closes the north side. The relay sits in the opening and the wire passes through the air above it. Keep that column clear all the way up to the second relay. The neighboring redstone connector remains accessible.

| View from above | West | Middle | East |
| --- | --- | --- | --- |
| North | Stand here | Buffer | Open |
| Center | Fence | Wire | Fence |
| South | Fence | Fence | Fence |

After installation, the five sections connected, the wire was intact and the buffer read 180,000 mB from the west approach.

## Display refresh

After editing, turn on **Bright**. We observed the larger title appear on a second client without reopening its editor. If a viewer still sees “Read me”, stand one block east of the elevator, sneak-right-click the display with an empty hand and close the editor. The four installed rows then appeared locally. Sneaking on the elevator itself takes you down.

Light at foot level measured 10 on the elevator and 11 and 12 on the two clear spaces in front of the display. Both bars have a fixed height of 10. The large title uses 20. The bottom half remains available.

## Operating checks

- Compare the charge percentage with the cube GUI. The expected raw unit at the module is joules. Never label that raw value FE.
- Verify the fluid reading against the 180,000 mB buffer by watching both during a burn. The generator has a smaller internal tank.
- Watch the rows change as the bank discharges and recharges. Shorten the labels if the readings overlap. Check legibility from the west and from the pad.
- The 86% departure target corresponds to 92.88 million FE. Check the actual charge and cutoff again at the wheel before starting. This screen is advisory and cannot release a lock.
