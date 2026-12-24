# Original main field collector

**Retired duct layout.** Use the [live crop return](west-terraces.md#crop-and-timber-returns) and [cutoff diagram](aubergine-cutoff.md) for service. The [original drawing](collector.json) and trial results below document the old servo settings.

**Keep the upper export duct at (8, −4, 2) disconnected on its south face.** At the drawer controller the servo pulls items out. A hopper connected to that duct received 960 Dewgonia and 64 seeds from storage. The south arm is now disconnected. The sorter remains connected below.

## Return to storage

Use the northwest planting space as the origin. The plan looks down at the layer four blocks below crop height. North is up.

```text
             East
             8   9
South 0      C   D
      1      |   T
      2      |   T
      3      H > A
```

Preserve the controller **C**, drawer **D** and the two export ducts **|**. Mount the Absorption Hopper **H** under sandstone. Place two pieces of Framed Trim **T** from the back of the drawer to a Controller Access Point **A**. Direct items east into the access point. The first test emptied all 16 hopper slots. The Dewgonia drawer rose from 1,169 to its capacity of 2,048. Seeds rose from 2,023 to 2,048. Both drawers void overflow. The aubergine drawer rose from 49 to 101 during the same interval.

## Dedicated fruit feed

One level lower, the new clear Itemduct at **(9, −5, 1)** supplies the Fermenter. Fit a Hardened Servo on its north face against the fruit drawer. Allow only aubergines, set the batch to 16, then set the servo to ignore redstone. Join the south face to the existing fruit duct at (9, −5, 2). Keep the upper collector isolated as shown above.

Set the servo facing the controller at (8, −4, 1) to **aubergine seeds only**, eight per pull, ignoring redstone. An unfiltered servo can hold fruit while the Fermenter is full and starve the Squeezer. With the seed filter, the Squeezer rose from 173 to 509 seeds while the Fermenter stayed full at 512 fruit.

The shared route originally delivered seeds first. During a four-minute generator run, the Fermenter used 245 fruit before refilling. The separate servo gives the Fermenter its own extraction point. The Squeezer keeps its seed supply.

With the generator idle, the Fermenter held 512 fruit. Over 41 seconds the bank gained 15 fruit and seven seeds. During a four-minute burn with the Basic Servo, the Fermenter fell from 512 fruit to 450 in the first minute, then held between 444 and 453. The Squeezer received seeds during the same burn. Two minutes after shutdown both machines held 512 items.

During a second four-minute burn with the Hardened Servo, the Fermenter held 448–449 fruit and returned to 512 within a minute of shutdown. It used about 57 fruit per minute. Both servos kept up. The gap of roughly one stack is consistent with travel time in the duct. If the level keeps falling after the first minute, inspect the fruit drawer, filter and south duct connection.

## Pickup test

All six upgrades are installed. Set the center six blocks south of the hopper and leave the other two offsets at zero. The verified volume spans 19 blocks on each axis. It covers the 16 × 15 main field and both Roots rows at south 16 and 17. All six crop drawers have void upgrades. The last check found 3,730 Cloud Berries in the upgraded drawer with capacity for 8,192. An aubergine seed entered and cleared the collector in consecutive checks.

The **hopper cart has been removed**. All five cargo slots were empty. The hopper and minecart were both recovered. The original circuit had 496 track positions, including four trapdoor rails. The service lever at east 15, south 20, four below crop height, is off. We lifted 25 track positions and their sandstone supports for the [east fuel return](east-return.json). Keep the cart in storage.

With the cart stopped, the main aubergine field and both Roots rows continued to grow and reset. A second check found all 16 hopper slots clear. Aubergines rose from 213 to 217 during the check. Both sprinklers held 49 of 50 mB.
