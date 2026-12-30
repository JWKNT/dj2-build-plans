# Oilgravel excavator and core map

[Core samples and ore mixes](cores.json) · [68 parts, controls and temporary supports](oilgravel.json) · [Coal installation](README.md#coal-installation)

**Dedicated wheel installed.** Oilgravel and Coal now each have a motor connected to the shared MV supply. Run one at a time. Keep both manual stops engaged between orders. The old west chest, servo, split drawer and ME bus remain in place.

## Assembly at the existing mill

From the Coal wheel center count **11 west and 4 north** at the same height. Use the Oilgravel center as zero. Check the west chest at **−5, 0, 0** before placing any parts. The three blocks below it are permanent.

| Code | Part | Installed quantity |
| --- | --- | ---: |
| s | Steel scaffolding | 26 |
| T | Steel sheetmetal | 15 |
| S | Block of steel | 9 |
| L | Light engineering | 9 |
| H | Heavy engineering | 5 |
| A | Radiator | 3 |
| R | Redstone engineering | 1 |
| + | Temporary dirt | 12 to place and recover |

Each row runs west to east from **−4 through +3**. A dot leaves the existing space untouched. The center column in the chart is the wheel plane. Build it before attaching either side.

```text
 Up   North −1    Center 0    South +1
-3    ........    ++++S+++    ........
-2    ........    ++SsssS+    ........
-1    ATTsss..    T+sssss+    TLTsss..
+0    RTTLLL..    HSssSssS    TLTHHH..
+1    HAALLL..    T.sssss.    TLTTTT..
+2    ........    ..SsssS.    ........
+3    ........    ....S...    ........
```

1. Set the supports in three layers of seven, three and two. Assemble the 29 wheel blocks, then the three center blocks at the west end.
2. Attach the lower two rows of each side to the center plane. Place the top rows on the side blocks beneath them.
3. Count all 68 parts, remove the 12 supports and check both sides. For the final hammer strike, build a temporary three-block step with feet at **−5, 0, +2**. Aim past the south edge of the chest at the west face of **−4, 0, 0**. Recover the step. This leaves the output line intact.
4. Check the two machines separately. Each has 39 excavator parts and 29 wheel parts. Keep both manual stops engaged while testing the charge receiver.
5. Test the 840-tick timer with the motor disconnected. Only link the insulated MV feed after the timer returns to idle and the manual stop is back on.

## Running a batch

Use the wheel center as zero. Coordinates run east, up and south. Check the charge, clear the wheel area and open the west chest from **−5, −3, 2** south of the item line. Leave room for both shale and gravel. Return to the north panel. Use a single step at **−4, −3, −5** to reach both controls. Remove the step when finished.

With the lower charge torch dark and the upper timer torch lit, release the stop lever. The drive should remain still until the button is pressed. Press once. The timer is set to 840 ticks. At the end of the cycle, confirm the wheel has stopped, power the lever and inspect the drawers. Keep the lever powered if the charge drops or the output backs up. The storage bus cannot stop a full drawer. Keep space for gravel, flint and bitumen before you start.

![Nine deposits and a plan for the wheel, controls, access and power](oilgravel.svg)

## Refit checks

The drive formed facing east with 39 parts. Its 29 wheel blocks face north. We recovered all 12 dirt supports. Open the chest from **−5, −3, +2**. With the feed disconnected, the timer returned to idle in 43.96 seconds including the button press. All 68 parts stayed stationary.

With power connected, the 840-tick cycle took **44.23 seconds** including button handling. The motor stopped and we restored the manual lock. The west chest cleared automatically. Check again after the mill processes the queue.

| Locked drawer | Before | At shutdown | About 90 seconds later |
| --- | ---: | ---: | ---: |
| Gravel | 11 | 14 | 14 |
| Bitumen | 0 | 6 | 30 |
| Flint | 10 | 12 | 18 |

These are inventory readings. Daybreak can draw bitumen while the Pulverizer is still running. The cube observer measured approximately 30,300 FE per second during the run and 11,000–12,000 otherwise. Allow about 0.8 million FE extra per batch, plus the normal load.

## First production run

The disconnected test returned to idle in 43.38 seconds including the button press. With the MV feed connected, the wheel stopped after 43.94 seconds by the same measurement. The west chest received **13 oil shale and 1 gravel**. The deck stayed intact and lit.

The energy cube fell from 94,860,886 to 93,853,907 FE over a 58-second interval around that run. The reading includes other machines. At 1,024 FE per tick the wheel alone has a nominal cost of 860,160 FE for 840 ticks.

## Shale processing

[Installed blocks, faces, filter and trial readings](shale.json)

The west chest now feeds a Pulverizer on the mining deck. The chest may look empty while the wheel is running. Check the drawers before assuming the machine stalled. From the west, look east at the following row.

| South offset | Equipment at east −6, level −3 | Setting |
| --- | --- | --- |
| 0 | Single drawer | Gravel only |
| 1 | Split drawer | Bitumen above flint, 1,024 of each |
| 2 | Pulverizer | Input above, both outputs north, auto-output on |
| 3 | Clear | Leave the full column open for maintenance |

Keep all three drawer slots locked. Looking east from the aisle, follow the five Ender IO item conduits from the west side of the chest down two blocks, then south two blocks. Extract on the east face, green channel, redstone ignored. Insert down at the gravel drawer. Disable the downward connection above the split drawer so only the Pulverizer can feed it. Above the mill, insert down with a Basic Item Filter allowing **only oil shale**.

The last block carries an energy conduit alongside the item conduit. Fit a downward MV connector directly above the pair at **−6, −1, 2** and span to the relay at **−6, 1, 5** with insulated MV wire. Leave the drive lead in place. Stand at **−7, −3, 2** for chest access.

**Conduit test.** One loose gravel went to the single drawer. A short wheel run then delivered one gravel, nine bitumen and one flint. The chest emptied and the Pulverizer returned to 20,000 FE. The manual stop is engaged.

### Original production benchmark

With the timer set to 840 ticks, the wheel stopped after 42.3 seconds. The operator re-engaged the manual stop. **17 shale and 2 gravel** yielded **51 bitumen and 13 flint**, plus the two gravel. We carried this batch of bitumen to ME. Allow time for the mill to finish before counting products.

The energy cube dropped 956,589 FE during the run. Just before the start, other loads drew about 2,200 FE per second. Subtracting that baseline puts the extra load near 864,000 FE. One minute after the stop, the cube was still discharging. Check the charge trend before scheduling another run.

## Bitumen supply to Daybreak

[All 130 cable positions](drawer-link.json) · [Automatic dust restock](../thermal/meter.md)

The split drawer is on ME. A west-facing Storage Bus on its east side uses one channel. Keep it in **Extract Only** mode. Bitumen and flint remain in the drawer until requested. The adjacent gravel drawer stays separate. During the connection test ME showed 172 bitumen before connection and 176 afterward, including the 4 in the drawer. Count that stock once.

![ME cable bends above and below the mining lift](drawer-link.svg)

Use the white mining lift block as the origin for both views. The cable falls 60 blocks beside the lift. Just beneath the floor it runs two blocks west, 18 south and 14 west, then rises two blocks behind the drawer. The gallery pass leaves the service opening clear. Keep all lift pads and the space directly above them unobstructed.

When moving the wheel, leave the Pulverizer, drawer and cable connected. Empty the chest and item line before removing the chest. Check that the drawer still appears in ME afterward.

## Core survey

![Twenty-five sampled deposits around Oilgravel, including Magnetite, Iron and Cinnabar](core-survey.svg)

Use chunk offsets from Oilgravel. North is up. The inner nine records have chest slots. Sixteen field reports complete the outer ring of the five-by-five survey. The [core index](cores.json) lists all outputs and the amount remaining when each sample was taken. The three Divine ores have equal weights.

* For iron and gold, use the [working Magnetite bay](magnetite.md) one chunk west and two south. Expect about 85 iron ore and 15 gold ore per 100 successful extractions. The previous Iron bay retains its controls, power connection and drawer.
* For coal and diamonds, use the existing site one chunk east. Leave the iron controls and drawer in place when moving.
* For redstone, the Cinnabar deposit two chunks east and two south has a 65% redstone ore share. Allow separate slots for Cinnabar Ore and the redstone clathrate (`oreClathrateRedstone`). Follow the [Cinnabar deck and connection plan](cinnabar.md) before moving equipment.
* For sulfur, the chunk two east between Osmium and Aluminum is Pyrite. It splits evenly between iron ore and sulfur dust.
* For clay, salt and sand, use Silt two west and one south.
* For Certus, use the [working wheel](certus.md) three chunks east and four north. The Certus deposit produces ordinary Certus, charged Certus and black quartz ore. For Nether Quartz, look for **Quartzite**. It has not turned up in this survey.

### Outer survey

![Fifty surveyed chunks including the Certus wheel and Yellorium](outer-survey.svg)

The [outer index](outer-cores.json) adds 24 field reports and the operating Certus site to the original grid. Dotted cells have no recorded sample here. The new Yellorium sample lies three west and two south. The two new Magnetite samples lie one east and three north, and five east and five north.

The outer field samples each showed 38,400 units at sampling. Check the current reserve before planning a move. The 24 new sites have ore reports only. The map does not imply a working wheel or access tunnel at those sites.

The west edge runs from Nickel in the north through Osmium, Oilsand and Silt to Divine in the south. The western Osmium sample showed 36,070 units remaining. The western Oilsand deposit gives oil sand. The central Oilgravel processor takes oil shale. Check recipes before changing the oil supply.

## Reading the archive

Stand facing north with the core chest open. The first three columns of its top three rows are a map. Each step is one chunk. Oilgravel is in the middle. Slot 18 is the southwest Coralium sample, confirmed by the drill operator. The 38,400 ore estimates were recorded when the samples were taken. Later excavation has already drawn down the iron and coal deposits.

## Console labels

[Label coordinates and wording](oil-controls.json) · [Java structure](oil-controls.nbt)

![Button on the left and manual lock on the right](oil-controls.svg)

Face south from the raised step. Read the three signs from east to west. Each attaches to the north face of a graphite Tyrian block directly below the controls. Leave the block at the operator’s feet open.

Check that the other wheels are parked and the power cutoff is clear. Release the lever on the right, press the button on the left once, and watch the timer. The pulse lasts 840 ticks. Restore the manual lock and verify the wheel is stationary. Allow the mill to finish the queued shale before counting bitumen.

## When to move

Check the stocks of energized dark dust, bitumen and coal together. [Daybreak](../thermal/meter.md) starts an order below 512 dust if at least 28 coal and 9 bitumen are on hand. Allow three coal and one bitumen per piece of dust plus those starting reserves when planning a run. Process stored oil sand or shale before scheduling a move.

Oilgravel yields around nine oil shale per ten good extractions, with gravel for the remainder. Pulverize shale separately for three bitumen apiece. The live line gets its tar while processing liquid coal. Leave the coal Crucible dedicated to its existing feed.

## Relocation sequence

1. Power the stop lever, check the wheel is stationary and disconnect the motor feed. Leave the locked coal drawer, the timer, the charge receiver and the supply relay in place. Photograph the controls and check the parts list before taking down the drive.
2. Measure **11 west and 4 north** from the coal wheel center at the same height. From the northwest floor block of the Oilgravel chunk this is 8 east, 4 up and 6 south. Use the new center as zero for the remainder of this plan. The 68 pieces rotate a quarter turn counterclockwise as seen from above. The planned footprint, access positions and temporary supports all clear the surveyed torches and existing wires.
3. Check the actual floor and both approaches. Leave the stone under the wheel intact. Build from the bottom up using the temporary supports in the file. Remove those supports before using the hammer on the **west face** at −4, 0, 0. Confirm both halves form without connecting power.
4. Start with an empty chest at −5, 0, 0 facing west. Reserve separate slots for oil shale and gravel when fitting permanent storage. The coal drawer is locked to different ores.
5. Copy the [cutoff circuit](charge-relay.md) with its physical faces rotated. The receiver faces west. The torch on the opposite side faces east. The manual lever faces north. Use the lower signal relay for the white channel and the existing MV relay for the motor. Check wire clearance again in person, especially at the signal relay outside the survey. Both spans have been connected in the installed layout.
6. Stand one block above deck at −4, −2, −5. Test both stops and the full 42-second timer with the motor disconnected. Keep the lever powered while connecting the insulated MV line to the south-facing connector. Run one attended batch, then reapply the stop and check charge, light, the floor and both outputs. Repeat only if needed.
