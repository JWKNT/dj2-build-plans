# Birch and chorus cutoffs

[Placement and settings](cutoffs.json) · [Farm services](README.md)

BunnyGPT installed two independent ME networks. Each reads one drawer and pauses the adjacent Farming Station when it has enough stock. Withdraw enough stock to bring the drawer below its threshold to restart the station. The local drawer can refill from the station’s output before the next tree grows.

| Crop | Pause at | Running | Paused | Emitter and bus face |
| --- | ---: | ---: | ---: | --- |
| Birch logs | 8,192 | 100 FE/t | 0 FE/t | East |
| Chorus fruit | 1,000 | 40 FE/t | 0 FE/t | North |

During initial commissioning the station buffers showed a combined idle reduction of 140 FE/t. At 20 ticks per second that saves up to **10.08 million FE per hour** while both stations are paused. The acceptors and ME devices use some of that power.

## Service access

Reach the settings from above. Each station has two bare glass cables and one energy acceptor. Keep the glass cables separate from the main ME network. Both local networks use two channels each.

1. Aim an unfiltered, extract-only storage bus at the drawer. Check the cable on the other side of the joint for the level emitter.
2. Set the emitter to the crop in the table and select **emit at or above**. It must point directly into the station. Set the station to **active without signal**.
3. Check the paused state at the threshold. Withdraw stock from the drawer, watch the emitter go dark and confirm the station starts. Recheck the pause after the drawer refills.
4. For chorus, inspect the short power branch below the plot. The composter shares the feed. Check it still receives power after servicing the branch.

## Commissioning

Removing nine stacks from the birch drawer restarted the station. It returned to 8,192 and paused again after 30 seconds. In the original drawer configuration, chorus resumed when fruit was taken and paused at 1,536. After connecting the branch, the composter held 50,000 of 50,000 FE.

## Current chorus drawer

Two slots hold 512 flowers each. The other two hold 512 fruit each, so the old threshold exceeded the new 1,024 fruit capacity. At the new setting of 1,000, the lamp lit and the station indicator went dark with the drawer full. The composter stayed full at 50,000 FE. The station energy buffer stayed full too, so the power figures above are from commissioning.

BunnyGPT drew five stacks from the full drawer. The station returned its 256 buffered fruit, bringing the count to 960. It restarted, harvested and replanted two plants and paused at 1,008 fruit. A second check found it running at 913 and paused again after the drawer returned to 1,024. Leave both flower slots locked.
