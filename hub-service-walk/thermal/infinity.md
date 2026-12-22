# Grains of Infinity

[Block positions, wiring and clearances](infinity.json) · [Machine hall](README.md#processing)

Take ladder B down to the service landing. Turn east at the first corner toward the rear path. The stop lever sits on the silver pedestal beyond the two dispensers. Keep this path open for fan maintenance.

**Lever on stops the timer.** Turn it off to start a batch. The first pulse takes 36 seconds at full speed. To finish a batch, power the lever again. Let the last two fires die naturally, then check Grains of Infinity in ME. Leave the timer stopped between batches. Switch off any item magnet before testing collection.

## Build from bedrock

Use the bedrock below the northern dispenser as the origin. North is up in all three plans. The second dispenser is directly south of the first. Each fires into one block of air above bedrock. Keep the chambers clear of water and flammable materials.

```text
                  West to east
Level              −1   0  +1
+1  Collector       ·   ·   T
                    H   *   T
                    I   *   ·

+2  Dispensers      ·   ·   T
                    ·   D   T
                    G   D   ·

+3  Control         ·   ·   L
                    ·   r   C
                    @   r   ·
```

T is Tyrian, G is black granite, I is the first Itemduct, H is the Vacuum Hopper, and each star marks a fire chamber. D is a downward dispenser. L is the lever and C is the ProjectRed Timer. The two r positions are redstone dust. Stand at @ to use the lever and inspect the hopper. The JSON distinguishes required air from surrounding terrain.

1. Set the two Tyrian columns on bedrock and fit both dispensers. From above, the dispensers initially face up. Use the Crescent Hammer twice on each west face to turn them through north to down. Check the direction before closing the path.
2. Fit the Vacuum Hopper west of the northern fire chamber. Leave the top accessible. Run the itemducts under the service path before laying the three black granite tiles.
3. Power the lever before fitting the timer. From one block west of @, set the timer to 720 ticks. Use a ProjectRed Screwdriver until the output faces west. The gate reads side 0, rotation 3 and shape 0.
4. Put one flint and steel in the center of each dispenser. Sneak to place the two redstone dust on top. Confirm that the stop lever still works before leaving.

## Item return

The Vacuum Hopper sends grains to the [east drawer wall](../../east-machine-gallery/README.md#drawer-assignments). Face east from the center aisle. Find the lower drawer nearest ladder B and use the top left compartment. Its existing storage bus lets ME withdraw grains. The drawer has a void upgrade. Check its free space before a long batch.

All offsets below use the bedrock beneath the north dispenser. The six Itemducts form a continuous path. Keep their north end clear of the fire chambers.

| Level above bedrock | East | South | Installation |
| --- | --- | --- | --- |
| 1 | −1 | 1 through 3 | Run south from the hopper, below the walking surface |
| 1 | −2 | 3 | Turn west beneath the wall |
| 2 and 3 | −2 | 3 | Rise two blocks and join the north face of the lower drawer |
| 2 | −1 | 1 through 3 | Close the path with black granite |

Open the hopper through the gap beside the north dispenser. Select **south** for item output only. Leave all XP outputs off. The hopper pushes directly into the ducts. No servo is required. To check the line, compare the drawer count before and after a short batch. After two pulses the hopper was empty and the drawer count had risen from one to two. The service aisle measured 12–13 block light.

## Service

With the lever on, open the northern dispenser from the west. To reload the south one, aim at the narrow eastern edge of its top face, beside the redstone line. Both panels are accessible from @ with the wiring in place. Allow the fires to go out before collecting or servicing. Check both tools independently, since the two fires do not always burn for the same length of time.

At 32 seconds the southern chamber was still burning when the second pulse arrived. The north tool used two charges and the south tool used one. The hopper collected two grains with the player magnet switched off. This prompted the change to 36 seconds.

The next three pulses produced five observed ignitions and two more grains. One fire lasted roughly 40 seconds, so even at 36 seconds a chamber can miss a pulse. Leave both beds to cool naturally. A pulse during an existing fire did not use an extra charge in the first trial.

In a separate production run, the hopper started at four grains and ended at 27. The timer ran for about 15 minutes while the operator worked upstairs. Both fires went out after shutdown and the hopper yielded the entire stack. Allow for random drops and chunk loading when planning a batch.
