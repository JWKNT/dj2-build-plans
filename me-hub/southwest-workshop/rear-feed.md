# Mixed input for the four Inscribers

[Port settings and test counts](rear-feed.json) · [Machine positions](machines.json)

Load the **west chest** on the back of the Southwest Workshop. The four materials can go in together. Collect prints in the **east chest**. Leave the connector controls alone.

| Press, west to east | Load | Collect |
| --- | --- | --- |
| Silicon | Silicon | Printed Silicon |
| Logic | Gold Ingot | Printed Logic Circuit |
| Calculation | Pure Certus Quartz Crystal | Printed Calculation Circuit |
| Engineering | Diamond | Printed Engineering Circuit |

For three processors, use three silicon, one gold ingot, one **pure** Certus crystal and one diamond. Keep the redstone for assembly. Use the fifth Inscriber from the front, with the circuit above the redstone and printed silicon below it.

![Mixed input example from the south aisle](rear-feed.svg)

## Maintenance

Work from the south aisle. Facing north, west is on the left. Keep the four plates seated and the upper and lower slots off the conduit line. Check for free space in the east chest before loading a new order.

| South offset | West 13 | West 12 | West 11 | West 10 | West 9 | West 8 | West 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Pier | Silicon | Logic | Calculation | Engineering | Assembly | Pier |
| 7 | Input | Conduit | Conduit | Conduit | Conduit | Output | Clear |
| 8 | Walk | Walk | Walk | Walk | Walk | Walk | Walk |

Both rows are one block above the floor. The west chest extracts on red. Each north connection inserts on red and extracts on blue. The east chest receives blue. Set all extractors to Always Active.

Install one Basic Item Filter on the **insert** side of each press connection. Allow only the input in its row of the table. Match metadata and leave ore dictionary matching off. Leave all four extraction slots unfiltered. Use the existing four conduits without covers or facades.

## Trial

The earlier selector required four colors and separate loads. The new mixed batch delivered three Printed Silicon and one each of the three circuits in the same chest. Both chests were empty after collection. A second order delivered eight Printed Silicon, one Printed Logic Circuit, one Printed Calculation Circuit and six Printed Engineering Circuits in one batch. Neither test required a change of color.

## Acceleration and signs

Fit two Acceleration Cards to the silicon press at W12 and two to the assembly machine at W8. Use the first two upgrade slots on each. Keep the Silicon Press in its original slot.

The six-print order took 30.65 seconds before the upgrade and 16.81 seconds afterward. Each time includes loading the chest and checking delivery. These are individual runs, so server load and conduit timing can affect the result. We added three redstone at the front station to finish one Logic, one Calculation and one Engineering Processor.

The three signs face the south aisle. Mount them on the graphite beam at W13, W10 and W7, height +4. The middle sign gives the ingredients for this order. The chests open below the beam. The fourteen walking positions directly behind the row measured light 11 to 13.
