# Excavator charge cutoff

[Block positions and wire spans](charge-relay.json) · [42-second timer](north.json) · [Ladder](relay-ladder.json)

All coordinates here use the **coal wheel center** as the origin. They run east, up, south. The signal wires carry redstone. Keep them separate from the insulated MV line that supplies motor power.

## Operator controls

Stand at **5, −3, −4**. The lever and the stone button are both reachable from deck height. Keep the lever powered between runs. The timer torch at **2, 0, −4** should be lit whenever the timer is idle. A second torch sits one block lower beneath the manual control. When that lower torch is lit, the charge signal is missing. Wait for the energy bank to recover.

Before each run, check that the energy cube is charging, the wheel is clear and the ore drawer has room. Turn the stop lever off. The wheel should stay still. Press the stone button once. When the timer torch lights and the wheel stops, turn the stop lever back on. A charge interruption can end before the timer resets, so use the lever to hold a stop. The relay alone cannot protect against full drawers or a stale signal in unloaded chunks.

## Circuit

The generator room has a one-way repeater that copies the charge signal onto dust above a solid support. The white input connector hangs below that support. Use the three intermediate connectors as orange outputs. Only the generator supplies the white channel. Protect the service-floor opening at the upper connector and preserve the walkway.

At the wheel, build a Tyrian 0 post from height −3 to −1 at east 1, south −6. Fit the white output connector on its north face. Mount the cutoff torch on its south face. Verify that the top block of the post receives **strong** power when the generator room sends a signal. The torch should go dark. With no signal it lights.

Keep the timer at rest with its torch lit during the retrofit. Replace the original stop lever at **1, 0, −5** with Tyrian 0, directly above the cutoff torch. Mount the lever on the east face of this block and power it. The lever and the torch can each power this block to stop the drive. The existing timer torch feeds the drive from the east.

| Charge signal | Manual stop | Timer | Wheel |
|---|---|---|---|
| Missing | Either | Either | Stopped |
| Present | On | Either | Stopped |
| Present | Off | Idle | Stopped |
| Present | Off | Running | Enabled |

## Tests at the wheel

With the original lever engaged, we recorded the generator restart at the receiver. The strong signal fell from 15 to zero for about half a second. The cutoff torch lit on the next client tick. The signal returned to 15 and the torch went dark one tick later. The motor stop stayed at 15 throughout.

After moving the lever, we ran the timer for a full cycle with the new lever powered. All 68 parts stayed idle. With the lever released, the wheel remained still until the button press. The drive was enabled for 41.8 seconds. The drawer gained 18 coal ore and one diamond ore. The timer stopped the drive and we re-engaged the lever.

The generator normally begins recharging as soon as the threshold is crossed, which explains the short signal interruption. The system still needs fuel and a clear output. We have not tested a prolonged fuel outage or chunk unloading.
