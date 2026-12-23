# Certus gallery

[Wheel, inspected floor and controls](certus.json) · [Other mining bays](README.md)

**Commissioned and parked.** The machine reports 39 west-facing excavator parts and 29 south-facing wheel parts. All 12 temporary supports have been recovered. The east-facing birch drawer sits on the illuminated stand.

## Finding the center

From the foot of the lower flight, look west along the gallery. The wheel center is ten blocks west, three up and five north. An independent check starts at the control port that replaced the test lamp. Count four west and one north at the same height. Both measurements must agree.

The 17 × 13 floor map is a survey of the existing Tyrian deck. Leave it in place. Each schematic coordinate starts at the wheel center with east, up and south positive. The JSON retains the original panel survey to guide repairs. The only cell shared with the machine is the former lamp position.

| Position | East | Up | South |
| --- | ---: | ---: | ---: |
| Redstone engineering block | 4 | 0 | 1 |
| Start button | 3 | −1 | 3 |
| Maintenance lock | 5 | 0 | 2 |
| OFF lever by the stairs | 7 | 0 | 2 |
| Wireless receiver | 6 | −1 | 3 |
| Hammer block | 4 | 0 | 0 |
| Output drawer | 5 | 0 | 0 |
| Motor connector | 3 | −1 | −2 |
| Upper relay | −3 | 3 | −6 |

## Stair and drawer stand

A pair of inset lamps marks the middle of the lower flight. The light readings in the JSON follow the two treads in each row from west to east, starting at the top. All 22 positions measured at least 8. Both graphite caps went into the output stand, one below the lamp and one above it. The top of the stand is one block beneath the drawer.

## Assembly order

1. Engage LOCK, leave the OFF lever unpulled and disconnect the motor before assembly. Verify the lamp is lit. Clear the service aisle below the foundry.
2. Turn the [Oilgravel pattern](oilgravel.md#assembly-at-the-existing-mill) half a turn. The JSON already contains that rotation. Build the 29-block wheel and the back of the drive from the temporary supports. Fit the north side first.
3. Recover the test lamp when ready to fit its redstone engineering block. Fit the south side. Remove all 12 supports and check each of the 68 positions.
4. Use the hammer on the east face. Fit the east-facing drawer after formation. Leave its top free for the downward storage bus. Assign one locked slot each to ordinary Certus ore, charged Certus ore and black quartz ore. Keep the spare slot locked empty and leave voiding off.
5. Test the stop controls with the motor disconnected. Leave the lock engaged while connecting the final insulated MV span. Keep all other drives parked during the first timed batch.

## Panel operation

| Control | Behavior |
| --- | --- |
| LOCK | Holds the wheel in place. The timer keeps counting. Releasing LOCK early can restart the wheel for the rest of the interval. |
| OFF | Cancels the pulse and blocks START. Returning this lever to its normal unpulled position leaves the machine idle. |
| START | Runs one 840-tick batch, about 42 seconds at full tick rate. |
| Low charge or loss of the tested signal | Stops the batch. Restoring charge alone leaves the drive idle. |

To park, engage LOCK. To cancel a batch, pull OFF, engage LOCK and verify that the latch has reset before returning OFF to normal. Before a new batch, verify the other drives are idle, the drawer has space and the charge signal is present. Release LOCK and check that the wheel remains still. Press START once. Re-engage LOCK after the timer resets.

## First batch

The first powered batch yielded **14 ore**. The controller reset after 43.70 seconds including interaction delays. All 68 parts returned to idle. The manual lock is engaged. Both drawer locks are set and voiding is disabled.

| Facing the drawer | Before | After | Mined |
| --- | ---: | ---: | ---: |
| Upper left · Certus quartz | 0 | 9 | 9 |
| Lower left · Charged Certus quartz | 1 | 2 | 1 |
| Upper right · Black quartz | 0 | 4 | 4 |
| Lower right · Spare | 0 | 0 | 0 |

The charged specimen in the starting inventory came from the Energetic Infuser. Disable automatic ejection before charging ore in the workshop. Otherwise the neighboring Pulverizer can consume the ore before you retrieve it.

The energy cube declined from 89,238,699 to 88,053,685 FE over the 70-second observation window. Subtracting an estimated idle draw of 4,600 FE per second leaves roughly 863,000 FE for the batch. Use a fresh charge reading for each new run. One batch gives a sample of the yield and energy cost.

## Storage link

The ME storage bus above the drawer faces down and allows extraction only. Its cable runs over the parapet to the P2P link. Keep the drive parked when testing the storage count. Both drawer locks stay set, with no void upgrade.

| Ore | ME before connection | ME after connection | In the drawer |
| --- | ---: | ---: | ---: |
| Certus | 0 | 9 | 9 |
| Charged Certus | 0 | 2 | 2 |
| Black quartz | 9 | 13 | 4 |

Both operators saw the same totals from the east terminal. All five south controllers stayed online. The charged count includes the specimen used to set the filter.

## Control checks

The assembled control port completed a full interval with the motor disconnected. The observed interval including button and polling delays was 44.09 seconds. All 68 parts remained stationary. The latch returned to 96 and the control port to signal 15. The manual lock was re-engaged.

The wireless lamp test caught a real signal loss about 41 seconds into the 42-second interval. The lamp indicated lockout and stayed locked for 60 seconds after signal recovery. The observed loss was near the end of that interval. The lever tests covered earlier interruptions. The powered trial checked normal timer expiry. Loss of the wireless sender itself remains untested.
