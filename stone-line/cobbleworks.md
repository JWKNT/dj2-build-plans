# Cobbleworks

[Machine coordinates](cobbleworks.json) · [Original stone line](README.md) · [Cattle court](../hub-service-walk/farming/ranch.md)

The six locked drawers are connected through a framed controller and an extract-only storage bus. All three Material Stonework Factories are running. Each has delivered both products. A Signalum Filter limits five products to 128 each. Cobblestone has its own direct delivery path. Existing stock above that amount stays available. ME may show more if there are additional supplies elsewhere.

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

### Installation

1. Leave the drawers locked without void upgrades. The glass drawer retains its filter even at zero stock. If service access is needed, tape the gravel drawer before lifting it. Check its contents and locks again after refitting.
2. The original four Itemducts form a T. Three basic servos face east. Each ignores redstone and can transfer eight items per 60 ticks. Leave the joints accessible from the maintenance aisle. All output colors start enabled. Pause the factory by selecting Redstone On with no signal while setting operations.
3. Face each factory toward the aisle. Set the operations in order from the first transition and leave later steps idle. Check that the silicon matches the drawer.
4. Allow the downstream stages to fill. The bottom right check mark controls the back of an east-facing factory. Leave only the intended products available there among the active stages. Confirm both products reach the intended drawers. Watch for a servo taking the first product exclusively.

### North service branch

The Deep Dark portal needs four quintuple blocks, equivalent to **236,196 cobblestone**. Leave the lower north drawer locked to cobblestone. A short riser directly behind it bypasses the stock limit for that drawer alone. Its compressed forms share inventory. Count the base units once.

At floor level, extend the rear item line one block north, then east. Fit a fourth basic servo on the south face of that elbow, facing the factory. Set it to ignore redstone. In the factory's side panel, enable yellow on the back and blue on the right. Disable yellow on the right and blue on the back. The north outlet now handles stone, and the rear outlet handles cobble. Keep the north approach clear for servicing.

The single rear servo previously starved the stone drawer at 64. With the new branch, stone reached 128. A second test took one stone and confirmed the drawer returned to 128 while cobblestone rose from 1,578 to 1,612. This run retains the stock filter. Preserve its limits when converting to shared conduits.

### Two attachments behind the gravel drawer

The upper Itemduct has a Signalum Filter facing up into the drawer controller. Leave its blacklist empty, count items in transit and set the stock limit to 128. The same duct has a basic Filter facing east. Give that one an empty whitelist to block the direct shortcut into gravel. Reopen both panels to check the settings before refitting the taped drawer.

Without this pair, a continuous stream of cobblestone could keep silicon and glass waiting even while their machines held two full stacks. Both stone and glass reached 128 with the limit active. Avoid void upgrades here. A stopped line saves power when the buffers are full.

**Return materials through ME.** Direct deposits into a drawer can put one product above the 128 limit while a delivery is in transit. That can stall both outputs from the same machine. If one drawer stops refilling, check the other drawer in the pair. Remove enough of the overstocked product to leave space for at least one eight-item delivery. Keep those items in hand until both drawer counts settle, then return the excess through ME.

ES tested this with a full gravel stage and an overfilled silicon drawer. Once silicon fell below the limit, it rose from 117 to 128 in about 14 seconds. Gravel then rose from 95 to 128. Both counts held.

### Commissioning check

With all three machines active, we took a stack each of stone and glass from ME. The stone listing climbed from 97 during refilling to 129 while the stack was still in hand. The glass listing held at 131 on both follow-up checks. For another test keep the withdrawal separate until the drawer count recovers.

Before adding the north branch, all six drawers held exactly 128 units. ES verified that the sand and glass pair recovered in about 15 seconds and cobblestone went from 55 to 128 in under 50 seconds. These times include the material already waiting inside the factories. A long continuous withdrawal will refill more slowly.
