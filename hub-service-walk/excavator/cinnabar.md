# Cinnabar bay

**The excavator is at Cinnabar.** All 39 drive parts and 29 wheel parts formed. The first live batch stopped after 44.07 seconds, with the floor intact and no loose items. The [Magnetite station](magnetite.md) retains its controls and ore return.

## Running a batch

1. **Generator room** · Read the **second** dust after the cube comparator, one step down from the output. From the Cinnabar wheel center it is 35 west, 50 up and 56 north. Wait for a steady **12 or higher here**, equivalent to at least 13 at the first dust. The eleven positions in [chargeReadback](cinnabar-plan.json) start at this lower monitoring point. Each step should drop by one. The separate relay dust at 31 west, 49 up and 52 north should read 15. A teammate upstairs can call out both readings.
2. **Wheel landing** · Stand on the lamp. The lower cutoff torch should be dark and the timer torch lit. A dark lower torch tells you the relay is powered. Read the numerical charge upstairs. Confirm drawer space, clear the wheel area and check that the other wheels are stopped.
3. **One cycle** · Release the lever and press the button once. Watch the 840-tick timer reset and re-engage the lever. If the lower torch lights or the charge reading drops below 12, engage the lever and wait for a full reset. Recheck the readings before starting another batch.

For example, with the cube near 90 million FE the first dust read 12, the monitor 11 and the relay 15. The operator held the wheel at rest. If two players report different values, compare their positions before estimating how much power the wheel used.

The upward storage bus is active in Extract Only mode. Inspect the bare riser from the aisle. Leave the upper east face clear at the cutoff torch. The cable through the deck replaced the temporary plug from the first lighting survey.

| Birch drawer | Left | Right |
| --- | --- | --- |
| Top | Destabilized Redstone Ore ×3 | Redstone Ore ×7 |
| Bottom | Cinnabar Ore ×4 | Empty during first run |

Those counts are from the first run. The bottom right compartment now holds redstone dust. Both lock settings are active. The drawer has Storage Upgrade I and no void upgrade. The main terminal delivered all seven redstone ore to MEK01. Two batches of five and two ore produced 60 and 24 dust respectively.

Use the surveyed chunk two east and two south of [Oilgravel](oilgravel.md). Count three east, four up and five south from the northwest floor block to locate the wheel center. That point is the origin in the [block list](cinnabar-plan.json). The axes are east, up and south, in that order.

![Cinnabar deck tiles, drive footprint, stairs and connections](cinnabar.svg)

## Rebuilding the bay

