# Printing and assembling processors

[Port settings and test counts](rear-feed.json) · [Machine positions](machines.json)

Stand in the south aisle facing north. The left lever hangs on the wall over the Engineering line. The right lever sits on the floor beside the east chest.

| Mode | Left, ME return | Right, assembly |
| --- | --- | --- |
| Normal ME operation | On | Off |
| Collect by hand | Off | Off |
| Assemble a balanced tray | Off | On |

**Never switch both on.** Before manual use, check that the CPU is idle and ask others to hold new orders. After collection, turn the floor lever off first, then restore the wall lever.

The [ME feed and return](west-feed.json) includes the six exact patterns and tested orders. The green return starts at the east chest on the west side. Fit an Advanced Item Filter on extraction. Allow the four prints, the three standard processors, the printed Methodology circuit, the Methodology Processor and the Operation Processor. That fills all ten filter slots. Match metadata and NBT. Redstone stays in the tray. This filter determines what can return to ME. The west interface supplies six prints. The second interface supplies five finished processors. At W12, S7 a single conduit drops to floor level and inserts west into the interface. The separate green assembly circuit beneath the east chest stays independent.

### Request a print from ME

Search for **Printed**. Choose a part and use the middle mouse button to request it if stock is already visible. Leave the wall switch on and the floor switch off. The west chest receives the ingredient, the east chest catches the print, and the green line returns it to ME. To request a finished processor instead, search for **Logic Processor**, **Calculation Processor**, **Engineering Processor**, **Methodology Processor** or **Operation Processor**. Use the same switch positions. Leave the east chest empty so it can collect the outputs.

### How the assembly order moves

The [assembly feed](assembly-feed.json) branches east from the last glass cable below the west interface. All the positions here are at S7, one block below the floor.

| Position | Part | Function |
| --- | --- | --- |
| W13 | Existing Fluix glass cable | Keep the connection above to the print interface |
| W12 and W11 | Two Fluix smart cables | One channel east to the assembly interface |
| W10 | ME Interface | Processing patterns in order, Logic, Calculation, Engineering, Methodology and Operation |
| W9 | Wooden Storage Crate | Buffer one printed circuit, one Printed Silicon and one redstone per unit |
| W8 | Existing item conduit | Extract from the west on green, always active |

Keep the crate off storage buses. The three filters around the Inscriber send the ingredients to its top, bottom and side. The blue channel returns the result to the east chest. The wall switch sends the finished processor through the shared filter into the west interface. This path also returns intermediate prints to ME, where the CPU reserves them for assembly.

### Methodology station

At W11, S7, replace the charcoal floor tile beneath the Logic feed with an upright Inscriber. Fit a dedicated Methodology Press in the top slot. To copy the library press, put it above one steel block in the manual Inscriber. Return the original to the library. The smart cable immediately below it powers the machine. Keep the extra connection above it set to extraction disabled. The north face of the conduit above still serves the Logic press.

The existing return conduit at W12, S7 has two independent faces. The **west face** still sends finished items into ME on green. On the **east face**, insert only Osmiridium on red and extract prints on blue. Use metadata matching and disable ore dictionary matching. The green assembly filter above the lower Inscriber now accepts four printed circuits. Keep Printed Silicon on the bottom.

For service, approach from S8 below the counter. Stand on temporary steps two blocks above the raised rail at W11 to open the Inscriber, or W12 to adjust the connector. Remove the steps after use. [Port positions and item IDs](rear-feed.json) use the hall origin.

### Operation station

One more Inscriber stands on top of the Calculation press at W10, S6, two blocks above the floor line. Seat the Inscriber Operation Press in its top slot. Put one Item Conduit behind it at W10, S7. It joins the conduit below, so the station needs no channel and no new wire. On its north face insert only Mithril on red and extract on green, always active.

Two filters each take one more entry. Add the Printed Operation Circuit to the filter above the lower Inscriber and the Operation Processor to the return filter at the east chest. The print recipe goes in slot six of the west interface, the processor recipe in slot five of the assembly interface.

An order for one processor with no prints in stock used one Mithril, one silicon and one redstone. It took 30 bytes and arrived within 20 seconds.

### Test orders

Both Methodology tests began with zero Printed Silicon and zero Printed Methodology Circuits. ME scheduled both printing steps and assembly. Each processor used one silicon, one Osmiridium ingot and one redstone. The single order used 30 bytes and the three-processor order used 90 bytes.

With both prints stocked, each of the three processors took 12 bytes and arrived in ME. A 63-byte order for three Logic Processors used two stocked circuits and one stocked Printed Silicon. The CPU made the missing circuit and two more Printed Silicon. With both print bins empty, a 60-byte order made two Logic Processors from two gold, two silicon and two redstone.

In the [order records](assembly-feed.json), withdrawals come from the CPU confirmation. Observed values are the change in shared stock during each test. Silicon stock recovered during the run, while the redstone count fell by more than the order used. Use the CPU quantities for planning.

