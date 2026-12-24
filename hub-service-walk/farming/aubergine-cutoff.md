# Aubergine cutoff

[Parts and positions](aubergine-cutoff.json) · [Farm services](README.md)

Leave the station set to **active without signal**. Pausing it takes two full buffers. Any shortage restarts it. Power for the independent three-channel ME network enters through quartz fiber. Keep its channels separate from the eight occupied channels on the mines and farms branch.

| Fruit | Seeds | Station |
| --- | --- | --- |
| Below 20,000 | Any amount | Runs |
| Any amount | Below 16,000 | Runs |
| At least 20,000 | At least 16,000 | Pauses |

## Following the signal

The **RFTools receiver** sits one block south of the station on channel 2. At the drawer bank, the two inputs face north into the ME emitters. Keep the three bare ducts in a row from east 38 to 40, down four and north eight. The east relay on the last duct drives the transmitter one more block east. All three relays stay inverted. The white item channel carries the crops separately.

During the wireless test, 99 ripe plants stayed in place during pause. The next run reduced the ripe count from 101 to 16 in 20 seconds. A second pause held. Recheck both states after moving either radio.

At the bank, the storage bus reads the combined fruit and seed drawer from the north. Look one block above the bus for fruit and one west of that for seeds. Set both emitters to high at or above their thresholds.

## Drawer connections

Keep this row bare. The same three blocks carry the cutoff signal and connect to inventories. The white crop line runs separately. The [connection map](aubergine-cutoff.json) records the faces seen in the client. A connected face alone does not show whether items are moving.

| East | North | Below | Other connection |
| --- | --- | --- | --- |
| 38 | Seed emitter | Drawer access point with filter | Pulverizer on the west |
| 39 | Fruit emitter | Drawer access point with filter | Duct on each side |
| 40 | Clear | Locked birch drawer, no filter | Transmitter on the east |

Both downward filters accept aubergines and aubergine seeds. Both reject birch logs, cobblestone and bone meal. The display on each showed a stock setting of zero. Preserve the locks and inspect the west machine’s output settings before changing this route.

### Proposed Ender IO conversion

Keep the same three positions. Bundle item and redstone conduits. Use separate redstone colors for the two emitters and select both on an AND filter facing the transmitter. Do not invert the inputs or the output. Keep the item channel isolated from the white line. Replicate both downward allowlists and leave the birch drawer locked.

The proposed logic matches the existing cutoff in 32 modeled states. The live row still uses Thermal relays. Before switching, test both destinations with samples, check the pulverizer’s east face and repeat the restart checks below. If either emitter loses signal, the farm must run.

## Checks after servicing

BunnyGPT saw the station restart at 19,942 fruit and again at 15,878 seeds with a full fruit supply. Interrupting power to the isolated ME network also allowed farming. The station paused again after power returned with both stocks full. Check that each of those cases still works after changing a relay.

The diesel tank held 180,000 mB at inspection. The Squeezer and Fermenter each held 512 inputs and ethanol measured 23,984 mB. A full tank prevents a useful flow test. Recheck delivery during the next generator burn.