1. Continue the three-wide approach east. Lay the lamp row first and follow it with the black granite and chert edges. Use a temporary granite plug at the cable opening until the riser is ready. The three blocks under the outside edge of the steps count toward the 28 permanent granite tiles.
2. Build the raised operator landing with three south-facing Black Granite Stairs, five granite blocks and a twelfth Neon lamp. Stand on the lamp at **[5, −2, −4]**. The timer, latch and push button run north to south. Match the 840-tick setting at Magnetite and engage the stop lever before testing the cutoff.
3. Run 31 Fluix glass cable blocks from the existing tee. This count includes the riser through the floor. Check the available channel and fit the upward storage bus in Extract Only mode. Leave space to hit the north face of the drive with the hammer before installing the drawer.
4. Build two four-block posts. The first uses four Tyrian blocks (variant 13). On the second, stack blue Tyrian, silver Tyrian and Neon Glowstone under the original Tyrian support. See [post B](README.md#south-aisle-and-wire-posts). The entries in `mastBlocks` follow the order of `masts`. The second insulated span crosses an existing signal wire with about 1.9 blocks of vertical clearance in the survey. Recheck clearance in the world. Leave the final motor connection open until the charge cutoff and stop work.
5. After moving the drive, verify all 39 excavator and 29 bucket wheel parts. Remove the temporary supports. Fit the north-facing drawer and check access from the main terminal before connecting the motor.

## Redstone processing

![Drawer face, filter, cable and chamber](enrichment.svg)

Read [the block list](cinnabar-plan.json) from the wheel center. The following blocks all sit at North 5. Looking south from the approach, west is on the right.

| East | Height | Block | Setting |
| ---: | ---: | --- | --- |
| 0 | 0 | Birch drawer | Lock the four samples, including dust at bottom right |
| −1 | 0 | Item Conduit | East, extract only on green. Fit a Basic Item Filter for ordinary redstone ore. |
| −1 | 1 | Item Conduit | East, insert only on green into the west input of the chamber |
| 0 | 1 | Enrichment Chamber | West input and automatic output down |
| 0 | 2 | MV Wire Connector | Insulated MV wire from the second relay |

Keep the manual stop engaged during service. Set the lower east face to Always Active after verifying the four drawer assignments. Keep metadata matching on, ore dictionary matching off and only ordinary redstone ore in the allowlist. Keep the motor on its own wire. The existing storage bus under the drawer exposes the finished dust to ME. One ordinary ore yields twelve dust. Allow room for the full batch before starting the wheel.

With the wheel stopped, one ore left the third compartment and 12 dust arrived in the fourth. The first two compartments stayed at 20 destabilized ore and seven cinnabar ore.

In the first automatic test the chamber converted ten ordinary ores into 120 dust. The drawer went from one dust to 121. All six destabilized ores and ten cinnabar ores remained in place.

## Ore return

| Expected share | Output | Use |
| ---: | --- | --- |
| 65% | Redstone Ore | Enrich here for 12 dust per ore |
| 20% | Cinnabar Ore | Keep separate for processing |
| 15% | Destabilized Redstone Ore | [Melt in the plastic shop](#destabilized-redstone-at-the-plastic-shop) |

Leave overflow visible and keep the void upgrade out. Check the charge and free drawer space before starting another timed batch.

## Destabilized redstone at the plastic shop

**Use the Crucible and Transposer beside the Vat.** From the center of the [north Farming Station](../farming/west-terraces.md), walk to the plastic shop between the two beds. Both machines face west. Looking east, the Vat is on the left, the Transposer in the middle and the Crucible on the right.

| Ingredient | Put into | Result |
| --- | --- | --- |
| 1 Destabilized Redstone Ore | Magma Crucible | 1,000 mB destabilized redstone |
| 4 Destabilized Clathrate | Magma Crucible | 1,000 mB destabilized redstone |
| 2 Blizz powder, 1 snowball and 1 redstone | Crafting grid | 2 Cryotheum Dust |
| 1 Cryotheum Dust with 1,000 mB from the Crucible | Fluid Transposer in fill mode | 10 redstone |

1. Check both machine inputs, outputs and tank **amounts**. At zero the label can still show the previous fluid. Finish any earlier order first.
2. Leave automatic ejection on at the Crucible. Its north face sends fluid directly to the Transposer. Turn off automatic ejection at the Transposer while collecting by hand.
3. Melt whole ores directly. Pulverizing one first gives three clathrates, worth 750 mB. Process existing clathrates in groups of four so the machines drain completely.
4. Feed the **dust** into the Transposer. Collect the output every six fills to keep the slot below a full stack.
5. Empty both machines and restore the Transposer’s automatic ejection. Leave all side assignments intact.

For 25 ores and 24 existing clathrates, prepare 32 Cryotheum Dust. This costs 32 Blizz powder, 16 snowballs and 16 redstone. The machines use 31 dust to return 310 redstone. That leaves 294 net redstone and one spare Cryotheum Dust.

## Thermal Cinnabar at the plastic shop

Use the [same two machines](#destabilized-redstone-at-the-plastic-shop) with the ingredients reversed. For this batch the **Cryotheum Dust goes into the Crucible**. The **Cinnabar Ore goes into the Transposer**. Start with empty tanks, empty slots and the Transposer set to fill.

1. Craft four Cryotheum Dust from four Blizz Powder, two snowballs and two redstone.
2. Keep automatic ejection on at the Crucible. Switch it off at the Transposer for manual collection.
3. Melt all four dust in the Crucible. Check for exactly 1,000 mB of Cryotheum in the Transposer.
4. Load five Thaumcraft Cinnabar Ore into the Transposer. Each ore uses 200 mB and yields four Thermal Cinnabar. The tested batch returned **20 Cinnabar**.
5. Collect the output, check both tank amounts are zero and restore automatic ejection. Leave the side assignments unchanged.

Take one Cinnabar and one Nickel Ore to the [Viaduct induction smelter](../../foundry-service-walk/lantern-viaduct/#batch-induction-smelter) for three Nickel Ingots and one Platinum Ingot.
