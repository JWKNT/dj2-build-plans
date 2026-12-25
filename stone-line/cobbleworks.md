# Cobbleworks

[Machine coordinates](cobbleworks.json) · [Original stone line](README.md) · [Cattle court](../hub-service-walk/farming/ranch.md)

The six locked drawers are connected through a framed controller and an extract-only storage bus. All three Material Stonework Factories are running. Each has delivered both products. Four direct connections feed cobblestone, stone, sand and glass. A Limited Item Filter at the controller maintains gravel and silicon at 64 each. ME may show extra stock from elsewhere.

Eight Basic Universal Cables feed the bays from a separate insulated MV branch behind the south end of the wall. The cable buffer read 10,240 of 10,240 FE. The forge heater stayed at 32,000 FE during a five-block test. With all three machines working, the heater still held 32,000 FE. The closed machine panels can show stale charge readings. Reopen them to check the live level.

Stand in the forge aisle facing west. The old furnace and the roof spring remain in service. Count three blocks north and two down from the Cincinnasite forge to find the center machine bay.

| From the aisle | Left · south | Center | Right · north |
| --- | --- | --- | --- |
| Upper drawers | Glass | Silicon | Stone |
| Lower drawers | Sand | Gravel | Cobblestone |
| Factory operations | Grind, grind, furnace | Grind three times | Furnace |
| Rear output colors | Green and orange | Blue and orange | Yellow |

Use Compacting Drawers throughout for a matching front. Sand and sandstone draw on the same stock at four to one. The drawer lookup also confirmed nine-to-one compression for gravel, cobblestone and silicon. Leave room for separate stock of stone and glass.

The drawer capacities are measured in single items. Cobblestone holds 331,776 with Storage Upgrade II. Gravel holds 82,944. Silicon holds 9,216, sand holds 4,096, and glass and stone hold 1,024 each. Withdrawing one sandstone from the lower left drawer reduced its sand reading from 64 to 60. Each pair of forms shares one inventory.

### Connections

Use the [relative positions](cobbleworks.json) with the center factory as zero. Keep the six drawers locked. Match the output colors above and expose blue on the north side of the right factory for stone. Use one channel for the ten Ender IO item conduits. Disable unused connections and leave the rear aisle clear.

1. Extract east from the three rear connections. Put one Extract Speed Upgrade behind the cobblestone factory. Each extraction ignores redstone.
2. Branch north one block behind that factory, then east. Extract south for stone.
3. Feed the four outside drawers directly from the west. Leave the center gravel drawer disconnected. On the connection below the controller, insert up with a Limited Item Filter allowing 64 gravel and 64 silicon.
4. Use the lower north drawer for bulk cobblestone. Four quintuple blocks hold **236,196 cobblestone**. The [Deep Dark portal](../harbour-of-doors/#s4-pad-check) is already installed. Leave the reserve available for other jobs.

### Checks under load

With the stone drawer at 1,024, the cobblestone drawer gained **11.39 per second** over 25 seconds. A single extraction upgrade moved 14.6 per second between chests. The same line without an upgrade moved 7.1.

After both center drawers were emptied, silicon reached 64 in ten seconds. Gravel then refilled to 64 while silicon was full. Check the filter on the controller connection if either stock climbs beyond that point.

### Nearby services

The [furnace and fluid routes](aisle.json) use the forge as their origin. The transposer held 20,000 FE while drawing 20 FE per tick. The creosote line sends fluid to the tank first and routes overflow upward. Keep round robin off. Toggle the connection after changing that setting. With one coal in each oven, all 1,000 mB reached the tank. A later [oven gallery](../oven-gallery/treated-wood.md) test confirmed that a partial final bucket drains cleanly. Three cycles raised the tank from 78,754 to 80,000 mB and left both ovens empty. The balance puts 254 mB through the overflow.
