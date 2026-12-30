# Daybreak automatic restock

[Block positions, gate settings and filters](meter.json) · [Daybreak operating guide](README.md#daybreak)

Take **Energized Dark Dust** from ME. The line requests more below 512 dust when at least 28 ordinary coal and 9 bitumen are available. The target controls the intake. The machines finish any work already in progress.

The [oven gallery](../../oven-gallery/treated-wood.md) keeps 64 coal in the drawer. With enough bitumen, Daybreak can use 36 of those coal to make 12 dust while the ovens wait. The emitter checks the total before each pulse. At 27 coal it stops sending new requests. That leaves enough coal for three furnace crafts if nobody else draws from storage. The other ingredients and the dust target can stop the line sooner.

For ingots, maintenance or manual batches, **power the lever at E10, level −8, S9 first**. Look up from the service deck. Wait for the line to clear. Restore the upper Pulverizer to Ignored before switching the lever off to resume automatic restocking.

## Service deck

![Silver route from the ladder to the Empowerer](daybreak-floor.svg)

[Finished floor](daybreak-floor.json) · [Java floor structure](daybreak-floor.nbt)

**From the ladder** step west onto E16, head south along the silver pair and turn east at S13. Both steps at S12 and S13 lead to the [Empowerer](../../empowerer/). To reach the powder drawers, continue to the south end of the silver loop.

The two construction stages below show the original floor. Once joined, use the finished floor plan for repairs. To match the current pattern, load a silver Tyrian panel into a single-block chisel and change the 22 graphite positions listed under `inlay`. The original silver tile under the ladder stays in place. All 28 lights remain in their sockets. The new silver tiles measured block light 12–13.

### North section

[Installed blocks](service.json) · [Java 1.12.2 structure](service.nbt)

Open the hatch beside the east return at E17, level −7, S10. Approach from the west. The five ladder rungs and the top half of the trapdoor all face west. Close the hatch after crossing. Leave the landing immediately west of the ladder clear on both floors.

The service deck starts at E8, level −13, S6. Its 11 × 6 floor uses 53 graphite Tyrian panels, 12 Neon lights and one silver landing tile. The silver tile came from the hatch opening. Four graphite posts, 25 iron bars and the ladder wall enclose the edge. The 35 open walking positions measured 12–14 block light before cabling.

Apply the structure after the main floor. It replaces the single silver tile at the hatch. The structure omits air and carries no machines or live settings. Follow the separate control plan below after fitting the deck.

### South extension

[Extension blocks and removals](south-service.json) · [Java 1.12.2 structure](south-service.nbt)

The service floor now reaches S18. The original deck file above covers the northern section. Remove the nine bars across S11 between the two graphite posts when joining the floors. Align the extension at E8, level −13, S12. Both sections use the same ladder. Leave the opening at S11 clear.

The extension has 61 graphite floor tiles, 16 Neon lights and two graphite corner posts. The new perimeter takes 21 bars, including the nine recovered from the divider. Measured block light was 12–14 after fitting the guardrails.

## From the service side

Connect to the storage network at the dust import cable. The 20 new Fluix cable positions stay in one chunk. The export bus needs one channel and the three level emitters need three more. Confirm four free channels upstream before opening the floor. Keep the chest accessible from the central aisle. Keep all emitter tips clear.

The plan below looks down at the control layer. East increases to the right. Heights are relative to the center of the hall floor.

```text
Height −8             East
South             9 10 11 12       17
  7               │     C
  8               B  T  N  D        │
  9                  L  F
```

- **C** points south and signals when at least 28 coal remain.
- **F** points north and signals when at least 9 bitumen remain.
- **D** points west and signals while ME holds fewer than 512 Energized Dark Dust.
- **N** is a west-facing NAND gate with all three inputs enabled. It holds the timer off whenever an input is missing.
- **L** is the stop lever on the south side of the timer. Keep it powered during setup.
- **T** is a west-facing timer set to 70 ticks. Its output powers **B**, a solid Tyrian block directly below the export bus. Vertical cable runs are marked with │.

Attach the timer, NAND and lever to the underside of the existing Tyrian ceiling at level −7. Stand east of each gate looking west to fit it. Verify both outputs point west. The three inputs active together should leave the NAND output dark. Either fuel signal dropping out or the dust signal turning off should light the output. On this ceiling, the gate metadata reads side 1, rotation 1 and shape 0.

The bus faces up into the chest. To service it, power the lever and remove the silver Tyrian relay beneath the bus. Stand at E9, level −12, S9. Aim at the exposed south edge of the bus. Replace the silver relay before resuming. Leave the Fluix core in place.

## Bench check before connecting

1. Start on a test chest with the timer stopped and no items configured. Fit one Redstone Card and one Capacity Card. Use pulse mode and round robin. Leave the speed slots empty.
2. Set the five filter positions in order to coal, coal, coal, bitumen and blank. Check each slot after reopening the panel. Shift-click can skip duplicate samples. Place them individually.
3. Keep the lever powered. Clear any single item released when setting the filters and confirm the count stays steady. Apply eight separate pulses. Verify exactly six coal and two bitumen, including the transition past the blank slot. Repeat after stopping mid-cycle.
4. Adjust one emitter at a time to hold the timer off. Confirm each one stops the feed independently. Restore the thresholds above. Verify that the lever also stops the feed.
5. Check that both pulverizers are running and finished dust is reaching ME. Move the bus to the underside of the intake chest with the timer stopped. Install the cards and set pulse mode again before assigning any items. Restore service only after checking that the import bus still has its channel.

One item every 3.5 seconds gives one dust in 14 seconds, about 257 per hour. The west Pulverizer, the Magma Crucible, Fractionating Still I and the Induction Smelter need a Hardened Upgrade Kit for that pace. The smelter is the slowest at 13.3 seconds per ingot. With plain machines set the timer to 100 ticks. Order the kits from ME, note the machine sides before the upgrade and compare them after. Ingredients already in the machines can bring the final count above the target. Monitor tar, secondary outputs and empty slots in the line. Keep the lever on during manual ingot runs.


## Test results

The isolated crate received three coal and one bitumen after four pulses, then six and two after eight. A separate test stopped at eight and two after ten pulses. Nine seconds later the counts were unchanged. Two further pulses brought the totals to nine and three.

All three emitters and the export bus acquired channels. Changing the signal on each emitter separately triggered the NAND output and restoring the setting cleared it. Three consecutive timer pulses reached the installed export bus at strength 15, seven seconds apart.

With 60 dust in ME, the automatic feed started and then stopped on the dust signal alone. The export bus stayed unpowered for the next 16 seconds. Both fuel signals remained active. After the line cleared, the terminal held **65 dust**. The intake and east return drawer were empty. Five finished pieces reached ME while the sample was out of storage.

The trials below ran with the first target of 64 dust. The target was raised later because one advanced machine can take 100 dust. Bitumen is the ingredient that runs out first. One [Oilgravel](../excavator/oilgravel.md) cut gives about 50, enough for 50 dust.

A second test withdrew four dust from a stock of 66. The count recovered from 62 to 63 and then 64 in 112 seconds without touching the lever. The four test pieces went back into ME afterward.

### Conduit binder run

Six dust went into 24 conduit binders. ME showed 64 dust before crafting, then 58, 62 and finally 65. The intake ran without anyone loading the chest or moving the lever. An extra dust can arrive after the feeder stops.

### Refilling both stocks

We took all eight ingots from the [reserve drawer](README.md#taking-ingots) and confirmed it remained locked at zero. We then took 14 dust from a stock of 65. Without touching the feed or the redstone tabs, we saw ME stock rise through 53, 57 and 62 to 65 within 16 minutes. The drawer held eight ingots again. The finishing mill was empty and set to Ignored. Bitumen fell from 87 to 65, matching 14 dust and eight ingots.

If the drawer was empty, check it before troubleshooting a slow start. It takes the first eight ingots. With a full drawer, the next ingot goes to the mill.

## Tar overflow

Keep the upper east drawer locked to dust and the lower drawer locked to tar. Leave the ME import bus unfiltered. During the retrofit the smelter retained its 16 tar and the first still emptied six excess tar into the network. ME increased from 27 to 33 after the sample returned. A further tar arrived during the restart test.
