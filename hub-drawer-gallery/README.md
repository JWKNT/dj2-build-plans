# Hub Drawer Gallery

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Continue north from the [hall](../me-hub/). The [first fifteen tiles](progress.json) form a five-wide landing with a central lamp. The north guard is back in place until the side lanes and edge rails are ready. Build only the entrance through north offset 19 in these finishes for now. The house lead is reviewing materials for the drawer banks.

Eight recessed panels flank a seven-wide passage. Each panel reserves sixteen framed drawer blocks, a drawer controller and a storage bus. The two rear lanes give access from either end. The four drawers per column run from floor level to one block below the lit trim.

See the [equipment overlay](storage.json) for all 128 positions. The shell uses five finishes. Match the drawer faces to silver Tyrian with graphite borders and cyan trim. Test the framing table on a single empty drawer and check its label at night before making a batch.

Build the first pair at the hall entrance. Face the west drawers east and the east drawers west. Put the controller behind the second column and face a bus inward against its back. Keep the graphite borders between groups. Confirm independent inventory counts on both panels before multiplying the design.

The eight bus drops replace silver floor tiles under the buses only when the cables and covers are ready. Leave the north trunk open for the future wing. Count the actual channels on each branch and confirm that no other bus already exposes the same inventory. Preserve existing drawer contents, upgrades and locks during migration.

## Construction order

1. **floor** (425) Extend north from the hall. Build one five-block section at a time. Keep the three middle lanes available for passing.
2. **guard** (75) Guard the rear maintenance paths and close the far end. Leave the five-wide entrance open. Remove the middle five far rail blocks only when the next bridge opens.
3. **bays** (82) Complete one pair of illuminated bays at a time. Keep the slots for the framed drawers, controllers and rear access open.
4. **roof** (87) Join the cyan rails with five stepped arches. Check each overhead lamp from floor level.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 76 |
| E | `chisel:tyrian` | 13 | variation=13 | 333 |
| L | `chisel:glowstone1` | 15 | variation=15 | 44 |
| M | `minecraft:concrete` | 2 | color=magenta | 41 |
| S | `chisel:tyrian` | 15 | variation=15 | 175 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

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

### Y +6

![Layer 6](layer-6.svg)

### Y +7

![Layer 7](layer-7.svg)
