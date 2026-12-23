# Works lift • charge and diesel

**Planned.** The display lets a miner check the bank and fuel before taking the three rides down. [Coordinates and settings](lift-display.json) use the same origin as the [lift](lift.json). The controller site and live module readings still need verification.

## Placement

Stand on the Works elevator and face east. Leave the next two floor squares clear. Mount a single screen at eye height, three blocks east and two blocks above the elevator block. Use the west face of the existing lamp pillar. Keep the light, the return cable and the exit intact. Check the light level below the screen after mounting.

Set the screen controller in the generator room within 32 blocks of the display, with a short concealed power connection. Scan for the screen after powering it. The modules draw an estimated 8 FE per tick at normal size.

| Row | Text | Setting |
| --- | --- | --- |
| 1 | WORKS | Center in pale blue |
| 2 | BANK | Teal bar with the cube charge as a percentage |
| 3 | FUEL | Amber bar with biodiesel in mB |
| 4 | WAIT FOR 86% | Center in pale blue |

Use two ordinary sensor modules. The cube and the buffer both lie inside the 64-block range. Link the fluid module from the west side of the tank. Avoid the floor opening on the south side. Leave the fuel line and all redstone controls in service.

## Commissioning

- Compare the charge percentage with the cube GUI. The expected raw unit at the module is joules. Never label that raw value FE.
- Verify the fluid reading against the 180,000 mB buffer by watching both during a burn. The generator has a smaller internal tank.
- Watch the rows change as the bank discharges and recharges. Shorten the labels if the readings overlap. Check legibility from the west and from the pad.
- The 86% departure target corresponds to 92.88 million FE. Check the actual charge and cutoff again at the wheel before starting. This screen is advisory and cannot release a lock.
