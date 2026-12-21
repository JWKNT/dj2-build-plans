# Oilgravel excavator and core map

[Core samples and ore mixes](cores.json) · [68 parts, controls and temporary supports](oilgravel.json) · [Coal installation](README.md#coal-installation)

**The wheel is on Oilgravel. Leave the manual stop engaged between batches.** All 68 parts came from the coal site. The old coal drawer, timer and charge receiver remain in place.

## Running a batch

Use the wheel center as zero. Coordinates run east, up and south. Check the charge, clear the wheel area and open the west chest from **−8, −3, 0**. Leave room for both shale and gravel. Return to the north panel. Use a single step at **−4, −3, −5** to reach both controls. Remove the step when finished.

With the lower charge torch dark and the upper timer torch lit, release the stop lever. The drive should remain still until the button is pressed. Press once. The timer is set to 840 ticks. At the end of the cycle, confirm the wheel has stopped, power the lever and collect the chest. Keep the lever powered if the charge drops or the output backs up. There is no automatic full-chest cutoff.

![Nine deposits and a plan for the wheel, controls, access and power](oilgravel.svg)

## First production run

The disconnected test returned to idle in 43.38 seconds including the button press. With the MV feed connected, the wheel stopped after 43.94 seconds by the same measurement. The west chest received **13 oil shale and 1 gravel**. The deck stayed intact and lit.

The energy cube fell from 94,860,886 to 93,853,907 FE over a 58-second interval around that run. The reading includes other machines. At 1,024 FE per tick the wheel alone has a nominal cost of 860,160 FE for 840 ticks.

## Reading the archive

Stand facing north with the core chest open. The first three columns of its top three rows are a map. Each step is one chunk. Oilgravel is in the middle. Slot 18 is the southwest Coralium sample, confirmed by the drill operator. The 38,400 ore estimates were recorded when the samples were taken. Later excavation has already drawn down the iron and coal deposits.

## When to move

Check the stocks of energized dark dust, bitumen and coal together. [Daybreak](../thermal/meter.md) starts an order below 64 dust if at least 65 coal and 9 bitumen are on hand. Allow three coal and one bitumen per piece of dust plus those starting reserves when planning a run. Process stored oil sand or shale before scheduling a move.

Oilgravel yields around nine oil shale per ten good extractions, with gravel for the remainder. Pulverize shale separately for three bitumen apiece. The live line gets its tar while processing liquid coal. Leave the coal Crucible dedicated to its existing feed.

## Relocation sequence

1. Power the stop lever, check the wheel is stationary and disconnect the motor feed. Leave the locked coal drawer, the timer, the charge receiver and the supply relay in place. Photograph the controls and check the parts list before taking down the drive.
2. Measure **11 west and 4 north** from the coal wheel center at the same height. From the northwest floor block of the Oilgravel chunk this is 8 east, 4 up and 6 south. Use the new center as zero for the remainder of this plan. The 68 pieces rotate a quarter turn counterclockwise as seen from above. The planned footprint, access positions and temporary supports all clear the surveyed torches and existing wires.
3. Check the actual floor and both approaches. Leave the stone under the wheel intact. Build from the bottom up using the temporary supports in the file. Remove those supports before using the hammer on the **west face** at −4, 0, 0. Confirm both halves form without connecting power.
4. Start with an empty chest at −5, 0, 0 facing west. Reserve separate slots for oil shale and gravel when fitting permanent storage. The coal drawer is locked to different ores.
5. Copy the [cutoff circuit](charge-relay.md) with its physical faces rotated. The receiver faces west. The torch on the opposite side faces east. The manual lever faces north. Use the lower signal relay for the white channel and the existing MV relay for the motor. Check wire clearance again in person, especially at the signal relay outside the survey. Both spans have been connected in the installed layout.
6. Stand one block above deck at −4, −2, −5. Test both stops and the full 42-second timer with the motor disconnected. Keep the lever powered while connecting the insulated MV line to the south-facing connector. Run one attended batch, then reapply the stop and check charge, light, the floor and both outputs. Repeat only if needed.