### Manual orders

1. Start with both chests empty and the lever off. Put three silicon, one gold ingot, one pure Certus crystal and one diamond into the **west chest**.
2. Wait for all six prints in the east chest. For loose parts, collect them now.
3. For finished processors, add three redstone to the **east chest** and flip the floor lever on. Wait for one Logic, one Calculation and one Engineering Processor to appear in that same chest. Take all three and switch off.

For a custom order, count one silicon and one redstone per circuit. Only the silicon and circuit ingredients go in the west chest. An unbalanced batch can leave an ingredient in the machine below the floor.

| Press, west to east | Load | Collect |
| --- | --- | --- |
| Silicon | Silicon | Printed Silicon |
| Logic | Gold Ingot | Printed Logic Circuit |
| Calculation | Pure Certus Quartz Crystal | Printed Calculation Circuit |
| Engineering | Diamond | Printed Engineering Circuit |

The fifth machine on the main floor still works for manual assembly. From the front, put a printed circuit in the top slot, redstone in the middle and printed silicon in the bottom slot.

![Mixed input example from the south aisle](rear-feed.svg)

## Maintenance

Work from the south aisle. Facing north, west is on the left. Keep the four plates seated and the upper and lower slots off the conduit line. Check for free space in the east chest before loading a new order.

| South offset | West 13 | West 12 | West 11 | West 10 | West 9 | West 8 | West 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Pier | Silicon | Logic | Calculation | Engineering | Assembly | Pier |
| 7 | Input | Conduit | Conduit | Conduit | Conduit | East chest | Lever |
| 8 | Walk | Walk | Walk | Walk | Walk | Walk | Walk |

Both rows are one block above the floor. The four press connections and the assembly loop use separate conduits. The west chest extracts on red. Each north connection inserts on red and extracts on blue. The east chest receives blue. Set all four press extractors to Always Active. The connection under the east chest requires a redstone signal.

Install one Basic Item Filter on the **insert** side of each press connection. Allow only the input in its row of the table. Match metadata and leave ore dictionary matching off. Leave the four north extraction slots unfiltered. Use the existing four conduits without covers or facades.

## Trial

The earlier selector required four colors and separate loads. The new mixed batch delivered three Printed Silicon and one each of the three circuits in the same chest. Both chests were empty after collection. A second order delivered eight Printed Silicon, one Printed Logic Circuit, one Printed Calculation Circuit and six Printed Engineering Circuits in one batch. Neither test required a change of color.

## Acceleration and signs

Fit two Acceleration Cards to the silicon press at W12 and two to the assembly machine at W8. Use the first two upgrade slots on each. Keep the Silicon Press in its original slot.

The six-print order took 30.65 seconds before the upgrade and 16.81 seconds afterward. Each time includes loading the chest and checking delivery. These are individual runs, so server load and conduit timing can affect the result. We added three redstone at the front station to finish one Logic, one Calculation and one Engineering Processor.

The three signs face the south aisle. Mount them on the graphite beam at W13, W10 and W7, height +4. The middle sign gives the ingredients for this order. The chests open below the beam. The fourteen walking positions directly behind the row measured light 11 to 13.

## Below the east chest

The sixth Inscriber faces west at W8, S7, height −2. A single Fluix glass cable behind it connects north to the supply at S6. The existing feed stays intact. Leave the two walking blocks above the service floor clear.

The six item conduits form a loop around three sides of the Inscriber at S7. Follow the lower half of the diagram from the chest down to height −1, east to W7, down to height −3 and west under the machine. The exact faces and filters are in the assembly section of [the port settings](rear-feed.json).

| Connection | Input to adjacent inventory | Extraction | Control |
| --- | --- | --- | --- |
| Bottom of the chest | Blue | Green | Requires signal |
| Top of the machine | Green, printed circuits | Disabled | Basic Item Filter |
| East side | Green, redstone | Blue | Always active |
| Bottom of the machine | Green, printed silicon | Disabled | Basic Item Filter |

Keep metadata matching on and ore dictionary matching off. The floor lever needs the solid silver Tyrian tile at W7, S7 to carry its signal to the conduit under the chest. Both aisles remain open. Light measured 10–13 on the main floor and 11–14 on the service deck.

The first complete test yielded six loose prints with the lever off. With three redstone added and the lever on, all three finished processors returned to the east chest. The team stored the processors in ME and reset the lever.

### Automatic assembly speed

Reach the sixth Inscriber from the service deck on its west side. Fit two Acceleration Cards in the first two upgrade slots. Leave the third slot free.

For one processor of each type, the wait from switching on to seeing all three outputs fell from **24.35 seconds** to **11.02 seconds**. Each test started with all six prints and three redstone in the east chest. These two observations exclude printing and collection. Both orders ended with three finished processors in ME and no loose parts left over.
