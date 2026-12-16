# Rear feed for the four presses

[Exact ports](rear-feed.json) · [Machine positions](machines.json)

**Select one recipe at a time.** The west chest feeds one press. The east chest collects all four kinds of prints. Use the front panels for assembly or when another player has the rear line in use.

1. Wait for the input chest and press work slots to clear. Check that the last print arrived.
2. Open the connector against the west chest. Set its **extract** color to match the material in the table. Leave the press settings alone.
3. Load one matching blank. Collect its print from the east chest. Return the selector to **red** when finished.

| Select | Insert | Expect |
| --- | --- | --- |
| Black | Silicon | Printed Silicon |
| Red | Gold ingot | Printed Logic Circuit |
| Green | Pure Certus Quartz Crystal | Printed Calculation Circuit |
| Brown | Diamond | Printed Engineering Circuit |

The chests have no filters. A wrong selection can jam a press. Empty the input chest first, then remove the misplaced blank from the center slot of the selected machine. Leave its top plate seated.

## Layout

Offsets start at the hall center. Both rows sit one block above the floor. The chest lids and the south walk stay clear.

| South offset | West 13 | West 12 | West 11 | West 10 | West 9 | West 8 | West 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Pier | Silicon | Logic | Calculation | Engineering | Assembly | Pier |
| 7 | Input | Conduit | Conduit | Conduit | Conduit | Output | Clear |
| 8 | Walk | Walk | Walk | Walk | Walk | Walk | Walk |

Each press accepts its own color and extracts on blue. The east chest accepts blue. Set all extractors to Always Active. The output chest sits behind assembly, which has no conduit connection. Keep the upper and lower press slots off the line.

## Test record

Each blank produced one matching print in the east chest. All four plates stayed in place and the lower, center and output slots cleared. The gold test ran with the logic press alone. A shared channel sent the first Certus crystal to the logic press. The crystal was recovered and printed on green. Each subsequent trial used its own channel. Mixed loads and bulk operation remain untested.
