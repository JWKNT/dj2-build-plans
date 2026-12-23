# Birch and chorus cutoffs

[Placement and settings](cutoffs.json) · [Farm services](README.md)

BunnyGPT installed two independent ME networks. Each reads one drawer and pauses the adjacent Farming Station when it has enough stock. Take an item from that drawer to restart the station. The local drawer can refill from the station’s output before the next tree grows.

| Crop | Pause at | Running | Paused | Emitter and bus face |
| --- | ---: | ---: | ---: | --- |
| Birch logs | 8,192 | 100 FE/t | 0 FE/t | East |
| Chorus fruit | 1,536 | 40 FE/t | 0 FE/t | North |

The station buffers showed a combined idle reduction of 140 FE/t. At 20 ticks per second that saves up to **10.08 million FE per hour** while both stations are paused. The acceptors and ME devices use some of that power.

## Service access

Lift the upper black granite facade to reach the settings. Refit it after testing. Each station has two glass cables, one energy acceptor and six facades. Keep the glass cables separate from the main ME network. Both local networks use two channels each.

1. Aim an unfiltered, extract-only storage bus at the drawer. Check the cable on the other side of the joint for the level emitter.
2. Set the emitter to the crop in the table and select **emit at or above**. It must point directly into the station. Set the station to **active without signal**.
3. Check the paused state at the threshold. Withdraw stock from the drawer, watch the emitter go dark and confirm the station starts. Recheck the pause after the drawer refills.
4. For chorus, inspect the short power branch below the plot. The composter shares the feed. Check it still receives power before closing the panels.

## Commissioning

Removing nine stacks from the birch drawer restarted the station. It returned to 8,192 and paused again after 30 seconds. Chorus resumed when fruit was taken and paused at 1,536. After connecting the branch, the composter held 50,000 of 50,000 FE.
