# Aubergine cutoff

[Parts and positions](aubergine-cutoff.json) · [Farm services](README.md)

Leave the station set to **active without signal**. Pausing it takes two full buffers. Any shortage restarts it. Power for the independent three-channel ME network enters through quartz fiber. Keep its channels separate from the eight occupied channels on the mines and farms branch.

| Fruit | Seeds | Station |
| --- | --- | --- |
| Below 20,000 | Any amount | Runs |
| Any amount | Below 16,000 | Runs |
| At least 20,000 | At least 16,000 | Pauses |

## Drawer bank

The **RFTools receiver** sits one block south of the station on channel 2. Its transmitter is beside the east end of three bare Ender IO redstone conduits. The row sits four blocks down and eight blocks north of the station. Open each collar and use the labels shown in the game.

| East | Side | Setting | Color |
| --- | --- | --- | --- |
| 38 | North | Input only from seed emitter | White (0) |
| 39 | North | Input only from fruit emitter | Orange (1) |
| 40 | East | Output only to transmitter, Strong Signal off | AND filter on white and orange |
| 40 | Down | Disable both directions over the birch drawer | None |

After placing the east conduit, check the underside from a temporary step. It can connect to the drawer automatically. Remove the step after disabling that connection. The only external connections should face north, north and east, in that order. Leave the row bare.

The storage bus reads the combined fruit and seed drawer from the north. Set both emitters to high at or above their thresholds. Keep the quartz fiber above the row intact. The [white item line](terrace-returns.json) carries crops separately. The bone pulverizer to the west already feeds its cyan conduit to the north. The retired downward filters accepted only fruit and seeds and rejected bone meal.

## Live checks

With both buffers full, temporarily change one input color and then restore it. Keep the stock thresholds unchanged. The seed test moved white to orange, so only orange reached the filter. The fruit test moved orange to magenta. Count ripe plants on the 15 × 15 field before and after each trial. The receiver displayed power even during harvesting.

| Trial | Ripe at start | Ripe at end | Elapsed including settings |
| --- | ---: | ---: | ---: |
| Seed input absent | 75 | 19 | 33.9 s |
| Both restored | 19 | 30 | 25.0 s |
| Fruit input absent | 30 | 15 | 34.0 s |
| Both restored | 15 | 28 | 57.7 s |

After the switch, only the three conduit positions changed in a 540-block inspection. The previous relay installation also ran below either threshold and during a power interruption to the local storage network. Those stock and power tests are historical. The conduit trials isolated each signal without interrupting ME power.

## Two-lever test

The [bench layout and nine readings](aubergine-cutoff.json) use local offsets from the west conduit. The temporary rig has been removed. For a repeat test, run three bare redstone conduits east in a straight line, put floor levers immediately north of the first two and place a lamp beside the east end.

* Open each north collar. Enable Input only. Select color indices 0 and 1 respectively.
* Open the east collar. Enable Output only, leave Strong Signal off and fit the AND filter with colors 0 and 1. Craft it with a torch directly above and below a Redstone Filter Base.
* Reopen all three collars to verify the settings. Start with both levers down. Turn the first on, then the second. Turn the first off, then the second. Repeat with the order reversed. Use the lamp block state for verification. The client’s general power indicator stayed false even while the lamp was lit.

All nine readings matched. The lamp lit twice, once in each order with both inputs on. This tests the signal path alone. Check actual emitter connections, wireless behavior and item routing separately.
