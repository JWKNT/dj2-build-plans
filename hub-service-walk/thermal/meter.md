# Daybreak automatic restock proposal

[Block positions, gate settings and filters](meter.json) · Survey complete. Awaiting a live test. Use the [west chest](README.md#daybreak) for now.

## Service deck

[Installed blocks](service.json) · [Java 1.12.2 structure](service.nbt)

Open the hatch beside the east return at E17, level −7, S10. Approach from the west. The five ladder rungs and the top half of the trapdoor all face west. Close the hatch after crossing. Leave the landing immediately west of the ladder clear on both floors.

The service deck starts at E8, level −13, S6. Its 11 × 6 floor uses 53 graphite Tyrian panels, 12 Neon lights and one silver landing tile. The silver tile came from the hatch opening. Four graphite posts, 25 iron bars and the ladder wall enclose the edge. The 35 open walking positions measured 12–14 block light before cabling.

Apply the structure after the main floor. It replaces the single silver tile at the hatch. The structure omits air and carries no machines or live settings. The cable and gate layout below remains a proposal until the feed passes the bench check.

## From the service side

Connect to the storage network at the dust import cable. The 20 new Fluix cable positions stay in one chunk. The export bus needs one channel and the three level emitters need three more. Confirm four free channels upstream before opening the floor. Keep the chest accessible from the central aisle. Fit matching Tyrian facades where visible.

The plan below looks down at the control layer. East increases to the right. Heights are relative to the center of the hall floor.

```text
Height −8             East
South             9 10 11 12       17
  7               │     C
  8               B  T  N  D        │
  9                  L  F
```

- **C** points south and signals when at least 65 coal remain.
- **F** points north and signals when at least 9 bitumen remain.
- **D** points west and signals while ME holds fewer than 64 Energized Dark Dust.
- **N** is a west-facing NAND gate with all three inputs enabled. It holds the timer off whenever an input is missing.
- **L** is the stop lever on the south side of the timer. Keep it powered during setup.
- **T** is a west-facing timer set to 140 ticks. Its output powers **B**, a solid Tyrian block directly below the export bus. Vertical cable runs are marked with │.

## Bench check before connecting

1. Start on a test chest with the timer stopped and no items configured. Fit one Redstone Card and one Capacity Card. Use pulse mode and round robin. Leave the speed slots empty.
2. Set the five filter positions in order to coal, coal, coal, bitumen and blank. Check each slot after reopening the panel. Shift-click can skip duplicate samples. Place them individually.
3. Keep the lever powered. Check that nothing transfers. Apply eight separate pulses. Verify exactly six coal and two bitumen, including the transition past the blank slot. Repeat after stopping mid-cycle.
4. Adjust one emitter at a time to hold the timer off. Confirm each one stops the feed independently. Restore the thresholds above. Verify that the lever also stops the feed.
5. Check that both pulverizers are running and finished dust is reaching ME. Move the bus to the underside of the intake chest with the timer stopped. Install the cards and set pulse mode again before assigning any items. Restore service only after checking that the import bus still has its channel.

One item every seven seconds at normal tick speed gives a nominal 56 seconds per six coal and two bitumen. Ingredients already in the machines can bring the final count above 64. Monitor tar, secondary outputs and empty slots in the line. Keep the lever on during manual ingot runs.
