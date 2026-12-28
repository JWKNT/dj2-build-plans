# Southwest Workshop

**In progress** · House lead · Revision 13

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The curing bath is working. The stepped frame is installed. Five machines face north. All ten cable segments are connected below the floor. Use the [service deck](service-deck/) to reach the feed. [Machine and water positions](machines.json) use the [hall](../) origin. The structure contains only the twenty-four decorative blocks.
Stand on the north side for the machines. The [crafting island](crafting-island/) and western passage now frame the two ends. Leave south 5, 8 and 9 open at walking height. Use the [rear feed plan](rear-feed.md) for the two chests and four installed conduits. See the [repair counter](repair-counter/) for the anvil and eight tool hooks. Keep both silver ends of the bath accessible.
The [Fluix mixer](../../fluix-mixer/) shares all eight rim blocks with this plan. Its feed, water and lighting are in the mixer structure. Leave both rows between the bath and rear feed clear. Both lanes were walked for eleven blocks from west 13 to west 3. Light at foot level was at least 10.
The left wall lever returns prints and finished processors to ME. Leave it on and the floor lever off for terminal requests. For manual work, wait for requests to finish, then switch both levers off. Load the west chest and collect prints from the east chest. For manual assembly, add one redstone per pair to the east chest and switch on the floor lever. Switch it off before restoring the wall lever. The [batch guide](rear-feed.md) shows the underfloor machine and filters.

The [numbered signs](labels.json) above the machines show each station’s role. From the north aisle, read from right to left for silicon through assembly. The gold chest two steps west of the first upright holds the Press Library. Keep the space above its lid clear.

## Dedicated ME feed

The [west cable route](west-feed.json) runs from the west face of the main controller to a full ME Interface directly under the west chest. Follow the 22 glass cables from the controller in the listed order. The vertical run follows the teal corner. Below the floor it crosses west at S1, clear of the tunnel network, then turns south at W13. Keep the older press power feed separate.

A second independent 1k crafting CPU sits at W5 S2, one block below the floor. Attach it to the underside of the graphite Tyrian tile from the service aisle. Its north face touches the eighth cable at W5 S1. It uses one west channel and no new cable. Both reserved drive positions remain free. After placement, allow the network to update and check that the CPU reads formed, powered and active before requesting [two orders at once](../../aster-drive-bank/patterns.md#parallel-crafting).

We returned one of the two recovered silver Tyrian tiles through the new interface. Its buffer emptied and the terminal count rose from two to three. The glass cable at the interface showed power with a channel count of zero during this transfer. Check the actual delivery when testing this line.

The [second interface](assembly-feed.json) supplies finished Logic, Calculation, Engineering and Methodology Processors. Keep the wall lever on and the floor lever off. Each request can also schedule its own missing prints.

The first four patterns in the west interface supply Printed Silicon, Printed Logic Circuit, Printed Calculation Circuit and Printed Engineering Circuit, in that order. Each pattern takes one item. Two terminal orders per pattern returned the requested quantities. Each print used 10 bytes in these tests. Slot five turns an Osmiridium ingot into a Printed Methodology Circuit. A dedicated press sits below the Logic feed. The assembly tests include the fifth pattern. See the [two lever settings](rear-feed.md) before using either chest by hand.

## Charger

The upright charger stands three blocks west and five south of the hall center, beside the crafting island. Look for the Charged Certus sign at the end of the inscriber row. Use an empty hand to collect the charged crystal. The [machine plan](machines.json) shows the smart cable directly below the charger. It joins the existing east–west Fluix line. Keep the crafting position immediately south clear.

## Construction order

1. **bath** (8) Center the rim on the new lamp at west 6, south 11. Cast at the ends and leave the middle source intact.
2. **piers** (6) Build up from graphite through magenta to the matching lamps. Keep five openings along the deck.
3. **beam** (7) Work in from each side. The dark center aligns with the lamp in the floor.
4. **crown** (3) Set the third lamp in the middle with silver shoulders. Check the silhouette from the cross aisle.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 9 |
| L | `chisel:glowstone1` | 15 | variation=15 | 3 |
| M | `minecraft:concrete` | 2 | color=magenta | 6 |
| S | `chisel:tyrian` | 15 | variation=15 | 6 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)
