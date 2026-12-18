# Southwest Workshop

**In progress** · House lead · Revision 10

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The curing bath is working. The stepped frame is installed. Five machines face north. All ten cable segments are connected below the floor. Use the [service deck](service-deck/) to reach the feed. [Machine and water positions](machines.json) use the [hall](../) origin. The structure contains only the twenty-four decorative blocks.
Stand on the north side for the machines. The [crafting island](crafting-island/) and western passage now frame the two ends. Leave south 5 and 8 open at walking height. Use the [rear feed plan](rear-feed.md) for the two chests and four installed conduits. See the [repair counter](repair-counter/) for the anvil and eight tool hooks. Keep both silver ends of the bath accessible.
The old rim has already moved. Its eight blocks are reused here. The change list records the finished relocation. Do not dismantle the new bath.
Use the machines from west to east for silicon, logic, calculation, engineering and assembly. Leave the four presses in place. The workshop produced a logic processor from a fresh gold print, printed silicon and redstone. The next two presses printed a calculation circuit from pure Certus Quartz and an engineering circuit from a diamond. The west station printed one silicon from a single smelted Certus Quartz dust. All five manual cycles passed. All four rear routes passed individual tests. Select the matching extract color at the west chest before loading one blank. Return the selector to red for gold.

The [numbered signs](labels.json) above the machines show each station’s role. From the north aisle, read from right to left for silicon through assembly. The gold chest two steps west of the first upright holds the Press Library. Keep the space above its lid clear.

## Charger

The upright charger stands three blocks west and five south of the hall center, beside the crafting island. Look for the Charged Certus sign at the end of the inscriber row. Use an empty hand to collect the charged crystal. The [machine plan](machines.json) shows the smart cable directly below the charger. It joins the existing east–west Fluix line. Keep the crafting position immediately south clear.

## Construction order

1. **bath** (8) Complete. The recovered rim surrounds the lamp at west 6, south 10. Cast at the two ends and keep the middle source intact.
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

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -9, 1, 7 | M | Already moved to the new rim. |
| -10, 1, 7 | E | Already moved to the new rim. |
| -8, 1, 7 | E | Already moved to the new rim. |
| -9, 1, 9 | M | Already moved to the new rim. |
| -10, 1, 9 | E | Already moved to the new rim. |
| -8, 1, 9 | E | Already moved to the new rim. |
| -11, 1, 8 | S | Already moved to the new rim. |
| -7, 1, 8 | S | Already moved to the new rim. |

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
